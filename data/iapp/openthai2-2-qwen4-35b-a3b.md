# iapp/OpenThai2.2-Qwen4-35b-a3b

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un ajuste fino del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo OpenThai (iApp Technology en colaboracion con AIEAT, la asociacion tailandesa de empresas de inteligencia artificial). El modelo parte de una arquitectura MoE de 35B parametros totales con 3B activos, codificador de vision y cabeza MTP, y su proposito es corregir un defecto concreto del modelo base: la aparicion de caracteres chinos y de otros alfabetos dentro de respuestas en tailandes e ingles.

El ajuste no modifica la arquitectura, el tokenizador, la plantilla de chat, la torre de vision ni la cabeza MTP; solo cambia el comportamiento linguistico de salida. Segun la model card, el modelo original introduce caracteres ajenos al tailandes y al ingles en el 30% de las respuestas con el modo de razonamiento desactivado y en el 59% con el modo activado; tras el ajuste, esas cifras bajan al 0,15% y al 0,12% respectivamente sobre 4.060 indicaciones en tailandes e ingles.

El modelo conserva la capacidad de escribir chino cuando el usuario lo solicita explicitamente y se distribuye en dos revisiones: `main`, que permite escribir otros alfabetos a peticion, y `strict`, en la que esos tokens estan desactivados y el modelo no puede producirlos en ningun caso. Es relevante para equipos que despliegan Qwen4-35B-A3B en entornos de produccion en tailandes o ingles y necesitan respuestas limpias sin contaminacion de scripts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con cabeza MTP, derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card indica 35B en la descripcion del base |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens en el modelo base; servido y probado a 65.536 tokens |
| Tipos de cuantizacion | BF16 en los pesos publicados; la model card menciona uso como Q4_K_M en llama.cpp para las pruebas comparativas |
| Idiomas soportados | Tailandes (th) e ingles (en); chino bajo peticion explicita en la revision `main` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 114 GB) |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura del base Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros con aproximadamente 3B activos por token, codificador de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction). El tokenizador, la plantilla de chat y la torre de vision son los del modelo original, por lo que se ejecuta con los mismos comandos y en los mismos entornos que Qwen4-35B-A3B.

El entrenamiento consistio en una compuerta (gate) sobre 100.525 tokens de salida seguida de un ajuste LoRA de rango 64 fusionado en los pesos; 250 tensores difieren del modelo base. Los datos de entrenamiento suman 60.084 conversaciones: 31.794 chats ordinarios respondidos por el propio modelo y conservados solo si superaban comprobaciones programaticas, 22.936 preguntas de conocimiento tailandes procedentes de los datos de entrenamiento de OpenThai 2.0 y 5.354 peticiones de otra lengua respondidas por el modelo original. El razonamiento esta activado por defecto y se desactiva mediante `chat_template_kwargs={"enable_thinking": false}`.

## Capacidades

- Generacion de texto en tailandes e ingles sin contaminacion de caracteres de otros alfabetos en las respuestas.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think) y desactivable por parametro de plantilla de chat.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision heredado del base.
- Soporte de tool calling y function calling, segun las etiquetas del modelo.
- Escritura de chino y otros alfabetos bajo peticion explicita en la revision `main`; bloqueo total en la revision `strict`.
- Capacidades multilingues limitadas a tailandes e ingles como idiomas de respuesta por defecto.
- Razonamiento multi-paso y uso en agentes, heredado de las capacidades del modelo base.

## Casos de uso

- Atencion al cliente en tailandes: el modelo mantiene conversaciones multi-turno con contexto de hasta 65.536 tokens probados, lo que permite arrastrar historiales largos e informacion de productos sin perder el hilo y sin que aparezcan caracteres chinos en las respuestas al cliente.
- Generacion de contenido editorial en tailandes e ingles: redaccion de articulos, resumenes y respuestas de FAQ donde la presencia de caracteres de otros alfabetos seria un defecto visible; el ajuste reduce esa contaminacion al 0,15% con razonamiento desactivado.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision, puede extraer y describir contenido de capturas, formularios o facturas en tailandes, integrado en pipelines de digitalizacion.
- Asistentes con tool calling: la herencia del soporte de function calling permite conectarlo a APIs internas para consultas de estado, reservas o calculos, manteniendo las respuestas en el idioma del usuario.
- Despliegue en produccion con vLLM: la publicacion de pesos BF16 completos con torre de vision y cabeza MTP, junto con la revision `strict`, permite servir el modelo en entornos donde no debe emitir ningun alfabeto distinto del tailandes o el ingles.
- Evaluacion y ajuste de modelos para tailandes: util como base para experimentos de alineacion linguistica, ya que documenta el metodo (gate sobre tokens de salida mas LoRA fusionado) y las metricas de contaminacion antes y despues.
- Traduccion y localizacion: puede responder en ingles a peticiones en tailandes y viceversa, y escribir chino cuando se solicite, lo que cubre flujos de localizacion entre estos tres idiomas.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K) con puntuaciones numericas. Indica que ninguna medida de benchmark queda por debajo de la del original en mas del doble de su error estandar, salvo en indicaciones que exigen una respuesta completa en otra lengua. Los datos publicados son recuentos de contaminacion linguistica sobre 4.060 indicaciones, con razonamiento desactivado y decodificacion greedy, ambos modelos como Q4_K_M en llama.cpp b12977:

| Respuestas con caracteres fuera de tailandes e ingles | Wisp (Centillex) | Este modelo |
|---|---:|---:|
| Todas las indicaciones simples, de 4.060 | 249 | 5 |
| Indicaciones ordinarias en tailandes, de 2.150 | 25 | 2 |
| Indicaciones en tailandes sobre temas chinos, de 280 | 139 | 2 |
| Indicaciones en ingles, de 1.630 | 85 | 1 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 114 GB en 33 shards, por lo que se necesita al menos un nodo multi-GPU con 128 GB o mas de memoria agregada.
- Cuantizacion Q4_K_M: la model card menciona su uso en llama.cpp con un tamano de archivo de aproximadamente 36 GB para el modelo comparable, lo que situa la inferencia cuantizada en el rango de 40 GB de VRAM.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB; para cuantizacion de 4 bits, una unica GPU de 48 GB o configuraciones consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer solo en cuantizaciones agresivas; no se especifican configuraciones concretas en la informacion disponible.
- Opciones de despliegue: vLLM para los pesos BF16 completos con torre de vision y cabeza MTP; llama.cpp para cuantizaciones GGUF, segun las pruebas del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de correccion linguistica | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (este modelo) | 35B totales, 3B activos | 1M (probado a 65.536) | Gate sobre la capa de salida mas LoRA fusionado (250 tensores) | Apache-2.0 | BF16 safetensors, 114 GB |
| Wisp (Centillex, Qwen4-35B-A3B-TH-GGUF) | Base Qwen4-35B-A3B | No disponible | Edicion de la capa de salida en forma cerrada (rango 3), sin entrenamiento | No disponible | GGUF 4 bits, 36 GB |
| Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | 1M | Sin correccion: 30% de respuestas contaminadas con razonamiento off | Apache-2.0 | safetensors |

El modelo se posiciona frente a Wisp como una solucion entrenada que integra la correccion en los pesos y mantiene la torre de vision y la cabeza MTP, mientras que Wisp opera solo sobre la capa de salida y se distribuye como GGUF de 4 bits. Segun la model card, este modelo lidera en recuento de contaminacion total (5 frente a 249 respuestas de 4.060) y Wisp lidera en palabras inglesas intercaladas en frases tailandesas (3,5% frente a 18,8% de las respuestas tailandesas).

## Limitaciones y advertencias

- La model card reconoce que Wisp obtiene menos palabras inglesas intercaladas en frases tailandesas (3,5% frente a 18,8%) y menos respuestas que se alargan hasta el limite de longitud.
- El modelo puede seguir generando respuestas que se extienden hasta la longitud maxima, segun la comparacion con Wisp.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de veracidad en la informacion disponible.
- La correccion linguistica se ha medido sobre 4.060 indicaciones; no hay garantia de cobertura completa en dominios especializados.
- La revision `strict` impide escribir cualquier alfabeto distinto del tailandes y el ingles, lo que puede ser una limitacion si se necesita salida en otros idiomas.
- El contexto probado es de 65.536 tokens, muy por debajo del maximo de 1M del base; el rendimiento a contextos mayores no esta documentado.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La fecha de creacion indicada es 2026-12-05, posterior a la mayoria de referencias del ecosistema; conviene verificar la disponibilidad real del modelo base Qwen4-35B-A3B antes de planificar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo comparable Wisp de Centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
