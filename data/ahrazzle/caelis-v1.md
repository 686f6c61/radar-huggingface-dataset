# ahrazzle/caelis-v1

## Resumen

Caelis v1 es un modelo de extracción de características desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle`) que aborda un problema muy concreto: el razonamiento relacional invariante a transformaciones de gauge. A diferencia de los transformers convencionales, que ligan sus representaciones a coordenadas, bases o alfabetos simbólicos arbitrarios, Caelis opera nativamente sobre la esfera unitaria y compara relaciones de tres cuerpos mediante liftings de Cayley-Menger, de modo que la misma estructura produce la misma salida aunque se rote, reescale o renombre.

Se trata de una arquitectura original escrita desde cero, con solo 174.999 parámetros (0,175 M) y un fichero `model.safetensors` de 771.604 bytes. No es un modelo generativo: su pipeline es `feature-extraction` y está pensado para emparejamiento estructural, reglas algebraicas y tests de si un sistema ha aprendido un patrón o solo ha memorizado su notación. La ventana de contexto no aplica en el sentido habitual (no hay embeddings posicionales); la entrada es un grafo relacional con características de nodo y de arista.

Su relevancia radica en que demuestra que un modelo minúsculo, con invariancia exacta a $SO(d)$ y a reescalados positivos, supera a baselines mucho mayores en tareas de asociatividad algebraica fuera de distribución, con un consumo energético por consulta medido varios órdenes de magnitud inferior. Es, por tanto, una prueba de concepto de arquitectura más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CaelisModel` (original from-scratch, hiperesférica relacional; 3 etapas triangulares) |
| Parametros totales | 174.999 (0,175 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin embeddings posicionales; entrada como grafo relacional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor reporta inferencia en FP32) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 771.604 bytes) |

## Arquitectura y entrenamiento

Caelis es una arquitectura relacional hiperesférica que opera sobre la esfera unitaria $\mathbb{S}^{d-1}$. Para vectores unitarios $u_i, u_j, u_k$ define invariantes de Gram por pares $g_{ij} = \langle u_i, u_j \rangle$ y calcula el producto triple cíclico $p_{ijk} = g_{ij} g_{jk} g_{ki}$ junto con el determinante de Gram/Cayley-Menger de $3 \times 3$, que es siempre no negativo. Como cada término se factoriza en productos sobre $(i,j)$, $(i,k)$ y $(k,j)$, la contracción triangular ponderada de tres cuerpos se ejecuta como cuatro multiplicaciones matriciales batched exactas, sin materializar tensores de 5 dimensiones.

La red tiene tres etapas triangulares: una capa 0 equivariante $S_L$ que actúa como lifting existencial bilineal de 2 saltos (con activación `tanh(2 * sum_k ...)` sobre contracciones salientes, de fuente compartida y de destino compartido, alimentando un stem de conjunción SwiGLU) y dos bloques esféricos de Cayley-Menger de tres cuerpos. Las representaciones de nodo se mantienen en la esfera mediante transporte ortogonal Woodbury-Cayley sesgado de rango 4 y mezcla isotrópica ortonormal Walsh-Hadamard $H_d / \sqrt{d}$. La configuración es `d_model = 64`, `d_edge = 32`, `n_layers = 2` (+ capa 0), `n_heads = 4`, `d_ff = 128` y `cayley_rank = 4`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor respalda propiedades de invariancia con 177 teoremas en Lean 4.36.0 de axiomas vacíos.

## Capacidades

- Extracción de características relacionales sobre grafos con características de nodo (`[B, L, 12]`) y de arista (`[B, L, L, 9]`), o sobre vectores crudos.
- Invariancia exacta a rotaciones $SO(d)$ y a reescalados positivos (deriva máxima de logits en FP32 de 1,07e-6 sobre 32 rotaciones de Haar en $SO(8)$).
- Razonamiento relacional de tres cuerpos: detección de asociatividad algebraica $(a*b)*c = a*(b*c)$ y reglas estructurales.
- Emparejamiento estructural entre dominios mediante `caelis_interpose.py`, con puntuación de isomorfismo de operadores invariante a $SO(d)$ y gating radial de pre-norma.
- Evaluación de si un sistema ha aprendido un patrón o solo su notación (tests de rotación, reescalado y renombrado).
- Integración estándar con `transformers` vía `AutoConfig`/`AutoModel` con `trust_remote_code=True` y `CaelisModel.from_pretrained("ahrazzle/caelis-v1")`.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión ni audio; no es un modelo generativo.

## Casos de uso

- Verificación de pipelines de razonamiento algebraico: dado un conjunto de tripletas de un dominio, Caelis puntúa si la regla de asociatividad se cumple de forma invariante a la representación, útil como test de regresión en sistemas simbólicos.
- Emparejamiento de operadores entre dominios: con `caelis_interpose.py` se puede comprobar si dos estructuras algebraicas de dominios distintos son isomorfas bajo rotación y reescalado, por ejemplo para traducir reglas entre formalismos.
- Detección de memorización frente a generalización: al evaluar un modelo o dataset bajo rotaciones de Haar y reescalados, Caelis sirve como referencia de comportamiento invariante y permite aislar si un fallo viene de la notación.
- Auditoría de representaciones: como extractor de características sobre grafos relacionales pequeños, permite medir estabilidad de embeddings bajo cambios de base ortonormal en experimentos de interpretabilidad.
- Prototipado de arquitecturas geométricas: con 0,175 M de parámetros y licencia Apache 2.0, es un banco de pruebas para validar ideas de atención relacional, transporte ortogonal y mezcla Walsh-Hadamard antes de escalarlas.
- Investigación en eficiencia energética: el autor reporta 0,008093 J/consulta frente a 8,763784 J/consulta de un baseline grande medido con NVML a ~49 Hz, lo que lo hace adecuado para estudios comparativos de coste por inferencia en tareas relacionales.
- Docencia y divulgación: por su tamaño y su base matemática explícita (Cayley-Menger, Gram, $SO(d)$), sirve para ilustrar invariancia de gauge en modelos de aprendizaje.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre NVIDIA A10, en precisión FP32, para tareas OOD de asociatividad algebraica (E1, E2, E3):

| Modelo | E1 | E2 | E3 | Media OOD | Energía por consulta |
|---|---|---|---|---|---|
| Caelis v1 (checkpoint unificado) | 0,9750 | 1,0000 | 0,9969 | 0,9906 | 0,008093 J |
| Caelis v1 (mejor semilla, E1) | 0,9583 | 1,0000 | 1,0000 | 0,9861 | no disponible |
| Baseline Stage-1 pairwise | 0,6104 | no disponible | no disponible | no disponible | no disponible |
| B0 (tokens discretos) | 0,3184 | no disponible | no disponible | no disponible | no disponible |
| B1 (euclídeo) | 0,2549 | no disponible | no disponible | no disponible | no disponible |
| B2 (`google/gemma-4-E2B-it`, BF16 zero-shot) | 0,2656 | no disponible | no disponible | no disponible | 8,763784 J |

El autor indica una ventaja de +72,05 puntos porcentuales en precisión OOD media y 1.082,9x menos energía por consulta frente al baseline B2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (771.604 bytes en safetensors); el consumo real lo dominan las activaciones del grafo de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna; el autor reporta mediciones en NVIDIA A10. También es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso iGPU) y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el código custom del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y por su naturaleza de `feature-extraction` no encaja en esos servidores de generación.
- Latencia y throughput: no disponibles de forma agregada; el autor aporta telemetría energética (0,008093 J/consulta, muestreo NVML a ~49 Hz) pero no latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v1 | 174.999 | no aplica (grafo) | Extracción relacional invariante | Apache 2.0 | Hugging Face |
| Baseline B0 (tokens discretos) | no disponible | no disponible | Asociatividad algebraica | no disponible | interno del autor |
| Baseline B1 (euclídeo) | no disponible | no disponible | Asociatividad algebraica | no disponible | interno del autor |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Generación general zero-shot | no disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría (extractores relacionales invariantes) más allá de los baselines internos del autor; indíquese como "no disponible" cualquier otra comparación.

## Limitaciones y advertencias

- Modelo de nicho: no genera texto ni mantiene conversaciones; su uso está restringido a extracción de características y scoring relacional.
- Idiomas: solo inglés (`en`); no hay soporte multilingüe declarado.
- Tamaño extremo: 0,175 M de parámetros implica capacidad de representación muy limitada fuera de las tareas relacionales para las que fue diseñado.
- Riesgo de sobreajuste a las tareas E1/E2/E3 del autor: los benchmarks son internos y no hay evaluación en tareas estándar que permita calibrar su generalidad.
- Requiere `trust_remote_code=True` y código custom (`caelis_interpose.py`), lo que añade superficie de ataque y dependencia del repo del autor en producción.
- Las garantías de invariancia están respaldadas por 177 teoremas en Lean 4.36.0 y mediciones empíricas en FP32; no se documenta comportamiento en FP16/BF16 ni en cuantización.
- Licencia Apache 2.0 permite uso comercial, pero al ser una prueba de concepto sin mantenimiento declarado, conviene fijar una revisión concreta del repo.
- No se documentan sesgos sociales ni de alucinación en el sentido generativo, pero tampoco hay evaluación de robustez frente a entradas malformadas o grafos de gran tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/caelis-v1
- Colección "Frontier Architecture POCs": https://huggingface.co/collections/ahrazzle/frontier-architecture-pocs
- Repositorio GitHub (Foundation-0/continuum): https://github.com/Foundation-0/continuum
- Licencia: https://huggingface.co/ahrazzle/caelis-v1/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
