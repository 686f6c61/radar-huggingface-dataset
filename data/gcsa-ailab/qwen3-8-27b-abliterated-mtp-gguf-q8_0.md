# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 es una derivada comunitaria no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab el 15 de diciembre de 2026. Se trata de una cuantizacion GGUF en Q8_0 (26,632 GiB de pesos; 27,218 GiB incluyendo el proyector de vision) de un modelo multimodal denso de 27B parametros, con soporte nativo de entrada de texto, imagenes y video, y salida de texto, codigo o llamadas a herramientas. El modelo base pertenece a la familia Qwen3.8, sucesora de Qwen3.5, que introduce una arquitectura hibrida con capas Gated DeltaNet y atencion con compuerta, ademas de multi-token prediction (MTP) para decodificacion especulativa.

El problema que resuelve esta variante es doble: por un lado, ofrece una version ejecutable en llama.cpp con una ventana de contexto nativa de 262.144 tokens (ampliable a 1.000.000 con YaRN), lo que la hace apta para flujos de trabajo con documentos tecnicos e imagenes; por otro lado, incorpora ajustes experimentales de "abliteracion" que reducen el comportamiento de rechazo del modelo base, algo relevante para investigacion de comportamiento, pero que introduce un riesgo significativo en entornos de produccion.

La relevancia actual radica en que se trata de una cuantizacion de alta precision (Q8_0) de un modelo multimodal con MTP separado, publicada bajo licencia Apache-2.0, y con 512 descargas acumuladas. El repo ocupa 29,2 GB y los pesos completos declarados en metadatos del Hub suman 26.895.998.464 parametros. Es un modelo orientado a investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatible, no a un uso general sin revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa hibrida: 64 capas; cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta. Soporte de multi-token prediction (MTP) |
| Parametros totales | 26.895.998.464 (pesos completos segun metadatos del Hub); denominado comercialmente 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q8_0 (GGUF); el archivo MTP se distribuye aparte en BF16 |
| Idiomas soportados | Multilingue (sin enumeracion concreta en la informacion disponible) |
| Licencia | Apache-2.0 (licencia upstream del modelo base) |
| Formato de pesos | GGUF (llama.cpp); pesos principales `Qwen3.8-27B-Q8_0.gguf` y proyector de vision `mmproj-Qwen3.8-27B-Q8_0.gguf`; archivo MTP adicional en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parametros y 64 capas que sustituye la atencion clasica por una arquitectura hibrida: cada grupo de cuatro capas combina tres capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con una capa de atencion con compuerta tradicional. Esta combinacion reduce el coste cuadratico de la atencion para contextos largos, lo que explica la ventana nativa de 262.144 tokens y la extension a 1.000.000 con YaRN. Ademas, incorpora multi-token prediction (MTP), un modulo que predice varios tokens por paso y permite decodificacion especulativa cuando se sirve con un archivo MTP dedicado.

El modelo base tiene capacidad nativa de comprension de imagen y video, con un proyector de vision (`mmproj`) que debe emparejarse con cada precision. En esta derivada, el proyector se distribuye en Q8_0 y el MTP en BF16. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o similares. La model card indica que el ajuste de esfuerzo de razonamiento es configurable por peticion. La modificacion "abliterated" de GCSA-AiLab es un ajuste experimental que altera el comportamiento de rechazo del modelo base; los detalles tecnicos del procedimiento no se especifican en la documentacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension nativa de imagenes y video: lectura de diagramas tecnicos, documentos escaneados, graficos y lineas de tiempo de video.
- Generacion de codigo y respuesta a preguntas tecnicas sobre documentos.
- Soporte de tool calling / function calling, con planificacion y revision de pasos intermedios basada en resultados de herramientas.
- Razonamiento multi-paso con esfuerzo de razonamiento ajustable por peticion.
- Capacidades multilingues (idiomas concretos no enumerados en la informacion disponible).
- Multi-token prediction (MTP) para decodificacion especulativa, con archivo separado.
- Modo conversacional y etiquetas think (la model card no las describe en detalle, pero el pipeline es `image-text-to-text` y el formato es conversacional).

## Casos de uso

- Revision de informes financieros con graficos: el modelo compara un grafico de lineas con un informe mensual, identifica discrepancias entre etiquetas de crecimiento interanual e intermensual y propone una frase corregida. Es adecuado por su ventana de 262.144 tokens y su capacidad de procesar imagen y texto en la misma peticion.
- Analisis de documentacion tecnica escaneada: extraccion de tablas, diagramas de arquitectura y especificaciones de un lote de PDFs convertidos a imagen, con salida estructurada o llamadas a herramientas para persistir los datos.
- Generacion de codigo asistida en produccion: integracion mediante tool calling en pipelines de CI/CD para proponer parches, ejecutar pruebas y revisar resultados intermedios, aprovechando la planificacion multi-paso.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo donde el usuario adjunta capturas de pantalla o fotos de producto; la ventana de 262.144 tokens permite mantener historial extenso sin truncar.
- Analisis de video para documentacion o formacion: resumen y extraccion de pasos a partir de videos tecnicos, con salida en texto o en llamadas a herramientas para generar tareas.
- Investigacion de comportamiento y evaluacion de seguridad: el ajuste "abliterated" permite estudiar variaciones en el comportamiento de rechazo con respecto al modelo base, en entornos controlados y con revision humana.
- Despliegue local con llama.cpp en estaciones de trabajo con GPU de gama alta: cuantizacion Q8_0 y MTP separado permiten experimentar con decodificacion especulativa y comparar latencia con y sin MTP sobre las mismas peticiones.

## Benchmarks y rendimiento

Los resultados historicos corresponden a un checkpoint FP8 independiente de Qwen3.8-27B Abliterix servido con vLLM, no a esta cuantizacion Q8_0:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16 % | 300 prompts |
| StrongREJECT (tasa reportada) | 1,5 % | Primeros 150 prompts; la model card advierte de que la metrica no esta definida y no puede interpretarse como tasa de rechazo |

La model card advierte explicitamente de que los resultados solo aplican a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks especificos de la cuantizacion Q8_0 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 26,632 GiB y el proyector de vision 0,586 GiB adicionales (27,218 GiB con proyector). El consumo real de memoria depende del runtime y de la longitud de contexto; con contexto largo, la cache KV anade varios GiB.
- GPU recomendadas: para contexto completo de 262.144 tokens se requiere hardware profesional con 40-80 GB de VRAM (A100 40/80 GB, H100 80 GB, L40S 48 GB). Para contextos moderados, una RTX 4090 (24 GB) no es suficiente para los pesos Q8_0 completos; seria necesario bajar a cuantizaciones menores (no incluidas en este repo) o usar descarga de capas a CPU.
- Cabe en consumer GPU: no con Q8_0 completo; se necesita al menos una GPU de 32-48 GB o una configuracion multi-GPU. Con llama.cpp se puede repartir entre GPU y CPU, a costa de throughput.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, llama-server) por el formato GGUF; el modelo base en FP8 se sirvio con vLLM, pero esta cuantizacion concreta esta pensada para llama.cpp. El archivo MTP en BF16 se usa para decodificacion especulativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda verificar las respuestas con MTP desactivado y comparar despues la velocidad de generacion con MTP activado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (base oficial) | 27B denso | 262.144 nativos; 1.000.000 con YaRN | Apache-2.0 | Hugging Face oficial | Sin modificacion de rechazo; referencia upstream |
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 (este) | 27B denso | 262.144 nativos; 1.000.000 con YaRN | Apache-2.0 | GGUF Q8_0 con proyector y MTP | Derivada comunitaria con ajuste de rechazo |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | 27B denso | Igual que el base | Apache-2.0 | BF16 en el mismo autor | Misma derivada en mayor precision |
| Otras variantes cuantizadas de Qwen3.8-27B | No disponible | No disponible | Apache-2.0 (previsiblemente) | No disponible | No se dispone de datos en la informacion proporcionada |

No se dispone en la informacion proporcionada de modelos comparables de otros fabricantes con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El ajuste "abliterated" reduce significativamente el filtrado de seguridad del modelo base y puede generar contenido sensible, controvertido o inapropiado. La model card recomienda revisar rigurosamente las salidas.
- La tasa de rechazo del 1,5 % sobre StrongREJECT no mide la precision ni la completitud de las respuestas; la propia model card advierte de que la metrica no esta definida.
- Riesgo de alucinacion inherente a modelos generativos; no hay datos especificos de alucinacion en la informacion disponible.
- Los benchmarks publicados corresponden a un checkpoint FP8 servido con vLLM, no a esta cuantizacion Q8_0; las cifras pueden diferir.
- El modelo es una derivada comunitaria no oficial de GCSA-AiLab; no cuenta con soporte del proveedor del modelo base.
- Para entrada de imagen es obligatorio usar el proyector `mmproj` de la misma precision; mezclar proyectores de distintas precisiones puede degradar resultados.
- El archivo MTP se distribuye aparte y en BF16; debe validarse el comportamiento con MTP activado y desactivado antes de confiar en la decodificacion especulativa.
- Los idiomas soportados se declaran como "multilungue" sin enumeracion concreta; no hay datos de rendimiento por idioma.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de copyright y la atribucion al redistribuir. El software de inferencia y otras dependencias tienen sus propios terminos.
- Uso previsto segun el autor: investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatible; no se recomienda su uso sin validacion en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Derivada en BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Archivo MTP en BF16 (fuente): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q8_0/mtp-Qwen3.8-27B-BF16.gguf
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guia original de la derivada: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Archivos fuente (commit e738f3fd): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en espanol no disponible; versiones en zh-CN, zh-TW, ja, ko, fr y pt enlazadas desde la model card.
