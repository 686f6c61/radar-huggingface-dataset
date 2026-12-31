# ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-GGUF es la version cuantizada en formato GGUF del modelo Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (sin las capas de rechazo aplicadas) del Gemma 4 12B Unified de Google. La publica el usuario ggufvault, que se encarga exclusivamente de la conversion a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) mediante llama.cpp, manteniendo la plantilla de chat y los metadatos del modelo original.

El modelo base pertenece a la familia Gemma 4 en su variante "Unified" de 12.000 millones de parametros, con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) y capacidad multimodal (texto e imagen, con soporte adicional de audio segun los benchmarks publicados). El proceso de "abliteration" elimina selectivamente las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que el Gemma original rechazaria.

Es relevante ahora porque permite desplegar localmente un modelo multimodal de ~12B con cuantizaciones de 4 a 8 bits en GPUs de consumo, usando Ollama, llama.cpp, LM Studio o Jan, y porque la version abliterated interesa a quienes necesitan un modelo sin filtros de contenido para investigacion o aplicaciones con requisitos de moderacion propios. El repositorio acumula 6.203 descargas y ocupa 33,0 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks de contexto largo evaluan hasta 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), un transformer multimodal de tipo "any-to-any" / image-text-to-text que procesa texto e imagenes (y, segun los benchmarks de la model card, tambien audio). El modelo original es `google/gemma-4-12B-it`, sobre el que huihui-ai aplico el proceso de abliteration para eliminar el comportamiento de rechazo, y sobre el que ggufvault realizo la cuantizacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La unica informacion de calibracion corresponde a la cuantizacion: el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat es el formato Gemma 4 Turn (`<|turn>system`, `<|turn>user`, `<|turn>model`, con tokens de parada `<turn|>` y `<eos>`), embebida en el GGUF y lista para `--jinja`. Los valores de muestreo por defecto son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) segun la familia Gemma 4.
- Procesamiento de imagenes: pipeline image-text-to-text con proyector multimodal (mmproj) en GGUF.
- Capacidades "any-to-any" segun los tags del repositorio, con metricas de audio publicadas para el modelo base.
- Razonamiento matematico y resolucion de problemas (AIME 2026, MATH-Vision en los benchmarks del base).
- Generacion de codigo (LiveCodeBench v6, Codeforces ELO en los benchmarks del base).
- Soporte de tool calling / function calling: la plantilla Jinja incluye formateo de parametros de funciones y el corpus de calibracion incorpora tool calling.
- Razonamiento multi-paso y uso de herramientas en agentes (metrica Tau2 en los benchmarks del base).
- Capacidades multilingues (metrica MMMLU en los benchmarks del base; lista de idiomas no disponible).
- Contexto largo: los benchmarks del base evaluan MRCR v2 con 8 agujas a 128k.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con la plantilla Gemma 4 Turn y, segun los benchmarks del base, mantiene recuperacion de informacion en contextos de hasta 128k tokens (MRCR v2 8 needle 128k: 43,4% en el 12B Unified).
- Generacion de codigo en produccion: con LiveCodeBench v6 del 72,0% y soporte de tool calling en la plantilla, puede integrarse en pipelines de asistencia de codigo o revision automatica de parches.
- Agentes con uso de herramientas: la metrica Tau2 del 69,0% (promedio sobre 3) y el formato de function calling permiten construir agentes que invocan APIs en varios pasos.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con mmproj permite extraer texto y responder preguntas sobre capturas, formularios o diagramas; OmniDocBench 1.5 del base es 0,164 de distancia de edicion media.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento de un modelo sin capas de rechazo, comparando respuestas frente al Gemma 4 original.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo con Ollama o LM Studio para prototipado sin conexion.
- Razonamiento matematico asistido: con AIME 2026 no tools del 77,5% en el base, es util para tutoria o verificacion de problemas con modo de pensamiento.
- Traduccion y tareas multilingues: MMMLU del 83,4% en el base respalda aplicaciones multilingues, aunque la lista exacta de idiomas no esta disponible.

## Benchmarks y rendimiento

Los datos corresponden al modelo base `google/gemma-4-12B-it` antes de la cuantizacion, copiados en la model card. No hay benchmarks propios de la version cuantizada ni de la abliterated.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (promedio de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 en torno a 13 GB; Q6_K alrededor de 10-11 GB; Q5_K_M unos 8,5-9 GB; Q4_K_M unos 7-7,5 GB, mas el proyector mmproj para vision.
- GPUs recomendadas: A100 o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q8_0 o Q6_K con margen; RTX 4080/4070 Ti (16 GB) para Q6_K o Q5_K_M; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; 12 GB o mas para Q6_K con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio incluye plantilla Jinja lista para `--jinja` y archivos mmproj para vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-GGUF | 11,96B | no disponible (base evaluado a 128k) | MMLU Pro 77,2%, LiveCodeBench v6 72,0% (base) | apache-2.0 | GGUF en HF, 6.203 descargas |
| Gemma 4 12B Unified (google) | 11,96B | no disponible (evaluado a 128k) | MMLU Pro 77,2%, LiveCodeBench v6 72,0% | Gemma Terms (segun el modelo base; no confirmado en la informacion) | Pesos originales en HF |
| Gemma 4 26B A4B | 26B (MoE, A4B activos) | no disponible | MMLU Pro 82,6%, LiveCodeBench v6 77,1% | no disponible | Pesos originales en HF |
| Gemma 3 27B (no think) | 27B | no disponible | MMLU Pro 67,6%, LiveCodeBench v6 29,1% | no disponible | Pesos originales en HF |

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, por lo que el modelo puede generar contenido sensible o inapropiado; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de ~12B; los benchmarks HLE no tools (5,2%) y BigBench Extra Hard (53,0%) del base indican margen limitado en tareas de razonamiento muy dificil.
- La cuantizacion introduce degradacion adicional frente a los pesos originales; no hay benchmarks publicados de la version GGUF.
- Lista de idiomas no disponible; el rendimiento multilingue fuera de los idiomas evaluados en MMMLU es incierto.
- Longitud de contexto exacta no disponible en la informacion proporcionada; los 128k de MRCR corresponden a una evaluacion del base, no a una especificacion confirmada.
- La licencia del repositorio es apache-2.0, pero el modelo base procede de Gemma 4 de Google, cuyos terminos pueden imponer condiciones adicionales no reflejadas en la model card; conviene verificar antes de uso comercial.
- El repositorio ocupa 33,0 GB por incluir varias cuantizaciones; descargar solo el archivo necesario.
- Solo hay 1 like y 6.203 descargas: es un repositorio reciente (creado en diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Repositorio i1-GGUF (iQuants ponderados): https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
