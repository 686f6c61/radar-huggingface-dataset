# mradermacher/IteraCoder-9B-v2-i1-GGUF

## Resumen

IteraCoder-9B-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-9B-v2, desarrollado por IteraCompute y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 9.197 millones de parametros orientado a generacion de codigo, uso de herramientas (tool calling) y flujos agente, derivado de la familia Qwen3.5 segun las etiquetas del repositorio. El modelo ha sido ajustado mediante tecnicas de RL y preferencia como ORPO, RLVR y GRPO, e incorpora un modo de razonamiento adaptativo ("adaptive-thinking").

La relevancia de esta publicacion reside en que ofrece cuantizaciones GGUF con calibracion imatrix (prefijo i1), lo que permite ejecutar un modelo de casi 9B parametros en hardware de consumo con perdidas de calidad reducidas. El repositorio incluye un amplio abanico de cuantizaciones desde IQ2_M (3.9 GB) hasta Q6_K (7.7 GB), facilitando el despliegue en GPUs consumer y entornos con VRAM limitada. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

El modelo esta disenado para tareas de programacion, agentes autonomos y razonamiento multi-paso, con soporte de tool calling y compatibilidad con motores de inferencia como vLLM y SGLang (segun las etiquetas del autor). Los idiomas soportados explicitamente son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun etiquetas) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q6_K (i1/imatrix); tambien disponibles quants estaticos en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors segun libreria transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a un transformer de la familia Qwen3.5, con 9.197 millones de parametros. Las etiquetas del repositorio indican el uso de tecnicas de ajuste fino como rslora, LoRA+, ORPO (preferencia directa sin reward model), RLVR (reinforcement learning con verificacion) y GRPO (group relative policy optimization), lo que sugiere un pipeline de entrenamiento en dos fases: SFT seguido de optimizacion por preferencias y refuerzo con recompensas verificables, habitual en modelos orientados a codigo y agentes.

El dataset de entrenamiento referenciado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a agentes y tool use. El modelo incorpora un mecanismo de "adaptive-thinking" (razonamiento adaptativo) que, segun la etiqueta, permite ajustar el esfuerzo de razonamiento segun la tarea. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas adicionales en la informacion proporcionada. Esta version concreta es una cuantizacion GGUF con calibracion imatrix realizada por mradermacher a partir del modelo base IteraCompute/IteraCoder-9B-v2.

## Capacidades

- Generacion de codigo y asistencia a la programacion (etiqueta "coding").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Flujos agente y razonamiento multi-paso (etiqueta "agent").
- Modo de razonamiento adaptativo ("adaptive-thinking").
- Conversacion multi-turno (etiqueta "conversational").
- Capacidades multilingues limitadas a ingles y chino.
- Posible soporte de vision: la model card menciona "This is a vision model" y que los archivos mmproj estarian en el repositorio estatico, aunque no se detalla ni confirma en la informacion disponible.
- Compatibilidad declarada con vLLM y SGLang (etiquetas).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y explicar codigo en ingles y chino, aprovechando sus 9,2B de parametros y el ajuste especifico en tareas de codigo para integrarse en extensiones tipo Copilot o plugins de editor.
- Agentes autonomos con tool calling: su entrenamiento en SFT-ORPO orientado a agentes y su soporte de function calling lo hacen adecuado para pipelines que requieren invocar APIs, ejecutar comandos o consultar bases de datos de forma iterativa.
- Generacion de codigo en produccion: con cuantizaciones Q4_K_M (5,9 GB) o Q6_K (7,7 GB) puede desplegarse en servidores con una sola GPU consumer, sirviendo como backend de generacion de codigo en pipelines de CI/CD o revisiones automatizadas.
- Razonamiento adaptativo para tareas de distinta complejidad: el modo "adaptive-thinking" permite usar el modelo tanto en consultas rapidas como en problemas que requieren cadenas de razonamiento mas largas, ajustando el coste computacional.
- Atencion al cliente tecnica bilingue (en/zh): el soporte de ingles y chino y la naturaleza conversacional permiten desplegarlo en soporte tecnico o mesas de ayuda para usuarios de ambos idiomas.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_M (3,9 GB) e IQ3_M (4,7 GB) permiten ejecutar el modelo en GPUs de 6-8 GB, habilitando prototipado local y entornos edge.
- Evaluacion e investigacion de tecnicas RL: al estar entrenado con ORPO, RLVR y GRPO, sirve como referencia para estudiar el efecto de estas tecnicas en modelos de ~9B orientados a codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ2_M ~3,9 GB; Q2_K_S ~4,0 GB; IQ3_M ~4,7 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q6_K ~7,7 GB. A estas cifras hay que anadir overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M o Q6_K, una RTX 4090 (24 GB) o RTX 4080 (16 GB) ofrecen margen amplio; para cuantizaciones IQ2/IQ3, GPUs de 6-8 GB como RTX 3060 o RTX 4060 son suficientes. En entornos de servidor, A100 o H100 para mayor throughput y contexto.
- Cabe en GPU consumer: si, en todas las cuantizaciones listadas, con margen creciente segun VRAM disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM y SGLang (compatibilidad declarada en etiquetas), y servidores compatibles con endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-v2 (este, GGUF) | 9,2B | no disponible | Apache 2.0 | GGUF i1 y estatico | Ajuste ORPO/GRPO/RLVR, agent + tool-use |
| Qwen2.5-Coder-7B | 7,6B | 32K (segun version) | Apache 2.0 | safetensors, GGUF | Referencia en codigo, sin modo adaptativo |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos) | 128K | Licencia propia | safetensors, GGUF | MoE, mayor contexto |
| Codestral-22B | 22B | 32K | Licencia no comercial (Mistral) | safetensors, GGUF | Mayor tamano, licencia restrictiva |

Nota: los datos de los modelos comparables son orientativos y pueden variar segun la version; no se dispone de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas (incluido el espanol) puede degradarse.
- Riesgo de alucinacion: como todo modelo de lenguaje de ~9B, puede generar codigo o afirmaciones incorrectas; se recomienda verificacion en entornos de produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a en y zh.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: las cuantizaciones de baja precision (IQ2_M, Q2_K_S, IQ3_XXS) tienen perdida de calidad notable segun las notas del cuantizador; para produccion se recomienda Q4_K_M o superior. La mencion de "vision model" en la model card no esta confirmada con archivos mmproj en este repositorio, por lo que no debe asumirse soporte multimodal sin verificar el repositorio estatico. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion minima y ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-9B-v2-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Quants estaticos: https://huggingface.co/mradermacher/IteraCoder-9B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#IteraCoder-9B-v2-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
