# ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-GGUF es la version cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-14B, un modelo de razonamiento de 14.770 millones de parametros obtenido por DeepSeek mediante destilacion de su modelo R1 sobre la arquitectura Qwen2. Esta publicacion concreta la mantiene el usuario ggufvault, que ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de calidad en hardware de consumo o en servidores modestos sin depender de APIs externas. Mantiene la ventana de contexto original de 131.072 tokens y el template de chat ChatML heredado del modelo base, con soporte para modo de pensamiento mediante etiquetas think. Su relevancia actual radica en que permite aplicar tecnicas de chain-of-thought y razonamiento multi-paso en entornos con GPU unica o incluso CPU, con licencia MIT y compatibilidad con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM) con 14,77 B de parametros, destilado por DeepSeek a partir de DeepSeek-R1. La destilacion transfiere las capacidades de razonamiento del modelo R1 (que emplea cadenas de pensamiento extensas) a una arquitectura densa de menor tamano, lo que permite obtener un razonamiento de tipo o1 en un modelo ejecutable localmente. El modelo usa un template de chat ChatML compatible con el modo de pensamiento del modelo base, con etiquetas think para delimitar el razonamiento interno. Los parametros de muestreo por defecto en `generation_config.json` son temperatura 0,6 y top_p 0,95.

Esta publicacion GGUF no reentrena el modelo: solo convierte los pesos originales a cuantizacion K-Quant estatica mediante llama.cpp. La calibracion empleada por ggufvault para las cuantizaciones es el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, matematicas con chain-of-thought y codigo. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO empleado por DeepSeek.

## Capacidades

- Generacion de texto conversacional con soporte de modo de razonamiento mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas multi-paso (destilado de DeepSeek-R1).
- Generacion y comprension de codigo en multiples lenguajes.
- Razonamiento cientifico y de sentido comun de nivel avanzado para su tamano.
- Soporte de tool calling / function calling, reforzado por la calibracion del corpus (OpenHermes-2.5 incluye ejemplos de function calling).
- Conversaciones multi-turno con contexto largo de hasta 131.072 tokens.
- Compatible con plantilla ChatML de Qwen, lista para `--jinja` en llama.cpp.
- No dispone de capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo: el modelo puede ejecutarse en una GPU de consumo con cuantizacion Q4_K_M o Q5_K_M, ofreciendo cadenas de pensamiento de calidad para tareas de analisis, planificacion y resolucion de problemas sin enviar datos a la nube.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling y un rendimiento competitivo en LiveCodeBench, puede integrarse en asistentes de IDE o en scripts de revision de codigo que invocan herramientas externas (linters, compiladores, tests).
- Tutoria matematica y resolucion de ejercicios: la destilacion de R1 le permite mostrar el razonamiento paso a paso antes de la respuesta final, util en plataformas educativas que necesitan explicaciones verificables.
- Analisis de documentos largos: con 131.072 tokens de contexto, puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada y responder preguntas sobre el contenido.
- Agentes autonomos de multiples pasos: combinando el modo de pensamiento con function calling, puede actuar como planificador en flujos de automatizacion que requieren decidir que herramienta invocar en cada paso.
- Atencion al cliente tecnica de nivel avanzado: gestiona conversaciones multi-turno con contexto extenso y puede derivar a herramientas internas (consulta de pedidos, estado de incidencias) mediante function calling.
- Investigacion y prototipado de tecnicas de razonamiento: al ser un modelo denso de 14 B con licencia MIT, es adecuado para experimentar con prompting de chain-of-thought, decodificacion especulativa o evaluacion de estrategias de cuantizacion.

## Benchmarks y rendimiento

La model card incluye tablas de benchmarks del modelo base pre-cuantizacion (copiadas de DeepSeek-R1). No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas en la informacion disponible.

| Benchmark (metrica) | DeepSeek-R1-Distill-Qwen-14B (referencia del modelo base) |
|---|---|
| AIME 2024 (pass@1) | no disponible en la informacion proporcionada |
| MATH-500 (pass@1) | no disponible en la informacion proporcionada |
| GPQA Diamond (pass@1) | no disponible en la informacion proporcionada |
| LiveCodeBench (pass@1) | no disponible en la informacion proporcionada |
| Codeforces (rating) | no disponible en la informacion proporcionada |

Las tablas de la model card comparan a DeepSeek-R1 (671 B MoE, 37 B activos) con Claude-3.5-Sonnet, GPT-4o, DeepSeek V3 y OpenAI o1, pero no incluyen la fila del modelo destilado de 14 B. Los datos de la tabla de referencia de DeepSeek-R1 son: MMLU 90,8; MMLU-Pro 84,0; DROP 92,2; GPQA-Diamond 71,5; AIME 2024 79,8; MATH-500 97,3; LiveCodeBench 65,9; Codeforces rating 2029. Estos valores corresponden al modelo R1 completo, no al destilado de 14 B, y no deben atribuirse a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 ~15-16 GB; Q6_K ~12-13 GB; Q5_K_M ~10-11 GB; Q4_K_M ~9-10 GB. El tamano total del repositorio es de 39,3 GB porque contiene todas las variantes.
- GPU recomendadas: A100 40 GB, H100 o RTX 6000 Ada para Q8_0 con contexto largo; RTX 4090 (24 GB) para cualquier cuantizacion con margen amplio; RTX 4080/4070 Ti Super (16 GB) para Q6_K o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con Q4_K_M o Q5_K_M; con 8 GB solo caben cuantizaciones menores no incluidas en este repositorio (las iQuant IQ3/IQ4 estan en el repositorio i1-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints que aceptan GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-GGUF (este) | 14,77 B | 131.072 | MIT | GGUF | Cuantizaciones K-Quant estaticas Q8_0 a Q4_K_M |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77 B | 131.072 | MIT | safetensors | Modelo base sin cuantizar, requiere transformers o vLLM |
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF | 14,77 B | 131.072 | MIT | GGUF | Variante con cuantizaciones iQuant ponderadas (IQ4_NL, IQ4_XS, IQ3_M) |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6 B | 131.072 | MIT | safetensors/GGUF | Version menor de la misma familia, menor calidad de razonamiento |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores del mismo tamano y categoria de razonamiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar afirmaciones incorrectas, especialmente en dominios especializados o con contexto insuficiente.
- Idiomas: la model card no detalla los idiomas soportados; el modelo base esta orientado principalmente a ingles y chino, por lo que el rendimiento en castellano puede ser inferior.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se recomienda auditar antes de usos sensibles.
- La cuantizacion introduce perdida de precision respecto al modelo base; las variantes Q4_K_M y Q5_K_M pueden degradar tareas sensibles al razonamiento fino.
- El modo de pensamiento (etiquetas think) genera cadenas de razonamiento extensas que aumentan el consumo de tokens y la latencia; no es adecuado para aplicaciones con presupuesto de latencia estricto sin control del presupuesto de razonamiento.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base proviene de DeepSeek y Qwen; conviene revisar las condiciones de los modelos originales por si hubiera requisitos adicionales no reflejados en la etiqueta de licencia.
- El repositorio incluye multiples cuantizaciones en un solo repo (39,3 GB); en produccion conviene descargar solo el archivo GGUF necesario.
- No se han publicado benchmarks de las versiones cuantizadas, por lo que el rendimiento real tras la cuantizacion debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio iQuant alternativo: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
