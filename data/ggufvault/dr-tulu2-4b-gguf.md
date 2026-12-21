# ggufvault/DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, un modelo de 4.205.751.296 parametros (4,54B segun la model card) especializado en deep research, busqueda y uso como agente. La cuantizacion la realiza ggufvault mediante llama.cpp con el metodo Q4_K_M, y el modelo deriva de la linea Qwen3.5-4B (arquitectura Qwen3_5ForConditionalGeneration), lo que le aporta una plantilla de chat ChatML compatible con modo thinking.

El modelo resuelve tareas de investigacion autonoma y multi-paso: busqueda web, razonamiento con herramientas (tool calling), sintesis de informacion en dominios como web, ciencia y finanzas. Los datasets de entrenamiento declarados (allenai/dr-tulu2-web, allenai/dr-tulu2-science, allenai/dr-tulu2-finance) apuntan a un entrenamiento orientado a agentes de investigacion.

Es relevante porque ofrece, en un tamano de 4B y con licencia Apache 2.0, un promedio de 49,3 en diez benchmarks de deep research, superando a modelos mucho mayores como Qwen3.5-397B (50,2 en promedio, practicamente empatado) y a GPT-5 (52,0), y quedando por debajo solo de GPT-6.1-sol (67,9). Su formato GGUF permite ejecucion local en Ollama, llama.cpp, LM Studio y Open WebUI con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (metadatos Hub); 4,54B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B. La plantilla de chat es ChatML con soporte de thinking (etiquetas think) y con marcas especiales para vision (<|vision_start|>, <|image_pad|>, <|vision_end|>) y video, lo que indica que la arquitectura subyacente contempla entradas multimodales image-text-to-text.

El entrenamiento se ha realizado sobre tres datasets declarados: allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance, orientados a investigacion web, cientifica y financiera. No se dispone de informacion sobre numero total de tokens, composicion exacta del dataset ni si se aplico RLHF o DPO. La cuantizacion GGUF se realizo con llama.cpp mediante conversion estatica K-Quant, calibrada con el corpus bartowski_v6 (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca), disenado para cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a investigacion (deep research).
- Tool calling / function calling con formato JSON en bloques tool_call dentro de la plantilla ChatML.
- Uso como agente autonomo: busqueda web, sintesis de fuentes y respuesta a preguntas complejas.
- Modo thinking (etiquetas think) heredado de Qwen3.5.
- Capacidades multimodales declaradas en la plantilla (image-text-to-text, vision y video), aunque el pipeline del repo es text-generation.
- Soporte multilingue limitado al ingles.
- Compatible con endpoints HTTP y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Investigacion web automatizada: el modelo puede planificar busquedas, ejecutar tool calls contra un buscador y sintetizar resultados, con un resultado de 44,6 en BrowseComp y 53,1 en BrowseComp-Plus (BM25).
- Agentes de deep research en produccion: integrado via tool calling en un orquestador que le proporcione herramientas de busqueda y lectura de documentos; su promedio de 49,3 en diez benchmarks lo hace competitivo frente a modelos de cientos de miles de millones de parametros.
- Analisis financiero asistido: con 57,8 en FinSearchComp, es adecuado para consultas sobre datos financieros, informes y comparativas de mercado en ingles.
- Investigacion cientifica: con 39,0 en FrontierScience-Research y 46,8 en SEAL-0, sirve para revision de literatura y preguntas de dominio cientifico.
- Asistente de codigo con busqueda: con 41,8 en HSCodeComp, puede resolver tareas de programacion que requieran consultar documentacion o repositorios mediante herramientas.
- Despliegue local en estaciones de trabajo: al estar en GGUF Q4_K_M (repo de 2,9 GB), permite ejecutar un agente de investigacion en portatiles o equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Evaluacion de agentes y benchmarks: util como modelo de referencia de bajo coste para comparar estrategias de prompting, herramientas y pipelines de busqueda.

## Benchmarks y rendimiento

Resultados del modelo base allenai/DR-Tulu2-4B (cifras previas a la cuantizacion, copiadas de la model card):

| Benchmark | DR-Tulu2-4B |
|---|---|
| BrowseComp | 44,6 |
| BrowseComp-Plus (BM25) | 53,1 |
| FinSearchComp | 57,8 |
| FrontierScience-Research | 39,0 |
| SEAL-0 | 46,8 |
| GAIA | 78,7 |
| DeepSearchQA | 57,7 |
| HLE | 31,7 |
| HSCodeComp | 41,8 |
| DeepResearch Bench II (rubric score) | 41,3 |
| Promedio | 49,3 |

Comparativa de promedio en los diez benchmarks:

| Modelo | Promedio |
|---|---|
| DR-Tulu2-4B | 49,3 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |
| Qwen3.5-397B | 50,2 |
| Nemotron 3 Super | 40,8 |
| GPT-5 | 52,0 |
| GPT-6.1-sol | 67,9 |

No se han publicado resultados de benchmarks especificos para la version cuantizada Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF Q4_K_M ocupa 2,9 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria (pesos mas cache KV y overhead del runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque para un modelo de 4B las consumer de gama media son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints HTTP.
- Latencia y throughput estimados: no disponible (no se proporcionan cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio 10 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (base de este GGUF) | 4,54B | no disponible | 49,3 | Apache 2.0 | Hugging Face (safetensors) y GGUF |
| Qwen3.5-4B | ~4B | no disponible | 30,8 | no disponible en la informacion | Hugging Face |
| Tongyi-DR (con summarizer) | no disponible | no disponible | 39,6 | no disponible en la informacion | no disponible |
| Nemotron 3 Super | no disponible | no disponible | 40,8 | no disponible en la informacion | no disponible |
| Qwen3.5-397B | ~397B | no disponible | 50,2 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; no asumir ventanas largas sin verificar el modelo base.
- Riesgo de alucinacion inherente a modelos de 4B en tareas de investigacion; conviene validar fuentes y citas en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base; los benchmarks reportados corresponden al modelo sin cuantizar.
- La model card del repo cuantizado mezcla tags de vision (image-text-to-text, image/video en la plantilla) con un pipeline text-generation; el soporte real de vision en la cuantizacion GGUF no esta confirmado.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets de entrenamiento declarados.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Variantes iMatrix: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linea Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset allenai/dr-tulu2-web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset allenai/dr-tulu2-science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset allenai/dr-tulu2-finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance
