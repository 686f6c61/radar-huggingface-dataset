# AlmarCode/abaya-commands-qwen3-1.7b

## Resumen

`abaya-commands-qwen3-1.7b` es un ajuste fino (LoRA fusionado) de Qwen/Qwen3-1.7B desarrollado por AlmarCode que convierte mensajes de clientas de una tienda de abayas, escritos en dialecto arabe, en una lista de comandos JSON que una aplicacion de comercio electronico puede ejecutar. El problema que resuelve es la traduccion de lenguaje natural dialectal y coloquial a acciones estructuradas (busqueda con filtros de color, talla y precio, consulta de politicas, navegacion o cambio de tema), un paso habitualmente fragil cuando se hace con prompts largos sobre un modelo generalista.

El modelo se entrena sobre el dataset `AlmarCode/abaya-commands` (3875 frases de entrenamiento y 416 de validacion, mas 178 frases de test) y utiliza una unica frase de sistema fija, reduciendo la necesidad de instrucciones extensas en tiempo de inferencia. Fue entrenado en Google Colab sobre una Tesla T4 durante unos 11 minutos, con LoRA de r=16, alpha=32 y dropout=0.05 (6.4 millones de parametros entrenados, el 0.37 % del total).

Su relevancia actual es de nicho pero clara: demuestra que un modelo de 1.7 mil millones de parametros, ajustado con un dataset pequeno y bien definido, puede superar a su modelo base en una tarea de function calling muy acotada (exact match de 0.208 a 0.624 en test), con un coste de entrenamiento minimo y capacidad de ejecutarse en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con LoRA fusionado en los pesos base |
| Parametros totales | 1.73 mil millones (segun la model card: 1.73 B; 6.4 M entrenados via LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible explicitamente; se menciona uso en float16 (`dtype=torch.float16`) |
| Idiomas soportados | arabe (dialectos yemeni y del Golfo principalmente; ingles insuficiente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo 3.5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1.73 mil millones de parametros. Sobre el se aplica un ajuste fino supervisado con LoRA r=16, alpha=32 y dropout=0.05, entrenando 6.4 millones de parametros (0.37 % del total). Tras el entrenamiento, los pesos LoRA se fusionan en el modelo base para su distribucion como safetensors con la misma arquitectura original.

El entrenamiento usa 3875 frases del dataset `AlmarCode/abaya-commands`, 3 epocas (729 pasos), batch size 16, learning rate 2e-4 y se ejecuto en una Tesla T4 via Google Colab en unos 11 minutos. La perdida de entrenamiento baja de 0.0218 a 0.0014 y la de validacion de 0.0675 a 0.0315. La mayoria de las frases del dataset estan generadas a partir de plantillas, igual que las de test, tal como advierte el autor. No se menciona RLHF, DPO ni otras tecnicas de alineacion.

Una innovacion practica destacable es el uso de una unica instruccion de sistema fija en arabe, con `enable_thinking=False` en el template de chat: el modelo aprende a producir JSON directamente sin razonamiento intermedio, lo que simplifica la integracion y reduce tokens generados.

## Capacidades

- Generacion de texto estructurado: salida en JSON con una lista de comandos, cada uno con un campo `action` y parametros especificos.
- Function calling dirigido al dominio de tienda de abayas: acciones como `search` (con `color`, `size`, `max_price`), `ask_policy` (temas como `returns`), `set_theme` (valores como `light`), `open_page` (paginas como `favorites`), entre otras definidas en el dataset.
- Comprension de dialectos arabes, principalmente yemeni y del Golfo.
- Soporte de conversaciones multi-turno via `apply_chat_template` con roles system y user (aunque el modelo esta optimizado para una interaccion simple).
- Generacion determinista recomendada (`do_sample=False`) para reducir variabilidad en la salida estructurada.
- No soporta vision, audio ni tool calling generico fuera del esquema de comandos aprendido.
- Capacidad multilingue limitada: ingles no suficientemente entrenado.

## Casos de uso

- Asistente de compra en tienda de abayas online: el modelo recibe la frase dialectal de la clienta y devuelve comandos `search` con filtros de color, talla y precio maximo, que la aplicacion traduce a consultas a la base de datos.
- Atendimiento de politicas de la tienda: frases como "kif arja' al abaya" se convierten en `ask_policy` con el tema `returns`, permitiendo respuestas controladas y auditables sin generacion libre.
- Control de interfaz por voz o texto: comandos `set_theme`, `open_page` o similares permiten a la clienta cambiar el modo nocturno o abrir la lista de favoritos mediante lenguaje natural.
- Automatizacion de atencion al cliente por chat: el modelo sirve como capa de interpretacion en un bot que convierte mensajes ambiguos en acciones verificables antes de ejecutarlas.
- Generacion de datos de entrenamiento para otros modelos del dominio: al tener un esquema JSON claro y un dataset publico asociado, se puede usar como generador o filtro en pipelines de datos sinteticos para comercio electronico en arabe.
- Prototipado de function calling en arabe dialectal: sirve como referencia para evaluar si un ajuste fino pequeno de 1.7 B supera a modelos mayores con prompts largos en tareas de extraccion estructurada.
- Clasificacion y enrutado de intenciones: uso del campo `action` como etiqueta de intent para derivar conversaciones a humanos o a flujos automatizados.
- Despliegue en entornos con hardware limitado: al ocupar poco mas de 3 GB en float16, puede ejecutarse en GPU consumer o incluso CPU con cuantizacion, adecuado para tiendas con requisitos de privacidad o sin acceso a APIs cloud.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 178 frases de test no vistas en entrenamiento:

| Metrica | Significado | Antes del ajuste | Despues del ajuste |
|---|---|---|---|
| `json_valid` | La salida es JSON valido | 0.994 | 1.000 |
| `action_acc` | Accion correcta | 0.444 | 0.680 |
| `exact_match` | Accion y todos los campos correctos | 0.208 | 0.624 |
| `field_f1` | F1 de campos | 0.193 | 0.676 |

Sobre 416 frases de validacion, `exact_match` pasa de 0.310 a 0.887. El autor advierte que este ultimo dato es optimista porque las frases de validacion comparten plantillas con las de entrenamiento. La comparacion "antes" se hizo dando al modelo base instrucciones largas con todos los comandos y ejemplos, para que fuera justa; tras el ajuste basta una sola frase de sistema.

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: alrededor de 3.5 GB de pesos mas overhead de activaciones y cache KV, del orden de 4 a 5 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100). El propio autor entreno en una Tesla T4 de 16 GB.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores con holgura. Con cuantizacion a 8 o 4 bits (no documentada por el autor) cabria en GPUs de 4 GB.
- Opciones de despliegue: transformers (metodo recomendado por el autor con `device_map="auto"`), text-generation-inference (el repo tiene tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF a partir de los safetensors (no distribuidos por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo de 729 pasos en una T4 duro unos 11 minutos; no se publican cifras de inferencia.
- Tamano del repo: 3.5 GB, coherente con pesos en float16 de un modelo de 1.7 B y ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlmarCode/abaya-commands-qwen3-1.7b | 1.73 B | no disponible | Conversion texto arabe dialectal a comandos JSON de tienda | Apache 2.0 | Hugging Face, demo en Spaces |
| Qwen/Qwen3-1.7B (modelo base) | 1.73 B | no disponible | Generacion de texto general y function calling | Apache 2.0 | Hugging Face |
| Modelos de function calling generalistas de ~7 B (p. ej. Qwen3-7B u otros) | ~7 B | no disponible | Function calling generico multilingue | segun modelo | Hugging Face |

Comparativa cualitativa: frente a su modelo base, `abaya-commands-qwen3-1.7b` eleva `exact_match` en test de 0.208 a 0.624 y permite usar una sola frase de sistema en lugar de instrucciones extensas. Frente a modelos generalistas mas grandes, el modelo ajustado es mas ligero (1.7 B, ~3.5 GB en float16), ejecutable en GPU consumer y con un esquema JSON cerrado y especifico del dominio, a cambio de no cubrir tareas fuera del dominio de la tienda de abayas. No hay datos comparativos publicados con modelos alternativos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Sesgo de plantillas: el autor indica que la mayoria de las frases de entrenamiento y de test estan generadas a partir de plantillas, por lo que el rendimiento sobre conversaciones reales de clientas puede diferir.
- Errores en frases indirectas: el modelo falla en 67 de 178 frases de test, muchas de ellas con peticiones indirectas (por ejemplo, "معي 500 بس ايش تعطوني" se clasifica como `ask_policy` de pago en lugar de `search` con precio maximo 500).
- Normalizacion de valores: puede devolver valores en transliteracion latin (por ejemplo `beige`) en lugar del valor esperado en arabe (`بيج`).
- Cobertura dialectal parcial: cubre principalmente arabe yemeni y del Golfo; el ingles no se ha entrenado lo suficiente, como muestra el ejemplo fallido en ingles de la model card.
- Riesgo de JSON valido con accion incorrecta: aunque `json_valid` sea 1.000 en test, `action_acc` es 0.680, de modo que la aplicacion debe validar el comando antes de ejecutarlo.
- Requiere confirmacion humana en acciones sensibles: el autor recomienda pedir confirmacion antes de borrar o comprar.
- Instruccion de sistema fija: el rendimiento depende de usar literalmente la frase de sistema con la que se entreno; cambiarla puede degradar la precision.
- Sin datos de contexto, cuantizacion ni benchmarks generales publicados, lo que limita la evaluacion comparativa fuera del dominio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el usuario debe cumplir las condiciones de la licencia del modelo base Qwen3-1.7B.
- No hay informacion sobre sesgos demograficos o linguisticos mas alla de la cobertura dialectal mencionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Dataset: https://huggingface.co/datasets/AlmarCode/abaya-commands
- Notebook de entrenamiento: https://huggingface.co/datasets/AlmarCode/abaya-commands/blob/main/train_abaya_commands.ipynb
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/2716omar/abaya-commands
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Perfil del coautor Omar AbdulFattah: https://huggingface.co/2716omar
- Perfil del coautor Ali Mutahar: https://huggingface.co/Eng-Ali
