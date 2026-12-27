# Eng-Ali/abaya-commands-qwen3-1.7b

## Resumen

abaya-commands-qwen3-1.7b es un ajuste fino (LoRA fusionado) de Qwen/Qwen3-1.7B desarrollado por Eng-Ali (en el marco de un proyecto conjunto con la organizacion AlmarCode) para convertir mensajes de clientas de una tienda de abayas, escritos en dialecto arabe, en una lista de comandos JSON que ejecuta la aplicacion del comercio. El problema que resuelve es acotado pero muy concreto: mapear lenguaje natural coloquial a llamadas estructuradas tipo function calling sin necesidad de un prompt largo con el catalogo completo de acciones.

El modelo parte de un transformer denso de 1,73 mil millones de parametros (Qwen3-1.7B) y se ha entrenado con 3.875 frases generadas para la tarea, en 3 epocas (729 pasos) sobre una Tesla T4 en Google Colab en unos 11 minutos. La relevancia practica esta en que demuestra un patron replicable de bajo coste: un modelo pequeno, con licencia Apache 2.0 y una ventana de contexto heredada de Qwen3, suficiente para inferencia en GPU de consumo y despliegue en endpoints compatibles con text-generation-inference.

El modelo se publica con licencia Apache 2.0, solo soporte declarado de arabe (`ar`), y un dataset propio de evaluacion (`Eng-Ali/abaya-commands`) con 178 frases de test fuera de entrenamiento sobre el que reporta `exact_match` de 0,624 y `action_acc` de 0,680.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3-1.7B) con ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 1,73 mil millones (modelo base Qwen/Qwen3-1.7B); 6,4 millones entrenados via LoRA (0,37 %) antes de la fusion |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen/Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; la cuantizacion depende de la herramienta de despliegue) |
| Idiomas soportados | Arabe (`ar`), con sesgo hacia dialectos yemeni y del Golfo; soporte de ingles no entrenado suficientemente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer causal denso. Sobre el se aplico un ajuste fino supervisado con LoRA (`r=16`, `alpha=32`, `dropout=0.05`) que entreno 6,4 millones de parametros de los 1,73 mil millones totales; posteriormente los adaptadores se fusionaron con el modelo base, de modo que el repositorio distribuido contiene un checkpoint estandar cargable con `AutoModelForCausalLM`. El entrenamiento uso 3.875 frases, batch de 16, tasa de aprendizaje `2e-4`, 3 epocas y un total de 729 pasos. La perdida de entrenamiento paso de 0,0218 a 0,0014 y la de validacion de 0,0675 a 0,0315 entre la primera y la tercera epoca.

El dataset `Eng-Ali/abaya-commands` incluye frases de entrenamiento, validacion y test, ademas de la lista de comandos. Segun el propio autor, la mayoria de las frases fueron generadas a partir de plantillas, tanto en entrenamiento como en test. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa; la inferencia de ejemplo emplea decodificacion greedy (`do_sample=False`) con `enable_thinking=False` y un unico mensaje de sistema como instruccion.

## Capacidades

- Conversion de lenguaje natural en dialecto arabe a JSON estructurado con listas de acciones (por ejemplo `search`, `ask_policy`, `set_theme`, `open_page`).
- Function calling / tool calling restringido al esquema de comandos de la tienda (no un tool calling generico abierto).
- Encadenamiento de varias acciones en una sola respuesta: el ejemplo de la model card devuelve `set_theme` y `open_page` en la misma salida.
- Extraccion de entidades de consulta: color, talla y precio maximo en busquedas de producto.
- Enrutado de preguntas de politica (por ejemplo devoluciones) a la accion `ask_policy`.
- Multilingue limitado: arabe con predominio de dialectos yemeni y del Golfo; el ingles se maneja de forma deficiente (el propio autor documenta un fallo al normalizar `beige` frente a `بيج`).
- Soporte de plantilla de chat de Qwen3 con modo think desactivado en los ejemplos de uso (etiquetas think).

## Casos de uso

- Atencion al cliente en tienda online de abayas: el modelo traduce una peticion como «اشتي عباية كحلي مقاس 56 ما تزيد عن 450» en una accion `search` con filtros de color, talla y precio, lista para ejecutarse contra el buscador del catalogo.
- Busqueda facetada por voz o chat: integrado detras de un asistente conversacional que rellena los filtros de la ficha de producto (color, talla, rango de precio) sin formularios manuales.
- Automatizacion de acciones de aplicacion: comandos como `set_theme` u `open_page` permiten que el asistente controle la UI de la app (cambio de tema, apertura de favoritos) a partir de frases del usuario.
- Enrutado de consultas de politica: preguntas del tipo «كيف ارجع العباية» se resuelven devolviendo `ask_policy` con el tema `returns`, lo que permite derivar a la pagina o flujo correcto sin clasificador adicional.
- Prototipado de asistentes para comercio en dialecto: el modelo sirve como base para validar un pipeline de NLU a JSON en mercados arabofonos donde el arabe estandar no refleja el habla real de la clientela.
- Extraccion estructurada en back-office: procesar transcripciones de consultas para generar registros JSON de intencion y filtros aplicados, utiles para analitica de demanda (colores y tallas mas consultados).
- Generacion de datos sinteticos de entrenamiento: como modelo de referencia para comparar la calidad de plantillas y prompts antes de escalar a un ajuste mayor.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo sobre el split de test de `Eng-Ali/abaya-commands` (178 frases no vistas en entrenamiento). Los tres resultados aparecen con `verified: false` en el model-index.

| Metrica | Significado | Antes del ajuste | Despues del ajuste |
|---|---|---|---|
| `json_valid` | El JSON generado es sintacticamente valido | 0,994 | 1,000 |
| `action_acc` (accuracy) | Las acciones emitidas son correctas | 0,444 | 0,680 |
| `exact_match` | Acciones y todos los campos son correctos | 0,208 | 0,624 |
| `field_f1` | F1 a nivel de campo | 0,193 | 0,676 |

En el split de validacion (416 frases), el autor reporta que `exact_match` sube de 0,310 a 0,887, aunque advierte de que esa cifra es optimista porque las frases de validacion comparten plantillas con las de entrenamiento.

Desglose de errores reportado por el autor: 67 fallos sobre 178 frases de test, concentrados en formulaciones indirectas:

| Mensaje | Salida correcta | Salida del modelo |
|---|---|---|
| «معي 500 بس ايش تعطوني» | `search` con precio maximo 500 | `ask_policy` sobre pago |
| «كم اقل سعر عندكم وريني» | `search` ordenado de mas barato a mas caro | `search` en rebajas |
| «i want a beige abaya size 56» | color `بيج` | color `beige` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras baterias generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor ejecuta el modelo en fp16 (`dtype=torch.float16`) con `device_map="auto"`. El repositorio ocupa 3,5 GB, por lo que un despliegue en fp16 necesita del orden de 3,5-4 GB de VRAM mas el margen de activaciones y cache KV (dependiente de la longitud de secuencia).
- GPU compatibles: el propio ajuste se hizo en una Tesla T4 (Google Colab), lo que indica que el modelo cabe holgadamente en GPU de clase servidor media. En tarjetas de consumo como RTX 3090/4090 el checkpoint en fp16 cabe sin problemas; en GPUs con 8 GB es recomendable cuantizar.
- GPU de consumo: si, cabe en GPUs consumer con 8 GB o mas en cuantizacion de 4-8 bits; en 16 GB en fp16. No se documentan mediciones concretas de VRAM por cuantizacion en la informacion disponible.
- Opciones de despliegue: compatible con la libreria `transformers`, con `text-generation-inference` (el repositorio incluye el tag `text-generation-inference` y `endpoints_compatible`), y por tanto desplegable en Hugging Face Inference Endpoints. La model card no documenta formatos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los ejemplos de uso generan con `max_new_tokens=128` y decodificacion greedy, lo que reduce la varianza de la salida pero no se acompanan de cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abaya-commands-qwen3-1.7b | 1,73 mil millones (6,4 M entrenados con LoRA) | No disponible (heredado de Qwen3-1.7B) | `exact_match` 0,624 y `action_acc` 0,680 en `abaya-commands` test (178 frases) | Apache 2.0 | Hugging Face: modelo, dataset, notebook y Space |
| Qwen/Qwen3-1.7B | 1,73 mil millones | No disponible en la informacion proporcionada | `action_acc` 0,444 y `exact_match` 0,208 en la misma tarea con prompt largo | Apache 2.0 | Hugging Face |
| AlmarCode/abaya-commands-qwen3-1.7b | 1,73 mil millones | No disponible | Version del mismo proyecto en la organizacion AlmarCode; no se detallan metricas propias en la informacion disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos arabes de proposito general (por ejemplo alternativas de 1-8 B) para comparar cifras en esta misma tarea.

## Limitaciones y advertencias

- Riesgo de sobredesajuste a plantillas: tanto el entrenamiento (3.875 frases) como el test estan generados en buena medida a partir de plantillas, por lo que el rendimiento real con mensajes espontaneos de clientas puede ser inferior al reportado.
- Alcance linguistico limitado: el modelo esta entrenado para dialectos arabes, con mayor cobertura de yemeni y del Golfo. El ingles no se ha entrenado lo suficiente y se muestran errores de normalizacion (devuelve `beige` en lugar de `بيج`).
- Errores semanticos con JSON valido: el 1,000 de `json_valid` no garantiza correccion de la accion; en test falla 67 de 178 frases. El propio autor recomienda que la aplicacion valide el comando antes de ejecutarlo.
- Requiere validacion en acciones destructivas o economicas: debe pedirse confirmacion explicita antes de operaciones de compra o borrado de datos.
- Dependencia del prompt: el modelo se entreno con un mensaje de sistema concreto; usar otro texto de instrucciones puede degradar la salida.
- Formato de salida estricto: si se genera con muestreo o sin `max_new_tokens` controlado, la salida puede incluir texto adicional o truncarse el JSON.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no hay garantia ni soporte asociado por parte de los autores.
- No se documenta version cuantizada: quien necesite GGUF u otros formatos debera generarlos por su cuenta y revalidar calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/abaya-commands-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/Eng-Ali/abaya-commands
- Notebook de entrenamiento: https://huggingface.co/datasets/Eng-Ali/abaya-commands/blob/main/train_abaya_commands.ipynb
- Demo (Space): https://huggingface.co/spaces/Eng-Ali/abaya-commands
- Version en la organizacion AlmarCode: https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Perfil del autor: https://huggingface.co/Eng-Ali
- Perfil del coautor: https://huggingface.co/2716omar
