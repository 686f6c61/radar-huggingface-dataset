# ahrazzle/caelis-v2

## Resumen

Caelis v2 (`ahrazzle/caelis-v2`) es un modelo de extraccion de caracteristicas (feature extraction) de tamano muy reducido, desarrollado por Moissanite Labs / Foundation-0, que transforma nubes de puntos o grafos relacionales en embeddings matematicos utilizables por tareas posteriores de clasificacion. No es un modelo de lenguaje ni de vision general: su dominio es el razonamiento geometrico y relacional sobre conjuntos sinteticos de evaluacion (suites E1, E2, E3 y E5).

El modelo se construye directamente sobre Caelis v1: hereda sus 174.999 parametros congelados sin modificacion y anade 66.892 parametros nuevos (241.891 en total, checkpoint de 1.042.668 bytes) detras de una puerta de residual par que solo se activa cuando aporta. Respecto a v1, corrige tres limitaciones simultaneas: el coste cubico en tiempo y memoria de comparar cada terna de puntos, los fallos numericos ante nubes de puntos degeneradas y la incapacidad de distinguir clases quirales (imagen especular) y estructura de tres cuerpos.

Su relevancia actual es de investigacion: demuestra que es posible componer operadores algebraicos exactos (resolvente de Faddeev-LeVerrier, volumen quiral SO(4), transporte racional de Cayley en SU(2)) sobre un checkpoint congelado sin degradar el rendimiento previo, elevando la media de cuatro tareas de 0,805469 a 0,992969 y pasando de 0,2500 a 1,0000 en el benchmark quiral E5. Se ejecuta en CPU o en una unica NVIDIA L4 mediante `transformers` con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de extraccion de caracteristicas geometricas con operadores algebraicos exactos (Faddeev-LeVerrier, SO(4) quiral, SU(2) Cayley, guarda de histeresis Schmitt-Cayley); codigo personalizado (`custom_code`) |
| Parametros totales | 241.891 (174.999 heredados de v1 congelados + 66.892 nuevos con puerta cero); los metadatos del Hub indican 257.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de extraccion sobre nubes de puntos y grafos, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) en metadatos; el modelo opera sobre geometria y grafos, no sobre texto libre |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `21c18a41...cb908169`) |
| Tamano del checkpoint | 1.042.668 bytes (aproximadamente 1 MB) |
| Modelo base | `ahrazzle/caelis-v1` (commit `88efa4fa`) |
| Pipeline | `feature-extraction` |
| Libreria | transformers |

## Arquitectura y entrenamiento

Caelis v2 no es un transformer generativo: es un extractor de embeddings sobre nubes de puntos y grafos relacionales. Sobre los 109 tensores heredados de Caelis v1 (174.999 parametros, transferidos literalmente y congelados con deriva de peso 0,000000 en las tres semillas de entrenamiento unificadas) se anaden 66.892 parametros residuales con puerta cero, enrutados a traves de una puerta de residual par (`v2_gate`) estrictamente invariante bajo O(d) y S_L. Esa invariancia garantiza que los parametros nuevos no puedan romper el manifold de decision de v1 en E1, E2 y E3.

Las innovaciones tecnicas declaradas son cinco. Primero, el resolvente de Faddeev-LeVerrier sustituye la inversion por Cholesky (que falla con matrices singulares) por la lectura de coeficientes polinomicos de una matriz d x d. Segundo, un volumen quiral exacto SO(4) que cambia de signo bajo reflexion especular y permanece fijo bajo rotacion. Tercero, transporte racional de Cayley en SU(2): actualizacion de cuaterniones con una formula solo de division que mantiene la norma exactamente en uno, sin `sin`, `cos`, `exp` ni `sqrt`. Cuarto, una guarda de histeresis Schmitt-Cayley de dos umbrales que reduce los conmutados en frontera de 16 a 1. Quinto, la puerta de ascendencia par ya mencionada.

El entrenamiento se realizo sobre suites sinteticas de evaluacion geometrica y relacional (E1, E2, E3 y E5). No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO, dado que el modelo no es de lenguaje.

## Capacidades

- Extraccion de embeddings a partir de nubes de puntos o grafos relacionales, aptos para clasificacion posterior.
- Razonamiento relacional de tres cuerpos sobre grafos (resuelve la obstruccion 1-WL 3-body heredada de v1).
- Distincion de quiralidad: separa clases quirales SO(4) espejo cuando los multiconjuntos de dos cuerpos y los autovalores de Gram son estrictamente iguales.
- Estabilidad numerica ante entradas degeneradas: 0 % de fallos donde Cholesky falla entre el 98 % y el 100 %.
- Escalado eficiente: a N = 512, 4,42x mas rapido y 3,62x menos memoria pico que v1; en modo lineal, 56,02x mas rapido y 119,5x menos memoria pico.
- No soporta generacion de texto, tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en benchmarks geometricos sinteticos: evaluar el modelo sobre las suites E1, E2, E3 y E5 para medir invarianza relacional y sensibilidad quiral en condiciones controladas.
- Clasificacion de estructuras moleculares o de graficos 3D: usar los embeddings como entrada de un clasificador posterior cuando la tarea depende de orientacion espacial y relaciones de tres cuerpos.
- Deteccion de enantiomeros en datos sinteticos: aprovechar el volumen quiral SO(4) para distinguir configuraciones espejo que los invariantes de dos cuerpos no separan.
- Validacion de operadores algebraicos: emplear el resolvente de Faddeev-LeVerrier y el transporte de Cayley en SU(2) como referencia para probar implementaciones numericas alternativas a Cholesky.
- Procesamiento de nubes de puntos degeneradas: escenarios donde todos los puntos son colineales o la matriz de Gram es singular, con 0 % de fallos frente al 98-100 % de Cholesky.
- Despliegue en entornos con recursos minimos: inferencia en CPU o en una unica NVIDIA L4 con un checkpoint de aproximadamente 1 MB, adecuado para prototipado rapido y experimentos reproducibles.
- Estudio de composicion de checkpoints: analizar el efecto de anadir parametros con puerta cero sobre un modelo congelado sin regresion en las tareas originales.

## Benchmarks y rendimiento

| Benchmark | Caelis v2 | Caelis v1 | Notas |
|---|---|---|---|
| E1 | 0,9750 | 0,9750 | Sin regresion (3 semillas, std = 0,0000) |
| E2 | 1,0000 | 1,0000 | Sin regresion |
| E3 | 0,9969 | 0,9969 | Sin regresion |
| Media E1-E3 | 0,990625 | 0,990625 | Identica a v1 |
| E5 (quiral, 24-cell S^3 Ruzsa-Weyl) | 1,0000 | 0,2500 | +75,00 puntos sobre v1 zero-shot; +51,77 sobre v1 fine-tuned |
| Media cuatro tareas | 0,992969 | 0,805469 | Mejora global |

| Metrica de eficiencia | Caelis v2 | Caelis v1 |
|---|---|---|
| Escalado a N = 512 (modo relacional) | 4,42x mas rapido, 3,62x menos memoria pico | Referencia |
| Modo lineal a N = 512 | 56,02x mas rapido, 119,5x menos memoria pico | Referencia |
| Latencia a N = 16 (modo relacional completo) | 14,85 ms | 9,29 ms (v2 es mas lento) |
| Fallos numericos ante matrices singulares | 0 % | Cholesky falla 98-100 % |
| Conmutados en frontera (guarda de histeresis) | 1 | 16 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1.042.668 bytes y el modelo tiene 241.891 parametros.
- GPU recomendadas: una unica NVIDIA L4 es el entorno declarado por el autor; cualquier GPU consumer moderna es sobrada.
- Cabe en CPU y en cualquier GPU consumer (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia: 14,85 ms a N = 16 en modo relacional completo y 9,29 ms en v1; a N = 512, 4,42x mas rapido que v1 en modo relacional y 56,02x en modo lineal. No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v2 (`ahrazzle/caelis-v2`) | 241.891 | No aplica (geometria) | Media E1-E3 0,990625; E5 1,0000 | Apache 2.0 | Hugging Face |
| Caelis v1 (`ahrazzle/caelis-v1`) | 174.999 | No aplica (geometria) | Media E1-E3 0,990625; E5 0,2500 | Apache 2.0 | Hugging Face |
| Otros modelos de extraccion geometrica | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente a su modelo base Caelis v1. No se dispone de datos sobre alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de vision general: solo procesa nubes de puntos y grafos relacionales; no genera texto ni admite tool calling.
- En modo relacional completo y con pocos puntos (N = 16) es mas lento que v1: 14,85 ms frente a 9,29 ms.
- Los resultados se han medido exclusivamente en suites sinteticas (E1, E2, E3, E5); no hay evidencia de generalizacion a datos reales.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor en el entorno de inferencia.
- El idioma declarado es ingles, aunque el modelo no opera sobre texto libre.
- El numero de parametros difiere entre la model card (241.891) y los metadatos del Hub (257.226); conviene verificar el checkpoint antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta orientado a investigacion y no se documentan garantias de robustez fuera de los benchmarks sinteticos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erroneas fuera de la distribucion de entrenamiento.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v2
- Checkpoint padre (Caelis v1): https://huggingface.co/ahrazzle/caelis-v1
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/caelis-v2/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
