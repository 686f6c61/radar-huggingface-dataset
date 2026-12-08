# kjarni-ai/Qwen2.5-0.5B-Instruct

## Resumen

Qwen2.5-0.5B-Instruct es el modelo de chat mas pequeno de la familia Qwen 2.5, desarrollado por el equipo Qwen de Alibaba y publicado en septiembre de 2024 bajo licencia Apache 2.0. Con aproximadamente 494 millones de parametros, esta disenado para inferencia rapida en CPU y para tareas de respuesta corta, clasificacion y generacion de salida estructurada, mas que para razonamiento largo. El repositorio analizado, kjarni-ai/Qwen2.5-0.5B-Instruct, es un espejo sin modificaciones de los pesos originales de Qwen, alojado para su uso con la libreria nativa Kjarni.

La relevancia de esta ficha radica en que el autor (kjarni-ai) no altera el modelo: todos los ficheros son identicos byte a byte a los de Qwen/Qwen2.5-0.5B-Instruct en la revision 7ae557604adf67be50417f59c2c2f167def9a775, salvo el README y un fichero GGUF de 4 bits (q4_k_m) procedente del repositorio oficial GGUF de Qwen. Por tanto, las capacidades, limitaciones y benchmarks del modelo son los del original de Qwen.

El interes practico esta en el empaquetado: Kjarni ofrece una unica libreria nativa (sin runtime de Python, servidor ni servicio en la nube) con bindings para Python, Rust, C#, C++23 y Go, ademas de CLI. Esto lo hace atractivo para despliegues embebidos, herramientas de linea de comandos y aplicaciones de escritorio donde no se quiere arrastrar un stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | pesos completos en safetensors; GGUF q4_k_m incluido |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (la model card de Qwen indica mas de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con unos 494 millones de parametros y ventana de contexto de 32.768 tokens. La model card de este repositorio no aporta detalles propios sobre el entrenamiento: remite explicitamente a la model card original de Qwen para datos de entrenamiento, benchmarks y uso previsto. Por tanto, la composicion del dataset, el numero de tokens de entrenamiento y las etapas de alineacion (SFT, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La unica innovacion destacable de este repositorio es de empaquetado, no de modelado: la integracion con Kjarni como libreria nativa con FFI, que permite cargar los pesos safetensors o el GGUF de 4 bits y ejecutar inferencia en CPU o GPU (mediante `--gpu` o `device="gpu"`) sin dependencia de Python. El autor declara compatibilidad con endpoints y que no hay cambios en los pesos respecto al original.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en formato chat.
- Generacion de salida estructurada, en particular JSON, segun la model card.
- Clasificacion de texto y tareas de respuesta corta, que es el uso recomendado por el autor.
- Capacidades multilingues en los 13 idiomas declarados en los tags, con soporte mas amplio (mas de 29 idiomas) segun la model card de Qwen.
- Inferencia local en CPU o GPU mediante la libreria Kjarni, con CLI y bindings en Python, Rust, C#, C++23 y Go.
- Soporte de cuantizacion a 4 bits (GGUF q4_k_m) para reducir memoria y acelerar la generacion en CPU.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de textos en local: el modelo puede etiquetar tickets, correos o resenas en una aplicacion de escritorio o CLI sin servidor, aprovechando su tamano reducido y su rapidez en CPU.
- Generacion de JSON estructurado: util para extraer campos de texto libre en pipelines ligeros donde se necesita una salida parseable y el esquema es sencillo.
- Asistente embebido en herramientas de linea de comandos: la CLI de Kjarni permite consultas puntuales ("en una frase, que es una tabla hash") sin levantar un servicio.
- Respuestas cortas en aplicaciones de escritorio: integracion mediante bindings nativos (C#, C++, Go, Rust) para funciones de ayuda contextual o resumen de una o dos frases.
- Prototipado y pruebas de integracion: al ser un espejo exacto de Qwen2.5-0.5B-Instruct, sirve para validar pipelines de inferencia antes de escalar a modelos mayores de la misma familia.
- Traduccion y generacion multilingue de frases cortas: con soporte declarado para 13 idiomas, adecuado para tareas de transformacion de texto breve, no para documentos largos.
- Entornos con recursos limitados: despliegue en maquinas sin GPU usando el GGUF de 4 bits, donde un modelo mayor no cabria o seria demasiado lento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la model card original de Qwen para los datos de evaluacion, y no se incluyen cifras propias.

## Requisitos de hardware

- Pesos completos en safetensors: aproximadamente 1 GB en disco; en FP16 la VRAM estimada ronda 1-1,5 GB, con margen para el contexto.
- GGUF q4_k_m: una fraccion del tamano anterior (del orden de 300-400 MB), apto para CPU y para GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) sobra para este modelo; tambien es viable en A100 o H100, aunque desaprovecha su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM; tambien funciona solo en CPU.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++23, Go) con soporte de CPU y GPU; los pesos safetensors y GGUF son compatibles con otros runners habituales, aunque la informacion proporcionada solo documenta Kjarni.
- Latencia y throughput: no se proporcionan cifras concretas; el autor indica que es "rapido en cualquier CPU" y que el GGUF de 4 bits genera mas rapido en CPU, sin datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este repositorio) | 494 M | 32.768 | Apache 2.0 | Hugging Face, via Kjarni |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 494 M | 32.768 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos pequenos de chat (por ejemplo, de la familia Llama o Gemma) | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparativa se limita a lo que la informacion proporcionada permite afirmar. El repositorio es funcionalmente identico al original de Qwen; la diferencia esta en el empaquetado y en el runtime (Kjarni frente a transformers/vLLM/llama.cpp). No se dispone de datos de rendimiento comparado con alternativas.

## Limitaciones y advertencias

- Modelo de 0,5 B de parametros: el propio autor lo describe como adecuado para respuestas cortas, clasificacion y salida estructurada, no para razonamiento largo; la calidad en tareas complejas sera limitada.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en preguntas factuales o contextos largos.
- Ventana de contexto de 32.768 tokens declarada, pero la calidad en contextos muy largos con un modelo de este tamano no esta respaldada por benchmarks en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion proporcionada; deben asumirse los del modelo base de Qwen.
- Licencia Apache 2.0, que permite uso comercial; el autor aclara que Kjarni y este alojamiento no estan afiliados ni respaldados por Alibaba ni por el equipo Qwen.
- El repositorio no modifica los pesos, pero sustituye la model card original por un README propio; para detalles de entrenamiento y uso previsto hay que consultar la model card de Qwen.
- Dependencia del runtime Kjarni para el flujo documentado; el soporte de otros runners no se detalla en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-0.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
