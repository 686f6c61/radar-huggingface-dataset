# eval-apply/silvann_tq_D8E4_deepseek_v4.1_flash_1214

## Resumen

`silvann_tq_D8E4_deepseek_v4.1_flash_1214` es un empaquetado cuantizado del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek, publicado por el usuario `eval-apply` en Hugging Face. No es un modelo nuevo: los pesos son los del release original, recodificados en el formato propietario `silvann-packed-v3` para el motor de inferencia SiLVANN (Eval-Apply Generalized Interpreter), que no es compatible con `transformers`.

La recodificación aplica una rotación bloqueada de Hadamard y signos sobre el eje de entrada de cada matriz de pesos, seguida de cuantización con escala por fila (TurboQuant). El esquema `D8E4` mantiene la parte densa (atención, indexador, expertos compartidos) a 8 bits y los expertos enrutados a 4 bits, reproduciendo las anchuras del release original (FP8 y FP4) en el formato rotado de SiLVANN. Normas, routers, mapas de hyper-connection, attention sinks y otros tensores pequeños se conservan sin pérdida; el embedding y la cabeza quedan a 8 bits.

El resultado ocupa 457,9 GiB frente a los 475,3 GiB del release original, de los cuales 189,1 GiB corresponden a las tablas Engram, que se conservan byte a byte. El interés práctico es la reducción de huella y el diseño de carga bajo demanda desde disco, pero el uso está condicionado a un runtime específico y a un requisito de memoria muy alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), hiper-conexiones, attention sinks, indexador y torre de visión ViT de 32 bloques; no disponible el detalle completo de capas y dimensiones |
| Parametros totales | no disponible (el repo ocupa 457,9 GiB en pesos empaquetados) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | D8E4: 8 bits en parte densa, embedding y cabeza; 4 bits en expertos enrutados; tensores pequeños sin pérdida; rotación Hadamard y signos con escala por fila (TurboQuant) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `silvann-packed-v3` (`pack.json`, `layers/NNN/`, `global.pkl`, `engram/`, `vision.pkl`); no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con mecanismos adicionales: hiper-conexiones, attention sinks, un indexador y una torre de visión de 32 bloques ViT con aligner. El pack de SiLVANN conserva la estructura de capas y reorganiza los pesos: cada capa se guarda en `layers/NNN/`, con los gate y up de cada experto enrutado como un único registro junto a su down. El embedding, la cabeza y la norma final van en `global.pkl`, y la torre de visión en `vision.pkl`, incluyendo las tres filas aprendidas del span de una imagen y el `bias_vl` de cada capa (sesgo del router para tokens de imagen).

No se dispone de datos de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO y detalles del preentrenamiento no aparecen en la información proporcionada. La innovación destacable de este repositorio no es de entrenamiento sino de almacenamiento: la rotación bloqueada de Hadamard y signos sobre el eje de entrada reduce la varianza de los pesos antes de cuantizar, y la cuantización con escala por fila (TurboQuant) permite anchuras de 8 y 4 bits manteniendo la fidelidad del release original. El autor verifica el empaquetado con 390 comprobaciones de bytes y escalares (0 fallos) y con una comparación de siguiente token frente a `inference/model.py` del release: " Rome" con probabilidad 0,9996 y KL de 0,0002 sobre el vocabulario.

Las tablas Engram (memoria de n-gramas) se conservan byte a byte con los SHA-256 originales y el runtime las lee de disco fila a fila, sin ocupar RAM. El tokenizador, los configs y `chat_template.jinja` son los del modelo original; el runtime de SiLVANN reproduce la codificación de prompt de DeepSeek (modo thinking, esfuerzo de razonamiento, llamadas a herramientas) token a token según `encoding.py` del release.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Modo thinking y control de esfuerzo de razonamiento, según la codificación de prompt de DeepSeek que replica SiLVANN.
- Llamadas a herramientas (tool calling) y function calling, con la codificación de tool calls del release original.
- Capacidad multimodal de visión: torre ViT de 32 bloques en `vision.pkl`; cada imagen se representa como un span de hasta 1.024 tokens, enrutado mediante `bias_vl` y excluido de la memoria de n-gramas.
- Memoria de n-gramas Engram: tablas de 189,1 GiB leídas bajo demanda desde disco.
- Contexto de 1.048.576 posiciones.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repo).

## Casos de uso

- Inferencia de contexto largo en documentación técnica: con 1.048.576 posiciones, el modelo puede analizar repositorios completos o expedientes extensos en una sola pasada, siempre que el despliegue use SiLVANN v3.0.0 o superior y disponga de RAM suficiente o mapeo desde disco.
- Análisis de imágenes con texto asociado: la torre ViT integrada permite procesar capturas, diagramas o documentos escaneados como spans de hasta 1.024 tokens, útiles en pipelines de extracción de información o revisión de interfaces.
- Asistentes con razonamiento explícito: el modo thinking y el control de esfuerzo de razonamiento permiten ajustar la profundidad de cómputo por consulta, adecuado para tareas de análisis que requieren cadenas de razonamiento largas.
- Agentes con uso de herramientas: el soporte de tool calling codificado como en el release original permite integrar el modelo en flujos de agente que consultan APIs o ejecutan funciones, con el runtime gestionando el formato de las llamadas.
- Despliegue con memoria limitada en GPU: al mapear las capas desde el pack y leer las tablas Engram de disco (idealmente NVMe), el modelo puede servirse en equipos donde los 267 GiB de capas no caben en RAM, a costa de latencia de lectura.
- Evaluación y reproducción de resultados: al conservar los SHA-256 de las tablas Engram y verificar el siguiente token contra `inference/model.py`, el pack sirve para reproducir experimentos del release original en un formato más compacto (457,9 GiB frente a 475,3 GiB).
- Investigación sobre cuantización rotada: el formato TurboQuant con rotación de Hadamard y escala por fila es un caso de estudio para medir el impacto de la cuantización a 4 bits en expertos enrutados frente a FP4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones de fidelidad del empaquetado: 390 verificaciones de bytes y escalares sin fallos, y una comparación de siguiente token frente a `inference/model.py` del release con " Rome" a probabilidad 0,9996 y KL de 0,0002 sobre el vocabulario.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 457,9 GiB; las capas suman 267 GiB (253 GiB de expertos enrutados, 6,3 GiB por capa) y las tablas Engram 189,1 GiB.
- RAM: las capas rinden más rápido desde RAM; si no caben, SiLVANN las mapea desde el pack y el sistema las lee según se seleccionan, sin escribir nada junto al pack.
- Disco: las tablas Engram permanecen en disco en todas las configuraciones; se recomienda NVMe para su servicio.
- VRAM: la torre de visión ocupa aproximadamente 0,6 GB de la tarjeta; no se indica VRAM para el resto del modelo porque las capas se sirven desde RAM o disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el diseño no depende de VRAM para las capas, sino de RAM y disco.
- Opciones de despliegue: exclusivamente el runtime SiLVANN v3.0.0 o superior; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor remite a la documentación de SiLVANN para tasas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| `eval-apply/silvann_tq_D8E4_deepseek_v4.1_flash_1214` | no disponible (457,9 GiB empaquetados) | 1.048.576 | `silvann-packed-v3` | MIT | SiLVANN v3.0.0+ |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible (475,3 GiB) | 1.048.576 | pesos originales (FP8/FP4) | MIT | `inference/model.py` del release |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el release original de DeepSeek: mismo modelo y misma licencia, con 17,4 GiB menos de almacenamiento en el pack y un runtime distinto. No se dispone de datos para comparar con otros modelos MoE de contexto largo.

## Limitaciones y advertencias

- Dependencia de runtime: el pack solo lo lee SiLVANN v3.0.0 o superior; no funciona con `transformers` ni con los servidores de inferencia habituales.
- Huella de almacenamiento muy alta: 457,9 GiB de repositorio, con 189,1 GiB de tablas Engram que deben residir en disco y servirse bajo demanda.
- Rendimiento condicionado por la memoria: si las capas no caben en RAM, la lectura desde el pack introduce latencia; las tasas reales no están publicadas en la información disponible.
- Idiomas soportados no declarados: no se puede confirmar la cobertura multilingüe del modelo base a partir del repo.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; son los del modelo base DeepSeek-V4.1-Flash-1214, no evaluados aquí.
- Fidelidad de la cuantización: aunque el autor verifica siguiente token y KL frente al release, la cuantización a 4 bits en expertos enrutados puede degradar tareas sensibles; no se aportan benchmarks que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero el autor del pack no asume responsabilidad sobre el comportamiento del modelo base y remite toda la autoría a DeepSeek.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8E4_deepseek_v4.1_flash_1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Documentación de SiLVANN: no disponible como URL en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
