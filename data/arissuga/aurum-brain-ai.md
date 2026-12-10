# arissuga/aurum-brain-ai

## Resumen

Aurum Brain AI es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario arissuga en Hugging Face. El modelo se presenta como un agente de IA en bahasa indonesio orientado a la ejecucion de tareas por pasos: programacion, resolucion de problemas y asistencia en tareas cotidianas. Segun la model card, el modelo fue entrenado originalmente para analisis de trading de oro (XAU/USD), pero esa parte se elimino por completo y el modelo se redirigio hacia un comportamiento de agente.

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros (segun los pesos en safetensors). El ajuste se realizo mediante LoRA con r=16 y alpha=32 sobre el modelo base, y el resultado se publica en formato safetensors. El modelo esta declarado como nativo en bahasa indonesio y su pipeline es text-generation.

La relevancia de este modelo es limitada: se trata de un fine-tune pequeno con 26 descargas y 0 likes, sin licencia declarada, sin benchmarks publicados y con una model card muy escueta. Su interes practico radica en ser un ejemplo de adaptacion de un modelo pequeno a un idioma concreto (indonesio) y a un comportamiento de agente, no en competir con modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se indican GGUF ni otras cuantizaciones) |
| Idiomas soportados | indonesio (id), declarado como nativo |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El fine-tune se realizo con LoRA de rango 16 y alpha 32, segun la model card. No se especifica si el adaptador LoRA se fusiono con los pesos base ni si se publican los pesos del adaptador por separado; el repositorio contiene pesos en safetensors con el numero de parametros del modelo base, lo que sugiere una fusion del adaptador.

El entrenamiento se llevo a cabo, segun la model card, en Google Colab con datos orientados a agente en una sola pasada. El dataset se describe como conversaciones en bahasa indonesio mas ejemplos de comportamiento de agente. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF, DPO o alguna etapa de alineamiento adicional. Tampoco se detalla ninguna innovacion tecnica en decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional en bahasa indonesio.
- Comportamiento de agente: planificacion de tareas, ejecucion por pasos, uso de herramientas disponibles y reporte de progreso (segun la model card).
- Generacion de codigo en Python, JavaScript, Rust, Go y SQL, segun el autor.
- Desarrollo web: HTML, CSS, React y Next.js, segun el autor.
- Resolucion de problemas y depuracion (debugging).
- Soporte de tool calling / function calling: no confirmado de forma explicita; la model card menciona "memakai tools yang tersedia" (usar las herramientas disponibles) como parte del comportamiento de agente, pero no detalla el mecanismo.
- Capacidades multilingues: limitadas al indonesio declarado; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion en indonesio: el modelo puede generar fragmentos de codigo en Python, JavaScript o SQL a partir de instrucciones en bahasa indonesio, aprovechando el ajuste sobre Qwen2.5-1.5B-Instruct y el entrenamiento con ejemplos de codigo.
- Automatizacion de tareas por pasos: dado su enfoque de agente, puede descomponer una tarea (por ejemplo, limpiar un CSV) en pasos y reportar el progreso, adecuado para prototipos de agentes ligeros.
- Atencion al cliente en indonesio: al ser nativo en ese idioma, puede gestionar conversaciones multi-turno basicas en un chatbot de soporte, aunque con la limitacion de un modelo de 1.5B parametros.
- Generacion de scripts de utilidades: la model card cita como ejemplo la creacion de un script Python para ordenar archivos CSV, un caso realista para un modelo pequeno.
- Educacion y asistencia en aprendizaje: puede explicar conceptos de programacion y resolver dudas en indonesio, con bajo coste de inferencia.
- Prototipado rapido de agentes con tool calling: sirve como base para experimentar con flujos de agente en entornos con recursos limitados, dado su tamano reducido.
- Desarrollo web asistido: generacion de componentes HTML/CSS/React para proyectos pequenos, segun las capacidades declaradas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, unos 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); para cuantizaciones de 4-8 bits, GPUs con 4 GB o incluso CPU.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers con PyTorch (formato safetensors), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF (no se proporciona GGUF en el repositorio). Tambien es posible usar la HF Inference API, como muestra la model card.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aurum Brain AI | 1.543.714.304 | no disponible | no disponible | Hugging Face (26 descargas) |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (segun el modelo base) | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B (base) | 1.543.714.304 | 32.768 tokens (segun el modelo base) | Apache 2.0 (segun el modelo base) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700.000.000 aprox. | 8.192 tokens (segun el modelo) | Apache 2.0 (segun el modelo) | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento comparativo para Aurum Brain AI. La principal diferencia frente a Qwen2.5-1.5B-Instruct es el ajuste al indonesio y el comportamiento de agente, a costa de una licencia no declarada y una ausencia total de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del modelo base, agravados por un dataset de ajuste pequeno y no descrito.
- Riesgo de alucinacion: alto en un modelo de 1.5B parametros, especialmente en tareas de codigo y agentes donde el modelo puede inventar APIs o pasos inexistentes.
- Limitaciones de contexto o idioma: el modelo esta declarado como nativo en indonesio; no se documenta soporte fiable de otros idiomas. La longitud de contexto no se especifica para este fine-tune.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. El modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el autor no declara la licencia del fine-tune.
- Caveats para produccion: el modelo tiene 26 descargas y 0 likes, sin benchmarks ni evaluacion independiente; el entrenamiento se realizo en una sola pasada en Google Colab, lo que sugiere un ajuste limitado. El repositorio ocupa 222,3 GB, un tamano desproporcionado para 1.5B parametros, lo que puede indicar artefactos de entrenamiento u otros ficheros no documentados. No se recomienda su uso en produccion sin una evaluacion previa.
- El modelo fue redirigido desde un fine-tune de trading de oro; aunque el autor afirma que esa parte se elimino, no hay verificacion independiente de que no queden sesgos residuales de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/arissuga/aurum-brain-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
