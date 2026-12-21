# ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs

## Resumen

Caelis v2 es un modelo de extracción de características (feature extraction) de 241.891 parámetros desarrollado por Moissanite Labs / Foundation-0 (autor de Hugging Face: ahrazzle). No es un modelo de lenguaje: toma nubes de puntos o grafos relacionales y los transforma en embeddings que una tarea posterior puede clasificar. Está pensado para investigación en benchmarks geométricos y relacionales sintéticos (suites E1, E2, E3 y E5), no para uso general de texto o visión.

Se construye directamente sobre Caelis v1: los 174.999 parámetros heredados (109 tensores) se transfieren sin modificar y se mantienen congelados, mientras que 66.892 parámetros nuevos se añaden detrás de una puerta residual par-impar que solo se activa cuando aporta. La arquitectura combina operadores algebraicos exactos: resolvente de Faddeev-LeVerrier en lugar de inversión de matriz con Cholesky, volumen quiral exacto en SO(4), transporte racional de Cayley en SU(2) para cuaterniones, guarda de histéresis Schmitt-Cayley y una puerta de ascendencia par-impar.

El checkpoint ocupa aproximadamente 1 MB (1.042.668 bytes) y se ejecuta en CPU o en una única GPU NVIDIA L4 mediante `transformers` con `trust_remote_code=True`. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caelis v2 (custom_code sobre transformers); operadores algebraicos Faddeev-LeVerrier, SO(4) quiral, SU(2) Cayley, guarda Schmitt-Cayley y puerta residual par-impar |
| Parametros totales | 241.891 (174.999 heredados de v1 + 66.892 nuevos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de extracción de características sobre nubes de puntos/grafos; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Modelo base | ahrazzle/caelis-v1 (finetune) |
| Tamano del checkpoint | 1.042.668 bytes (~1 MB) |
| Tamano del repo | 0.0 GB (metadatos Hub) |
| Descargas / likes | 54 descargas, 0 likes |

## Arquitectura y entrenamiento

Caelis v2 es un modelo geométrico de extracción de características que opera sobre nubes de puntos o grafos relacionales y produce embeddings. Sobre la base congelada de Caelis v1 (174.999 parámetros, 109 tensores transferidos verbatim desde el commit `88efa4fa`, SHA-256 `21c18a41...cb908169`), se añaden 66.892 parámetros nuevos en forma de residuos con puerta cero, enrutados a través de `v2_gate`, una puerta invariante bajo permutaciones S_L y de orden O(d), par-impar. Esta puerta garantiza que los parámetros nuevos no alteren el comportamiento de v1 en sus benchmarks (deriva de pesos de 0.000000 en las tres semillas de entrenamiento unificadas).

Los operadores nuevos son: (1) resolvente de Faddeev-LeVerrier, que sustituye la inversión con Cholesky (frágil ante matrices singulares) por lectura de coeficientes polinómicos de una matriz d x d; (2) volumen quiral exacto en SO(4), construido a partir de un marco de vectores que cambia de signo bajo reflexión y permanece fijo bajo rotación; (3) transporte racional de Cayley en SU(2), que actualiza cuaterniones con una fórmula solo de división que mantiene la norma exactamente en uno sin seno, coseno, exp ni raíz cuadrada; (4) guarda de histéresis Schmitt-Cayley, con dos umbrales que reducen los conmutadores en frontera de 16 a 1. El entrenamiento se realizó sobre las suites sintéticas E1, E2, E3 y E5 (E5 es el benchmark quiral de estrés sobre el 24-cell S^3 Ruzsa-Weyl con ciego a 2-cuerpos).

## Capacidades

- Extracción de embeddings a partir de nubes de puntos o grafos relacionales para clasificación posterior.
- Razonamiento relacional de 3 cuerpos en grafos (resuelve la obstrucción 1-WL de 3 cuerpos).
- Detección de quiralidad: separa clases quirales SO(4) espejo cuando los multiconjuntos de 2 cuerpos y los autovalores de Gram son estrictamente iguales.
- Estabilidad numérica: 0 % de fallos donde Cholesky falla entre el 98 % y el 100 %.
- Escalado a N = 512: 4,42x más rápido y 3,62x menos memoria pico que v1 en modo relacional completo; en modo lineal, 56,02x más rápido y 119,5x menos memoria pico.
- No es un modelo de generación de texto ni de visión; no dispone de tool calling, agentes, modo thinking ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Investigación en benchmarks geométricos sintéticos: evaluación de modelos sobre las suites E1, E2, E3 y E5 para medir razonamiento relacional y quiralidad en grafos y nubes de puntos.
- Clasificación de estructuras moleculares o de puntos 3D: usar los embeddings como entrada a un clasificador aguas abajo cuando la orientación espacial (quiralidad) es relevante y los invariantes de 2 cuerpos no bastan.
- Análisis de grafos relacionales con estructura de 3 cuerpos: el modelo captura testigos relacionales de tercer orden que los productos internos por pares y los espectros de covarianza global descartan.
- Procesamiento de nubes de puntos degeneradas: a diferencia de v1, no falla cuando todos los puntos están sobre una línea, gracias al resolvente de Faddeev-LeVerrier en lugar de Cholesky.
- Extracción de características en CPU o en una única NVIDIA L4: el checkpoint de ~1 MB y los 241.891 parámetros permiten ejecución en entornos con recursos muy limitados.
- Comparación de linajes de modelos geométricos: servir como referencia para estudiar compuestos de parámetros con puerta de ascendencia que preservan el comportamiento del modelo padre (deriva 0.000000).

## Benchmarks y rendimiento

| Benchmark | Caelis v2 | Caelis v1 | Diferencia |
|---|---|---|---|
| E1 | 0.9750 | 0.9750 | 0 |
| E2 | 1.0000 | 1.0000 | 0 |
| E3 | 0.9969 | 0.9969 | 0 |
| E5 (quiral) | 1.0000 | 0.2500 | +75,00 pp (zero-shot); +51,77 pp sobre v1 fine-tuned |
| Media E1-E3 | 0.990625 | 0.990625 | 0 |
| Media 4 tareas | 0.992969 | 0.805469 | +0,1875 |

| Metrica de eficiencia | Caelis v2 vs v1 |
|---|---|
| Escalado a N = 512 (modo relacional) | 4,42x más rápido, 3,62x menos memoria pico |
| Modo lineal a N = 512 | 56,02x más rápido, 119,5x menos memoria pico |
| Fallos numéricos | 0 % (Cholesky: 98 %-100 % de fallos) |
| Latencia a N = 16 (modo relacional completo) | 14,85 ms vs 9,29 ms (v2 más lento) |
| Conmutadores en frontera (guarda Schmitt-Cayley) | 16 -> 1 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~1 MB; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: CPU o una única NVIDIA L4 según la model card; cualquier GPU consumer es suficiente por tamaño.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 4090, etc.) y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es de generación de texto).
- Latencia: 14,85 ms a N = 16 en modo relacional completo (frente a 9,29 ms de v1); a N = 512, 4,42x más rápido que v1 en modo relacional y 56,02x en modo lineal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | E5 quiral | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v2 | 241.891 | No aplica (feature extraction) | 1.0000 | Apache 2.0 | Hugging Face |
| Caelis v1 | 174.999 | No aplica (feature extraction) | 0.2500 | Apache 2.0 | Hugging Face |
| Otros modelos geométricos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (extracción de características geométricas sobre nubes de puntos y grafos relacionales) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión general: solo produce embeddings para tareas geométricas y relacionales.
- A N = 16, el modo relacional completo es más lento que v1 (14,85 ms frente a 9,29 ms).
- El único idioma declarado es inglés; no hay soporte multilingüe.
- Requiere `trust_remote_code=True` en `transformers` por el código personalizado (`custom_code`).
- El modelo está orientado a investigación sobre benchmarks sintéticos (E1, E2, E3, E5); no hay evidencia de rendimiento en datos reales de producción.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de cambios.
- El tamaño del repo en el Hub figura como 0.0 GB en metadatos, mientras que la model card indica 1.042.668 bytes para el checkpoint; conviene verificar el contenido real del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs
- Caelis v2 (referencia de la model card): https://huggingface.co/ahrazzle/caelis-v2
- Checkpoint padre Caelis v1: https://huggingface.co/ahrazzle/caelis-v1
- Colección "Best-in-class standard stack": https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub (Moissanite Labs / holosphere): https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/caelis-v2/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
