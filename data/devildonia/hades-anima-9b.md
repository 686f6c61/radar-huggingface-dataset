# DeVilDoNia/HaDeS-Anima-9B

## Resumen

HaDeS Anima 9B es un modelo de lenguaje de 9.000 millones de parametros, derivado de Qwen/Qwen3.5-9B y afinado por DeVilDoNia (proyecto HaDeS) para actuar como codificador de texto ("text encoder") de Anima, un modelo de difusion orientado a ilustracion anime. El problema que resuelve es preciso: Anima dibuja bien pero su codificador de texto nativo es pequeno, se pierde con prompts complejos, con varias acciones simultaneas o con negaciones del tipo "sin sombrero", que tiende a pintar igualmente.

La propuesta es interponer un LLM de 9B entre el usuario y Anima: el modelo interpreta la peticion en lenguaje natural, razona que debe verse en la imagen y reescribe el prompt en terminos que Anima sabe dibujar. Ademas, incorpora vision, de modo que puede mirar una imagen de entrada y reescribir la escena completa con el cambio solicitado antes de pasar por image-to-image.

Es relevante porque ataca una limitacion estructural de los pipelines de difusion (el cuello de botella del text encoder) con un modelo de 9B cuantizado/compactado en un unico fichero de 6,3 GB, integrable en ComfyUI sin sustituir el modelo Anima, los LoRAs ni el VAE del usuario. El repositorio es de creacion muy reciente (30 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje basado en Qwen/Qwen3.5-9B (transformer decoder-only, segun el modelo base), empaquetado como fichero unico de difusion para ComfyUI |
| Parametros totales | 9B (heredados del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el fichero principal ocupa 6,3 GB frente a los ~18 GB de un 9B en bf16, lo que sugiere una reduccion de precision, pero el autor no especifica el esquema) |
| Idiomas soportados | Multilingue; en las pruebas del autor funciono en ingles, espanol, frances, aleman, ruso, japones, chino, coreano y arabe |
| Licencia | "other", identificada como "mixed-see-license-section" (licencia mixta; consultar LICENSE.md del repositorio) |
| Formato de pesos | safetensors (fichero unico de 6,3 GB; adaptadores LoRA opcionales en safetensors de 0,54 GB) |

Reparto de ficheros del repositorio (7,4 GB en total):

| Fichero | Tamano | Funcion |
|---|---|---|
| `qwen3.5_9b_anima_vision.safetensors` | 6,3 GB | Modelo principal: reescribe el prompt y admite entrada de imagen |
| `HaDeS_Anima_9B_Adapter_Natural.safetensors` | 0,54 GB | Adaptador opcional; lectura del prompt con un estilo cercano al de Anima |
| `HaDeS_Anima_9B_Adapter_Stylized.safetensors` | 0,54 GB | Adaptador opcional; lectura con un estilo propio mas marcado |

Los tres ficheros deben copiarse en `ComfyUI/models/text_encoders` y conservar su nombre, ya que el nodo los localiza por nombre.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como base y se presenta como un afinado ("finetune" del base_model declarado en los metadatos) orientado a una tarea concreta: convertir instrucciones de usuario en prompts optimizados para Anima. El autor declara dos modelos base, Qwen/Qwen3.5-9B y circlestone-labs/Anima, lo que sugiere que el ajuste se apoyo tambien en artefactos o datos del proyecto Anima. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similares: esos datos no estan disponibles.

Las innovaciones tecnicas descritas son de ingenieria de producto mas que de arquitectura. Por un lado, el modelo aprende a transformar negaciones ("sin parche", "sin nariz") en descripciones positivas de lo que si debe verse, porque el modelo de difusion pinta todo lo que aparece en el prompt. Por otro lado, resuelve la desambiguacion de atributos en escenas con varios personajes (quien lleva que, quien hace que a quien). Ademas, expone dos modos de redaccion: `caption`, que se limita a lo solicitado, y `detailed`, que anade pose, escenario, iluminacion y texturas. Por ultimo, el modo con imagen permite conectar la salida `prompt` de Anima Image Start al puerto `original`, de forma que el 9B copia el prompt original y modifica solo lo pedido, preservando etiquetas, personajes y estilos. Tambien puede extraer unicamente el estilo de una imagen (tecnica, linea, color y luz) para reescribir una escena nueva inspirada en el, no copiada.

## Capacidades

- Generacion de texto y reescritura de prompts en lenguaje natural, tanto en modo conciso (`caption`) como detallado (`detailed`).
- Razonamiento sobre la escena: identifica objetos necesarios (silla de dentista, gorro de cocinero), resuelve atribuciones entre varios personajes y separa acciones simultaneas.
- Interpretacion de negaciones, traduciendolas a descripciones positivas.
- Comprension multilingue: funciona con instrucciones en espanol, arabe, japones u otros idiomas, incluyendo jerga y frases con correcciones.
- Vision: acepta una imagen de entrada y reescribe la escena completa incorporando el cambio solicitado.
- Extraccion de estilo a partir de una imagen de referencia.
- Preservacion de prompts originales cuando se le facilita la salida `prompt` de Anima Image Start.
- Integracion en ComfyUI como nodo de text encoder, con adaptadores LoRA opcionales de estilizado.
- No se documentan capacidades de tool calling, function calling, uso agente ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de ilustraciones anime complejas desde lenguaje natural: el usuario describe la escena en su idioma y el 9B la descompone en un prompt que Anima puede dibujar. En las pruebas del autor la tasa de acierto global pasa de 49/90 a 69/90 en escenas dificiles.
- Edicion dirigida por instruccion sobre una imagen existente: se conecta la imagen al nodo, se pide un cambio ("cambia el sombrero por una corona") y el 9B reescribe la escena completa para que Anima la redibuje por image-to-image. El autor reporta 20 de 24 aciertos frente a 2 de 24 sin el 9B.
- Flujos de trabajo profesionales con identidad y estilo fijados: conectando el `prompt` original a la entrada `original`, el modelo conserva etiquetas, personajes y artistas y modifica solo lo pedido (17 de 24 aciertos en la misma bateria de pruebas).
- Traduccion de prompts para equipos internacionales: el 9B permite escribir la instruccion en nueve idiomas distintos de forma que Anima renderice la escena; en la prueba del autor, Anima sola solo entendia la version inglesa.
- Creacion de prompts a partir de referencias estilisticas: el modelo analiza una imagen fuente y extrae tecnica, linea, color y luz para aplicarlos a una escena nueva, util en direccion de arte y desarrollo visual.
- Escenas con multiples personajes en produccion audiovisual (storyboarding, simulacion de portadas, merchandising): el 9B mejora la atribucion de acciones entre personajes, del 19/36 al 28/36 en la bateria del autor.
- Estandarizacion de prompts para estudios de animacion: un modo `detailed` añade automaticamente pose, luz y texturas, lo que permite obtener un nivel de detalle homogeneo entre distintas peticiones sin que el usuario escriba cientos de tags.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias sobre la calidad de las imagenes generadas comparando Anima solo frente a Anima con el 9B:

| Escenarios (numero de imagenes) | Anima sola | Con el 9B |
|---|---|---|
| Dos acciones a la vez (20 imagenes) | 5 | 12 |
| Tres personajes (10 imagenes) | 3 | 6 |
| Quien hace que a quien (36 imagenes) | 19 | 28 |
| Atributos fisicos de cada personaje (24 imagenes) | 22 | 23 |
| Total (90 imagenes) | 49 | 69 |

| Metrica de cambio sobre una imagen | Peticion directa | Con el 9B |
|---|---|---|
| Cambios correctos con escena preservada (24 imagenes) | 2 | 20 |

Notas metodologicas del autor: las 90 imagenes corresponden a 45 escenas dificiles con dos semillas cada una; de ellas, 18 mejoraron, 22 quedaron igual y 5 empeoraron. Las evaluaciones fueron automatizadas mediante un modelo de vision con preguntas fijas, no revision humana. Los datos completos, con prompts y semillas, estan publicados en el repositorio `Devildonia/HaDeS-Anima-Suite`.

## Requisitos de hardware

- Peso del modelo principal: 6,3 GB en un unico safetensors. Con los adaptadores opcionales se añaden 0,54 GB cada uno.
- VRAM estimada: no disponible de forma explicita, pero con 6,3 GB de pesos el modelo entra en GPUs consumer de 12 GB y por encima considerando el contexto y los tensores de activacion.
- GPUs recomendadas: tarjetas con 12 GB o mas dejan margen comdo; con 8 GB el margen es reducido. En datacenter, A100/H100 no aportan ventajas significativas de memoria para un 9B, pero si mayor throughput.
- Despliegue: integracion documentada para ComfyUI como text encoder (carpeta `ComfyUI/models/text_encoders`). No se documentan instrucciones para vLLM, Ollama, llama.cpp o TGI, ya que el formato es un fichero unico orientado a ComfyUI.
- Latencia y throughput: no disponibles. La arquitectura de inferencia es la propia de un LLM de 9B junto a su codificacion de vision, por lo que cada generacion de prompt añade una pasada de prefill+decode que resulta insignificante frente al coste de muestreo de un modelo de difusion en GPUs consumer actuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Estado |
|---|---|---|---|---|---|
| HaDeS Anima 9B | 9B | No disponible | Text encoder / reescritura de prompts para Anima con vision | Mixta (other) | Repositorio nuevo (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | LLM general y multimodal, sin ajuste especifico para prompts de difusion | Consultar repositorio del base | Publicado por Qwen |
| circlestone-labs/Anima | No disponible | No disponible | Modelo de difusion de ilustracion anime | Consultar repositorio | Modelo generativo objetivo |
| Text encoders clasicos (CLIP, T5-XXL) | 0,1-4,7B | 77 tokens (CLIP) / 512 tokens (T5) | Codificacion de texto para difusion, sin razonamiento ni vision de apoyo | Consultar segun variante | Estandar |

La diferencia clave frente a CLIP o T5 es que HaDeS Anima 9B no solo codifica el prompt: lo reescribe y razona sobre la escena. Frente a usar el propio Qwen3.5-9B en bruto, el valor añadido esta en el ajuste especifico para el dominio de prompts de Anima y en el contrato de entrada/salida con la salida `original` de Anima Image Start.

## Limitaciones y advertencias

- No es un editor de imagenes: Anima redibuja la imagen completa, por lo que rostros y detalles pequenos cambian un poco respecto a la original.
- Algunos cambios no funcionan bien: eliminar un personaje entero suele dejar otro elemento en su lugar; Anima Image to Image rara vez consigue cambios de tecnica completos (a acuarela, a blanco y negro) y el autor recomienda empezar de un latent vacio.
- Los adaptadores opcionales alteran el color de las imagenes; si se busca preservar la paleta conviene desactivarlos.
- Las mediciones las ha realizado el propio autor y han sido revisadas con un modelo de vision con preguntas fijas, no por personas; pueden existir sesgos de evaluacion.
- No hay resultados de benchmarks academicos y no consta tamano de contexto, cuantizacion explicita ni numero de tokens de entrenamiento.
- Riesgo de alucinacion: como LLM, el 9B podria anadir elementos no solicitados en modo `detailed`; el modo `caption` mitiga ese riesgo.
- La licencia declarada es "other / mixed-see-license-section" y requiere revisar LICENSE.md del repositorio antes de un uso comercial en produccion.
- Creado y actualizado el 30 de diciembre de 2026, con 0 descargas y 0 likes, y con dependencia estricta de nombres concretos de fichero: el ecosistema alrededor es joven y puede cambiar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/DeVilDoNia/HaDeS-Anima-9B
- Suite de pruebas y resultados completos: https://github.com/Devildonia/HaDeS-Anima-Suite/blob/main/tools/RESULTS.md
- Resultados especificos del 9B: https://github.com/Devildonia/HaDeS-Anima-Suite/blob/main/tools/RESULTS.md#a-9b-that-writes-the-prompt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base circlestone-labs/Anima: (buscar en Hugging Face) circlestone-labs/Anima
- Pagina de comunidad de ComfyUI para modelos de difusion single-file: https://www.comfy.org (integracion en `ComfyUI/models/text_encoders`)
