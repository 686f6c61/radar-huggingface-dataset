# ggufvault/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-1B, desarrollado por OpenBMB y empaquetado por ggufvault para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se trata de un modelo de generacion de texto de 1.080.632.832 parametros (1,08B) con arquitectura LlamaForCausalLM, ventana de contexto de 131.072 tokens e idiomas soportados ingles y chino.

El modelo resuelve el problema de desplegar un LLM conversacional con capacidades de tool calling y contexto largo en hardware de consumo o dispositivos edge, donde un modelo de mayor tamano no cabe en memoria. La cuantizacion K-Quant estatica (Q8_0, Q6_K, Q5_K_M, Q4_K_M) reduce el peso en disco y en VRAM manteniendo, segun el autor, la plantilla de chat ChatML original del modelo base.

Su relevancia actual radica en que combina tres caracteristicas poco habituales en modelos de 1B: contexto de 128K tokens, soporte de function calling con plantilla Jinja lista para `--jinja` y licencia Apache 2.0 sin restricciones comerciales conocidas. El repositorio ocupa 3,9 GB e incluye cuatro niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

Datos adicionales de la model card: plantilla de chat ChatML (Qwen / Thinking-Ready) copiada de openbmb/MiniCPM5-1B (9.061 caracteres, compatible con `--jinja`); tokens EOS de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo del `generation_config.json` del modelo base: `temperature=0.9`, `top_p=0.95`.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 1,08B parametros. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion (GQA, ventana deslizante, RoPE escalado) ni sobre si el contexto de 128K se logra mediante extension post-entrenamiento.

Segun las etiquetas del repositorio y la model card, el modelo base openbmb/MiniCPM5-1B se entreno con los datasets openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605. La model card incluye una imagen del pipeline de RL en dos etapas del modelo base (`rl_two_stage_overview.png`), lo que indica que hubo refinamiento por refuerzo tras el SFT, aunque las cifras concretas de tokens de entrenamiento y la composicion del dataset no estan disponibles en el texto proporcionado.

La version GGUF se genero mediante conversion K-Quant estatica con llama.cpp. La calibracion usa el corpus `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multi-turno, tool calling, razonamiento matematico CoT y codigo. Las cuantizaciones con imatrix ponderada (IQ4_NL, IQ4_XS, IQ3_M, etc.) se publican en un repositorio separado: ggufvault/MiniCPM5-1B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo "thinking" (la plantilla ChatML se etiqueta como Thinking-Ready; los tags en modelo imponen razonamiento CoT).
- Tool calling y function calling, con formato XML `<function name="...">` y `<tool_call>` JSON en la plantilla Jinja, ademas de bloques `<tools>` para definiciones.
- Soporte de agentes y razonamiento multi-paso (la plantilla Jinja incluye un namespace `multi_step_tool`).
- Instrucciones y codigo en el corpus de calibracion (Python code instructions, GSM8K).
- Multilingue limitado a ingles y chino.
- Empaquetado listo para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Contexto largo de hasta 131.072 tokens declarado en la model card.
- Capacidad de vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131K tokens de historial, lo que permite incluir transcripciones largas o documentacion de producto sin truncar el contexto. Adecuado por su tamano pequeno y plantilla ChatML estandar.
- Asistente local en portatil o escritorio: mediante Q4_K_M o Q5_K_M en Ollama o LM Studio, el modelo puede ejecutarse en un PC con 8 GB de RAM sin GPU dedicada, ofreciendo chat privado sin envio de datos a la nube.
- Agentes con tool calling en entornos edge: la plantilla Jinja ya soporta definiciones de funciones y llamadas multi-paso, por lo que puede integrarse en pipelines que invocan APIs locales o funciones del sistema operativo.
- Procesamiento de documentos largos en chino e ingles: la ventana de 128K tokens permite resumir, extraer y responder preguntas sobre informes extensos sin tecnicas de chunking complejas.
- Clasificacion y moderacion ligera: el modelo sirve como primera capa de filtrado de textos o clasificacion de intenciones antes de derivar a modelos mayores, reduciendo coste por inferencia.
- CI/CD y automatizacion de codigo: con un corpus de calibracion que incluye instrucciones de Python, puede emplearse para generar textos de documentacion, comentarios o pruebas simples dentro de pipelines, aunque su rendimiento en codigo complejo deberia validarse.
- Prototipado rapido de aplicaciones LLM: al estar en GGUF y compatible con los endpoints de Hugging Face, permite pruebas locales antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

La model card no publica cifras numericas de benchmarks en texto; únicamente enlaza imagenes del leaderboard publico de MiniCPM-5 1B (`public_leaderboard_radar_en.png`, `public_leaderboard_en.png`) del modelo base, sin tablas con valores concretos en la informacion proporcionada.

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. Cualquier comparacion numerica entre cuantizaciones (Q8_0 frente a Q4_K_M) o contra otros modelos debe obtenerse de las imagenes del leaderboard del modelo base o de evaluaciones propias.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas cache KV, que crece con el contexto):
  - Q8_0: aproximadamente 1,1-1,2 GB de pesos.
  - Q6_K: aproximadamente 0,9-1,0 GB.
  - Q5_K_M: aproximadamente 0,8 GB.
  - Q4_K_M: aproximadamente 0,7 GB.
  - Con contexto de 128K tokens la cache KV aumenta de forma significativa; para uso en consumer GPU conviene limitar la ventana o usar cuantizacion de cache KV.
- GPU recomendadas: cualquiera con mas de 4 GB de VRAM para contexto corto (GTX 1660, RTX 3050, RTX 4060); para contexto largo, RTX 4090, A10, A100 o H100. El modelo es lo bastante pequeno para GPU integrada en algunos casos, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente en todas las GPU modernas con 4 GB o mas para contexto corto; en Q4_K_M puede ejecutarse completamente en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card). vLLM y TGI no se mencionan; el formato GGUF no es el nativo de vLLM/TGI, por lo que requeririan conversion a safetensors del modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08B | 131.072 tokens | en, zh | Apache 2.0 | GGUF (Q8/Q6/Q5/Q4) | Hugging Face, Ollama, llama.cpp, LM Studio |
| openbmb/MiniCPM5-1B | 1,08B | 131.072 tokens | en, zh | Apache 2.0 | safetensors | Hugging Face (modelo base) |
| ggufvault/MiniCPM5-1B-i1-GGUF | 1,08B | 131.072 tokens | en, zh | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, ...) | Hugging Face (cuantizaciones imatrix) |
| Otros modelos de 1B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos para comparar el rendimiento frente a alternativas como Qwen2.5-1.5B o Llama 3.2 1B; las unicas comparaciones disponibles son las imagenes del leaderboard del modelo base.

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado y debe evaluarse antes de produccion.
- Riesgo de alucinacion: al ser un modelo de 1,08B, la fiabilidad en hechos complejos es menor que en modelos mayores; conviene imponer recuperacion externa (RAG) para tareas facticas.
- Sesgos: no hay informacion sobre evaluacion de sesgos en la model card; el dataset Ultra-FineWeb y el SFT pueden introducir sesgos propios de sus fuentes.
- El contexto de 128K es el declarado por el modelo base; no se han publicado evaluaciones del modelo cuantizado a esa longitud y la calidad puede degradarse en el extremo de la ventana.
- Diferencia de precision entre cuantizaciones: Q4_K_M y Q5_K_M, aunque calibras con corpus mixto, pueden degradar tool calling o CoT frente a Q8_0; conviene validar cada nivel en la tarea concreta.
- El modelo cuantizado hereda la plantilla de chat del base con etiquetas think; para evaluacion comparativa es necesario respetar los tokens de parada `<|im_end|>` y `<|im_start|>`.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion con atribucion, segun los terminos estandar de la licencia; revisar el NOTICE del modelo base si aplica.
- Esta version es una cuantizacion no oficial de ggufvault; para produccion conviene contrastar con el modelo base openbmb/MiniCPM5-1B y, si la precision es critica, con las cuantizaciones imatrix del repositorio i1.
- El repositorio tiene 948 descargas y 0 likes en el momento de la consulta; no hay evidencia amplia de la comunidad sobre la calidad de estas cuantizaciones especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Cuantizaciones imatrix del mismo autor: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen del leaderboard publico de MiniCPM5-1B: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png
- Imagen radar de capacidades: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_radar_en.png
- Esquema del pipeline RL en dos etapas: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/rl_two_stage_overview.png
