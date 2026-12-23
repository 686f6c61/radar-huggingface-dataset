# AlmarCode/abaya-commands-qwen3-1.7b

## Resumen

`AlmarCode/abaya-commands-qwen3-1.7b` es un ajuste fino (LoRA fusionado) de Qwen/Qwen3-1.7B especializado en convertir mensajes de clientas de una tienda de abayas, escritos en dialecto arabe, en una lista de comandos JSON que una aplicacion de comercio electronico puede ejecutar. Lo desarrolla el usuario AlmarCode y se publica bajo licencia Apache 2.0 con pesos en safetensors, listo para `transformers` y compatible con text-generation-inference.

El modelo resuelve un problema acotado de traduccion de lenguaje natural a acciones estructuradas (intent + slots) en arabe dialectal, con soporte de function calling implicito: cada salida es un array de objetos con `action` y parametros. Su relevancia radica en que demuestra que un modelo de 1.7B parametros puede especializarse con 3.875 frases y unos 11 minutos de entrenamiento en una Tesla T4, alcanzando un 0.680 de precision de accion y un 0.624 de coincidencia exacta en un conjunto de 178 frases de prueba fuera de entrenamiento, frente a 0.444 y 0.208 del modelo base con instrucciones largas.

Es un modelo de nicho, no un asistente general: el prompt de sistema debe usarse tal cual se indica, la salida esperada es JSON estricto y el ambito linguistico se limita al arabe (principalmente dialectos yemeni y del Golfo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1.73 mil millones (1.7B, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 3.5 GB) |
| Idiomas soportados | Arabe (dialectos yemeni y del Golfo principalmente); ingles no entrenado suficientemente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | AlmarCode/abaya-commands (3.875 frases) |
| Etiquetas | arabic, dialect, text-to-json, function-calling, lora, e-commerce |
| Compatibilidad de despliegue | transformers, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.73 mil millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0.05, que entreno 6.4 millones de parametros (0.37% del total). Los pesos LoRA se fusionaron posteriormente con el modelo base, de modo que el checkpoint publicado es un modelo completo, no un adaptador separado.

El entrenamiento uso 3.875 frases del dataset `AlmarCode/abaya-commands`, durante 3 epocas (729 pasos), con tamano de lote 16 y tasa de aprendizaje 2e-4, en una Tesla T4 de Google Colab en aproximadamente 11 minutos. La perdida de entrenamiento bajo de 0.0218 a 0.0014 y la de validacion de 0.0675 a 0.0315 entre la primera y la tercera epoca. El autor indica que la mayor parte de los datos se genero con plantillas, lo que condiciona la generalizacion a lenguaje real. No se menciona RLHF ni DPO; el ajuste es puramente supervisado sobre pares mensaje-comandos. La generacion se realiza con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generacion de texto en arabe dialectal orientada a la extraccion de intenciones y parametros.
- Traduccion de lenguaje natural a JSON estricto (text-to-JSON), con salida en forma de lista de objetos `{"action": ..., ...}`.
- Function calling implicito: cada accion del array corresponde a una funcion de la aplicacion (busqueda, politica, tema, navegacion, etc.).
- Razonamiento multi-paso dentro de una misma frase: el modelo puede emitir varias acciones encadenadas, por ejemplo cambiar el tema y abrir una pagina en una sola respuesta.
- Gestion de comandos de interfaz: `set_theme`, `open_page` (por ejemplo, favoritos), `ask_policy` (por ejemplo, devoluciones), `search` con filtros de color, talla y precio maximo.
- Capacidad multilingue limitada: el arabe es el idioma principal; el ingles aparece en los ejemplos de error y el autor reconoce que no se entreno lo suficiente.
- No se documentan capacidades de vision, audio ni tool calling externo con esquemas arbitrarios.

## Casos de uso

- Atencion al cliente en una tienda de abayas: el modelo transforma el mensaje de la clienta en una accion ejecutable (`search`, `ask_policy`), reduciendo la necesidad de un LLM grande en produccion y permitiendo respuestas en milisegundos con un modelo de 1.7B.
- Busqueda de producto con filtros: a partir de "اشتي عباية كحلي مقاس 56 ما تزيد عن 450" el modelo extrae color, talla y precio maximo y los entrega como JSON listo para consultar el catalogo.
- Automatizacion de politicas de devolucion y envio: la accion `ask_policy` con `topic: "returns"` permite enrutar la consulta a la base de conocimiento correspondiente sin clasificadores adicionales.
- Control de interfaz por voz o chat: las acciones `set_theme` y `open_page` permiten que la clienta cambie el modo oscuro o abra favoritos mediante lenguaje natural, util en apps moviles con accesibilidad reducida.
- Enrutado de intenciones en backend de e-commerce: el array JSON se puede validar contra un esquema y ejecutar como comandos de API, integrándose en pipelines existentes sin reentrenar un modelo grande.
- Prototipado rapido en entornos con recursos limitados: con 1.7B parametros y pesos safetensors de ~3.5 GB, cabe en una GPU consumer y se puede servir con `transformers` o TGI en una sola maquina.
- Evaluacion de calidad de datos dialectales: el modelo y su dataset sirven como referencia para medir cuanto mejora un ajuste LoRA pequeno frente al modelo base en una tarea concreta de arabe dialectal.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 178 frases de prueba fuera del conjunto de entrenamiento:

| Metrica | Significado | Antes del ajuste | Despues del ajuste |
|---|---|---|---|
| `json_valid` | JSON sintacticamente valido | 0.994 | 1.000 |
| `action_acc` | Accion correcta | 0.444 | 0.680 |
| `exact_match` | Accion y todos los campos correctos | 0.208 | 0.624 |
| `field_f1` | F1 de campos | 0.193 | 0.676 |

Sobre 416 frases de validacion, `exact_match` subio de 0.310 a 0.887; el autor advierte de que esta cifra es optimista porque las frases de validacion provienen de las mismas plantillas que el entrenamiento. La comparacion "antes" se hizo dando al modelo base instrucciones largas con todos los comandos y ejemplos, para que fuera justa; tras el ajuste basta una frase de sistema.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.5 GB de pesos mas overhead de activaciones y cache KV, en torno a 4-5 GB en total (estimacion a partir de 1.73B parametros y del tamano de repo de 3.5 GB; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; Tesla T4 (usada en el entrenamiento) es suficiente. Para mayor throughput, A100 o H100 con vLLM o TGI.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en configuraciones con cuantizacion de 8 o 4 bits, aunque el autor no publica pesos GGUF.
- Opciones de despliegue: `transformers` (codigo de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documentan pesos GGUF ni Ollama.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (unos 11 minutos en T4) y `max_new_tokens=128` con decodificacion greedy en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlmarCode/abaya-commands-qwen3-1.7b | 1.73B | No disponible | Text-to-JSON en arabe dialectal para e-commerce | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen/Qwen3-1.7B (base) | 1.73B | No disponible | Generacion de texto general, multilingue | Apache 2.0 | Hugging Face |
| Modelos de function calling generalistas (por ejemplo, familias Qwen o Llama con tool calling) | 1B-8B | Variable | Tool calling generico multilingue | Variable | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: en la misma tarea, el ajuste sube `action_acc` de 0.444 a 0.680 y `exact_match` de 0.208 a 0.624, con la ventaja adicional de requerir un prompt de sistema mucho mas corto. Frente a modelos generalistas de tool calling, este checkpoint sacrifica cobertura linguistica y de dominios a cambio de precision en un esquema JSON concreto y de un coste de inferencia muy bajo. No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de plantillas: los datos de entrenamiento y de prueba se generaron en su mayoria con plantillas; el rendimiento sobre mensajes reales de clientas puede ser inferior al reportado.
- Cobertura dialectal desigual: cubre mejor los dialectos yemeni y del Golfo; no se entreno suficientemente en ingles y falla en casos como "i want a beige abaya size 56", donde devuelve el color en ingles en lugar de `بيج`.
- Errores en frases indirectas: de 178 frases de prueba fallo en 67; por ejemplo, "معي 500 بس ايش تعطوني" se clasifica como `ask_policy` de pago en lugar de `search` con precio maximo 500.
- Riesgo de JSON valido con accion incorrecta: el modelo puede emitir JSON sintacticamente correcto pero semanticamente equivocado (`json_valid` = 1.000 frente a `action_acc` = 0.680), por lo que la aplicacion debe validar el esquema y el contenido antes de ejecutar.
- Necesidad de confirmacion en acciones destructivas: el autor recomienda pedir confirmacion antes de borrar o comprar.
- Dependencia del prompt de sistema: el modelo se entreno con una frase de instrucciones concreta y debe usarse tal cual; variaciones pueden degradar el resultado.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte del autor.
- No se documentan sesgos sociales especificos ni evaluaciones de seguridad; el ambito de aplicacion es acotado a comandos de tienda.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un modelo muy reciente y con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/AlmarCode/abaya-commands
- Notebook de entrenamiento: https://huggingface.co/datasets/AlmarCode/abaya-commands/blob/main/train_abaya_commands.ipynb
- Demo en Spaces: https://huggingface.co/spaces/2716omar/abaya-commands
