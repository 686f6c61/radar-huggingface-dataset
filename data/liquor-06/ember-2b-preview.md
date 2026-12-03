# Liquor-06/Ember-2B-preview

## Resumen

Ember-2B-preview es un modelo de lenguaje en ingles de 1.965 millones de parametros totales (0,39B activos por token) con arquitectura Mixture of Experts y attention hibrida, desarrollado por Liquor-06 (Zihao Wu) como version post-entrenada de Ember-2B-base. Lo relevante del proyecto es su restriccion de recursos: el preentrenamiento se hizo desde cero con 25B tokens en una unica RTX 4090, y el ajuste supervisado en una B300 alquilada. A pesar de ese presupuesto (~1% de los tokens de modelos como Gemma-2B o Llama-2-7B), supera a ambos en GSM8K y HumanEval segun los datos del autor.

El modelo combina 18 capas de Kimi Delta Attention (KDA) con 6 capas de full attention (GQA, NoPE, QK-norm), 32 expertos de 512 dimensiones con top-4 mas un experto compartido, y una memoria hasheada de n-gramas ("Engram") en las capas 1 y 11. Soporta contexto de 128K tokens, formato de chat ChatML con bloque de razonamiento (etiquetas think) y llamadas a funciones estilo Hermes. Su licencia es Apache 2.0.

Es un modelo de investigacion y prototipo, no un producto listo para produccion: no usa `transformers` (requiere codigo propio de los repos de GitHub), solo habla ingles y sus resultados en tareas de agente y documentos largos son modestos. Aun asi, es un caso interesante para estudiar eficiencia de entrenamiento y arquitecturas hibridas a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con attention hibrida (18 capas KDA + 6 capas full attention GQA/NoPE/QK-norm), 24 capas, d=1024 |
| Parametros totales | 1.965.192.934 (~1,97B), de los cuales 0,50B en tablas Engram |
| Parametros activos | 0,39B por token |
| Longitud de contexto | 128K tokens (entrenamiento SFT); 64K en el fine-tune de agente |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32); tokenizer.json |
| Vocabulario | 65.536 tokens |
| MoE | 32 expertos x 512, top-4, mas 1 experto compartido |
| Memoria adicional | Engram hashed n-gram memory (capas 1 y 11), Block AttnRes residuals |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas con mezclador de tokens hibrido: 18 capas usan Kimi Delta Attention (una variante de attention lineal con estado recurrente) y 6 capas mantienen full attention con Grouped Query Attention, sin positional encoding (NoPE) y con QK-norm. La capa MoE tiene 32 expertos de dimension 512 con enrutamiento top-4 mas un experto compartido, lo que da 0,39B parametros activos sobre 1,97B totales. Ademas incorpora dos mecanismos poco habituales: una memoria hasheada de n-gramas llamada Engram en las capas 1 y 11 (0,50B parametros en tablas) y residuales Block AttnRes.

El preentrenamiento uso solo 25B tokens desde cero en una RTX 4090. El post-entrenamiento tuvo dos etapas supervisadas: SFT de 1,5B tokens a contexto 128K en una B300 alquilada (matematicas, codigo, razonamiento, chat, function calling y documentos largos) y un fine-tune de agente de 0,18B tokens a 64K en una RTX 4090, con tareas multiturno y resultados reales de herramientas. Una tercera etapa de reinforcement learning estaba planeada pero no se ejecuto por falta de computo. No se menciona uso de DPO ni de RLHF.

## Capacidades

- Generacion de texto y conversacion en formato ChatML, con bloque de razonamiento (etiquetas think) en cada turno del asistente.
- Razonamiento matematico basico (GSM8K 34,8; MATH-500 21,0).
- Generacion de codigo (HumanEval 26,2; MBPP 31,2).
- Function calling estilo Hermes: selecciona funcion correcta en el 81,9% de los casos y argumentos correctos en el 68,1%; se abstiene de llamar cuando no hace falta en el 54,4%.
- Uso de agentes multiturno con herramientas `run_tests`, `read_file`, `edit_file` y `write_file` en un proyecto de codigo pequeno (hasta 10 turnos).
- Procesamiento de documentos largos (preguntas sobre documentos de 74K-85K tokens, token F1 de 32,1).
- Recuperacion de passkey a 4K y 32K tokens (8/8 en ambos).
- Multilingue: no, solo ingles.

## Casos de uso

- Prototipado de asistentes conversacionales con razonamiento explicito: el bloque think permite separar la traza de razonamiento de la respuesta final, util para depurar y auditar respuestas en un entorno de investigacion.
- Automatizacion de tareas de mantenimiento de codigo en repos pequenos: el fine-tune de agente le permite leer un fichero, ejecutar tests, editarlo y volver a comprobar, con hasta 10 turnos, lo que encaja en pipelines de correccion de bugs acotados.
- Enrutamiento de llamadas a funciones en backends: con un 81,9% de acierto en seleccion de funcion, puede usarse como capa de function calling en un asistente interno donde las herramientas esten bien descritas.
- Analisis de documentos largos en ingles: su contexto de 128K y su rendimiento en preguntas sobre documentos de 74K-85K tokens permiten resumir o extraer datos de informes extensos, aunque con calidad limitada.
- Educacion y experimentacion en eficiencia de entrenamiento: sirve como banco de pruebas para estudiar arquitecturas hibridas KDA/full attention y MoE a escala de una sola GPU.
- Evaluacion de tecnicas de decodificacion rapida: el decodificador del repo alcanza 418 tokens/s en fp32 en una RTX 4090 con kernels Triton y CUDA graphs, util para comparar estrategias de inferencia.
- Generacion de codigo asistida en entornos de baja latencia: con 0,39B parametros activos y decodificacion optimizada, puede desplegarse en una GPU consumer para autocompletado o generacion de fragmentos cortos.

## Benchmarks y rendimiento

Decodificacion greedy, formato de chat con razonamiento activado; solo se puntua la respuesta final.

| Tarea | Tamano | Resultado |
|---|---|---|
| GSM8K | 1.319 | 34,8 |
| MATH-500 | 500 | 21,0 |
| HumanEval | 164 | 26,2 |
| MBPP (test) | 500 | 31,2 |
| Function calling: funcion correcta / argumentos correctos | 210 llamadas | 81,9 / 68,1 |
| Function calling: no llamar cuando no hace falta | 90 | 54,4 |
| Tareas de agente en proyecto pequeno | 360 | 29,4 |
| Preguntas sobre documentos de 74K-85K tokens (token F1) | 12 | 32,1 |
| Passkey retrieval a 4K y 32K | 8 | 8 / 8 |

Comparativa publicada por el autor frente a modelos preentrenados con muchos mas tokens:

| Modelo | Tokens de preentrenamiento | Contexto | GSM8K | HumanEval | MBPP |
|---|---|---|---|---|---|
| Ember-2B-preview | 25B | 128K | 34,8 | 26,2 | 31,2 |
| Gemma-2B | 3T | 8K | 17,7 | 22,0 | 29,2 |
| Llama-2-7B | 2T | 4K | 14,6 | 12,8 | 20,8 |

Los datos de Gemma y Llama 2 provienen de sus papers (arXiv:2403.08295 y arXiv:2307.09288).

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 7,9 GB; en fp16 serian unos 3,9 GB, pero no se publican cuantizaciones GGUF ni otras, por lo que la inferencia practica es en fp32 o fp16 con el codigo propio.
- GPU recomendadas: RTX 4090 (usada por el autor para preentrenamiento, fine-tune y decodificacion rapida); B300 para el SFT; A100/H100 no documentadas pero compatibles en principio.
- Cabe en GPU consumer: si, en una RTX 4090 con fp32 (7,9 GB de pesos) y presumiblemente en GPUs con 12-16 GB de VRAM.
- Opciones de despliegue: no compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere clonar los repos de GitHub y cargar los pesos con el codigo `moe_llm`. Existe un decodificador rapido con Triton y CUDA graphs (`runs/mac_eval/fast_decode.py`).
- Latencia y throughput: 418 tokens/s en una RTX 4090 en fp32 con el decodificador rapido, frente a 23 tokens/s del decodificador plano, medido generando 256 tokens de una conversacion corta. Las respuestas del decodificador rapido coinciden token a token con las del plano en las primeras 200 preguntas de GSM8K.
- Nota: cargar un modelo por proceso de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ember-2B-preview | 1,97B totales / 0,39B activos | 128K | 34,8 | 26,2 | Apache 2.0 | Hugging Face + GitHub |
| Gemma-2B | 2,5B | 8K | 17,7 | 22,0 | Gemma Terms | Hugging Face |
| Llama-2-7B | 6,7B | 4K | 14,6 | 12,8 | Llama 2 License | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32K | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con Gemma-2B y Llama-2-7B es la publicada por el autor; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo en ingles; no soporta otros idiomas.
- Rendimiento bajo en matematicas y codigo en terminos absolutos (GSM8K 34,8; HumanEval 26,2), adecuado para prototipos pero no para produccion exigente.
- Tasa de abstenccion en function calling del 54,4%: llama a funciones cuando no deberia en casi la mitad de los casos sin herramienta necesaria.
- Rendimiento flojo en tareas de agente (29,4 sobre 360) y en documentos largos (token F1 32,1), con solo 12 documentos evaluados.
- No se ejecuto la etapa de reinforcement learning por falta de computo, lo que limita la calidad del alineamiento.
- Arquitectura personalizada: no funciona con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere codigo propio y un proceso por modelo.
- Pesos en fp32 sin cuantizaciones oficiales publicadas; el despliegue en entornos con poca VRAM no esta documentado.
- Riesgo de alucinacion propio de un modelo de 25B tokens de preentrenamiento; no se documentan sesgos especificos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un preview de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/Liquor-06/Ember-2B-preview
- Modelo base: https://huggingface.co/Liquor-06/Ember-2B-base
- Repo de post-entrenamiento: https://github.com/Zihao-Wu06/Ember-2B-preview
- Repo de arquitectura y preentrenamiento: https://github.com/Zihao-Wu06/Ember-2B-base
- Paper Gemma: https://arxiv.org/abs/2403.08295
- Paper Llama 2: https://arxiv.org/abs/2307.09288
