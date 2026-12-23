# ahrazzle/caelis-v2

## Resumen

Caelis v2 (`ahrazzle/caelis-v2`) es un modelo pequeno de extraccion de caracteristicas geometricas desarrollado por Moissanite Labs / Foundation-0 (usuario `ahrazzle`). Toma nubes de puntos o grafos relacionales y los convierte en embeddings que pueden alimentar tareas de clasificacion posteriores. No es un modelo de lenguaje ni de vision general: su dominio es la investigacion en benchmarks geometricos y relacionales sinteticos (suites E1, E2, E3 y E5).

Se construye directamente sobre Caelis v1 (`ahrazzle/Caelis-v1-CayleyMenger-mlabs`): conserva intactos los 174.999 pesos heredados de v1 y anade 66.892 parametros nuevos detras de una puerta que solo se activa cuando aportan mejora. El checkpoint ocupa aproximadamente 1 MB (1.042.668 bytes) y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`).

La relevancia de esta version reside en que elimina tres limitaciones de v1: el coste cubico en tiempo y memoria al comparar ternas de puntos, los fallos numericos en nubes de puntos degeneradas y la incapacidad de distinguir clases quirales (imagen especular). En el benchmark quiral E5 pasa de 0,2500 a 1,0000, manteniendo sin cambios la media de E1 a E3 (0,990625).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red geometrica personalizada con operadores algebraicos exactos (Faddeev-LeVerrier, volumen quiral SO(4), transporte SU(2) Cayley, guarda de histeresis Schmitt-Cayley, puerta de ascendencia par) sobre el checkpoint v1 |
| Parametros totales | 241.891 (174.999 heredados de v1 + 66.892 nuevos); los metadatos del Hub indican 257.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto; procesa nubes de puntos o grafos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` del Hub); el modelo opera sobre datos geometricos, no sobre texto libre |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `custom_code` y carga via `transformers` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

Caelis v2 no es un transformer de lenguaje. Es una red de extraccion de caracteristicas disenada para invariantes geometricos y relacionales. Sobre el checkpoint v1 se anaden cuatro operadores algebraicos exactos: un resolvente de Faddeev-LeVerrier que evita la inversion matricial con Cholesky (que falla en matrices singulares), un volumen quiral exacto en SO(4) que cambia de signo bajo reflexion especular, un transporte racional SU(2) tipo Cayley que actualiza cuaterniones solo con division manteniendo norma exactamente uno, y una guarda de histeresis Schmitt-Cayley de dos umbrales que reduce los cambios de estado en la frontera de 16 a 1.

Los 109 tensores heredados de v1 (174.999 parametros) se transfieren literalmente y permanecen congelados: el autor reporta deriva de pesos de 0,000000 en las tres semillas de entrenamiento unificadas. Los 66.892 parametros nuevos se enrutan a traves de una puerta residual par (`v2_gate`) invariante bajo permutaciones y de orden O(d), de modo que su activacion no altera el comportamiento de v1 en E1, E2 y E3. El entrenamiento se realizo sobre las suites sinteticas E1, E2, E3 y E5; no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Extraccion de embeddings a partir de nubes de puntos y grafos relacionales.
- Invariantes de cuerpo 3 (relaciones ternarias) que los productos internos por pares y los espectros de covarianza global descartan.
- Distincion de clases quirales en SO(4): separa una forma de su imagen especular cuando las invariantes de dos cuerpos coinciden.
- Estabilidad numerica en nubes de puntos degeneradas: 0 % de fallos donde Cholesky falla entre el 98 % y el 100 %.
- Escalado eficiente: 4,42x mas rapido y 3,62x menos memoria pico que v1 a N = 512; en modo lineal, 56,02x mas rapido y 119,5x menos memoria pico.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: no es un modelo de lenguaje.
- No dispone de vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en benchmarks geometricos sinteticos: evaluar los operadores Faddeev-LeVerrier y SU(2) Cayley sobre las suites E1, E2, E3 y E5 para reproducir los resultados reportados (media E1-E3 de 0,990625 y E5 de 1,0000).
- Clasificacion de nubes de puntos en entornos de laboratorio: usar los embeddings como entrada de un clasificador aguas abajo en conjuntos pequenos y controlados, aprovechando que el checkpoint ocupa cerca de 1 MB y corre en CPU.
- Deteccion de quiralidad en datos sinteticos: distinguir configuraciones enantiomericas de 24 celdas en S^3 donde las invariantes de dos cuerpos son identicas, escenario en el que v1 obtiene 0,2500 y v2 alcanza 1,0000.
- Analisis de grafos relacionales con estructura de tres cuerpos: procesar grafos donde las relaciones ternarias son relevantes y las comparaciones por pares resultan insuficientes, con coste O(d) en lugar de O(L^3).
- Prototipado en hardware modesto: validar pipelines de extraccion de caracteristicas en CPU o en una unica GPU NVIDIA L4 antes de escalar a modelos mayores.
- Estudio de estabilidad numerica: comparar el comportamiento del resolvente Faddeev-LeVerrier frente a descomposiciones Cholesky en matrices singulares o casi singulares, con la guarda de histeresis Schmitt-Cayley como referencia de control de cambios de estado.
- Investigacion sobre invariantes gauge y simetria de paridad: emplear la puerta de ascendencia par como objeto de estudio para disenar actualizaciones que no degraden el comportamiento previo del modelo base.

## Benchmarks y rendimiento

| Benchmark | Caelis v2 | Caelis v1 | Diferencia |
|---|---|---|---|
| E1 | 0,9750 (heredado, sin regresion) | 0,9750 | 0,0000 |
| E2 | 1,0000 (heredado, sin regresion) | 1,0000 | 0,0000 |
| E3 | 0,9969 (heredado, sin regresion) | 0,9969 | 0,0000 |
| Media E1-E3 | 0,990625 | 0,990625 | 0,0000 |
| E5 (quiral, 24 celdas S^3, Ruzsa-Weyl) | 1,0000 | 0,2500 (zero-shot) | +75,00 puntos porcentuales |
| E5 frente a v1 ajustado | 1,0000 | 0,4883 (inferido de +51,77 puntos) | +51,77 puntos |

| Metrica de eficiencia | Caelis v2 | Caelis v1 |
|---|---|---|
| Escalado a N = 512 (modo completo) | 4,42x mas rapido, 3,62x menos memoria pico | referencia |
| Modo lineal a N = 512 | 56,02x mas rapido, 119,5x menos memoria pico | referencia |
| Latencia a N = 16 (modo relacional completo) | 14,85 ms | 9,29 ms |
| Fallos numericos en matrices degeneradas | 0 % | 98 %-100 % (Cholesky) |
| Cambios de estado en la frontera (histeresis) | 1 | 16 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint pesa 1.042.668 bytes (aproximadamente 1 MB), por lo que la huella en memoria es minima.
- GPU recomendadas: el autor indica CPU o una unica GPU NVIDIA L4.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (cerca de 1 MB), aunque no se detallan modelos concretos de consumo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: a N = 16 en modo relacional completo, 14,85 ms frente a 9,29 ms de v1 (v2 es mas lento en ese regimen). A N = 512, 4,42x mas rapido que v1 en modo completo y 56,02x en modo lineal. No se reporta throughput en tokens por segundo porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v2 (`ahrazzle/caelis-v2`) | 241.891 | No aplica (datos geometricos) | E1-E3 media 0,990625; E5 1,0000 | Apache 2.0 | Hugging Face, 87 descargas, 0 likes |
| Caelis v1 (`ahrazzle/Caelis-v1-CayleyMenger-mlabs`) | 174.999 | No aplica | E1 0,9750; E2 1,0000; E3 0,9969; E5 0,2500 | Apache 2.0 | Hugging Face |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos de la misma categoria con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de vision general: no genera texto, no hace tool calling y no soporta agentes. Su uso esta restringido a extraccion de caracteristicas geometricas y relacionales.
- En regimen de pocos puntos, el modo relacional completo es mas lento que v1: 14,85 ms frente a 9,29 ms a N = 16.
- Los benchmarks reportados (E1, E2, E3, E5) son suites sinteticas disenadas por el propio autor; no hay evidencia de generalizacion a datos reales.
- Solo se declara soporte de ingles en los metadatos, aunque el modelo no procesa texto libre.
- La carga requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor en el entorno de inferencia.
- El modelo tiene 87 descargas y 0 likes en el Hub, por lo que no cuenta con validacion externa de la comunidad.
- Existe una discrepancia entre los parametros declarados en la model card (241.891) y los metadatos del Hub (257.226); conviene verificarla antes de usar el modelo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo de investigacion sobre benchmarks sinteticos no se documentan garantias de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v2
- Checkpoint referenciado en la model card: https://huggingface.co/ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs
- Checkpoint padre (Caelis v1): https://huggingface.co/ahrazzle/Caelis-v1-CayleyMenger-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/Caelis-v2-FaddeevLeverrier-SU2-Cayley-mlabs/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
