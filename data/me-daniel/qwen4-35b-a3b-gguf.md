# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) publicado originalmente por Qwen y redistribuido por el usuario Me-Daniel. El modelo combina 35.000 millones de parametros con solo 3.000 millones activos por token, mas una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee desde el SSD. Esta pensado para ejecutarse en equipos de consumo (GPU NVIDIA de 10 a 24 GB y Macs con Apple Silicon de 16 a 32 GB) sin renunciar a la calidad del modelo original.

La aportacion principal de esta ficha es la mezcla de cuantizacion propia del autor, denominada DMix, que redistribuye los bits de forma no uniforme segun la sensibilidad medida de cada tensor. El autor reporta que, a igual memoria de GPU, sus cuatro variantes quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original que las cuantizaciones UD de Unsloth. Ademas, el modelo incluye capacidad multimodal de imagen (lectura de fotos, capturas y graficos) mediante un proyector opcional de 0,6 GB, y soporta modo "thinking" y decodificacion especulativa con MTP.

La relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en una GPU de 16 GB con contexto de 32K a 64K tokens, gracias a una arquitectura hibrida de atencion (una de cada cuatro capas con atencion dispersa, el resto con atencion lineal) y a mantener la tabla de n-gramas fuera de la memoria de la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa cada cuarta capa), 40 capas |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560 pesos, incluyendo tabla de n-gramas de 20B) |
| Parametros activos | 3B |
| Longitud de contexto | 32K por defecto en los comandos del autor; hasta 64K en configuraciones concretas |
| Tipos de cuantizacion | GGUF DMix en cuatro tamanos: IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); proyector multimodal Q8_0 (0,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas tabla de n-gramas separada de 11,5 GB y archivo mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B de parametros activos. La arquitectura tiene 40 capas: una de cada cuatro emplea atencion dispersa y las otras 30 usan atencion lineal, lo que reduce el coste computacional y la memoria de la cache KV en contextos largos. Un elemento distintivo es una tabla de n-gramas de 20B parametros (11,5 GB en disco) que llama.cpp lee desde el SSD en lugar de cargarla en VRAM; esta tabla es identica en todas las variantes de tamano.

El autor construyo las cuantizaciones DMix a partir de los tensores afinados de Unsloth, moviendo los bits hacia los tensores donde la medicion indico mayor impacto en la calidad. No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset o si se uso RLHF/DPO) en la informacion proporcionada. Si se menciona que el modelo soporta modo "thinking" activado por defecto (muestreo recomendado: temperatura 1.0, top-p 0.95, top-k 20) y decodificacion especulativa mediante MTP (Multi-Token Prediction) con la opcion `--spec-type draft-mtp`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento en modo "thinking" (etiquetas think) activado por defecto.
- Comprension de imagenes: fotos, capturas de pantalla y graficos, mediante el proyector multimodal `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Generacion de codigo: el autor reporta resultados en LiveCodeBench (problemas de dificultad media).
- Matematicas y tareas de razonamiento de varios pasos, inferido por el rol del modelo base como MoE conversacional.
- Soporte de plantilla Jinja para funciones de chat y tool calling (opcion `--jinja` en llama-server).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con MTP para reducir latencia.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon (16 a 32 GB): la variante DMix-IQ1_S ocupa unos 9,4 GiB de los 10,7 GiB disponibles en un Mac de 16 GB, lo que permite usar el modelo sin conexion para asistencia de escritura, resumen y preguntas sobre documentos.
- Despliegue en GPU de consumo de 16 GB (por ejemplo, RTX 4060 Ti o RTX 4070 Ti Super): con DMix-IQ2_XS a 32K de contexto ocupa 13,1 de 16 GiB, dejando margen para el escritorio; adecuado para un asistente de codigo local en el IDE.
- Analisis de imagenes y capturas en local: el proyector multimodal de 0,6 GB suma unos 0,9 GiB y permite preguntar sobre graficos, capturas de interfaz o fotos desde la interfaz web de llama-server en `localhost:9931`.
- Prototipado de agentes conversacionales con tool calling: con `--jinja` y la plantilla de chat del modelo, se puede integrar en flujos de funcionamiento con llamadas a herramientas para automatizar tareas de escritorio.
- Servidor local compatible con la API de OpenAI: llama-server expone endpoints compatibles, lo que permite conectar clientes existentes (por ejemplo, extensiones de chat o scripts propios) sin reescribir la integracion.
- Recuperacion de codigo en CI/CD o entornos sin salida a internet: un modelo GGUF autocontenido de 9,7 a 20 GB puede ejecutarse en una estacion de trabajo y resolver problemas de dificultad media, dado que el autor reporta un 51 % en LiveCodeBench medium para la variante de 9,7 GB (64 % para el original, 67 % para la de 15 GB).
- Contextos largos en Mac de 24 GB: con DMix-IQ2_XS a 64K de contexto (unos 12,4 de 16 GiB) se pueden procesar documentos extensos o transcripciones completas en local.
- Generacion acelerada con MTP: en cualquiera de las variantes se puede activar `--spec-type draft-mtp` para reducir la latencia en tareas de generacion larga.

## Benchmarks y rendimiento

| Metrica | DMix-IQ1_S (9,7 GB) | DMix-IQ2_XS (12,9 GB) | DMix-IQ2_M (15 GB) | DMix-IQ4_XS (20 GB) | Modelo original |
|---|---|---|---|---|---|
| Cercania al original en texto retenido (vs. equivalente Unsloth) | +3,2 % frente a UD-IQ1_S | +3,2 % frente a UD-IQ2_XS | +3,6 % frente a UD-IQ2_M | +2,7 % frente a UD-IQ4_XS | referencia |
| LiveCodeBench (problemas medios) | 51 % | no disponible | 67 % | no disponible | 64 % |

El autor indica que la variante de 9,7 GB se aleja del original unas 2,6 veces mas que la de 15 GB. No hay datos publicados de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- **VRAM y memoria de GPU (indicadas por el autor, incluyendo pesos, cache KV y buffers a 32K de contexto):**
  - GPU NVIDIA de 10 GB (RTX 3080): DMix-IQ1_S ocupa 9,9 GiB, demasiado justo con pantalla; cabe a 16K poniendo las cuatro ultimas capas de expertos en CPU.
  - macOS 16 GB: DMix-IQ1_S ocupa unos 9,4 de 10,7 GiB de GPU.
  - GPU NVIDIA de 16 GB con pantalla: DMix-IQ2_XS ocupa 13,1 de 16 GiB; 13,9 a 64K (sin mmproj).
  - GPU NVIDIA de 16 GB sin pantalla: DMix-IQ2_M ocupa 15,1 de 16 GiB; 13,9 con las cuatro ultimas capas de expertos en CPU.
  - macOS 24 GB: DMix-IQ2_M ocupa 14,4 de 16 GiB.
  - GPU NVIDIA de 24 GB (RTX 3090, RTX 4090): DMix-IQ4_XS ocupa 20,0 de 24 GiB.
  - macOS 32 GB: DMix-IQ4_XS ocupa unos 19,3 de 21,3 GiB.
- **Vision:** el proyector multimodal suma unos 0,9 GiB. Cabe en GPU de 16 GB con el archivo de 12,9 GB a 32K; en un Mac de 24 GB el archivo de 15 GB queda justo (unos 15,3 de 16 GiB). En GPU de 10 GB y Mac de 16 GB con el archivo de 9,7 GB solo hay texto (`--no-mmproj`).
- **GPU recomendadas:** RTX 3080 (10 GB) condicionado, RTX 4070 Ti / 4080 / 5070 Ti y similares de 16 GB, RTX 3090 / 4090 / 5090 de 24 GB; Macs con Apple Silicon de 16, 24 y 32 GB.
- **Despliegue:** llama.cpp con soporte Qwen4 (build b12973 o posterior). No se mencionan adaptadores para vLLM, TGI u Ollama en la informacion disponible.
- **Latencia y throughput:** no disponibles; solo se indica que la decodificacion MTP reduce la latencia al activar `--spec-type draft-mtp`.
- **Particionado:** la tabla de n-gramas (11,5 GB) se lee desde el SSD y es comun a todas las variantes; los archivos se descargan en dos piezas (pesos GPU + tabla) mas el `mmproj` opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix GGUF) | 35B totales / 3B activos (+20B n-gramas) | 32K-64K | Referencia: hasta 3,6 % mas cerca del original que UD de Unsloth | Apache 2.0 | GGUF, mmproj, tabla n-gramas |
| Qwen4-35B-A3B GGUF de Unsloth (UD-IQ1_S / UD-IQ2_XS / UD-IQ2_M / UD-IQ4_XS) | Igual | Igual | Hasta 3,6 % menos cercano al original en texto retenido | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B GGUF de Me-Daniel | 15B totales / 2,5B activos | no disponible | Sin comparacion directa; el autor recomienda considerarlo en GPU de 10 GB | no disponible | GGUF, archivo de 8,1 GB |
| Inkling 2 Mini Metal GGUF de Me-Daniel | no disponible | no disponible | Sin comparacion directa; el autor lo recomienda en Mac de 16 GB | no disponible | GGUF, archivo de 8,9 GB |

El autor advierte que la comparacion con los dos ultimos no procede de pruebas directas, sino de la relacion bits por peso; cualquier afirmacion de rendimiento entre categorias distintas no esta respaldada por mediciones publicadas.

## Limitaciones y advertencias

- La variante de 9,7 GB tiene la mayoria de pesos de expertos a 1-2 bits: el autor indica que se aleja unas 2,6 veces mas del original que la de 15 GB y baja a un 51 % en LiveCodeBench medium frente al 64 % del original.
- La tabla de n-gramas debe residir en el SSD; requiere 11,5 GB de almacenamiento adicional y un SSD con buena lectura secuencial.
- En memoria de GPU, las cifras de 16K y las marcas "about" son estimaciones derivadas, no mediciones directas.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ2_XS) pueden degradar de forma desproporcionada tareas de razonamiento y codigo; no hay datos de MMLU, HumanEval ni GSM8K para acotar el impacto.
- No se informa de sesgos conocidos ni de alucinacion en la informacion disponible.
- Los idiomas soportados no estan declarados; se recomienda validar el comportamiento en espanol antes de produccion.
- La licencia es Apache 2.0, favorable para uso comercial, pero se hereda del modelo base Qwen4-35B-A3B y del trabajo de cuantizacion de Unsloth; no hay informacion sobre terminos adicionales.
- El archivo `mmproj` de vision comparte tamaño entre variantes, pero en GPU de 10 GB y Mac de 16 GB con la variante de 9,7 GB no cabe: hay que usar `--no-mmproj`.
- Requiere llama.cpp reciente (b12973 o posterior) con soporte Qwen4; versiones anteriores pueden fallar al cargar la arquitectura o el modo thinking.
- El modelo esta creado en 2026-12-04 y actualizado en 2026-12-25; con solo 4 likes y 33.006 descargas, la comunidad de usuarios y el soporte son limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MiniCPM5-15B-A2.5B GGUF (autor): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Inkling 2 Mini Metal GGUF (autor): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
