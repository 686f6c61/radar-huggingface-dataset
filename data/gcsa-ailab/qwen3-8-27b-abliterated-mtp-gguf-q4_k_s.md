# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S es una cuantizacion GGUF en Q4_K_S de Qwen3.8-27B, un modelo denso de 27.000 millones de parametros con capacidad nativa de comprension de imagen y video, publicado por el usuario comunitario GCSA-AiLab. No es una release oficial de Qwen: se trata de un derivado no oficial que incorpora ajustes experimentales sobre el comportamiento de rechazo (el sufijo "Abliterated" del nombre) y que separa el modulo de multi-token prediction (MTP) en un fichero aparte para decodificacion especulativa.

El modelo base combina 64 capas organizadas en grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. La cuantizacion Q4_K_S ocupa 14,516 GiB para los pesos del modelo y 14,985 GiB si se incluye el proyector de vision, lo que la hace desplegable en GPUs de consumo de gama alta con 24 GB o en configuraciones de doble GPU.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 27B en llama.cpp con cuantizacion de 4 bits, manteniendo el soporte de entrada de imagen y video, tool calling y razonamiento multi-paso, ademas de ofrecer decodificacion especulativa mediante MTP para reducir latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, 64 capas; grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q4_K_S (esta variante); el repo de archivo ofrece BF16 para MTP |
| Idiomas soportados | Multilingue (sin listado detallado de idiomas) |
| Licencia | Apache-2.0 (licencia upstream del modelo base) |
| Formato de pesos | GGUF (llama.cpp); fichero MTP separado en BF16; proyector de vision `mmproj` separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas en la que cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta, un diseno hibrido que mezcla mecanismos de estado lineal con atencion clasica para sostener contextos muy largos con coste cuadratico reducido. Incluye soporte de multi-token prediction (MTP), que en esta distribucion GGUF se entrega como fichero independiente y se usa para decodificacion especulativa.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta que el modelo base parte de la arquitectura de Qwen3.5 y anade comprension nativa de imagen y video, y que el "esfuerzo de razonamiento" es ajustable por peticion. Esta variante concreta aplica ajustes experimentales sobre el comportamiento de rechazo ("abliteration"), lo que puede alterar las salvaguardas del modelo original.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo denso de 27B.
- Comprension de imagen: lectura de diagramas tecnicos, documentos y graficos (requiere el proyector `mmproj` correspondiente a esta precision).
- Comprension de video: respuesta a preguntas sobre contenido de video.
- Tool calling y function calling: el modelo puede emitir peticiones de llamada a herramientas.
- Razonamiento multi-paso y planificacion: puede planificar y revisar pasos siguientes a partir de resultados de herramientas.
- Esfuerzo de razonamiento ajustable por peticion.
- Capacidades multilingues (el tag de idioma es "multilingual", sin listado cerrado de idiomas).
- Decodificacion especulativa mediante MTP (fichero separado) para acelerar la generacion.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede recibir capturas de diagramas, tablas o graficos junto con texto y responder preguntas cruzadas sobre ellos, aprovechando el proyector de vision y la ventana de 262.144 tokens para incluir documentos extensos.
- Revision de informes financieros o de negocio con graficos: comparar una grafica de lineas con un informe mensual y localizar discrepancias en etiquetas o cifras, como en el ejemplo de prompt de la model card.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos) gracias al contexto largo y al soporte de imagen.
- Generacion de codigo asistida en pipelines: integrar el modelo en un flujo de CI/CD o en un asistente de IDE mediante tool calling, usando el contexto largo para incluir varios ficheros del repositorio.
- Agentes con uso de herramientas: construir agentes que planifiquen pasos, invoquen APIs y revisen sus resultados, aprovechando el razonamiento multi-paso y el ajuste del esfuerzo de razonamiento.
- Analisis de video para documentacion o soporte: resumir o responder preguntas sobre grabaciones de producto, tutoriales o incidencias, con el modelo corriendo en local via llama.cpp.
- Despliegue en entornos con requisitos de privacidad: ejecutar el modelo en hardware propio (GPU de consumo o servidor) sin enviar datos a la nube, gracias a la cuantizacion Q4_K_S de ~14,5 GiB.
- Investigacion sobre comportamiento de modelos: al ser una variante "abliterated", sirve para estudiar el efecto de los ajustes sobre rechazo y seguridad en entornos autorizados de evaluacion.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint FP8 "Standalone Qwen3.8-27B Abliterix" servido con vLLM, no a esta cuantizacion GGUF Q4_K_S:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5% | La fuente no define la metrica; no interpretable como tasa de rechazo |

La propia model card advierte de que los resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks especificos para esta cuantizacion Q4_K_S en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 14,516 GiB para `Qwen3.8-27B-Q4_K_S.gguf`; 14,985 GiB si se incluye el proyector `mmproj-Qwen3.8-27B-Q4_K_S.gguf`. El repo completo ocupa 16,1 GB.
- VRAM estimada para inferencia: por encima de los ~15 GB de pesos, mas overhead de contexto KV; el consumo real depende del runtime y de la longitud de contexto. Con contextos muy largos (cientos de miles de tokens) la VRAM necesaria crece de forma significativa.
- GPU recomendadas: GPUs de 24 GB (RTX 4090, RTX 3090) para contextos moderados; A100/H100 o configuraciones multi-GPU para contextos largos o mayor throughput.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizacion Q4_K_S y contextos contenidos; en GPUs de 16 GB es ajustado y depende del contexto y del runtime.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y runtimes compatibles con GGUF; el modelo base se evaluo con vLLM en FP8, pero esta variante GGUF esta pensada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda verificar las respuestas con MTP desactivado y luego comparar la velocidad de generacion con MTP activado sobre los mismos prompts.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de esta cuantizacion ni de comparativas oficiales en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S (esta ficha) | ~27B densos | 262.144 nativos / 1M con YaRN | Apache-2.0 | GGUF Q4_K_S, comunidad |
| Qwen/Qwen3.8-27B (original) | ~27B densos | 262.144 nativos / 1M con YaRN | Apache-2.0 | Checkpoint oficial (FP8/BF16) |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | ~27B densos | 262.144 nativos / 1M con YaRN | Apache-2.0 | GGUF BF16, comunidad |

No se han identificado en la informacion disponible otros modelos comparables de terceros con datos de rendimiento verificables.

## Limitaciones y advertencias

- Es un derivado no oficial de comunidad: no procede del proveedor del modelo base y no debe tratarse como release oficial.
- Incorpora ajustes experimentales sobre el comportamiento de rechazo que pueden alterar las salvaguardas del modelo original; es necesario validar las salidas y las medidas de seguridad en el entorno de uso.
- Reducir los rechazos no implica mayor precision ni capacidades equivalentes; las salidas pueden ser inexactas.
- Los benchmarks publicados corresponden a un checkpoint FP8 servido con vLLM, no a esta cuantizacion Q4_K_S; el rendimiento real puede degradarse por la cuantizacion de 4 bits.
- La metrica de rechazo reportada (1,5% en los primeros 150 prompts de StrongREJECT) no esta definida en la fuente y no puede interpretarse como tasa de rechazo.
- La entrada de imagen requiere el proyector `mmproj` correspondiente a esta precision; cada precision tiene su propio proyector.
- El modulo MTP se entrega en un fichero separado (BF16); su uso es opcional y debe validarse frente a la generacion sin MTP.
- El listado concreto de idiomas soportados no esta disponible; el tag indica "multilingual" sin detalle.
- Licencia Apache-2.0: se deben conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia y otras dependencias tienen sus propios terminos.
- Uso previsto segun el autor: investigacion de comportamiento de modelos, evaluacion autorizada y experimentos de despliegue compatible; no para actividades ilegales ni para causar dano.
- Los ficheros se proporcionan "AS IS", sin garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Variante BF16 con MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Fichero MTP Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q4_K_S/mtp-Qwen3.8-27B-BF16.gguf
- README original archivado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Arbol de ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a
