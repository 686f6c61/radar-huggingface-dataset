# ggufvault/gemma-4-12B-GGUF

## Resumen

gemma-4-12B-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-12B, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante K-Quants (Q6_K) generada con llama.cpp, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El paquete incluye tambien un proyector multimodal (mmproj) que habilita el procesamiento de imagenes junto con texto, por lo que el pipeline declarado es image-text-to-text.

El modelo base pertenece a la familia Gemma 4 de Google y, segun la model card, utiliza la arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified), con 11.907.350.576 parametros (aproximadamente 11,96 B). La ficha del autor incluye resultados de benchmarks del modelo base (no del cuantizado) que lo situan como un modelo de rango medio con capacidades de razonamiento, codigo, vision y audio, y con soporte de contexto largo de hasta 128k tokens segun las pruebas MRCR v2.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de casi 12 B en hardware de consumo o en una unica GPU profesional, con una licencia Apache 2.0 declarada en el repositorio, lo que facilita su integracion en entornos de desarrollo y prototipado sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), multimodal (image-text-to-text) |
| Parametros totales | 11.907.350.576 (~11,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks del modelo base incluyen MRCR v2 a 128k tokens |
| Tipos de cuantizacion | Q6_K en este repositorio; la model card menciona Q8_0, Q6_K, Q5_K_M y Q4_K_M como metodos de conversion, y remite a ggufvault/gemma-4-12B-i1-GGUF para iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj-gemma-4-12B-Q8_0.gguf para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma4UnifiedForConditionalGeneration, una arquitectura unificada multimodal que, segun los benchmarks publicados por el autor, cubre texto, vision y audio (con resultados en CoVoST y FLEURS). El repositorio no detalla la composicion interna de la arquitectura (numero de capas, atencion, etc.), por lo que esos datos no estan disponibles.

Los pesos han sido cuantizados por ggufvault mediante conversion estatica K-Quant con llama.cpp, partiendo de google/gemma-4-12B. La calibracion utilizada es el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, RLHF/DPO, etc.).

## Capacidades

- Generacion de texto y razonamiento, con resultados del modelo base en MMLU Pro (77,2 %), GPQA Diamond (78,8 %) y AIME 2026 sin herramientas (77,5 %).
- Generacion de codigo: LiveCodeBench v6 del 72,0 % y Codeforces ELO de 1659 en el modelo base.
- Capacidades matematicas: AIME 2026 y MATH-Vision (79,7 %).
- Vision multimodal: MMMU Pro del 69,1 %, OmniDocBench 1.5 (0,164 de distancia de edicion media) y MedXPertQA MM del 48,7 %.
- Audio: CoVoST (38,5) y FLEURS (0,069, menor es mejor) segun los datos del modelo base.
- Tool calling y agentes: Tau2 con media del 69,0 % en el modelo base.
- Contexto largo: MRCR v2 con 8 agujas a 128k, media del 43,4 % en el modelo base.
- Multilingue: MMMLU del 83,4 % en el modelo base; no se detalla la lista de idiomas.
- Etiquetas think: la comparativa de benchmarks incluye la columna "Gemma 3 27B (no think)", lo que sugiere soporte de modo de razonamiento en la familia, aunque la model card no lo detalla para este modelo.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio incluye mmproj para entrada de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling (Tau2 del 69,0 % en el modelo base) y ejecutarse en local con Ollama, lo que permite integrar consultas a sistemas internos sin enviar datos a terceros.
- Analisis de documentos e imagenes: con el mmproj incluido y resultados como OmniDocBench 1.5 (0,164) y MMMU Pro (69,1 %), es adecuado para extraer informacion de capturas, formularios o diagramas en flujos de back office.
- Asistencia de programacion en local: LiveCodeBench v6 del 72,0 % y Codeforces ELO de 1659 en el modelo base lo hacen util como autocompletado o revisor de codigo en IDE mediante llama.cpp o LM Studio, sin coste por token.
- Razonamiento matematico y tutorizacion: AIME 2026 del 77,5 % y MATH-Vision del 79,7 % permiten resolver problemas paso a paso y explicar ejercicios con imagenes de enunciados.
- Procesamiento de contexto largo: el rendimiento en MRCR v2 a 128k (43,4 %) lo hace viable para resumir o consultar documentos extensos, aunque con precision decreciente frente a modelos mayores.
- Agentes autonomos con herramientas: la combinacion de tool calling, razonamiento multi-paso y despliegue local encaja en pipelines de automatizacion (por ejemplo, consulta a bases de datos o APIs internas) con control total de la infraestructura.
- Transcripcion y traduccion de audio: los resultados en CoVoST y FLEURS del modelo base sugieren uso en tareas de voz, siempre que el runtime utilizado soporte la parte de audio de la arquitectura.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base google/gemma-4-12B antes de la cuantizacion, copiados por el autor desde su model card. No se han publicado resultados de benchmarks del archivo Q6_K en si.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2 % | 82,6 % | 85,2 % | 67,6 % |
| AIME 2026 no tools | 77,5 % | 88,3 % | 89,2 % | 20,8 % |
| LiveCodeBench v6 | 72,0 % | 77,1 % | 80,0 % | 29,1 % |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8 % | 82,3 % | 84,3 % | 42,4 % |
| Tau2 (media de 3) | 69,0 % | 68,2 % | 76,9 % | 16,2 % |
| HLE no tools | 5,2 % | 8,7 % | 19,5 % | - |
| BigBench Extra Hard | 53,0 % | 64,8 % | 74,4 % | 19,3 % |
| MMMLU | 83,4 % | 86,3 % | 88,4 % | 70,7 % |
| MMMU Pro | 69,1 % | 73,8 % | 76,9 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7 % | 82,4 % | 85,6 % | 46,0 % |
| MedXPertQA MM | 48,7 % | 58,1 % | 61,3 % | - |
| CoVoST | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4 % | 44,1 % | 66,4 % | 13,5 % |

## Requisitos de hardware

- VRAM/RAM minima estimada para Q6_K: aproximadamente 12,2 GB segun la tabla del autor (archivo de 10,03 GB).
- Proyector multimodal mmproj (Q8_0): archivo de 0,16 GB, con unos 0,8 GB adicionales de memoria estimada.
- GPU recomendadas: no se indica una lista concreta; por el tamano, encaja en GPU profesionales como A100 o H100 (con holgura) y en GPU de consumo de gama alta con 16 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para Q6_K; con cuantizaciones menores (Q4_K_M o los iQuants del repositorio i1-GGUF) el requisito baja.
- Opciones de despliegue: llama.cpp (llama serve con --mmproj-auto y -ngl 99), Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este, Q6_K) | ~11,96 B | 128k en pruebas MRCR v2 | MMLU Pro 77,2 %; LiveCodeBench v6 72,0 % | Apache 2.0 | GGUF en este repositorio |
| Gemma 4 26B A4B | no disponible (MoE, A4B) | no disponible | MMLU Pro 82,6 %; LiveCodeBench v6 77,1 % | no disponible | Modelo base de Google |
| Gemma 4 31B | no disponible | no disponible | MMLU Pro 85,2 %; LiveCodeBench v6 80,0 % | no disponible | Modelo base de Google |
| Gemma 3 27B (no think) | no disponible | no disponible | MMLU Pro 67,6 %; LiveCodeBench v6 29,1 % | no disponible | Generacion anterior |

El modelo se situa entre los modelos pequenos de la familia (E4B y E2B, con MMLU Pro de 69,4 % y 60,0 %) y los grandes (26B A4B y 31B), con un equilibrio razonable para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas de conocimiento avanzado el modelo base obtiene HLE no tools del 5,2 %, lo que indica limitaciones en preguntas de alta dificultad.
- Contexto largo: el rendimiento en MRCR v2 a 128k cae al 43,4 %, por lo que la recuperacion de informacion en ventanas muy largas es imperfecta.
- Idiomas: no se detalla la lista de idiomas soportados; el MMMLU del 83,4 % sugiere cobertura multilingue, pero sin garantias por idioma.
- Licencia: el repositorio declara apache-2.0, pero conviene verificar las condiciones de la licencia del modelo base google/gemma-4-12B antes de uso comercial, ya que las familias Gemma suelen tener terminos propios.
- Cuantizacion: los benchmarks mostrados son del modelo base sin cuantizar; el Q6_K introduce una perdida de precision no medida en este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre la calidad de la conversion.
- El prompt format requiere las etiquetas de turno propias de Gemma 4 (turn|, eos) y las plantillas de chat de los runtimes deben configurarse en consecuencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/gemma-4-12B-Q6_K.gguf
- Proyector multimodal: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/mmproj-gemma-4-12B-Q8_0.gguf
