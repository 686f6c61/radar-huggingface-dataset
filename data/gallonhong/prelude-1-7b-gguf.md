# GallonHong/Prelude-1.7B-GGUF

## Resumen

Prelude 1.7B es un modelo de conversación en chino desarrollado por el proyecto independiente opensi-ink (publicado en Hugging Face bajo la cuenta GallonHong). Se construye a partir de `Qwen/Qwen3-1.7B-Base` mediante un proceso de preentrenamiento continuado (CPT) sobre corpus literario chino y un ajuste fino supervisado (SFT) centrado en transcripciones de pódcast reales. El objetivo declarado del autor es alejarse del tono de "atención al cliente artificial" típico de los modelos instruidos y conseguir una cadencia conversacional más humana, con capacidad de mantener posiciones propias y respetar los límites del usuario.

El modelo tiene 1.720.574.976 parámetros (aproximadamente 1,72B) y se distribuye en formato GGUF con cuantización Q8_0, pensado para ejecutarse localmente con llama.cpp en equipos de un solo nodo, con una longitud de contexto de 8192 tokens. Incluye además una integración nativa de un protocolo ligero de memoria local denominado Micro-Wiki, basado en cuatro ficheros Markdown editables y cuatro herramientas JSON (`wiki_read`, `wiki_search`, `wiki_append`, `get_now`).

La relevancia actual del modelo es doble: por un lado, explora hasta dónde puede llegar un modelo de 1,7B en naturalidad conversacional en chino; por otro, documenta con detalle de ingeniería problemas prácticos de los modelos pequeños, como la degeneración de los embeddings de tokens especiales en el modelo base y el sesgo de copia de parámetros en llamadas a herramientas con índices de memoria no vacíos. El repositorio publica tres checkpoints de desarrollo (v0.1, v0.5 y v1) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (según model card, para ejecución local con llama.cpp) |
| Tipos de cuantizacion | Q8_0 (único publicado en el repo); formato MLX disponible por la librería declarada |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors (repo base/MLX) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only denso de 1,72B parámetros, y se entrena con actualización completa de parámetros (full-parameter) sobre Apple Silicon usando MLX, con cálculo en BF16 y pesos maestros en FP32. El entrenamiento se divide en dos fases. La primera es un CPT v2 sobre aproximadamente 27,18 millones de tokens de literatura china, ensayos y corpus generales, destinado a afinar el registro y el ritmo del chino antes de la fase instructiva. La segunda es un SFT de un epoch completo (288 pasos para v1) con batch efectivo 16 (micro-batch 2, acumulación de gradiente 8) y longitud máxima de secuencia de 4096 tokens.

La receta de datos de SFT de v1 suma 2296 muestras empaquetadas y 121 189 tokens objetivo supervisados, distribuidos en cinco bloques: diálogo de pódcast real (58,7%), muestras de herramientas y límites de Micro-Wiki (15,0%), charla corta cotidiana y contra-servilismo (11,8%), reescritura bilingüe, programación básica y pulido de textos (11,0%), e identidad de Prelude y fidelidad al contexto (3,5%). El autor documenta una innovación técnica concreta: en el modelo base los embeddings de los tokens especiales (`<|im_start|>`, `<|im_end|>`, etiquetas think y etiquetas tool_call/tool_response) presentan distancia L2 nula entre sí, por lo que se separaron en un grupo de parámetros con optimizador AdamW propio (sin weight decay, `special_token_lr` de 3e-4 a 3e-5) frente al cuerpo del modelo (AdamW con `lr` de 1,5e-5 a 1,5e-6, `weight_decay` 0,1, `grad_clip` 1,0). Tras un epoch, la distancia L2 entre las parejas de tokens de apertura y cierre se estabiliza en 0,36-0,40. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en chino con control de longitud: respuestas cotidianas breves (mediana de 32-34 caracteres en el conjunto de regresión de 13 preguntas) y expansión natural en temas humanísticos o emocionales.
- Conversación multi-turno con memoria de contexto y fidelidad a la información previa; el modelo declara explícitamente cuándo carece de contexto en lugar de inventarlo.
- Uso de herramientas locales mediante tool calling en formato Qwen3: `wiki_read`, `wiki_search`, `wiki_append` y `get_now`, con llamadas JSON planas y respuestas envueltas en etiquetas tool_response.
- Memoria persistente entre sesiones a través de cuatro ficheros Markdown locales (perfil, personas, línea temporal, temas), con índice de memoria inyectado en el system prompt (máximo 250 caracteres).
- Conciencia temporal local: consulta de fecha, hora y día de la semana del dispositivo.
- Cambio entre registro conversacional y tareas estructuradas: generación de código Python de una línea, traducción y reescritura bilingüe chino-inglés, y pulido de textos breves.
- Gestión de límites y contra-servilismo: mantiene posiciones ante presión del usuario y distingue entre desahogo emocional no decidido y petición explícita de redacción.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido más allá de las etiquetas think heredadas del tokenizador de Qwen3.

## Casos de uso

- Asistente conversacional local en chino: el modelo puede desplegarse con llama.cpp en un portátil o mini-PC y sostener conversaciones multi-turno de hasta 8192 tokens de contexto, con un registro más natural que el de un modelo instruido genérico del mismo tamaño.
- Compañero de escritura y reescritura: dado su entrenamiento en corpus literario y su bloque de datos de reescritura bilingüe (11,0% del SFT), resulta adecuado para pulir textos breves, redactar mensajes delicados (por ejemplo, una despedida profesional) y alternar entre chino e inglés en un mismo hilo.
- Memoria personal persistente sin base de datos vectorial: con Micro-Wiki, el modelo puede recordar preferencias y relaciones entre sesiones escribiendo en ficheros Markdown locales que el usuario inspecciona y edita con cualquier editor de texto; encaja en asistentes de escritorio que priorizan transparencia y control de datos.
- Atención al cliente de nicho en chino: para dominios donde se busca un tono sobrio y no adulador, el modelo puede gestionar conversaciones multi-turno con contexto largo y derivar a un humano cuando detecta falta de información, gracias a su comportamiento de reconocimiento explícito de contexto ausente.
- Prototipado de agentes con tool calling en entornos con recursos limitados: los cuatro tools JSON y la activación condicional de la gramática GBNF en llama.cpp permiten construir flujos de lectura-escritura-verificación (write-then-read) sin infraestructura adicional.
- Investigación sobre estilos conversacionales: el repositorio publica tres checkpoints con proporciones de pódcast controladas (26,7%, 38,7% y 58,7%), lo que permite estudiar de forma reproducible el efecto de la mezcla de datos sobre la longitud de respuesta y la fidelidad al contexto.
- Generación de código auxiliar y automatizaciones simples: el modelo puede producir fragmentos de Python de una línea o pequeñas utilidades dentro de un pipeline, aunque no está orientado a tareas de ingeniería complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de entrenamiento (proporción de tokens por bloque de datos, número de pasos, longitud mediana de respuesta en un conjunto de regresión de 13 preguntas) y análisis cualitativos de los checkpoints, sin tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0, los 1,72B parámetros ocupan aproximadamente 1,8-2,0 GB de pesos; sumando caché KV para 8192 tokens de contexto, el consumo se sitúa en torno a 3-4 GB, dependiendo de la implementación y del tamaño de batch.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM puede ejecutar el modelo con holgura; una RTX 3060 de 12 GB, RTX 4060 Ti o RTX 4090 lo ejecutan sin problemas. En entornos de servidor, una A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo, salvo por concurrencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna con 6 GB o más; también en Apple Silicon mediante MLX, que es el framework de entrenamiento declarado.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y de gramáticas GBNF para las herramientas), Ollama, y MLX en macOS. No se documenta soporte explícito para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles de forma numérica; el autor solo indica que el modelo "se ejecuta con fluidez" en un solo equipo con llama.cpp y contexto de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Prelude 1.7B (v1) | 1,72B | 8192 | zh, en | Apache 2.0 | SFT sobre pódcast chinos; tool calling Micro-Wiki nativo |
| Qwen3-1.7B-Base | 1,72B | no disponible en la informacion | multilingüe (familia Qwen3) | Apache 2.0 | Modelo base; sin ajuste conversacional ni herramientas |
| Qwen3-1.7B (instruido) | 1,72B | no disponible en la informacion | multilingüe | Apache 2.0 | Alternativa instruida de propósito general; no especializada en registro conversacional chino |
| Modelos de ~1-2B de la familia Llama o Gemma | ~1-2B | variable | multilingüe | licencias propias | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible: el autor no publica benchmarks frente a Qwen3-1.7B instruido ni frente a otros modelos del mismo tamaño.

## Limitaciones y advertencias

- El modelo está especializado en chino; el inglés se limita a tareas de traducción y reescritura puntual, sin garantías de calidad conversacional general.
- El contexto máximo documentado es de 8192 tokens, inferior al de modelos actuales de su categoría; conversaciones muy largas requerirán truncado o resumen externo.
- Riesgo de alucinación inherente a un modelo de 1,7B: aunque se entrena para admitir falta de contexto, puede generar información incorrecta en dominios factuales o especializados.
- El contra-servilismo y la toma de posiciones son comportamientos entrenados, no garantías; en producción conviene evaluar el comportamiento ante prompts adversariales.
- La integración Micro-Wiki escribe en ficheros Markdown locales: requiere control de acceso y copias de seguridad, y el modelo puede realizar escrituras no deseadas si el prompt induce una llamada a herramienta.
- El repositorio incluye tres checkpoints de desarrollo (v0.1, v0.5, v1); solo v1 se recomienda como versión principal, y no se documenta un proceso de evaluación independiente.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte ni compromisos de mantenimiento.
- No se documentan evaluaciones de sesgo; al entrenarse sobre pódcast y literatura chinos, puede reflejar sesgos culturales y de registro de esas fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GallonHong/Prelude-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Preprint técnico (Zenodo): https://zenodo.org/records/24496498
- Pesos GGUF v0.1: https://huggingface.co/GallonHong/Prelude-1.7B-GGUF/blob/main/Prelude-v0.1-1.7B-Q8_0.gguf
- Pesos GGUF v0.5: https://huggingface.co/GallonHong/Prelude-1.7B-GGUF/blob/main/Prelude-v0.5-1.7B-Q8_0.gguf
- Pesos GGUF v1: https://huggingface.co/GallonHong/Prelude-1.7B-GGUF/blob/main/Prelude-v1-1.7B-Q8_0.gguf
- Sumas de verificación: https://huggingface.co/GallonHong/Prelude-1.7B-GGUF/blob/main/SHA256SUMS
