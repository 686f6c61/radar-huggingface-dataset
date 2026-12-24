# ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs

## Resumen
Caelis v2 es un modelo de extraccion de caracteristicas geometricas desarrollado por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`). Toma nubes de puntos o grafos relacionales como entrada y los convierte en embeddings matematicos utilizables por tareas downstream (clasificacion, deteccion de estructura, analisis relacional). No es un modelo de lenguaje ni de vision general: su dominio es la geometria y el razonamiento relacional.

El modelo parte de Caelis v1 (`ahrazzle/Caelis-v1-CayleyMenger-mlabs`) y conserva los 174.999 parametros heredados congelados, anadiendo 66.892 parametros nuevos detras de una compuerta de paridad par, para un total de 241.891 parametros y un checkpoint de aproximadamente 1 MB. La release resuelve tres limitaciones de v1: el coste cubico O(L^3) en tiempo y memoria al comparar ternas de puntos, la fragilidad numerica cuando la nube de puntos es degenerada, y la ceguera ante quiralidad (imagenes especulares) y estructura de tres cuerpos.

Es relevante en el nicho de investigacion en benchmarks geometricos y relacionales sinteticos (suites E1, E2, E3 y E5), donde logra una media de 0.992969 frente a 0.805469 de v1, y ejecuta en CPU o una unica GPU NVIDIA L4. Su licencia Apache 2.0 y su tamano lo hacen facil de integrar en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `caelis_v2` (custom_code sobre transformers); bloque basado en invariantes geometricos con lift de Cayley-Menger y operadores algebraicos (Faddeev-LeVerrier, SO(4) quiral, SU(2) Cayley, guarda Schmitt-Cayley) |
| Parametros totales | 241.891 (174.999 heredados de v1 + 66.892 nuevos); los metadatos del Hub indican 257.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto; opera sobre nubes de puntos o grafos con tamano N configurable) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) en las etiquetas del Hub; el modelo no procesa texto de forma nativa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), repo de aproximadamente 0.0 GB (checkpoint de 1.042.668 bytes) |

## Arquitectura y entrenamiento
Caelis v2 es un modelo de extraccion de caracteristicas que opera sobre geometria: recibe nubes de puntos o grafos relacionales y produce un embedding invariable. La arquitectura hereda el lift de Cayley-Menger esferico de v1, que resolvia la obstruccion 3-cuerpos de 1-WL (score 0.9750 en E1, 1.0000 en E2, 0.9969 en E3), y le anade cuatro operadores algebraicos exactos:

- Resolvente de Faddeev-LeVerrier: sustituye la inversion de matrices con Cholesky (que falla con matrices singulares) por una lectura de coeficientes polinomicos de una matriz d x d. Resultado: 0% de fallos numericos donde Cholesky falla entre el 98% y el 100%.
- Volumen quiral exacto SO(4): un volumen con signo construido a partir de un pequeno marco de vectores que cambia de signo ante una reflexion especular y se mantiene fijo ante una rotacion, lo que permite distinguir una forma de su imagen especular.
- Transporte racional SU(2) por Cayley: actualiza cuaterniones con una formula que solo usa division, manteniendo su norma exactamente en 1 sin sin, cos, exp ni sqrt.
- Guarda de histeresis Schmitt-Cayley: conmutador de dos umbrales que se activa solo cuando la deriva es alta y se desactiva solo cuando es claramente baja (reduce 16 conmutaciones a 1).
- Compuerta de ancestria de paridad par (`v2_gate`): escala los parametros nuevos con un factor calculado solo a partir de caracteristicas simetricas bajo reflexion, de modo que no puede romper el comportamiento previo de v1.

Sobre el entrenamiento: los 109 tensores heredados de v1 (174.999 parametros) se transfieren literalmente y se mantienen congelados, con 0.000000 de deriva de peso en las tres semillas de entrenamiento unificadas. Los 66.892 parametros nuevos se enrutran a traves de la compuerta invariante O(d) y S_L. No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Un parrafo de la model card al final del texto extraido queda truncado ("What changes in this release:"), por lo que no se dispone del detalle completo de esa seccion.

## Capacidades
- Extraccion de embeddings a partir de nubes de puntos o grafos relacionales, orientada a clasificacion downstream.
- Razonamiento relacional de 3-cuerpos (resuelve la obstruccion 3-cuerpos de 1-WL en grafos relacionales y nubes de puntos radiales).
- Distincion de quiralidad (imagenes especulares) mediante invariantes SO(4) con signo.
- Estabilidad numerica ante configuraciones degeneradas: 0% de fallos donde Cholesky falla entre el 98% y el 100% (por ejemplo, todos los puntos colineales).
- Escalado eficiente con el numero de puntos: a N = 512, 4.42x mas rapido y 3.62x menos memoria pico que v1; en modo lineal, 56.02x mas rapido y 119.5x menos memoria pico.
- Invariabilidad de gage, quiralidad y paridad controlada mediante la compuerta `v2_gate`.
- No soporta tool calling, generacion de texto ni capacidades de vision o audio: su pipeline es `feature-extraction`.

## Casos de uso
- Clasificacion de estructuras geometricas sinteticas en investigacion: el modelo convierte nubes de puntos en embeddings que se pasan a un clasificador ligero; su rendimiento de 0.990625 en la media E1-E3 y 1.0000 en E5 lo hace adecuado para validar hipotesis sobre invariantes geometricos.
- Deteccion de quiralidad en moleculas o formas 3D: el volumen quiral SO(4) separa una configuracion de su imagen especular aunque los multisets de dos cuerpos y los autovalores del Gram sean identicos, un caso que v1 no podia resolver (0.2500 frente a 1.0000).
- Analisis de grafos relacionales donde los metodos basados en 1-WL fallan: util para distinguir grafos con la misma estructura de dos cuerpos pero distinta estructura de tres cuerpos.
- Procesamiento de nubes de puntos degeneradas (por ejemplo, todos los puntos sobre una recta): la resolvente de Faddeev-LeVerrier evita los fallos de Cholesky y permite procesar entradas antes inutilizables.
- Prototipado en CPU o GPU de gama baja: con aproximadamente 1 MB de checkpoint y ejecucion en CPU o una NVIDIA L4, sirve para experimentos reproducibles sin infraestructura de alto coste.
- Evaluacion de robustez numerica en pipelines de geometria: el informe de 0% de fallos frente a Cholesky lo convierte en una alternativa controlada para tareas donde la inversion de matrices es un cuello de botella.

## Benchmarks y rendimiento
Se dispone de resultados de las suites sinteticas E1, E2, E3 y E5 reportados en la model card:

| Benchmark | Caelis v2 | Caelis v1 | Diferencia |
|---|---|---|---|
| E1 | 0.990625 (media E1-E3 sin cambio) | 0.9750 | No disponible por tarea individual |
| E2 | incluido en la media | 1.0000 | No disponible por tarea individual |
| E3 | incluido en la media | 0.9969 | No disponible por tarea individual |
| E5 (quiral, S^3 Ruzsa-Weyl 2-body-blind) | 1.0000 | 0.2500 | +75.00 puntos porcentuales |
| Media E1-E3 | 0.990625 | 0.990625 | 0.000 (sin regresion) |
| Media cuatro tareas (E1, E2, E3, E5) | 0.992969 | 0.805469 | +0.1875 |

Otros datos reportados:
- A N = 512: 4.42x mas rapido y 3.62x menos memoria pico que v1.
- En modo lineal a N = 512: 56.02x mas rapido y 119.5x menos memoria pico.
- Estabilidad: 0% de fallos frente a 98%-100% de Cholesky.
- Histeresis: de 16 conmutaciones a 1.
- Sobre E5, ganancia de +51.77 puntos frente a v1 fine-tuned.
- A N = 16, el modo relacional completo es mas lento que v1: 14.85 ms frente a 9.29 ms.

No hay benchmarks de MMLU, HumanEval, GSM8K ni similares, ya que no es un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa 1.042.668 bytes (aproximadamente 1 MB), por lo que el requisito de memoria para pesos es minimo y el cuello de botella es la memoria intermedia de los tensores O(L^3) en modo relacional.
- GPU recomendadas: CPU o una unica NVIDIA L4, segun la model card.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna y en CPU; no se detallan modelos concretos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (requiere `custom_code`, por lo que la compatibilidad con esos inferidores no esta garantizada).
- Latencia y throughput estimados: a N = 16, 14.85 ms en modo relacional completo (frente a 9.29 ms de v1); a N = 512, 4.42x mas rapido que v1 en modo relacional y 56.02x en modo lineal. No se da throughput absoluto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v2 (este modelo) | 241.891 | Nubes de puntos / grafos, N configurable; escalado lineal y relacional | E1-E3 0.990625; E5 1.0000; media 4 tareas 0.992969 | Apache 2.0 | Hugging Face (`ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs`) |
| Caelis v1 (`ahrazzle/Caelis-v1-CayleyMenger-mlabs`) | 174.999 | Nubes de puntos / grafos | E1 0.9750; E2 1.0000; E3 0.9969; E5 0.2500; media 4 tareas 0.805469 | No disponible en la informacion | Hugging Face |
| 1-WL / GIN (referencia implicita) | No disponible | Grafos | No puede separar la obstruccion 3-cuerpos | No disponible | No disponible |

Nota: no se dispone de datos de terceros comparables en la informacion proporcionada; los unicos puntos de comparacion son v1 y la referencia implicita a la obstruccion 1-WL citada en la model card.

## Limitaciones y advertencias
- No es un modelo de lenguaje ni de vision general: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades de vision o audio.
- Dominio estrecho: orientado a benchmarks sinteticos de geometria y razonamiento relacional (E1, E2, E3, E5); su generalizacion a datos reales no esta validada en la informacion disponible.
- A N = 16, el modo relacional completo es mas lento que v1 (14.85 ms frente a 9.29 ms); la mejora de rendimiento se manifiesta a partir de N mayores.
- Requiere `trust_remote_code=True` y la definicion `caelis_v2` no viene de serie en transformers, lo que introduce una dependencia de codigo del autor.
- Los metadatos del Hub (257.226 parametros) no coinciden con la model card (241.891 parametros); conviene verificar el recuento real antes de citarlo.
- Idioma: las etiquetas del Hub indican solo ingles, aunque el modelo no procesa texto de forma nativa.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, siempre que se cumplan las obligaciones de atribucion; no obstante, el caracter experimental del checkpoint y su modelo base congelado deben tenerse en cuenta en produccion.
- Riesgo de sobreajuste a las tareas sinteticas reportadas: los datos de entrenamiento y validacion son suites producidas por el propio autor, sin evaluacion independiente en la informacion disponible.
- La seccion de cambios de la model card aparece truncada en la informacion extraida, por lo que puede haber detalles adicionales relevantes.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs
- Parent checkpoint (Caelis v1): https://huggingface.co/ahrazzle/Caelis-v1-CayleyMenger-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub (Moissanite-Labs/holosphere): https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs/blob/main/LICENSE
