# ahrazzle/caelis-v2

## Resumen

Caelis v2 (identificador `ahrazzle/caelis-v2`) es un modelo de extracción de características (feature extraction) desarrollado por Moissanite Labs / Foundation-0, publicado por el usuario `ahrazzle` en Hugging Face. No es un modelo de lenguaje generativo, sino un extractor de representaciones geométricas diseñado para razonamiento relacional sobre nubes de puntos. Concretamente, opera sobre puntos unitarios en la esfera $\mathbb{S}^{d-1}$ y calcula invariantes algebraicos exactos (resolventes de Faddeev-LeVerrier, canales de quiralidad $SO(4)$, transporte de cuaterniones $SU(2)$) que preservan información de tercer orden y orientación espacial, dos propiedades que los modelos basados en productos internos por pares o en espectros de covarianza descartan.

El modelo se construye como un finetune directo de `ahrazzle/caelis-v1`, del que hereda 109 tensores (174.999 parámetros) congelados sin deriva, y añade 66.892 parámetros nuevos en una compuerta residual (`v2_gate`). El total de parámetros es de 241.891, según la model card, aunque los metadatos del Hub reportan 257.226 pesos completos. Su relevancia radica en que elimina la complejidad $O(N^3)$ de la versión anterior sustituyéndola por un resolvente $O(N d^2)$ sin descomposición de Cholesky, y en que resuelve simetrías quirales de 3 cuerpos que ni los baselines por pares ni Caelis v1 podían distinguir.

Es un modelo de nicho, orientado a investigación en geometría computacional y aprendizaje relacional, no a tareas de generación de texto, código o diálogo. Su licencia Apache 2.0 y su tamaño reducido lo hacen fácilmente desplegable, pero su ámbito de aplicación es muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor de características geométrico con operadores algebraicos exactos (Faddeev-LeVerrier, Cayley-Menger, SU(2) Cayley); no es un transformer generativo |
| Parametros totales | 241.891 (según model card); 257.226 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.042.668 bytes) |

## Arquitectura y entrenamiento

Caelis v2 no es un transformer ni un modelo de lenguaje. Es un módulo de extracción de características que compone cuatro operadores algebraicos exactos sobre la arquitectura de Caelis v1. El primero es un resolvente de Faddeev-LeVerrier que calcula adjugados polinómicos de la matriz de momentos $S = \frac{1}{N}\sum_j u_j u_j^\top$ en tiempo $O(N d^2)$, sustituyendo los tensores de Cayley-Menger esféricos $(B, L, L, L)$ y las descomposiciones `eigvalsh` de v1, que imponían coste $O(L^3)$ y fallaban en nubes de puntos degeneradas. El segundo añade canales de volumen Krylov-Jacobiano con signo, invariantes bajo $SO(4)$, para capturar quiralidad. El tercero implementa transporte racional de cuaterniones $SU(2)$ con la fórmula de Euler de cuatro cuadrados, conservando la norma unitaria. El cuarto es una guarda de histéresis Schmitt-Cayley de doble umbral que reduce el chatter en fronteras deterministas.

El entrenamiento consiste en el transferencia verbatim de los 109 tensores de Caelis v1 (174.999 parámetros) mantenidos congelados, con deriva de pesos de 0.000000 en las tres semillas de entrenamiento, más 66.892 parámetros nuevos enrutados por la compuerta `v2_gate`, que es invariante bajo $O(d)$ y $S_L$ y paridad par. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje. La innovación técnica destacable es la eliminación completa de Cholesky (0% de fallos frente al 98-100% de Cholesky en nubes casi singulares) y la conservación exacta de la norma de los cuaterniones (error de 2,66e-15).

## Capacidades

- Extracción de características geométricas sobre nubes de puntos unitarios en $\mathbb{S}^{d-1}$.
- Cálculo de invariantes relacionales de tercer orden (resuelve la obstrucción 1-WL de 3 cuerpos).
- Distinción de clases quirales $SO(4)$ espejo que los baselines por pares y Caelis v1 no separan.
- Transporte de cuaterniones $SU(2)$ con conservación exacta de norma unitaria.
- Robustez numérica ante nubes de puntos degeneradas, duplicadas o casi singulares (residuo de resolvente inferior a 2,78e-15).
- Reducción de chatter en fronteras de decisión mediante histéresis de doble umbral.
- Carga determinista bit a bit vía `CaelisV2Model.from_pretrained` y `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- No soporta tool calling, function calling, agentes, generación de texto, código, matemáticas simbólicas ni visión.
- Capacidad multilingüe: no disponible; solo inglés en metadatos, aunque al no ser un modelo de lenguaje el idioma es en gran medida irrelevante para su función.

## Casos de uso

- Investigación en aprendizaje relacional geométrico: el modelo sirve como extractor de features para experimentos que requieran distinguir configuraciones de puntos con los mismos multiconjuntos de distancias por pares pero distinta orientación, aprovechando los canales de quiralidad $SO(4)$.
- Análisis de estructuras moleculares y conformaciones: dado un conjunto de coordenadas unitarias, el resolvente $O(N d^2)$ permite calcular invariantes de forma robusta ante configuraciones casi degeneradas donde Cholesky falla, útil en quimioinformática y docking.
- Detección de simetrías y enantiomería en datos 3D: la separación de clases quirales espejo permite clasificar configuraciones que son imágenes especulares entre sí, un caso relevante en cristalografía y visión por computador 3D.
- Benchmarking de modelos relacionales: el modelo incluye benchmarks sintéticos (E1, E2, E3, E5) y nulls exactos que pueden usarse como referencia para evaluar otros extractores geométricos.
- Procesamiento de nubes de puntos a gran escala con restricciones de VRAM: el modo `forward_resolvent_only` reduce el pico de VRAM a 33,5 MB y el tiempo a 6,29 ms para $N=512$ en una NVIDIA L4, adecuado para pipelines con muchos puntos o lotes grandes.
- Sistemas de verificación geométrica en producción: la carga bit-exacta y la ausencia de fallos numéricos en nubes degeneradas permiten usar el modelo en validaciones deterministas donde la reproducibilidad es crítica.
- Investigación en teoría de gauge discreta: los canales de invariancia gauge y quiralidad documentados pueden emplearse como bloque de features en experimentos de física computacional.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan Caelis v2 con Caelis v1 en tareas sintéticas del propio autor.

| Benchmark | Caelis v1 | Caelis v2 | Observaciones |
|---|---|---|---|
| E1 | 0,9750 | 0,990625 (media 4 tareas) | Sin regresión; v2 mantiene el manifold de decisión de v1 |
| E2 | 1,0000 | 1,0000 | Sin regresión |
| E3 | 0,9969 | 0,9969 | Sin regresión |
| E5 (24-cell $S^3$ Ruzsa-Weyl, 2-body-blind chiral) | 0,2500 zero-shot; 0,4823 fine-tuned | 1,0000 ± 0,0000 (640/640) | +75,00 pp sobre v1 zero-shot; +51,77 pp sobre v1 fine-tuned |
| Media OOD 4 tareas | No disponible | 0,992969 | — |
| Null $S_4$ (24 permutaciones) | No disponible | 0,250000 en E1, E2, E3, E5 | Null exacto |
| Null feature-scrambled (16 semillas) | No disponible | [0,2434, 0,2537] | — |

Rendimiento medido en NVIDIA L4 con $N=512$:

| Modo | Tiempo | Pico VRAM | Aceleración vs v1 |
|---|---|---|---|
| Relacional completo | 79,67 ms | 1104,2 MB | 4,42× más rápido; 3,62× menos VRAM |
| Solo resolvente (`forward_resolvent_only`) | 6,29 ms | 33,5 MB | 56,02× más rápido; 119,5× menos VRAM |

Tasa de fallo del resolvente: 0% frente al 98-100% de Cholesky en 200 nubes rank-1, rank-2, duplicadas y casi singulares ($10^{-10}$). Residuo máximo del resolvente: inferior a 2,78e-15. Deriva de pesos del padre: 0,000000 en las tres semillas. Deriva máxima de logits bajo $SO(4)$: 1,43e-6; bajo $SO(8)$: 9,54e-7. Error de conservación de norma $SU(2)$: 2,66e-15. Reducción de chatter: de 16 a 1 en frontera determinista; 5,99× en trayectoria ruidosa (de 13,35 a 2,23 flips).

## Requisitos de hardware

- VRAM estimada: 33,5 MB en modo solo resolvente y 1104,2 MB en modo relacional completo para $N=512$ (medido en NVIDIA L4).
- GPU recomendadas: NVIDIA L4 (medida), y por el reducido tamaño del modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM; una RTX 4090 o RTX 3060 son suficientes.
- Cabe en GPU consumer: sí, con amplio margen; el modelo completo ocupa aproximadamente 1 MB en disco (1.042.668 bytes).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo de lenguaje generativo estas herramientas no aplican.
- Latencia y throughput: 6,29 ms por forward en modo resolvente y 79,67 ms en modo relacional completo para $N=512$ en L4; el throughput escala con $N$ de forma aproximadamente lineal en el modo resolvente ($O(N d^2)$) y cuadrática o superior en el modo relacional completo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (extractores geométricos con invariancia quiral y resolventes exactos). La comparación más directa es con su propio predecesor:

| Modelo | Parámetros | Contexto | E5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v1 | 174.999 | No disponible | 0,2500 zero-shot | Apache 2.0 | Hugging Face |
| Caelis v2 | 241.891 (card) / 257.226 (Hub) | No disponible | 1,0000 | Apache 2.0 | Hugging Face |

Frente a baselines por pares o basados en espectros de covarianza, la model card indica que estos descartan información de tercer orden y orientación, pero no se proporcionan nombres ni resultados numéricos de dichos baselines en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; no debe evaluarse con MMLU, HumanEval o GSM8K.
- Ámbito de aplicación muy restringido a nubes de puntos unitarios y razonamiento relacional geométrico; fuera de ese dominio su utilidad es nula.
- Los benchmarks E1, E2, E3 y E5 son sintéticos y definidos por el propio autor; no hay validación independiente publicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación por la comunidad.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Discrepancia entre el recuento de parámetros de la model card (241.891) y los metadatos del Hub (257.226); conviene verificar contra los tensores reales.
- Idiomas: solo inglés en metadatos; al no ser generativo, el impacto es limitado, pero no se documentan capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido habitual, pero los invariantes calculados pueden ser numéricamente inestables en configuraciones extremas no cubiertas por los tests del autor.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte; el modelo se ofrece tal cual.
- No se documentan sesgos de datos porque no se documenta el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v2
- Checkpoint padre (Caelis v1): https://huggingface.co/ahrazzle/caelis-v1
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub (Moissanite-Labs/holosphere): https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/caelis-v2/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
