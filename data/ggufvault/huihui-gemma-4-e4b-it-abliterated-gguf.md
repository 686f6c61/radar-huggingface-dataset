# ggufvault/Huihui-gemma-4-E4B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-E4B-it-abliterated-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-gemma-4-E4B-it-abliterated, una variante "abliterated" (sin las capas de rechazo alineadas) del modelo multimodal google/gemma-4-E4B-it. La cuantizacion la realiza ggufvault con llama.cpp y ofrece ficheros estaticos en Q8_0, Q6_K, Q5_K_M y Q4_K_M, junto con el proyector multimodal mmproj necesario para el procesamiento de imagenes. El modelo esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Con aproximadamente 8.000 millones de parametros y arquitectura Gemma4ForConditionalGeneration, el modelo cubre la modalidad image-text-to-text y any-to-any (vision y audio segun la model card del modelo base). Su relevancia radica en combinar capacidades multimodales con una ventana de contexto larga (se evalua con MRCR v2 a 128k) en un tamano manejable para GPU de consumo, y en ofrecer una variante sin censura para casos de uso donde el filtrado del modelo original resulta restrictivo.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, si bien conviene revisar las condiciones del modelo upstream de Google por si hubiera restricciones adicionales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 8,00B (7.518.069.290 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (evaluado en MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-quants) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

Otros datos tecnicos relevantes:

- Metodo de cuantizacion: GGUF estatico con llama.cpp y mmproj.
- Corpus de calibracion: bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.
- Plantilla de chat: Gemma 4 Turn Format (11.926 caracteres, compatible con `--jinja`).
- Tokens de parada/EOS: `<turn|>`, `<eos>`.
- Valores por defecto de muestreo: temperature=1.0, top_p=0.95, top_k=64.
- Tamano del repositorio: 28,4 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma4ForConditionalGeneration, un transformer multimodal de la familia Gemma 4 de Google. La variante E4B corresponde al modelo "effective 4B" de la gama, con 8.000 millones de parametros totales. El pipeline declarado es image-text-to-text, con soporte de vision mediante el proyector mmproj empaquetado en los ficheros GGUF, y la model card del modelo base tambien reporta evaluaciones de audio (CoVoST, FLEURS), lo que sugiere capacidad any-to-any.

Sobre el entrenamiento no se dispone de detalles en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). La variante "abliterated" de huihui-ai implica una modificacion de los pesos orientada a eliminar el comportamiento de rechazo del modelo alineado original; no se documentan en la informacion disponible los metodos exactos empleados para ello. La cuantizacion se ha realizado con un corpus de calibracion hibrido que mezcla conversacion multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y codigo, con el objetivo de preservar el rendimiento en esos dominios tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Gemma 4 Turn Format.
- Razonamiento y matematicas: evaluado en AIME 2026 (42,5% sin herramientas en E4B), GSM8K en el corpus de calibracion, BigBench Extra Hard (33,1%).
- Generacion de codigo: LiveCodeBench v6 (52,0%) y Codeforces ELO 940 en la variante E4B.
- Vision: comprension de imagenes mediante mmproj, evaluado en MMMU Pro (52,6%), MATH-Vision (59,5%) y OmniDocBench 1.5 (0,181 de distancia de edicion media).
- Audio: la model card del modelo base reporta resultados en CoVoST (35,54) y FLEURS (0,08), lo que indica capacidad de procesamiento de audio en el modelo base.
- Tool calling / function calling: el template Jinja incluye formateo de parametros de funciones, y el corpus de calibracion incluye datos de tool calling; evaluado en Tau2 (42,2% de media).
- Razonamiento multi-paso y agentes: soporte de cadena de pensamiento (el dataset de calibracion incluye CoT) y evaluacion en Tau2 y BigBench Extra Hard.
- Contexto largo: ventana de 128k con MRCR v2 8 needle 128k de 25,4% en E4B.
- Capacidades multilingues: evaluado en MMMLU (76,6% en E4B), aunque la lista de idiomas no esta disponible.
- Modo "uncensored"/abliterated: comportamiento sin rechazo alineado, orientado a usos donde el filtrado del modelo original es limitante.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de hasta 128k tokens, lo que permite mantener el historial completo de una incidencia larga sin truncar contexto; la variante abliterated reduce rechazos en consultas sensibles de soporte.
- Analisis de documentos con imagenes: gracias al proyector mmproj y a resultados como OmniDocBench 1.5 (0,181) y MMMU Pro (52,6%), es adecuado para extraer informacion de facturas, formularios o capturas de pantalla en pipelines locales.
- Generacion de codigo asistida en local: con LiveCodeBench v6 de 52,0% y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y revision de codigo en entornos sin conexion.
- Agentes con llamadas a funciones: el template incluye formateo de parametros de funciones y el modelo se evalua en Tau2 (42,2%), por lo que es viable para agentes que consultan APIs o bases de datos en flujos multi-paso.
- Procesamiento de audio y transcripcion: la model card del base reporta CoVoST y FLEURS, lo que permite usarlo en tareas de reconocimiento o traduccion de voz en local, siempre que el runtime GGUF soporte la modalidad de audio.
- Razonamiento matematico asistido: con AIME 2026 de 42,5% y datos de CoT en la calibracion, es util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Despliegue en estaciones de trabajo sin censura: para investigacion sobre alineacion, red teaming o generacion de contenido creativo sin filtros, la variante abliterated evita los rechazos del modelo original.
- Chat multimodal en escritorio: con Q4_K_M o Q5_K_M cabe en GPU de consumo y se integra en LM Studio, Jan u Open WebUI para asistencia con imagenes en local.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del modelo base google/gemma-4-E4B-it (cifras previas a la cuantizacion) y se comparan con otros modelos de la familia Gemma 4 y con Gemma 3 27B:

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 4 12B Unified | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 69,4% | 60,0% | 77,2% | 67,6% |
| AIME 2026 no tools | 42,5% | 37,5% | 77,5% | 20,8% |
| LiveCodeBench v6 | 52,0% | 44,0% | 72,0% | 29,1% |
| Codeforces ELO | 940 | 633 | 1659 | 110 |
| GPQA Diamond | 58,6% | 43,4% | 78,8% | 42,4% |
| Tau2 (media de 3) | 42,2% | 24,5% | 69,0% | 16,2% |
| BigBench Extra Hard | 33,1% | 21,9% | 53,0% | 19,3% |
| MMMLU | 76,6% | 67,4% | 83,4% | 70,7% |
| MMMU Pro (vision) | 52,6% | 44,2% | 69,1% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,181 | 0,290 | 0,164 | 0,365 |
| MATH-Vision | 59,5% | 52,4% | 79,7% | 46,0% |
| MedXPertQA MM | 28,7% | 23,5% | 48,7% | no disponible |
| CoVoST (audio) | 35,54 | 33,47 | 38,5 | no disponible |
| FLEURS (menor es mejor) | 0,08 | 0,09 | 0,069 | no disponible |
| MRCR v2 8 needle 128k | 25,4% | 19,1% | 43,4% | 13,5% |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la version cuantizada GGUF ni para la variante abliterated; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 5-6 GB; con Q5_K_M, en torno a 6-7 GB; con Q6_K, unos 7-8 GB; con Q8_0, aproximadamente 9-10 GB. Hay que anadir el proyector mmproj (unos cientos de MB) para vision.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 4080 para Q8_0 con comodidad; RTX 4070, RTX 3080 o RTX 4060 Ti de 12-16 GB para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; en tarjetas de 6 GB conviene Q4_K_M con contexto reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun indica la model card; tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (este, abliterated GGUF) | 8,00B | 128k | 69,4% | apache-2.0 | GGUF en Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | 60,0% | no disponible | Hugging Face |
| Gemma 4 12B Unified | no disponible | no disponible | 77,2% | no disponible | Hugging Face |
| Gemma 3 27B (no think) | no disponible | no disponible | 67,6% | no disponible | Hugging Face |

El modelo se situa por encima de Gemma 4 E2B en todos los benchmarks reportados y por encima de Gemma 3 27B en MMLU Pro, AIME 2026, LiveCodeBench v6, GPQA Diamond, Tau2 y MMMLU, con un tamano de parametros menor. Queda por debajo de Gemma 4 12B Unified en todas las metricas de razonamiento y vision, a cambio de un coste de inferencia menor. No se dispone de comparativa con modelos de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo alineado; esto implica que puede generar contenido que el modelo original bloquearia, con el riesgo asociado en produccion (contenido ofensivo, inseguro o no conforme a politicas).
- La cuantizacion degrada la precision respecto al modelo en punto flotante; no se publican benchmarks de la version cuantizada, por lo que el impacto real en cada tarea no esta medido.
- Riesgo de alucinacion: como todo modelo de 8B, especialmente en tareas de razonamiento (AIME 2026 de 42,5%, GPQA Diamond de 58,6%), no es fiable para dominios de alta precision sin verificacion.
- Rendimiento en contexto largo limitado: MRCR v2 8 needle 128k de 25,4% en E4B, muy por debajo de los modelos mayores de la familia; el contexto de 128k no equivale a recuperacion fiable de informacion en toda la ventana.
- Idiomas soportados no disponibles: aunque hay evaluacion MMMLU (76,6%), no se documenta la lista de idiomas ni la calidad por idioma.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero conviene revisar los terminos del modelo upstream de Google (google/gemma-4-E4B-it) por si imponen condiciones adicionales de uso comercial o atribucion.
- El soporte de audio depende de que el runtime GGUF y el proyector correspondiente lo implementen; la model card no detalla el procedimiento de despliegue de audio en llama.cpp.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni evidencia de uso en produccion.
- La model card indica que las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado (ggufvault/Huihui-gemma-4-E4B-it-abliterated-i1-GGUF); este repositorio solo contiene K-quants estaticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-E4B-it-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Modelo upstream de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Huihui-gemma-4-E4B-it-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
