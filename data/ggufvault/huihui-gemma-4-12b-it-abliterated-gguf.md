# ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF

## Resumen
Huihui-gemma-4-12B-it-abliterated-GGUF es la cuantizacion en formato GGUF del modelo multimodal Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (sin los mecanismos de rechazo aprendidos) derivada del google/gemma-4-12B-it. La publica el usuario ggufvault con archivos Q8_0, Q6_K, Q5_K_M y Q4_K_M generados mediante llama.cpp, junto con el proyector multimodal (mmproj) necesario para tareas de imagen a texto.
La arquitectura es Gemma4UnifiedForConditionalGeneration (gemma4_unified), con 11.907.350.576 parametros y capacidad any-to-any, lo que incluye entrada de imagen, texto y audio segun los bencharks de la familia Gemma 4 recogidos en la model card. La cuantizacion permite ejecutar un modelo de 12B con vision en equipos locales usando Ollama, llama.cpp, LM Studio, Jan o Open WebUI, algo relevante porque reduce la barrera de acceso a modelos multimodales abliterated.
El conjunto de cuantizaciones estaticas K-Quants se calibra con el corpus bartowski_v6 (chat, tool calling, codigo y chain-of-thought), y se ofrece por separado una variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M) para cuantizaciones mas agresivas. La licencia publicada es apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified) |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita benchmarks a 128k de la familia Gemma 4) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF |
| Idiomas soportados | no disponible (la model card no lo detalla; MMMLU de Gemma 4 12B: 83,4%) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para la parte multimodal); repositorio base en transformers |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GGUF de huihui-ai/Huihui-gemma-4-12B-it-abliterated, cuya procedencia es google/gemma-4-12B-it. La arquitectura es Gemma4UnifiedForConditionalGeneration (tipo gemma4_unified), un modelo multimodal unificado de 11,96B de parametros disenado para entradas y salidas de texto, imagen y audio (etiqueta any-to-any). No se especifica si utiliza Mixture of Experts ni la longitud exacta de contexto en la informacion disponible.
El proceso de cuantizacion usa llama.cpp con K-Quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibradas con el corpus bartowski_v6, un mix estratificado de bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, combinando chat multi-turno, function/tool calling, razonamiento matematico y codigo. La variante abliterated elimina del modelo base las direcciones de activacion asociadas al rechazo; la model card no detalla el metodo exacto aplicado por huihui-ai. El repositorio embebe una plantilla de chat Jinja2 (Gemma 4 Turn Format, 17.466 caracteres) lista para `--jinja`, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades
- Generacion de texto conversacional en formato multi-turno con plantilla de chat propia (Gemma 4 Turn Format).
- Procesamiento multimodal de imagen a texto (pipeline image-text-to-text) mediante el archivo mmproj asociado.
- Capacidades de audio segun los benchmarks de la familia Gemma 4 (CoVoST, FLEURS) reportados para la variante 12B Unified.
- Razonamiento matematico y resolucion de problemas, con soporte de modo thinking segun etiquetas think de Gemma 4.
- Generacion de codigo y tareas de programacion (LiveCodeBench v6 y Codeforces ELO en las cifras de referencia de Gemma 4 12B).
- Function calling y tool calling, con plantilla Jinja2 que formatea parametros de herramientas.
- Uso en modo agente y razonamiento multi-paso (Tau2 en las cifras de referencia).
- Contexto largo (benchmark MRCR v2 a 128k reportado para la familia Gemma 4).
- Variante abliterated orientada a reducir rechazos en produccion.

## Casos de uso
- Asistente multimodal local autoalojado: con los archivos Q4_K_M o Q5_K_M y el mmproj se puede desplegar en basico un asistente de chat con vision en Ollama o LM Studio, util para equipos con requisitos de privacidad y sin GPU profesional.
- Atencion al cliente automatizada: la plantilla de chat multi-turno y el soporte de tool calling permiten integrar el modelo en flujos de soporte con consultas a bases de datos y APIs, ejecutando la inferencia completamente en local.
- Generacion de codigo en pipelines de CI/CD: con cuantizacion Q6_K o Q8_0 se obtiene cercania al modelo base, y la calibracion incluye codigo Python y tool calling; adecuado para revisiones, generacion de tests y explicacion de errores.
- Procesamiento de documentos con vision: el mmproj permite extraer informacion de capturas, formularios y paginas escaneadas; los resultados de OmniDocBench de Gemma 4 12B (0,164 de distancia de edicion) indican la calidad esperada del modelo base.
- Resolucion de problemas matematicos en entornos educativos: el calibrado con gsm8k y los resultados de AIME 2026 (77,5% en Gemma 4 12B) lo hacen util para tutores automatizados y generacion de problemas resueltos.
- Evaluacion de seguridad y red-teaming: la variante abliterated sirve para probar sistemas de moderacion frente a modelos que rechazan menos; util en investigacion sobre alineacion y filtros de contenido.
- Traduccion y transcripcion multimodal: con las capacidades de audio de la variante 12B Unified se pueden montar demos de traduccion voz a texto en local con GGUF cuantizado.
- Investigacion academica con recursos limitados: permite reproducir experimentos sobre modelos multimodales de ~12B en una GPU consumidora con cuantizacion Q4_K_M o Q5_K_M.

## Benchmarks y rendimiento
Los datos de la model card son las cifras de referencia de google/gemma-4-12B-it (antes de la cuantizacion y del proceso abliterated); no se aportan benchmarks de la version cuantizada en GGUF.

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 85,2% | 82,6% | 67,6% |
| AIME 2026 (no tools) | 77,5% | 89,2% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 80,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8% | 84,3% | 82,3% | 42,4% |
| Tau2 (media 3) | 69,0% | 76,9% | 68,2% | 16,2% |
| HLE (no tools) | 5,2% | 19,5% | 8,7% | no disponible |
| BigBench Extra Hard | 53,0% | 74,4% | 64,8% | 19,3% |
| MMMLU | 83,4% | 88,4% | 86,3% | 70,7% |
| MMMU Pro (vision) | 69,1% | 76,9% | 73,8% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 85,6% | 82,4% | 46,0% |
| MedXPertQA MM | 48,7% | 61,3% | 58,1% | no disponible |
| CoVoST (audio) | 38,5* | no disponible | no disponible | no disponible |
| FLEURS (menor es mejor, audio) | 0,069* | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 66,4% | 44,1% | 13,5% |

*Valores marcados con asterisco en la model card original.

## Requisitos de hardware
- VRAM estimada para inferencia (sin contar el mmproj adicional): Q8_0 ~12-13 GB; Q6_K ~9,5-10,5 GB; Q5_K_M ~8,5-9,5 GB; Q4_K_M ~7-8 GB. Debe sumarse el proyector multimodal y la memoria de la clave-valor para el contexto.
- GPU recomendadas: H100, A100 80GB o RTX A6000 para cuantizaciones Q8_0 con contexto muy largo; L40S o RTX 4090 (24 GB) para Q6_K/Q8_0 con contexto medio; RTX 3090 (24 GB) suficiente para Q5_K_M o Q6_K.
- Cabe en GPU consumidora: Q4_K_M y Q5_K_M entran en GPU de 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 12GB) con contexto moderado; Q6_K y Q8_0 requieren 16-24 GB. En CPU con memoria del sistema tambien es ejecutable, a menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM y TGI no estan documentados en la model card para esta cuantizacion, aunque el modelo base en transformers es compatible con vLLM si se carga en precision completa.
- Latencia y throughput estimados: no disponible; la model card no aporta mediciones de tok/s.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-GGUF (este) | 11,96B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) + i1-GGUF | Multimodal, abliterated, despliegue local |
| google/gemma-4-12B-it | 11,96B | no disponible | no disponible en la informacion | Hugging Face transformers | Original sin abliteration; mismas cifras de benchmarks |
| Gemma 4 26B A4B | no disponible (MoE segun nombre) | no disponible | no disponible en la informacion | Hugging Face | Mas capacidad (MMLU Pro 82,6 vs 77,2), mayor huella de memoria |
| Gemma 3 27B (no think) | ~27B | no disponible | no disponible en la informacion | Hugging Face | Generacion anterior, peor rendimiento en casi todos los benchmarks cotejados |
| Gemma 4 E4B | no disponible (eficiente) | no disponible | no disponible en la informacion | Hugging Face | Menor rendimiento (MMLU Pro 69,4 vs 77,2), disenado para dispositivos limitados |

Nota: los datos de contexto, licencia y tamaños de los modelos de comparacion no aparecen explicitamente en la informacion suministrada y se han marcado como no disponibles.

## Limitaciones y advertencias
- La abliteration elimina direcciones de rechazo en el modelo, por lo que el modelo puede generar contenido sensible o inapropiado en ausencia de filtros externos; esto afecta al cumplimiento de politicas en entornos de produccion.
- El proceso de cuantizacion degrada progresivamente la calidad al reducir bits; Q4_K_M y Q5_K_M introducen perdida medible, aunque la model card no publica evaluaciones cuantizadas.
- Riesgo de alucinacion: los modelos de 12B tienen tasas de error relevantes en tareas dificiles (HLE no tools 5,2%, BigBench Extra Hard 53,0%); en razonamiento factual abierto se debe validar la salida.
- No se documentan idiomas soportados en la model card; aunque MMMLU es 83,4%, no se puede garantizar calidad homogenea en castellano.
- La longitud exacta de contexto y la configuracion recomendada para contexto largo no figuran en la informacion; los benchmarks a 128k son de la familia Gemma 4, no de este GGUF.
- Licencia apache-2.0 declarada por el autor de la cuantizacion, pero no se especifican restricciones adicionales de uso comercial; conviene revisar las condiciones de Google para los modelos Gemma originales.
- Las cuantizaciones GGUF estaticas requieren llama.cpp actualizado para reconocer la arquitectura gemma4_unified; otras herramientas pueden no dar soporte aun.
- El texto de la model card esta truncado en la informacion disponible y falta la seccion completa de la plantilla Jinja2 y de uso.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Repositorio iMatrix: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo upstream (Google): https://huggingface.co/google/gemma-4-12B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
