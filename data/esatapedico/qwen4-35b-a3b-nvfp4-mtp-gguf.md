# esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una familia de cuantizaciones GGUF del checkpoint Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros con 40 capas, 256 expertos enrutados por capa y un experto compartido por capa. La publica el usuario esatapedico como conversión propia orientada al silicio Blackwell (sm_120) de NVIDIA, empleando la ruta nativa NVFP4 de llama.cpp para mantener los expertos enrutados en formato NVFP4 de 4 bits con escala por peso.

La relevancia de esta ficha esta en su estrategia de despliegue: seis niveles de calidad (LOW, MEDIUM, MID-HIGH, HIGH, VERY-HIGH y HIGHEST) comparten un backbone de 120 tensores NVFP4 byte a byte identico (16,88 GiB), mientras el resto del modelo (trunk, embeddings, tabla PLE, cabeza MTP) escala en precision. Incorpora una cabeza de decodificacion especulativa MTP integrada en cada fichero, una tabla n-gram PLE de 10 millones de entradas y un proyector de vision separado, con contexto nativo de 1 millon de tokens.

El modelo base combina atencion hibrida Gated-DeltaNet + Qwen-Sparse-Attention y esta disenado para consumir mucha menos VRAM de la que sugiere su tamano en disco: el nivel LOW ocupa 31,80 GB en disco pero solo 19,9 GiB de VRAM. La licencia es Apache 2.0. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa + experto compartido por capa |
| Parametros totales | 35 000 millones (nominal del modelo base); 446 571 248 en el fichero safetensors del repo de referencia |
| Parametros activos | 3 000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | 1 000 000 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_XS, Q5_0, Q6_K, Q8_0, BF16 segun nivel; tabla PLE hasta Q2_K |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), ruta nativa NVFP4 para Blackwell sm_120; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa mas un experto compartido por capa, sobre una columna vertebral hibrida que combina capas Gated-DeltaNet (atención lineal con estado recurrente) y Qwen-Sparse-Attention. Incluye una tabla de memoria de frases PLE (per-layer token embedding) de 10 millones de entradas, que actua como tabla n-gram de recuperacion y se carga obligatoriamente en memoria. La cabeza MTP (multi-token prediction) de una capa sirve como draft head para decodificacion especulativa y va embebida en cada GGUF (`blk.40.nextn.*`), activable con `--spec-type draft-mtp`. La torre de vision es nativa y se sirve mediante el proyector `mmproj-Qwen4-35B-A3B-NVFP4.gguf`.

La conversion mantiene los 120 tensores de expertos enrutados en NVFP4 con escala por peso, byte a byte identicos en todos los niveles, y escala el resto (trunk, embeddings, tabla PLE, cabeza MTP) segun el nivel elegido. El nivel HIGHEST usa BF16 en trunk, embeddings, PLE y MTP con atencion Q8_0. Las proyecciones del indexador QSA permanecen en BF16 en todos los niveles (22 tensores, unos 25 MB). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto nativo de hasta 1 millon de tokens.
- Procesamiento de vision: la torre nativa se activa emparejando el GGUF con el proyector `mmproj` mediante `--mmproj`.
- Decodificacion especulativa integrada mediante cabeza MTP, sin necesidad de un drafter separado.
- Recuperacion y calidad en contexto largo apoyadas en la tabla PLE de 10 millones de entradas.
- Capacidades multilingues segun la model card del modelo base (ingles y multilingue).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Comportamiento agentico y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 1 millon de tokens de contexto nativo, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada sin trocear, manteniendo coherencia entre secciones distantes gracias a la tabla PLE.
- Asistentes de codigo en local sobre GPU de consumo: el nivel LOW cabe en 19,9 GiB de VRAM y permite servir un MoE de 35B en dos tarjetas de 16 GB, util para autocompletado y refactorizacion en estaciones de trabajo sin acceso a la nube.
- Procesamiento multimodal de capturas y diagramas: emparejando el `mmproj`, el modelo puede describir interfaces, extraer texto de imagenes tecnicas o responder preguntas sobre diagramas de arquitectura en pipelines de documentacion.
- Generacion aumentada por recuperacion (RAG) de alto rendimiento: la decodificacion especulativa MTP integrada acelera la generacion en produccion, y la ventana de 1M evita la perdida de contexto en corpus extensos.
- Despliegue en infraestructura Blackwell para inferencia por lotes: la ruta NVFP4 nativa de llama.cpp aprovecha la densidad de 4 bits en GPUs sm_120, reduciendo VRAM frente a cuantizaciones tradicionales de 8 bits.
- Investigacion sobre cuantizacion: la escalera LOW a HIGHEST con backbone identico permite estudiar el impacto aislado de la precision del trunk, embeddings y PLE sobre la perplejidad, con un ancla de referencia de 4,11 en el checkpoint original.
- Servicio de resumen y clasificacion multilingue: el modelo base declara soporte multilingue, adecuado para triaje de tickets o resumenes en varios idiomas en entornos con GPU limitada.

## Benchmarks y rendimiento

La model card solo publica perplejidad sobre un payload de texto diverso, con contexto de 4096 y dos tarjetas Blackwell de 16 GB. Son observaciones de una sola ejecucion, no un benchmark formal.

| Nivel | Tamano | Perplejidad | VRAM (GPU0 + GPU1) | Prueba de humo |
|---|---|---|---|---|
| LOW | 31,80 GB | 4,56 ± 0,13 | 10,3 + 9,6 GiB | coherente |
| MEDIUM | pendiente | 4,03 ± 0,11 (pendiente) | pendiente | pendiente |
| MID-HIGH | pendiente | 4,05 ± 0,11 (pendiente) | pendiente | pendiente |
| HIGH | pendiente | 4,03 ± 0,11 (pendiente) | pendiente | pendiente |
| VERY-HIGH | pendiente | 4,08 ± 0,11 (pendiente) | pendiente | pendiente |
| HIGHEST | 65,55 GB | 4,06 ± 0,11 | 11,1 + 11,0 GiB | coherente |

Referencia: la conversion del checkpoint original obtiene 4,11 de perplejidad sobre el mismo payload. Los niveles desde LOW en adelante quedan dentro del ruido respecto a esa ancla; la precision de trunk tipo Q2_K degrada la calidad y no se distribuye. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: LOW requiere 19,9 GiB (10,3 + 9,6 en dos GPU); HIGHEST requiere 22,1 GiB (11,1 + 11,0). No existe ningun nivel que quepa en una sola tarjeta de 16 GB.
- GPU recomendadas: tarjetas Blackwell con compute capability sm_120, en configuracion de dos GPU de 16 GB como minimo. La ruta NVFP4 nativa depende de dicho silicio.
- GPU de consumo: si, dos tarjetas de 16 GB de la generacion Blackwell; no cabe en una unica GPU de 16 GB ni en tarjetas de 8 o 12 GB.
- Opciones de despliegue: llama.cpp y llama-server con la ruta NVFP4 nativa; activacion de la cabeza MTP con `--spec-type draft-mtp`; vision con `--mmproj mmproj-Qwen4-35B-A3B-NVFP4.gguf`. Compatibilidad con vLLM, TGI u Ollama no disponible en la informacion proporcionada.
- Almacenamiento: el nivel LOW ocupa 31,80 GB en disco y HIGHEST 65,55 GB; la tabla PLE es de carga obligatoria y ocupa 38,15 GiB en BF16.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Dependencia de hardware: la ruta NVFP4 nativa esta ligada a Blackwell sm_120; en otras arquitecturas el rendimiento o la compatibilidad no estan garantizados.
- Requisito de doble GPU: ningun nivel cabe en una sola tarjeta de 16 GB, lo que descarta configuraciones de un solo dispositivo de consumo.
- Tabla PLE obligatoria: se carga siempre en memoria y ocupa 38,15 GiB en BF16 (unos 10 GiB en Q2_K), lo que condiciona el diseno del despliegue.
- Niveles incompletos: MEDIUM, MID-HIGH, HIGH y VERY-HIGH figuran como pendientes de reconstruccion, con tamano, SHA-256 y mediciones sin publicar.
- Perplejidad como unica metrica: no hay benchmarks de razonamiento, codigo o matematicas, y las mediciones de VRAM y perplejidad son observaciones unicas, no reproducibles como benchmark.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Idiomas: la model card declara ingles y multilingue sin detallar cobertura ni calidad por idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes derivados.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
