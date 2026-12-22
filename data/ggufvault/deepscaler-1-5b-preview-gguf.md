# ggufvault/DeepScaleR-1.5B-Preview-GGUF

## Resumen

DeepScaleR-1.5B-Preview es un modelo de lenguaje de 1.777 millones de parametros (1,78B) especializado en razonamiento matematico, desarrollado por agentica-org y distribuido en este repositorio en formato GGUF cuantizado por ggufvault. Se trata de un ajuste fino sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, a su vez derivado de la familia Qwen2, orientado a tareas de competicion matematica y razonamiento de multiples pasos.

El modelo destaca por su relacion rendimiento/tamano: con solo 1,78B de parametros alcanza un promedio de 57,0 en el conjunto de benchmarks matematicos reportados por el autor (AIME 2024, MATH 500, AMC 2023, Minerva Math y OlympiadBench), superando a modelos de 7B como Qwen2.5-7B-Instruct o Eurus-2-7B-PRIME. Su contexto maximo es de 131.072 tokens y su licencia es MIT, lo que facilita su uso comercial.

Esta version GGUF permite ejecutar el modelo localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, en cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que lo hace viable en hardware de consumo. Es relevante ahora porque demuestra que modelos pequenos con entrenamiento especializado en razonamiento pueden competir con alternativas mucho mayores en tareas matematicas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion por ventanas deslizantes y RoPE. Al ser un derivado de DeepSeek-R1-Distill-Qwen-1.5B, hereda el proceso de destilacion de razonamiento de la familia DeepSeek-R1, que produce trazas de pensamiento antes de la respuesta final (etiquetas think).

El entrenamiento de DeepScaleR-1.5B-Preview se ha realizado mediante aprendizaje por refuerzo sobre conjuntos de datos matematicos: AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. El modelo base incluye una plantilla de chat ChatML embebida en el GGUF (2.081 caracteres) con formato compatible con razonamiento y tool calling, y unos valores de muestreo por defecto de temperature=0.6 y top_p=0.95.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con trazas de pensamiento (etiquetas think) antes de la respuesta final.
- Resolucion de problemas matematicos de competicion: aritmetica, algebra, geometria, combinatoria, teoria de numeros.
- Razonamiento tipo cadena de pensamiento (chain-of-thought) potenciado por el entrenamiento con RL sobre datos CoT.
- Soporte de tool calling / function calling segun la plantilla ChatML y el formato `<tool_call>` documentado en la model card.
- Capacidad conversacional multi-turno con plantilla ChatML (roles system, user, assistant, tool).
- Contexto largo de hasta 131.072 tokens, adecuado para problemas extensos o documentos largos.
- No dispone de vision, audio ni otras modalidades: es un modelo estrictamente de texto.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo puede abordar enunciados de tipo AIME, AMC u Olimpiada, generando una traza de razonamiento antes de la respuesta final, gracias a su entrenamiento especifico en datasets como Omni-MATH y competition_math.
- Asistente educativo de matematicas: integrado en una plataforma de tutoria, puede explicar paso a paso la resolucion de ejercicios, aprovechando las trazas de pensamiento para mostrar el proceso intermedio al estudiante.
- Generacion de codigo para calculo simbolico o numerico: mediante tool calling, el modelo puede invocar funciones de calculo (por ejemplo, un interprete Python) y encadenar el resultado en un razonamiento posterior.
- Agentes de resolucion de problemas en pipelines automatizados: con contexto de 128K tokens y soporte de tool calling, puede gestionar tareas de varios pasos donde se consultan herramientas externas y se acumula contexto.
- Evaluacion de razonamiento en entornos de investigacion: util como baseline pequeno y barato para comparar tecnicas de RL, destilacion o cuantizacion en tareas matematicas.
- Despliegue local en entornos con recursos limitados: al caber en GPU de consumo en cuantizacion Q4_K_M, sirve para prototipos offline de asistente matematico en portatiles o estaciones de trabajo sin GPU dedicada de gama alta.
- Generacion de datasets sinteticos de razonamiento matematico: puede producir soluciones paso a paso que luego se filtran y se usan para entrenar modelos mayores o para aumentar datos de entrenamiento.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantizacion):

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Avg. |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13,3 | 79,8 | 50,6 | 34,6 | 40,7 | 43,8 |
| rStar-Math-7B | 26,7 | 78,4 | 47,5 | - | 47,1 | - |
| Eurus-2-7B-PRIME | 26,7 | 79,2 | 57,8 | 38,6 | 42,1 | 48,9 |
| Qwen2.5-7B-SimpleRL | 26,7 | 82,4 | 62,5 | 39,7 | 43,3 | 50,9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28,8 | 82,8 | 62,9 | 26,5 | 43,3 | 48,9 |
| Still-1.5B | 32,5 | 84,4 | 66,7 | 29,0 | 45,4 | 51,6 |
| DeepScaleR-1.5B-Preview | 43,1 | 87,8 | 73,6 | 30,2 | 50,0 | 57,0 |
| O1-Preview | 40,0 | 81,4 | - | - | - | - |

No se han publicado resultados de benchmarks especificos para esta version cuantizada GGUF; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 en torno a 2 GB; Q6_K en torno a 1,7 GB; Q5_K_M en torno a 1,5 GB; Q4_K_M en torno a 1,3 GB, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M y contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En A100/H100 el modelo queda infrautilizado por su tamano, pero permite contextos muy largos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (esta version GGUF) | 1,78B | 131.072 | 57,0 | MIT | GGUF en HF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 131.072 (heredado de Qwen2) | 48,9 | MIT (segun modelo base) | safetensors y GGUF en HF |
| Still-1.5B | 1,5B | no disponible | 51,6 | no disponible | HF |
| Qwen2.5-7B-SimpleRL | 7B | 131.072 | 50,9 | no disponible | HF |
| Qwen-2.5-7B-Instruct | 7B | 131.072 | 43,8 | no disponible | HF |

DeepScaleR-1.5B-Preview supera en promedio a modelos de 7B en los benchmarks matematicos reportados, con menos de una cuarta parte de los parametros. Frente a su antecesor directo (DeepSeek-R1-Distill-Qwen-1.5B) mejora 8,1 puntos de promedio, con especial ventaja en AIME 2024 (43,1 frente a 28,8).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles y en datos matematicos, su comportamiento fuera de ese dominio puede ser limitado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos; en matematicas conviene verificar los resultados, especialmente en problemas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto maximo de 131.072 tokens es teorico y el rendimiento puede degradarse en ventanas muy largas.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; no obstante, conviene revisar la licencia del modelo base y de los datasets empleados.
- Caveats para produccion: las cifras de benchmarks corresponden al modelo base sin cuantizar; la cuantizacion Q4_K_M puede introducir degradacion en tareas de razonamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de las cuantizaciones.
- El modelo esta especializado en matematicas y razonamiento; no es adecuado como asistente generalista ni para tareas de vision o audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Linaje upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset Omni-MATH: https://huggingface.co/datasets/KbsdJames/Omni-MATH
- Dataset STILL-3-Preview-RL-Data: https://huggingface.co/datasets/RUC-AIBOX/STILL-3-Preview-RL-Data
- Dataset competition_math: https://huggingface.co/datasets/hendrycks/competition_math
