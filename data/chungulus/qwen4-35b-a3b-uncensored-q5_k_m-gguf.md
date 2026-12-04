# Chungulus/Qwen4-35B-A3B-Uncensored-Q5_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q5_K_M-GGUF es una cuantizacion en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante del modelo Qwen4 de Alibaba con el alineamiento de seguridad retirado (uncensored), empaquetada en cuantizacion Q5_K_M para su uso con llama.cpp. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva capacidades multimodales de entrada de imagen y texto.

El nombre del modelo sugiere una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (sufijo A3B), si bien el dato real de parametros reportado en safetensors es de 20.480.458.752, cifra que no coincide con la nomenclatura del nombre. Esta discrepancia debe tenerse en cuenta al planificar el despliegue. El repositorio ocupa 41,3 GB y esta dividido en cuatro shards GGUF, mas un fichero independiente para los embeddings n-gram del modelo original y un proyector multimodal en F16.

La relevancia de esta ficha es acotada: el repositorio no registra descargas ni interacciones, no incluye resultados de benchmarks y no documenta idiomas soportados. Se trata, por tanto, de una publicacion reciente y sin validacion externa, orientada a usuarios que quieran ejecutar localmente una variante sin censura del modelo base con soporte de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 35B totales y 3B activos; sin confirmar en la model card) |
| Parametros totales | 20.480.458.752 (dato real de safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere unos 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el modelo base admite otras, no documentadas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards) + fichero de embeddings n-gram + proyector multimodal F16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El nombre Qwen4-35B-A3B apunta a un transformer con Mixture of Experts de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, pero esta informacion no se confirma en la documentacion disponible y contradice el recuento real de parametros en safetensors (20.480 millones). Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

El proceso de cuantizacion si esta documentado: se genero directamente desde el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored con llama.cpp, en una revision concreta del repositorio. El autor indica que verifico las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos. Un detalle tecnico destacable es que el GGUF conserva el embedding n-gram original de Qwen4 en un fichero separado, lo que permite colocarlo de forma independiente en disco y pasar el shard correspondiente mediante el parametro `--shard` de llama-cli. El proyector multimodal se distribuye aparte en F16 y se activa con `--mmproj`.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado.
- Entrada multimodal imagen-texto: procesa imagenes junto con texto mediante el proyector mmproj en F16.
- Razonamiento: la interfaz de llama-cli expone un flag `--reasoning` que sugiere soporte de modo de razonamiento, aunque no se detalla su funcionamiento.
- Variante sin censura: el alineamiento de seguridad del modelo base ha sido retirado, lo que afecta al tipo de contenido que puede generar.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: el formato GGUF y la cuantizacion Q5_K_M permiten ejecutar el modelo con llama.cpp en equipos con GPU de consumo o incluso en CPU, sin depender de servicios en la nube.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede usarse para extraer y describir contenido de capturas, diagramas o documentos escaneados en pipelines locales.
- Investigacion sobre alineamiento y seguridad: al ser una variante uncensored, resulta util para estudiar el comportamiento de modelos sin filtros y comparar respuestas frente al modelo base alineado.
- Prototipado de asistentes conversacionales: la interfaz de llama-cli y el formato GGUF facilitan pruebas rapidas de conversacion multi-turno antes de invertir en infraestructura mayor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, permite procesar texto e imagenes sensibles sin enviarlos a APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye shards y digests verificados, lo que lo hace util para medir el impacto de Q5_K_M frente a otras cuantizaciones del mismo modelo base en tareas de calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 41,3 GB; con Q5_K_M y reparto en cuatro shards, se necesita espacio en disco o VRAM equivalente al tamano de los pesos mas el proyector F16 y el fichero de embeddings n-gram.
- GPU recomendadas: no documentadas por el autor. Por el volumen de pesos, encajan GPU de 48 GB o mas (A6000, A100 80 GB, H100) para carga completa en VRAM; con offloading parcial a RAM puede funcionar en GPU de 24 GB.
- GPU de consumo: es plausible en RTX 4090 (24 GB) solo con offloading parcial de capas a CPU, dado el tamano del modelo; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, con soporte de `--shard`, `--mmproj`, `--image` y `--reasoning`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q5_K_M-GGUF (este) | 20,48B reales segun safetensors | no disponible | Apache 2.0 | GGUF | Variante uncensored con vision, sin benchmarks publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base del que deriva esta cuantizacion |
| Qwen4-35B-A3B (original de Alibaba) | no disponible | no disponible | no disponible | no disponible | Version alineada del mismo modelo; no se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos que permitan evaluar la calidad del modelo ni el impacto de la cuantizacion Q5_K_M.
- Discrepancia de parametros: el nombre indica 35B-A3B pero el recuento real en safetensors es de 20,48B; conviene verificar la arquitectura antes de dimensionar infraestructura.
- Variante uncensored: la retirada del alineamiento de seguridad implica riesgo de generar contenido danino, ofensivo o ilegal; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado ni documentado por el autor.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a la model card del modelo base y al fichero LICENSE para condiciones adicionales.
- Madurez: repositorio sin descargas ni interacciones, creado y actualizado el mismo dia; sin evidencia de uso en produccion.
- Soporte de tooling: no se confirma soporte de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del modelo base citada por el autor: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada para la cuantizacion: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
