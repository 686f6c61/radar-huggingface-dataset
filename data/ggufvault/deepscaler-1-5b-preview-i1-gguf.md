# ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF

## Resumen

DeepScaleR-1.5B-Preview-i1-GGUF es una version cuantizada en formato GGUF del modelo agentica-org/DeepScaleR-1.5B-Preview, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,78 mil millones de parametros, especializado en razonamiento matematico y cadenas de pensamiento (chain-of-thought), derivado de la familia Qwen2 (Qwen2ForCausalLM) y entrenado por destilacion y refuerzo a partir de DeepSeek-R1-Distill-Qwen-1.5B.

El modelo original busca resolver problemas de matematicas complejas con un tamano muy reducido, compitiendo con modelos de 7B o incluso con o1-preview en benchmarks de competicion (AIME 2024, MATH 500, AMC 2023, OlympiadBench). Esta version concreta aplica cuantizaciones no lineales de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de embedding y salida en Q8_0, pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite desplegar un modelo de razonamiento matematico de alto rendimiento en hardware de consumo, con una ventana de contexto de 131.072 tokens y licencia MIT, lo que facilita su integracion en herramientas locales y pipelines de evaluacion sin coste de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion causal estandar. Los pesos fueron cuantizados con llama.cpp mediante cuantizaciones no lineales IQ* calibradas con un corpus mixto (bartowski_v6: chat multi-turno, tool calling, codigo y chain-of-thought, incluyendo OpenHermes-2.5, GSM8K y Python Code Instructions), con proteccion de tensores de embedding y salida en Q8_0 para preservar calidad.

El modelo original DeepScaleR-1.5B-Preview se entrena sobre datasets matematicos (NuminaMath-CoT, Omni-MATH, STILL-3-Preview-RL-Data, competition_math) mediante tecnicas de reinforcement learning y destilacion desde DeepSeek-R1-Distill-Qwen-1.5B. La plantilla de chat es ChatML con soporte de etiquetas think (heredada de DeepSeek-R1-Distill-Qwen-1.5B), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo son temperature=0.6 y top_p=0.95.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, MATH, AMC, OlympiadBench).
- Cadenas de pensamiento (chain-of-thought) mediante etiquetas think.
- Generacion de codigo y resolucion de problemas de programacion.
- Soporte de tool calling / function calling segun la plantilla ChatML documentada.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas al ingles.
- Compatible con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Resolucion de problemas matematicos de competicion en local: el modelo puede generar soluciones paso a paso con chain-of-thought para problemas de AIME o MATH, aprovechando su entrenamiento especifico y su bajo requisito de VRAM.
- Tutoria educativa automatizada: integrado en una interfaz conversacional (ChatML), puede explicar demostraciones matematicas en multiples turnos gracias a la ventana de 131.072 tokens.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de tool calling y la plantilla ChatML permiten invocarlo desde agentes que ejecutan funciones externas para validar soluciones.
- Evaluacion de modelos de razonamiento: util como baseline ligero en benchmarks de matematicas y CoT en entornos de investigacion sin GPU de datacenter.
- Despliegue en estaciones de trabajo sin conexion: al caber en GPUs de consumo con cuantizacion IQ4, sirve para asistentes matematicos en entornos air-gapped.
- Agentes multi-paso para resolucion de problemas estructurados: el formato de tool calling permite encadenar llamadas a calculadoras o interpretes de Python.
- Prototipado rapido de aplicaciones de IA generativa en Ollama o LM Studio: la disponibilidad de GGUF y la licencia MIT facilitan pruebas locales sin coste de API.

## Benchmarks y rendimiento

Resultados del modelo base (pre-cuantizacion), copiados de la model card de agentica-org/DeepScaleR-1.5B-Preview:

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Avg. |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13.3 | 79.8 | 50.6 | 34.6 | 40.7 | 43.8 |
| rStar-Math-7B | 26.7 | 78.4 | 47.5 | - | 47.1 | - |
| Eurus-2-7B-PRIME | 26.7 | 79.2 | 57.8 | 38.6 | 42.1 | 48.9 |
| Qwen2.5-7B-SimpleRL | 26.7 | 82.4 | 62.5 | 39.7 | 43.3 | 50.9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28.8 | 82.8 | 62.9 | 26.5 | 43.3 | 48.9 |
| Still-1.5B | 32.5 | 84.4 | 66.7 | 29.0 | 45.4 | 51.6 |
| DeepScaleR-1.5B-Preview | 43.1 | 87.8 | 73.6 | 30.2 | 50.0 | 57.0 |
| O1-Preview | 40.0 | 81.4 | - | - | - | - |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas IQ4_NL, IQ4_XS e IQ3_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,8 GB con IQ4_XS/IQ4_NL y alrededor de 1,0 GB con IQ3_M (estimacion basada en 1,78B parametros y el tamano del repo de 3,5 GB, que incluye todas las variantes).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M para mayor fidelidad.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (Avg. benchmarks matematicos) |
|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (este) | 1,78B | 131.072 | MIT | GGUF, HF | 57,0 |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | MIT (familia Qwen) | HF, GGUF | 48,9 |
| Still-1.5B | 1,5B | no disponible | no disponible | HF | 51,6 |
| Qwen2.5-7B-SimpleRL | 7B | no disponible | MIT (Qwen) | HF | 50,9 |
| Qwen-2.5-7B-Instruct | 7B | no disponible | MIT (Qwen) | HF, GGUF | 43,8 |

DeepScaleR-1.5B-Preview supera a modelos de 7B en los benchmarks matematicos reportados, con un coste computacional muy inferior, a cambio de un enfoque mas estrecho (matematicas y razonamiento, solo en ingles).

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado predominantemente con datos matematicos en ingles, puede presentar sesgos de dominio y un rendimiento pobre fuera de tareas cuantitativas.
- Riesgo de alucinacion: como todo modelo de razonamiento, puede generar demostraciones plausibles pero incorrectas; se recomienda verificacion con herramientas externas.
- Limitaciones de idioma y contexto: soporta unicamente ingles; aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos no esta documentado.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones, pero los datasets de entrenamiento pueden tener condiciones propias que conviene revisar.
- Caveats de produccion: las cuantizaciones IQ3_M e IQ4_XS pueden degradar la precision en tareas de razonamiento largo; para produccion se recomienda IQ4_NL o las variantes Q5_K_M/Q6_K del repo hermano.
- El modelo es una cuantizacion no oficial (ggufvault), no publicada por el autor original; la fidelidad respecto al modelo base no esta verificada con benchmarks propios.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Linea upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
