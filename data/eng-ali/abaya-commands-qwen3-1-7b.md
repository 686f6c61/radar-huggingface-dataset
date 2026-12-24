# Eng-Ali/abaya-commands-qwen3-1.7b

## Resumen

`abaya-commands-qwen3-1.7b` es un ajuste fino (LoRA fusionado) del modelo base Qwen/Qwen3-1.7B, desarrollado por Eng-Ali (proyecto conjunto con el usuario 2716omar en la organizacion AlmarCode). Su tarea es convertir mensajes de clientas de una tienda de abayas escritos en dialecto arabe (principalmente yemeni y del Golfo) en una lista de comandos JSON que una aplicacion de comercio electronico puede ejecutar directamente.

El modelo resuelve un problema de interfaz: transformar lenguaje natural coloquial en acciones estructuradas (`search`, `ask_policy`, `set_theme`, `open_page`, etc.) con campos tipados como color, talla y precio maximo. Se entrena sobre el dataset propio `Eng-Ali/abaya-commands` (3875 frases de entrenamiento) mediante LoRA con r=16 y alpha=32, entrenando solo 6,4 millones de parametros de los 1,73 mil millones totales (0,37 %). El entrenamiento completo se realizo en una Tesla T4 de Google Colab en unos 11 minutos.

Es relevante como ejemplo de ajuste fino muy economico y de bajo coste computacional para una tarea vertical concreta (function calling en arabe dialectal), con metricas publicadas antes y despues del ajuste y con el cuaderno de entrenamiento reproducible disponible publicamente. El modelo tiene 1,7 mil millones de parametros y esta pensado para ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con LoRA fusionado |
| Parametros totales | 1,73 mil millones (base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card usa float16) |
| Idiomas soportados | arabe (dialectos yemeni y del Golfo principalmente); ingles insuficiente segun el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,73 mil millones de parametros, y se ajusta mediante LoRA con r=16, alpha=32 y dropout de 0,05, fusionando despues los pesos adaptadores con el modelo base. Se entrenaron 6,4 millones de parametros (0,37 % del total) durante 3 epocas (729 pasos) con tamano de lote 16 y tasa de aprendizaje 2e-4 sobre 3875 frases del dataset `Eng-Ali/abaya-commands`.

La perdida de entrenamiento baja de 0,0218 en la epoca 1 a 0,0014 en la epoca 3, y la de validacion de 0,0675 a 0,0315. El autor indica que la mayor parte de los datos de entrenamiento y de prueba se genero a partir de plantillas, por lo que las cifras de validacion son optimistas. La model card menciona el uso de etiquetas think desactivadas (`enable_thinking=False`) en la generacion, lo que sugiere que el modelo base Qwen3 soporta modo de razonamiento, aunque el ajuste se orienta a salida JSON directa.

## Capacidades

- Conversion de texto en arabe dialectal a listas JSON de comandos ejecutables por una aplicacion de tienda de abayas.
- Generacion de acciones como `search` (con campos color, talla, precio maximo), `ask_policy` (temas como devoluciones o pago), `set_theme` y `open_page`.
- Soporte de function calling / text-to-json en un dominio cerrado y con esquema de comandos definido.
- Comprension de mensajes multi-accion: una misma frase puede producir varias entradas en la lista JSON (por ejemplo, cambiar el tema y abrir una pagina).
- Manejo de dialectos arabes yemeni y del Golfo; el ingles no esta cubierto de forma suficiente segun el autor.
- No se documentan capacidades de vision, audio, agentes multi-paso ni razonamiento general fuera del dominio de la tienda.

## Casos de uso

- Asistente de busqueda en tienda de abayas: el modelo traduce peticiones coloquiales como "quiero una abaya azul marino talla 56 que no pase de 450" en un comando `search` con filtros de color, talla y precio maximo, listo para consultar el catalogo.
- Gestion de politicas de devolucion y pago: convierte preguntas como "como devuelvo la abaya" en `ask_policy` con el tema correspondiente, permitiendo respuestas automatizadas sin NLP adicional.
- Control de interfaz por voz o texto: comandos como cambiar el tema claro/oscuro o abrir la pagina de favoritos se traducen en acciones `set_theme` y `open_page` ejecutables por el frontend.
- Integracion en pipelines de comercio electronico: al emitir JSON validado, el modelo se puede encadenar con validadores de esquema y ejecutores de acciones, con confirmacion obligatoria antes de operaciones destructivas o de compra.
- Atencion al cliente en arabe dialectal: el modelo puede clasificar y estructurar las peticiones iniciales de clientas antes de derivarlas a un agente humano o a un flujo automatizado.
- Prototipado de asistentes conversacionales en arabe: por su tamano (1,7B) y licencia Apache 2.0, sirve como base para experimentar con function calling en dialectos arabes en entornos con recursos limitados.
- Evaluacion de tecnicas de ajuste fino: el cuaderno de entrenamiento reproducible y las metricas antes/despues lo convierten en referencia para comparar estrategias de LoRA en tareas de extraccion estructurada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 178 frases de prueba no vistas durante el entrenamiento:

| Metrica | Significado | Antes del ajuste | Despues del ajuste |
|---|---|---|---|
| `json_valid` | JSON de salida valido | 0,994 | 1,000 |
| `action_acc` | Acciones correctas | 0,444 | 0,680 |
| `exact_match` | Acciones y todos los campos correctos | 0,208 | 0,624 |
| `field_f1` | F1 de campos | 0,193 | 0,676 |

Sobre 416 frases de validacion, `exact_match` sube de 0,310 a 0,887, aunque el autor advierte que esta cifra es optimista porque las frases de validacion comparten plantillas con las de entrenamiento. La comparacion con el modelo base se realizo dando a este ultimo instrucciones largas con todos los comandos y ejemplos, mientras que el modelo ajustado solo necesita una frase de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: alrededor de 3,5 GB de pesos (1,73B parametros a 2 bytes), mas overhead de activaciones; el repositorio ocupa 3,5 GB.
- Cabe en GPU de consumo como RTX 3090, RTX 4090 o incluso RTX 3060 de 12 GB en float16; en cuantizacion de 8 o 4 bits cabria en GPUs de 6-8 GB, aunque el autor no publica cuantizaciones especificas.
- GPU recomendadas para entrenamiento: el autor uso una Tesla T4 (Google Colab) durante unos 11 minutos; para inferencia cualquier GPU con al menos 4-6 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abaya-commands-qwen3-1.7b | 1,73B | no disponible | Text-to-JSON en arabe dialectal para e-commerce | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,73B | no disponible | Generacion de texto general y function calling | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de function calling en arabe de mayor tamano (p. ej. variantes de Qwen o Llama ajustadas) | no disponible | no disponible | Generacion y tool calling multilingue | variable | no disponible |

La comparativa directa con el modelo base es la mas relevante: el ajuste mejora `exact_match` de 0,208 a 0,624 en la tarea especifica, a cambio de especializarse en un dominio cerrado y perder generalidad. No se dispone de datos publicados de otros modelos comparables en esta tarea concreta.

## Limitaciones y advertencias

- Los datos de entrenamiento y de prueba son en su mayoria generados a partir de plantillas; el rendimiento sobre mensajes reales de clientas puede diferir.
- El modelo cubre principalmente los dialectos yemeni y del Golfo; el ingles no esta suficientemente entrenado y puede producir campos incorrectos (por ejemplo, devolver "beige" en lugar de "بيج").
- Puede generar JSON valido con una accion equivocada; el autor recomienda validar el comando en la aplicacion y pedir confirmacion antes de eliminar o comprar.
- Errores documentados en 67 de 178 frases de prueba, especialmente en peticiones indirectas (por ejemplo, "tengo 500, que me dais" se clasifica como consulta de pago en lugar de busqueda con precio maximo).
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir la del modelo base sin verificarla.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 conviene revisar tambien las condiciones del modelo base.
- El modelo esta especializado exclusivamente en la tarea de comandos de tienda de abayas; no es adecuado para generacion de texto general ni para razonamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/abaya-commands-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Eng-Ali/abaya-commands
- Cuaderno de entrenamiento: https://huggingface.co/datasets/Eng-Ali/abaya-commands/blob/main/train_abaya_commands.ipynb
- Demo en Spaces: https://huggingface.co/spaces/Eng-Ali/abaya-commands
- Version en la organizacion AlmarCode: https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Perfiles de los autores: https://huggingface.co/Eng-Ali y https://huggingface.co/2716omar
