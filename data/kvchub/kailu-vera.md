# KvcHub/KaiLu-Vera

## Resumen

KaiLu-Vera es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por KvcHub, publicado en Hugging Face bajo una licencia propia denominada `kailu-vera-license`. Con 174,7 millones de parametros totales, se posiciona en la categoria de small language models (SLM), pensado para despliegues con recursos limitados y para tareas conversacionales con soporte de tool calling. Emplea la arquitectura `lfm2_moe` y se distribuye tanto en formato safetensors como en GGUF, lo que facilita su ejecucion en entornos de inferencia local mediante herramientas como llama.cpp.

El modelo esta entrenado exclusivamente para ingles y su pipeline declarado es `text-generation`. Su conjunto de datos de entrenamiento combina corpus generales de alta calidad (FineWeb-Edu, SmolLM-Corpus), datos matematicos (FineMath), conversacionales (SmolTalk) y varios datasets especializados en function calling (Glaive, Hermes, xLAM) y generacion de codigo (CodeFeedback, Magicoder, self-oss-instruct). Esta composicion sugiere un enfoque deliberado hacia asistentes conversacionales capaces de invocar herramientas y resolver problemas de codigo.

La relevancia actual del modelo radica en su reducido tamano (0,6 GB de repositorio) combinado con capacidades de razonamiento multi-paso y tool calling, lo que lo hace atractivo para integraciones en produccion con latencia baja y coste minimo. No obstante, el acceso esta restringido (gated) y requiere aceptar las condiciones de uso en Hugging Face antes de poder descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_moe (mixture of experts) |
| Parametros totales | 174.700.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | kailu-vera-license (licencia propia, acceso gated) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

KaiLu-Vera utiliza una arquitectura de mezcla de expertos (`lfm2_moe`), una variante derivada de la familia LFM2 que combina capas de atencion con capas de mezcla de expertos para reducir el coste computacional por token manteniendo una capacidad de representacion relativamente alta. Con 174,7 millones de parametros totales, el numero de parametros activos por token no se ha especificado en la informacion disponible, aunque en arquitecturas MoE de este tamano suele ser una fraccion del total. No se detalla el numero de expertos ni la estrategia de enrutamiento.

El entrenamiento se ha realizado sobre una mezcla de datasets publicos: `HuggingFaceFW/fineweb-edu` y `HuggingFaceTB/smollm-corpus` para conocimiento general, `HuggingFaceTB/finemath` para matematicas, `HuggingFaceTB/smol-smoltalk` para dialogo, `glaiveai/glaive-function-calling-v2`, `NousResearch/hermes-function-calling-v1` y `Salesforce/xlam-function-calling-60k` para tool calling, y `m-a-p/CodeFeedback-Filtered-Instruction`, `ise-uiuc/Magicoder-OSS-Instruct-75K` y `bigcode/self-oss-instruct-sc2-exec-filter-50k` para codigo. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y resolucion de problemas matematicos, apoyado por el corpus FineMath.
- Generacion y comprension de codigo, con entrenamiento especifico en instrucciones de programacion (Magicoder, CodeFeedback, self-oss-instruct).
- Tool calling y function calling: el modelo ha sido entrenado con tres datasets dedicados (Glaive, Hermes, xLAM), lo que indica soporte para invocar funciones externas y estructurar llamadas.
- Razonamiento multi-paso y uso como agente en pipelines que requieran encadenar herramientas.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni un modo de razonamiento extendido (thinking mode) mas alla de las etiquetas think habituales en modelos conversacionales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles con un coste de inferencia muy bajo gracias a sus 174,7 millones de parametros, adecuado para despliegues en CPU o GPU de gama baja.
- Asistente de codigo en editores: su entrenamiento con Magicoder y CodeFeedback le permite autocompletar y explicar fragmentos de codigo, integrandose en extensiones de IDE con latencia reducida.
- Automatizacion de tareas con tool calling: puede actuar como capa de enrutamiento que decide que funcion externa invocar (APIs, bases de datos) en flujos de agentes, gracias a los datasets de function calling incluidos en el entrenamiento.
- Chatbot embebido en dispositivos: el formato GGUF y el reducido tamano del repositorio (0,6 GB) permiten ejecutarlo en Raspberry Pi, moviles o navegadores mediante llama.cpp o WebLLM.
- Generacion de respuestas en formularios y FAQs: para sistemas que requieren respuestas cortas y estructuradas en ingles, con bajo coste por consulta.
- Prototipado rapido de agentes multi-paso: util en entornos de investigacion donde se necesita un modelo pequeno que soporte encadenamiento de herramientas sin depender de APIs externas.
- Filtrado y clasificacion de texto: su base en FineWeb-Edu y SmolLM-Corpus le permite tareas de etiquetado y resumen en ingles con recursos minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 174,7 millones de parametros, en FP16 requiere aproximadamente 0,35 GB; en cuantizacion de 8 bits, unos 0,18 GB; en 4 bits, alrededor de 0,09 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior ofrece margen de sobra. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama a traves del formato GGUF, y potencialmente vLLM o TGI si la arquitectura `lfm2_moe` esta soportada por dichos motores (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KaiLu-Vera | 174,7 M (MoE) | no disponible | kailu-vera-license (gated) | Hugging Face, acceso restringido |
| SmolLM2-135M | 135 M | 8.192 tokens (segun model card publica) | Apache 2.0 | Hugging Face, acceso abierto |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (segun model card publica) | Apache 2.0 | Hugging Face, acceso abierto |

La comparativa se limita a datos publicos de modelos de tamano similar; no se dispone de resultados de benchmarks de KaiLu-Vera que permitan una comparacion de rendimiento objetiva. Frente a SmolLM2-135M y Qwen2.5-0.5B, KaiLu-Vera destaca por su enfasis en tool calling y codigo, pero pierde en apertura de licencia y en documentacion de contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus web (FineWeb-Edu), es probable que herede sesgos presentes en dichos datos.
- Riesgo de alucinacion: elevado en un modelo de este tamano, especialmente en tareas de conocimiento factual y matematicas complejas.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada, lo que impide garantizar dialogos largos.
- Restricciones de licencia: la licencia `kailu-vera-license` es propia y el acceso esta restringido (gated); es imprescindible revisar los terminos antes de cualquier uso comercial.
- Caveats para produccion: no se han publicado benchmarks ni documentacion de robustez; el numero de descargas (3) y likes (0) indica una adopcion practicamente nula, por lo que no hay validacion de la comunidad.
- La ausencia de datos sobre parametros activos y contexto dificulta el dimensionamiento preciso de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/KvcHub/KaiLu-Vera
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
