# ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF

## Resumen

gemma-4-12B-it-abliterated-uncensored-GGUF es la version cuantizada en formato GGUF del modelo OpenYourMind/gemma-4-12B-it-abliterated-uncensored, un derivado abliterado (sin las capas de rechazo del modelo original) de google/gemma-4-12B-it. Lo publica ggufvault y esta pensado para ejecucion local mediante llama.cpp, Ollama, LM Studio o Jan. La arquitectura declarada es Gemma4UnifiedForConditionalGeneration (tipo gemma4_unified), con 11.907.350.576 parametros (11,96B), modalidad image-text-to-text y soporte declarado de vision y audio en los tags.

El modelo es relevante porque empaqueta un modelo multimodal de la familia Gemma 4 en cuantizaciones K-Quants estaticas (Q8_0, Q6_K y, segun la model card, Q5_K_M y Q4_K_M), lo que permite desplegarlo en hardware de consumo. Ademas, la model card incluye cifras de referencia del modelo base google/gemma-4-12B-it en benchmarks de razonamiento, codigo, vision, audio y contexto largo (MRCR v2 con 128k y 8 needles), lo que facilita la evaluacion comparativa.

La variante "abliterated-uncensored" implica que se ha modificado el modelo para reducir los rechazos ante ciertas solicitudes. Esto tiene implicaciones de seguridad y de responsabilidad civil en produccion que conviene tener en cuenta. El repositorio ocupa 22,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (tipo gemma4_unified) |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el benchmark MRCR v2 se mide a 128k en el modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K (en este repo); Q5_K_M y Q4_K_M mencionados en la model card; IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Metodo de cuantizacion | Static K-Quants via llama.cpp, calibracion bartowski_v6 (corpus híbrido chat + tool + code + CoT) |
| Plantilla de chat | Gemma 4 Turn Format, Jinja2 embebida (17.466 caracteres) |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Configuracion de muestreo recomendada | temperature=1.0, top_p=0.95, top_k=64 |
| Modalidades | texto, imagen (image-text-to-text), audio segun tags |
| Tamano del repo | 22,9 GB |

## Arquitectura y entrenamiento

La arquitectura es Gemma4UnifiedForConditionalGeneration, identificada en la model card como gemma4_unified. Es una arquitectura multimodal unificada de la familia Gemma 4: el pipeline declarado es image-text-to-text y los tags incluyen vision, mmproj y audio, lo que indica soporte de entrada de imagen (mediante proyector multimodal en formato mmproj para llama.cpp) y, segun los tags, de audio. No se proporcionan detalles sobre la composicion interna (atencion, capas, mecanismos de linealizacion o decodificacion especulativa) en la informacion disponible.

El entrenamiento original corresponde a google/gemma-4-12B-it. Sobre ese modelo se aplico un proceso de abliteracion (eliminacion de direcciones de rechazo) que da lugar a OpenYourMind/gemma-4-12B-it-abliterated-uncensored, y de ahi se derivo esta cuantizacion GGUF. La calibracion para las K-Quants se realizo con el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato turno a turno (Gemma 4 Turn Format).
- Razonamiento y matematicas: los benchmarks del modelo base muestran resultados en AIME 2026, GPQA Diamond y BigBench Extra Hard.
- Generacion de codigo: LiveCodeBench v6 y Codeforces ELO reportados en el modelo base.
- Vision: entrada de imagenes (MMMU Pro, OmniDocBench 1.5, MATH-Vision, MedXPertQA MM en los benchmarks del modelo base).
- Audio: tags de la model card y metricas CoVoST y FLEURS en la tabla del modelo base.
- Contexto largo: el modelo base reporta MRCR v2 con 8 needle a 128k.
- Tool calling y function calling: la plantilla Jinja2 embebida incluye formateo de parametros de herramientas y el corpus de calibracion incluye tool calling.
- Multilingue: MMMLU reportado en los benchmarks del modelo base (83,4% para la variante 12B Unified).
- Modo "thinking": el modelo base Gemma 4 lo contempla en los benchmarks (AIME 2026 no tools, LiveCodeBench v6); no se especifica si esta variante abliterada conserva las etiquetas think en el formato de turno.
- Comportamiento sin filtros de rechazo (abliterated-uncensored).

## Casos de uso

- Asistente local multimodal: desplegar el modelo con Ollama o LM Studio para conversar sobre imagenes (capturas, documentos escaneados, graficos) en un equipo de escritorio con GPU de consumo, aprovechando el proyector mmproj.
- Generacion de codigo en local: usar la cuantizacion Q8_0 o Q6_K en un IDE con integracion via API compatible con OpenAI (endpoints_compatible aparece en los tags) para autocompletado y refactorizacion sin enviar codigo a la nube.
- Razonamiento matematico y analisis tecnico: aprovechar los resultados de AIME y GPQA del modelo base para tareas de resolucion de problemas paso a paso en entornos privados.
- Extraccion y analisis de documentos: combinar la capacidad de vision con contexto largo (hasta 128k en el modelo base) para procesar PDF escaneados, facturas o informes y extraer campos estructurados.
- Agentes con tool calling: integrar las plantillas de herramientas embebidas en el GGUF dentro de un framework de agentes (por ejemplo, Open WebUI con herramientas) para tareas multi-paso que requieran llamadas a APIs.
- Procesamiento de audio en local: segun los tags de audio y las metricas FLEURS y CoVoST del modelo base, transcribir o traducir contenido de voz en flujos sin conexion.
- Investigacion sobre alineacion y safety: evaluar el efecto de la abliteracion comparando respuestas con el modelo gemma-4-12B-it original en tareas sensibles, en un entorno aislado y con supervision.
- Prototipado de chatbots tematicos sin restricciones editoriales: para entornos de ficcion o roleplay donde se necesita un tono sin rechazos, siempre con avisos claros al usuario final.

## Benchmarks y rendimiento

Las cifras siguientes estan copiadas de la model card y corresponden a google/gemma-4-12B-it (referencia previa a la cuantizacion), no a la version cuantizada ni a la abliterada:

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | no disponible |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (edit distance, menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | no disponible |
| CoVoST | 38,5 | no disponible | no disponible | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

No se han publicado resultados de benchmarks especificos para esta cuantizacion GGUF ni para la variante abliterated-uncensored en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (11,96B parametros, sin contar el proyector multimodal): Q8_0 aproximadamente 12-13 GB, Q6_K aproximadamente 10-11 GB, Q5_K_M aproximadamente 8-9 GB, Q4_K_M aproximadamente 7-8 GB. Hay que anadir varios cientos de MB para el mmproj y para la cache KV, que crece con la longitud de contexto (hasta 128k en el modelo base).
- GPU recomendadas: para Q8_0, RTX 4090 (24 GB) o A6000; para Q4_K_M/Q5_K_M, RTX 3090/4070 Ti Super o superiores; en datacenter, A100 40/80 GB o H100 para maxima longitud de contexto y batch.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M con GPUs de 12-16 GB o mas, y en Q6_K/Q8_0 con GPUs de 16-24 GB. En GPUs de 8 GB no cabe completo; habria que hacer offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; tambien hay endpoints compatibles (tags endpoints_compatible). El repositorio hermano i1-GGUF ofrece cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) para reducir aun mas la huella.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran de la GPU, la cuantizacion y la longitud de contexto.
- Requisito adicional: para usar imagen y audio hay que cargar el archivo mmproj asociado junto con el GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Este modelo (gemma-4-12B-it-abliterated-uncensored-GGUF) | 11,96B | 128k (segun modelo base) | gemma | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multimodal texto/imagen/audio, abliterado |
| google/gemma-4-12B-it | 12B (aprox.) | 128k (segun benchmarks) | gemma | safetensors | Modelo original con filtros de seguridad; referencia de los benchmarks |
| Gemma 4 26B A4B | 26B (MoE, A4B activados) | no disponible | gemma | no disponible | Mejor MMLU Pro y LiveCodeBench que la variante 12B; requiere mas VRAM |
| Gemma 3 27B (no think) | 27B | no disponible | gemma | no disponible | Generacion anterior; cifras notablemente peores en AIME, LiveCodeBench y MRCR v2 |

No se han identificado en la informacion disponible otras variantes abliteradas comparables en formato GGUF para este mismo modelo base.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo: el modelo puede responder a solicitudes que el gemma-4-12B-it original rechazaria. Esto implica riesgo legal y reputacional si se despliega en produccion sin filtros externos.
- Sesgos conocidos: no disponibles en la model card; el modelo hereda los sesgos de los datos de entrenamiento de Gemma 4.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; los benchmarks HLE no tools (5,2%) y BigBench Extra Hard (53,0%) del modelo base sugieren espacio de mejora en tareas abiertas de conocimiento.
- Limitaciones de contexto: aunque el modelo base reporta MRCR v2 a 128k con 43,4%, la eficacia cae respecto a variantes mayores (66,4% en 31B); ademas, la cache KV a 128k exige bastante VRAM.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible; el MMMLU sugiere cobertura multilingue, pero sin lista concreta.
- Licencia gemma: sujeta a los terminos de uso de Google Gemma. Hay que revisar las condiciones para uso comercial, redistribucion y atribucion antes de integrar el modelo.
- Cuantizacion: las K-Quants estaticas introducen perdida de calidad frente a los pesos originales; no hay evaluaciones publicadas del impacto en esta variante abliterada.
- No se comprueba en la informacion disponible que la abliteracion haya degradado capacidades multimodales (vision/audio); conviene evaluarlo empiricamente en el caso de uso concreto.
- El repositorio no registra descargas ni likes, por lo que no hay senales de adopcion de la comunidad para validar la calidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
- Repositorio i1-GGUF (cuantizaciones iMatrix): https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF
- Modelo base abliterado: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
