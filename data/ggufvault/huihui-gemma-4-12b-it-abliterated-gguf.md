# ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-GGUF es la version cuantizada en formato GGUF de Huihui-gemma-4-12B-it-abliterated, un modelo multimodal de 11,96 mil millones de parametros derivado de google/gemma-4-12B-it y modificado mediante la tecnica de "abliteration", que elimina selectivamente direcciones de activacion asociadas a rechazos de seguridad. La publica el usuario ggufvault, que actua como cuantizador del modelo de huihui-ai y distribuye pesos listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal (entrada de texto e imagen) de aproximadamente 12B parametros sin depender de APIs externas, ofreciendo ademas una variante sin filtros de rechazo para casos de uso que requieren respuestas sin restricciones editoriales. Su arquitectura, denominada Gemma4UnifiedForConditionalGeneration (gemma4_unified), admite conversacion, vision y tarea "any-to-any" segun las etiquetas del autor.

Es relevante ahora porque la familia Gemma 4 incorpora una variante "Unified" de 12B que combina texto, vision y audio, y porque las cuantizaciones Q8_0 y Q6_K permiten desplegarla en GPU de consumo con un tamano de repositorio de 33,0 GB para el conjunto de archivos. El contexto declarado en los benchmarks de referencia del modelo base incluye pruebas de hasta 128k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified) |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks de referencia incluyen MRCR v2 a 128k |
| Tipos de cuantizacion | GGUF estatico K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M; iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) en repositorio separado |
| Idiomas soportados | No disponibles (la model card no enumera idiomas; los benchmarks base incluyen MMMLU y FLEURS) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision; plantilla Jinja2 embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 11,96B parametros bajo la clase Gemma4UnifiedForConditionalGeneration. El prefijo "Unified" y las etiquetas any-to-any, multimodal y vision indican una arquitectura unificada que procesa entradas de texto e imagen en un mismo espacio de representacion; la model card no detalla el numero de capas, la dimension oculta ni el modulo de codificacion visual. El procesador incluye un archivo mmproj necesario para la ruta de vision en llama.cpp.

El entrenamiento original corresponde a google/gemma-4-12B-it, sobre el que huihui-ai aplico abliteration: una modificacion de pesos que suprime direcciones de rechazo en las activaciones. La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. La calibracion uso el corpus "bartowski_v6 — GGUFVault v6 Hybrid", compuesto por bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo declarado de equilibrar chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. No se indica en la informacion disponible si hubo RLHF o DPO adicionales ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con la plantilla "Gemma 4 Turn Format" (tokens de parada `<turn|>` y `<eos>`, modo `--jinja`).
- Procesamiento de imagen junto a texto (pipeline image-text-to-text) y etiqueta any-to-any.
- Razonamiento matematico y de codigo, evidenciado por los benchmarks de referencia del modelo base (AIME 2026, LiveCodeBench v6, Codeforces, GPQA Diamond).
- Capacidad multimodal de vision evaluada en MMMU Pro, MATH-Vision, MedXPertQA MM y OmniDocBench 1.5.
- Capacidad de audio en el modelo base segun los benchmarks CoVoST y FLEURS atribuidos a la variante 12B Unified (marcados con asterisco en la model card).
- Ventana larga con pruebas MRCR v2 de 8 agujas hasta 128k en la referencia de la familia.
- Respuestas sin rechazo editorial en las areas suprimidas por la abliteration.
- Etiquetas think mencionadas en las capacidades de la familia (Gemma 3 27B "no think" aparece como referencia comparativa), aunque la model card no detalla el modo thinking para esta variante.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo, y la ventana de hasta 128k en la referencia permite mantener historiales extensos de ticket sin truncado agresivo; la cuantizacion Q6_K reduce el coste de inferencia en servidor local.
- Analisis de documentos e imagenes: con el archivo mmproj y el pipeline image-text-to-text, se puede procesar capturas, PDFs escaneados o diagramas; los benchmarks OmniDocBench 1.5 y MMMU Pro respaldan tareas de lectura documental y comprension visual.
- Asistente de programacion en local: los benchmarks LiveCodeBench v6 (72,0%) y Codeforces ELO (1659) del modelo base lo hacen adecuado como asistente de codigo empaquetado en Ollama o LM Studio sin enviar codigo a terceros.
- Generacion de codigo en pipelines de CI/CD: la plantilla Jinja embebida incluye macros de formateo de parametros de funciones, lo que facilita el tool calling y la integracion en flujos automatizados que invocan herramientas.
- Investigacion sobre seguridad y alineacion: la version abliterated permite estudiar el comportamiento de modelos sin rechazo, comparar tasas de contestacion frente al modelo original y medir efectos colaterales de la supresion de direcciones.
- Despliegue en escritorio con privacidad: al ejecutarse en Ollama, Jan o Open WebUI sobre una GPU de consumo, permite asistencia multimodal sin conexion externa, util en entornos con datos sensibles.
- Evaluacion de cuantizaciones: los archivos Q8_0 a Q4_K_M y el repositorio separado de iQuants permiten medir la degradacion de calidad por nivel de cuantizacion en tareas de codigo y matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta cuantizacion en la informacion disponible. La model card reproduce las cifras de referencia de google/gemma-4-12B-it antes de la cuantizacion:

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE sin herramientas | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5* | - | - | - |
| FLEURS (audio, menor es mejor) | 0,069* | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

Las cifras marcadas con asterisco son las que la model card atribuye a la variante 12B Unified en tareas de audio. No hay resultados medidos sobre los archivos GGUF de este repositorio ni comparacion con el modelo abliterated sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano de pesos en 11,96B parametros, Q8_0 ocupa aproximadamente 12-13 GB, Q6_K en torno a 10 GB, Q5_K_M cerca de 8,5 GB y Q4_K_M alrededor de 7 GB, a lo que se suma el mmproj para vision y la cache KV, que crece con el contexto.
- GPU recomendadas: no indicadas por el autor. Por el volumen de pesos, una RTX 4090 (24 GB) permite Q8_0 o Q6_K con contexto moderado; A100 y H100 son adecuadas para contextos largos y mayor concurrencia; una RTX 3060 de 12 GB o similar solo admite cuantizaciones de 4-5 bits.
- Cabida en GPU de consumo: si para Q4_K_M, Q5_K_M y Q6_K en tarjetas de 8 a 16 GB, condicionado al largo de contexto y a la carga del mmproj.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien es compatible con endpoints por la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles; no se aportan mediciones por token/s ni por lote.
- Parametros de muestreo por defecto del modelo base: temperature=1.0, top_p=0.95, top_k=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| Este GGUF (Huihui-gemma-4-12B-it-abliterated) | 11,96B | Hasta 128k en la referencia de la familia | apache-2.0 | GGUF en Hugging Face; 4219 descargas, 1 like en el repositorio | Sin benchmarks propios; hereda las cifras del modelo base |
| Gemma 4 26B A4B | 26B | 128k en pruebas MRCR v2 | No disponible en la informacion | Referencia de la model card | MMLU Pro 82,6%, LiveCodeBench v6 77,1%, MMMU Pro 73,8% |
| Gemma 4 31B | 31B | 128k en pruebas MRCR v2 | No disponible en la informacion | Referencia de la model card | MMLU Pro 85,2%, LiveCodeBench v6 80,0%, MMMU Pro 76,9% |
| Gemma 3 27B (no think) | 27B | Limite no disponible | No disponible en la informacion | Referencia de la model card | MMLU Pro 67,6%, AIME 2026 20,8%, MRCR v2 13,5% |

Los dos modelos de 26B y 31B rinden mejor en todos los benchmarks recogidos, pero requieren mas memoria y no ofrecer en la informacion disponible la variante abliterated. Frente a Gemma 3 27B, la variante 12B Unified obtiene mejores resultados en todos los indicadores citados pese a tener menos parametros.

## Limitaciones y advertencias

- La abliteration elimina salvaguardas de rechazo: el modelo puede responder a peticiones que el modelo original denegaria, con implicaciones legales y de seguridad en produccion.
- No hay resultados de benchmarks del checkpoint abliterated ni de las cuantizaciones: las cifras mostradas corresponden al modelo base original y no garantizan el rendimiento tras la modificacion y la cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en el modelo base HLE sin herramientas se queda en 5,2%, lo que indica debilidad en razonamiento avanzado de alto conocimiento.
- Contexto largo limitado en la practica: MRCR v2 8 needle 128k cae al 43,4% en la variante 12B, por debajo de las variantes 31B (66,4%), de modo que el uso intensivo de ventanas muy largas debe validarse en la tarea concreta.
- Idiomas soportados no declarados: aunque el modelo base se evalua en MMMLU y FLEURS, no se garantiza cobertura de todos los idiomas del conjunto.
- Licencia apache-2.0 declarada por el cuantizador; la genealogia incluye google/gemma-4-12B-it, cuyos terminos de uso podem imponer condiciones adicionales no recogidas en la model card, por lo que conviene revisar la licencia original de Gemma antes de uso comercial.
- La model card cita la plantilla de chat (17.466 caracteres) y las etiquetas think de la familia sin documentar el comportamiento exacto del modo thinking en esta variante.
- Repositorio con bajo volumen de validacion comunitaria: 4219 descargas y 1 like, sin informes de calidad ni issues de referencia.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
