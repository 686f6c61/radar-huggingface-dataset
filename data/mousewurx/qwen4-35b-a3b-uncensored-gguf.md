# MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante con el rechazo ablacionado (abliterated) del Qwen4-35B-A3B original de Alibaba Qwen. Lo publica el usuario MouseWurX el 4 de diciembre de 2026, apenas unas horas después del anuncio del modelo original, con el objetivo de ofrecer versiones listas para usar en motores de inferencia locales basados en llama.cpp.

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B. Los metadatos del Hub indican 56.376.690.560 parámetros en los pesos completos, una cifra que no coincide con el nombre comercial y que conviene verificar antes de dimensionar hardware. El repositorio acumula 185.701 descargas y 12 likes, con un tamaño total de 848,8 GB repartido entre ocho niveles de cuantización.

Su relevancia radica en que permite ejecutar localmente un modelo MoE de gran tamaño con cuantizaciones desde Q3_K_M (28,9 GB) hasta BF16 (112,8 GB), incluyendo builds con imatrix de Unsloth en los niveles Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos unicos y divididos en piezas) |

## Arquitectura y entrenamiento

La model card no documenta detalles propios de entrenamiento: se limita a indicar que se trata de builds GGUF de OpenUncensored/Qwen4-35B-A3B-Uncensored (revision 5b438b3), que a su vez es una version del Qwen/Qwen4-35B-A3B con el rechazo ablacionado. La ablacion de rechazo (abliteration) es una tecnica que modifica los pesos para reducir la probabilidad de respuestas de negativa ante peticiones sensibles, sin reentrenamiento completo. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del Qwen4 original.

El trabajo de MouseWurX consiste exclusivamente en la cuantizacion. Los niveles Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M se generaron con la imatrix de Unsloth, lo que mejora la fidelidad respecto a cuantizaciones sin matriz de importancia. La model card menciona ademas capacidad de vision, aunque advierte que para consultar imagenes es necesario descargar un archivo adicional de "picture reader" cuyo detalle no se especifica en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en un unico turno y multiturno, segun la etiqueta conversational del repositorio.
- Razonamiento y respuesta a instrucciones heredados del Qwen4-35B-A3B base; no hay evaluaciones publicadas en la informacion disponible.
- Capacidad de vision declarada mediante una etiqueta de la model card, con un archivo adicional de lectura de imagenes no detallado.
- Etiquetas de razonamiento (etiquetas think) propias de la familia Qwen: no se confirma en la documentacion disponible si el modo de pensamiento se mantiene tras la ablacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; la model card no lista idiomas.
- Comportamiento sin rechazos ante peticiones que el modelo original rechazaria, como consecuencia de la ablacion.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU consumer de gran VRAM: las cuantizaciones IQ4_XS (31,0 GB) y Q3_K_M (28,9 GB) permiten cargar un MoE de este tamano en configuraciones de 32 a 48 GB de VRAM o con descarga parcial a memoria del sistema mediante llama.cpp.
- Despliegue en servidores con una o dos GPU de 80 GB: Q8_0 (60,0 GB) o Q6_K (51,3 GB) caben en una A100/H100 de 80 GB o en dos GPU de 48 GB, con fidelidad cercana al BF16.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar como la ablacion de rechazo afecta a la tasa de negativas, la calidad de respuesta y los sesgos residuales frente al Qwen4-35B-A3B original.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece siete niveles del mismo modelo, lo que permite medir la degradacion de perplejidad y calidad entre Q3_K_M y BF16 con un protocolo controlado.
- Prototipado de asistentes conversacionales sin filtros de contenido en entornos cerrados de investigacion, donde se necesita analizar respuestas a peticiones sensibles sin capas de rechazo que enmascaren el comportamiento del modelo.
- Generacion de datos sinteticos para entrenamiento o evaluacion en dominios donde los modelos alineados declinan responder, siempre que el uso cumpla la legislacion aplicable y las politicas internas de la organizacion.
- Pruebas de robustez y red teaming: el modelo permite generar contenido adversario controlado para evaluar clasificadores de seguridad y filtros de moderacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (OpenUncensored/Qwen4-35B-A3B-Uncensored) para conocer como puntua, pero esos datos no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun el archivo descargado, sin contar el contexto ni el overhead de ejecucion: BF16 112,8 GB; Q8_0 60,0 GB; Q6_K 51,3 GB; Q5_K_M 41,0 GB; Q4_K_M 36,1 GB; IQ4_XS 31,0 GB; Q3_K_M 28,9 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0 y Q6_K en una sola tarjeta; dos RTX 4090 (48 GB en total) o dos L40S para Q5_K_M y Q4_K_M; dos RTX 3090/4090 con descarga a memoria del sistema para IQ4_XS y Q3_K_M.
- No cabe en una unica GPU consumer: incluso Q3_K_M (28,9 GB) supera los 24 GB de una RTX 4090 o 3090 si se quiere mantener todo en VRAM con contexto razonable. Si cabe en equipos con dos GPU consumer de 24 GB o en una configuracion con memoria del sistema amplia y offload.
- Opciones de despliegue: llama.cpp y servidores derivados (llama-server, Ollama, LM Studio) son los directamente compatibles con GGUF. vLLM y TGI soportan GGUF de forma parcial o no lo soportan, por lo que para esos motores seria necesario partir de los pesos originales en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, el coste por token deberia ser inferior al de un modelo denso de 35.000 millones, pero no hay mediciones publicadas en la informacion disponible.
- Almacenamiento: el repositorio completo ocupa 848,8 GB; conviene descargar solo el archivo o el conjunto de piezas del nivel elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF | 56.376.690.560 en metadatos Hub (35B A3B nominal) | No disponible | Apache 2.0 | GGUF (7 niveles) | Cuantizaciones de la variante abliterated |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible en la informacion | Pesos originales | Modelo fuente, revision 5b438b3 |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (segun nombre) | No disponible | No disponible en la informacion | No disponible | Modelo original de Alibaba Qwen, sin ablacion |

No se dispone de datos de rendimiento comparado entre estas versiones en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina salvaguardas: el modelo puede producir contenido danino, ilegal o inseguro ante peticiones directas. No es apto para aplicaciones de cara al publico sin filtros externos.
- La ablacion suele degradar capacidades generales y puede aumentar la tasa de alucinacion y de respuestas incoherentes; no hay evaluaciones publicadas que cuantifiquen ese efecto en esta version.
- Sesgos conocidos: no disponible. No hay documentacion sobre sesgos demograficos, culturales o linguisticos del modelo base ni del proceso de ablacion.
- Idiomas soportados no documentados: se desconoce el rendimiento en castellano y en idiomas distintos del ingles y el chino.
- La longitud de contexto no figura en la model card; no debe asumirse ningun valor hasta verificarlo en la configuracion del modelo.
- Discrepancia entre el nombre comercial (35B A3B) y los metadatos del Hub (56.376.690.560 parametros): conviene inspeccionar el archivo GGUF antes de planificar hardware.
- Los datos de la model card (fechas de publicacion y disponibilidad del archivo de vision) no estan verificados en la informacion disponible; tratar con cautela.
- Licencia Apache 2.0 en el repositorio de cuantizacion, pero la licencia del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored no se indica en la informacion proporcionada; verificar antes de uso comercial.
- El repositorio ocupa 848,8 GB y los archivos divididos en piezas deben permanecer juntos en la misma carpeta para cargarse correctamente.
- Uso responsable: el despliegue debe cumplir la legislacion aplicable en materia de contenido generado y las politicas de la organizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/MouseWurX
- Proyecto Lamplight: https://github.com/MouseWurX/lamplight
- Proyecto Lightsmith: https://github.com/MouseWurX/Lightsmith
- Space Lightwell-paper: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Anuncio de Qwen4 en X: https://x.com/Alibaba_Qwen/status/2128672205282435077
- Historial de subidas del repositorio GGUF: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF/commits/main
- Historial de subidas del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/commits/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
