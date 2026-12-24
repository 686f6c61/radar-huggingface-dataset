# 2716omar/abaya-commands-qwen3-1.7b

## Resumen

`abaya-commands-qwen3-1.7b` es un ajuste fino (fine-tune) de Qwen3-1.7B desarrollado por 2716omar (en colaboracion con la organizacion AlmarCode) cuyo objetivo es convertir mensajes de clientas de una tienda de abayas, escritos en dialecto arabe, en una lista de comandos JSON que una aplicacion de e-commerce pueda ejecutar directamente.

El modelo resuelve un problema concreto de procesamiento de lenguaje natural en produccion: la traduccion de intenciones en lenguaje natural coloquial (arabe dialectal, principalmente yemeni y del Golfo) a llamadas estructuradas a funciones del backend (busqueda de productos, consulta de politicas, cambio de tema de la interfaz, apertura de paginas, etc.). Se entrena mediante LoRA sobre el modelo base Qwen3-1.7B y las pesas resultantes se fusionan con el modelo original.

Su relevancia radica en que demuestra un caso de uso muy especifico y medible: con solo 3875 frases de entrenamiento y unos 11 minutos de entrenamiento en una Tesla T4, consigue una tasa de JSON valido del 100% y una precision de coincidencia exacta de comandos y campos del 62,4% sobre un conjunto de test de 178 frases, partiendo de un 20,8% del modelo base. Es un ejemplo de ajuste fino economico y orientado a una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA y fusion de pesos |
| Parametros totales | 1,73 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo muestra uso en float16) |
| Idiomas soportados | arabe (dialectos yemeni y del Golfo principalmente; ingles insuficiente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1,73 mil millones de parametros. Sobre el se aplica un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0,05, que entrena 6,4 millones de parametros (el 0,37% del total). Posteriormente las pesas LoRA se fusionan con el modelo base, de modo que el modelo publicado es un modelo completo y no un adaptador separado.

El entrenamiento se realizo sobre el dataset `2716omar/abaya-commands`, con 3875 frases de entrenamiento, durante 3 epocas (729 pasos), con tamano de lote 16 y tasa de aprendizaje 2e-4, en una Google Colab con GPU Tesla T4 durante aproximadamente 11 minutos. La perdida de entrenamiento baja de 0,0218 en la epoca 1 a 0,0014 en la epoca 3, y la de validacion de 0,0675 a 0,0315. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El modelo se utiliza con las etiquetas think desactivadas (`enable_thinking=False`) y con un prompt de sistema fijo que forma parte del entrenamiento.

## Capacidades

- Generacion de texto en arabe dialectal (yemeni y del Golfo) orientada a intenciones de compra y navegacion.
- Conversion de texto a JSON estructurado (text-to-json) con listas de comandos ejecutables.
- Soporte de function calling / tool calling mediante el esquema de comandos del dataset `abaya-commands`.
- Razonamiento multi-paso limitado: puede emitir varias acciones en una misma respuesta (por ejemplo, cambiar el tema y abrir una pagina).
- Comprension de atributos de producto: color, talla y precio maximo en busquedas.
- Consulta de politicas de la tienda (por ejemplo, devoluciones) mediante la accion `ask_policy`.
- Control de la interfaz de la aplicacion (tema claro/oscuro, apertura de paginas como favoritos).
- Capacidades multilingues muy limitadas: el autor indica explicitamente que no se entreno suficientemente en ingles.

## Casos de uso

- Busqueda de productos en tienda de abayas: el modelo traduce frases como "quiero una abaya azul marino talla 56 que no pase de 450" a un comando `search` con color, talla y precio maximo, listo para consultar el catalogo.
- Atencion al cliente automatizada: gestiona consultas sobre devoluciones o politicas mediante `ask_policy`, sin necesidad de un LLM mayor, gracias a su tamano reducido y a la salida JSON directa.
- Control de interfaz desde el chat: permite comandos como cambiar el tema o abrir la pagina de favoritos, integrandose en asistentes conversacionales dentro de la aplicacion.
- Pipelines de agentes de bajo coste: al ser un modelo de 1,7 mil millones de parametros con salida estructurada, puede desplegarse como "router" de intenciones en arquitecturas multi-agente donde derive las peticiones al servicio correcto.
- Prototipado rapido de asistentes de e-commerce en dialecto arabe: el proyecto incluye dataset, cuaderno de entrenamiento y demo en Spaces, lo que facilita replicar el ajuste para otros dominios o tiendas.
- Extraccion estructurada de intenciones en logs de conversacion: permite convertir historicos de mensajes de clientas en comandos JSON para analitica de intenciones de compra.
- Filtrado y validacion previa de peticiones: como genera JSON valido en el 100% de los casos de test, puede usarse como primera capa de normalizacion antes de pasar la peticion a un sistema transaccional.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 178 frases de test no vistas en entrenamiento:

| Metrica | Significado | Antes del ajuste | Despues del ajuste |
|---|---|---|---|
| `json_valid` | JSON de salida valido | 0,994 | 1,000 |
| `action_acc` | Acciones correctas | 0,444 | 0,680 |
| `exact_match` | Acciones y todos los campos correctos | 0,208 | 0,624 |
| `field_f1` | F1 de campos | 0,193 | 0,676 |

Sobre 416 frases de validacion, `exact_match` pasa de 0,310 a 0,887; el autor advierte que esta cifra es optimista porque las frases de validacion provienen de las mismas plantillas que el entrenamiento. La comparacion con el modelo base se realizo dando al original instrucciones extensas con todos los comandos y ejemplos, mientras que el modelo ajustado funciona con una sola frase de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,5 GB de pesos, mas overhead de activaciones y cache KV; en la practica se requiere una GPU con al menos 4-6 GB de VRAM para inferencia comoda.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien funciona en Tesla T4 (fue la GPU usada para el entrenamiento) y en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en float16; con cuantizacion a 4 bits cabria en GPUs de 4 GB, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo), y en principio llama.cpp/Ollama si se convierten los pesos a GGUF, aunque no se proporcionan ficheros GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abaya-commands-qwen3-1.7b | 1,73 B | no disponible | Ajuste fino para text-to-JSON en arabe dialectal (e-commerce) | apache-2.0 | Hugging Face, demo en Spaces |
| Qwen/Qwen3-1.7B (base) | 1,73 B | no disponible | LLM generalista multilingue | apache-2.0 | Hugging Face |
| Otros ajustes de Qwen3-1.7B para function calling en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el propio modelo base Qwen3-1.7B: el ajuste mejora `exact_match` de 0,208 a 0,624 y `field_f1` de 0,193 a 0,676 en la tarea especifica, a costa de perder generalidad fuera del dominio de la tienda de abayas. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y de test estan mayoritariamente generados a partir de plantillas; el rendimiento sobre mensajes reales de clientas puede diferir de las cifras publicadas.
- El modelo cubre principalmente los dialectos yemeni y del Golfo; otros dialectos arabes y el arabe estandar pueden degradar la precision.
- No se entreno suficientemente en ingles: en el ejemplo documentado, el modelo devuelve el color en ingles (`beige`) en lugar de en arabe (`بيج`).
- El modelo falla en 67 de las 178 frases de test, muchas de ellas indirectas o ambiguas (por ejemplo, "tengo 500, que me dais" se interpreta como consulta de pago en lugar de busqueda con precio maximo).
- Puede generar JSON valido con una accion incorrecta: el autor recomienda que la aplicacion valide el comando antes de ejecutarlo y pida confirmacion antes de borrar o comprar.
- El prompt de sistema debe usarse tal cual, porque el modelo se entreno con el; cambiar la instruccion puede afectar al formato de salida.
- La licencia apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales del dataset ni del proyecto.
- No se publican datos de longitud de contexto, cuantizaciones ni latencias, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/abaya-commands-qwen3-1.7b
- Dataset: https://huggingface.co/datasets/2716omar/abaya-commands
- Cuaderno de entrenamiento: https://huggingface.co/datasets/2716omar/abaya-commands/blob/main/train_abaya_commands.ipynb
- Demo en Spaces: https://huggingface.co/spaces/2716omar/abaya-commands
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion AlmarCode: https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Perfil del autor: https://huggingface.co/2716omar
