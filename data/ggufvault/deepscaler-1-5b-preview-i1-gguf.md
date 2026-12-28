# ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF

## Resumen

DeepScaleR-1.5B-Preview es un modelo de generacion de texto de 1.780 millones de parametros especializado en razonamiento matematico, desarrollado por Agentica (agentica-org) como una continuacion del linaje de DeepSeek-R1-Distill-Qwen-1.5B. La ficha que nos ocupa es la cuantizacion i1-GGUF publicada por ggufvault, un conjunto de pesos en formato GGUF optimizados con imatrix (matrices de importancia) para su ejecucion en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Qwen2ForCausalLM, con una ventana de contexto maxima de 131.072 tokens y un total de 1,78B de parametros, lo que lo sitúa en la franja de modelos compactos aptos para hardware de consumo. Su relevancia radica en que logra resultados de razonamiento matematico muy por encima de su escala (43,1 en AIME 2024 y 87,8 en MATH 500 segun las cifras del autor del modelo base), superando incluso a modelos de 7B y a O1-Preview en tareas de competicion.

La cuantizacion GGUF permitida por su licencia MIT y su reducido tamanho hacen de esta version una opcion practica para despliegue local en entornos sin GPU de datacenter, algo especialmente relevante para investigadores que necesitan ejecutar modelos de razonamiento en portatiles o equipos con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.780.000.000 (1,78B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix / i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorios separados |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

Datos adicionales de la model card: prototipo de chat ChatML (Qwen / thinking-ready) copiado de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (2.090 caracteres, compatible con `--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; configuracion de muestreo del origen `temperature=0.6`, `top_p=0.95`; perfil de cuantizacion con proteccion de tensores (`sota_protect`, corpus de referencia `bartowski_v6`).

## Arquitectura y entrenamiento

El modelo base DeepScaleR-1.5B-Preview es un transformer decoder-only de la arquitectura Qwen2ForCausalLM, con 1,78B de parametros y ventana de contexto de 131.072 tokens. Hereda su estructura de DeepSeek-R1-Distill-Qwen-1.5B, a su vez destilado de DeepSeek-R1 sobre el backbone Qwen2.5-1.5B. La informacion proporcionada no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, pero si indica los conjuntos de datos asociados al modelo: AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math, todos ellos orientados a matematicas de competicion y cadenas de razonamiento (chain-of-thought). La denominacion "RL" en STILL-3 sugiere entrenamiento por refuerzo sobre razonamiento, aunque la informacion disponible no detalla la metodologia exacta de RLHF/DPO.

La cuantizacion i1-GGUF se realizo con llama.cpp y emplea matrices de importancia (imatrix) calibradas sobre un corpus hibrido `bartowski_v6` compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar la calidad en chat multi-turno, tool calling, razonamiento matematico y codigo. Los tensores de salida y embedding se mantienen en Q8_0 para reducir perdida de precision.

## Capacidades

- Generacion de texto y razonamiento matematico de nivel de competicion (AIME, MATH 500, AMC 2023, OlympiadBench, Minerva Math).
- Razonamiento multi-paso mediante cadenas de pensamiento (chain-of-thought), heredado del linaje R1-Distill. La model card menciona plantilla "thinking-ready" y etiquetas think compatibles con el formato ChatML de Qwen/DeepSeek.
- Soporte de tool calling / function calling mediante el formato ChatML con bloque de herramientas `<tools>` y `<tool_call>` documentado en la model card.
- Generacion de codigo (el modelo base se asocia a datasets y calibracion con codigo Python).
- Capacidad conversacional multi-turno con plantilla ChatML.
- Contexto largo de hasta 131.072 tokens (utilidad real en razonamiento con CoT extenso).
- Idiomas: solo ingles.

## Casos de uso

- Resolucion de problemas matematicos de competicion en local: el modelo puede resolver problemas de tipo AIME/MATH/AMC sin conexion, con 1,78B de parametros ejecutables en GPU de consumo, lo que lo hace adecuado para investigacion en entornos con restricciones de recursos.
- Generacion de cadenas de razonamiento para datasets de entrenamiento: investigadores que necesitan producir trazas CoT de alta calidad para destilacion o fine-tuning pueden usar DeepScaleR en un pipeline automatizado en Ollama o llama.cpp.
- Asistente de razonamiento para estudio y tutorizacion: al soportar ChatML multi-turno y contexto de 128K, puede mantener conversaciones largas con explicaciones paso a paso en ingles.
- Agentes con tool calling en entorno local: la plantilla incluye soporte de llamada a herramientas, de modo que puede integrarse en flujos que consulten APIs o calculadoras (por ejemplo, ejecutar Python simbolicamente y verificar resultados).
- Evaluacion comparativa de cuantizaciones: al ofrecer IQ3_M, IQ4_XS e IQ4_NL sobre el mismo modelo base, sirve como banco de pruebas para medir la degradacion de precisión de razonamiento frente a la reduccion de tamano del fichero.
- Generacion de codigo asistida en procesos locales: aunque su foco es matematico, la calibracion incluye codigo Python, permitiendo su uso como asistente de scripting en entornos sin acceso a la nube.
- Investigacion sobre decodificacion con contexto largo: su ventana de 128K permite probar tecnicas de prompting y evaluacion con prompts extensos en GPU de 8-12 GB con cuantizaciones IQ4.

## Benchmarks y rendimiento

La model card de la cuantizacion copia las cifras del modelo base (pre-cuantizacion):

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

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB para la cuantizacion IQ3_M, 1,0-1,1 GB para IQ4_XS y 1,2 GB para IQ4_NL, a los que hay que sumar la memoria de la cache KV, que crece con el contexto. Con contexto completo de 128K, la cache KV puede anadir varios GB, por lo que en GPU de 8 GB es recomendable limitar el contexto a 8K-32K.
- GPU recomendadas: no requieren GPU de datacenter; el modelo cabe en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) y funciona tambien en CPU.
- Cabe en consumer GPU: si, en todas las GPU con >= 4 GB de VRAM, y en CPU con AVX2 (aunque con mayor latencia).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; los tags tambien mencionan endpoints compatibles.
- Latencia y throughput estimados: no disponible. Con 1,78B parametros en IQ4, es de esperar un throughput alto en GPU consumer, pero no se publican cifras.
- Tamano del repositorio en el Hub: 3,5 GB (incluye varios ficheros de cuantizacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (Avg.) | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (base) | 1,78B | 128K | MIT | safetensors | 57,0 | Hub |
| DeepScaleR-1.5B-Preview i1-GGUF (esta ficha) | 1,78B | 128K | MIT | GGUF (IQ3/IQ4) | no medido tras cuantizacion | Hub |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 128K | MIT | safetensors/GGUF | 48,9 | Hub |
| Still-1.5B | ~1,5B | no disponible | no disponible | no disponible | 51,6 | Hub |
| Qwen2.5-7B-SimpleRL | 7B | 128K | no disponible | no disponible | 50,9 | Hub |

## Limitaciones y advertencias

- Solo soporta ingles de forma documentada; el rendimiento en castellano no esta garantizado.
- El foco es el razonamiento matematico y de competicion; otras tareas (chat general, conocimiento del mundo) pueden rendir por debajo de modelos generalistas del mismo tamano.
- Riesgo de alucinacion en problemas matematicos fuera de dominio o cuando el modelo genera cadenas CoT erroneas; se recomienda verificacion externa.
- Las cuantizaciones IQ3_M e IQ4_XS son agresivas (3-4 bits); pueden degradar la precision en tareas de razonamiento largas frente al modelo base o a Q4_K_M/Q5_K_M. La model card no publica evaluacion tras cuantizacion.
- La ventana nominal de 131.072 tokens puede no ser efectivamente utilizada por el modelo en tareas de razonamiento largo; el contexto util real no esta documentado.
- Licencia MIT del modelo base, pero conviene revisar las licencias de los datasets de entrenamiento (NuminaMath-CoT, Omni-MATH, STILL-3, competition_math) si el uso comercial es sensible.
- El modelo esta etiquetado como "Preview"; puede haber cambios de comportamiento o retirada de la version.
- La plantilla Jinja incluida en el GGUF es compleja y requiere `--jinja` en llama.cpp para tool calling; en otros runtimes puede no funcionar identicamente.
- Parametros calibrados con corpus en ingles y dominante en matemáticas/código; sesgos de dominio y de idioma son esperables.

## Enlaces

- Modelo cuantizado (esta ficha): https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- Repositorio de cuantizaciones del autor: https://huggingface.co/ggufvault
- Cuantizaciones K-Quants del mismo modelo: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Linaje upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
