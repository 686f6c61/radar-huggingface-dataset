# ahmchaws/norwegian-decisions-548m

## Resumen

Norwegian Decisions 12B es un modelo de decisión zero-shot especializado en texto e imágenes en noruego (bokmål, nynorsk) e inglés, desarrollado por el usuario ahmchaws sobre el modelo base Borealis Open 12B de la National Library of Norway. A diferencia de un LLM conversacional, su propósito es responder preguntas estructuradas de tipo elección múltiple (entre 2 y 26 opciones), sí/no o puntuación, devolviendo además una confianza calibrada (0-1) y una ruta de decisión (`auto` o `review`) que indica si el caso puede automatizarse o debe revisarlo una persona.

El modelo mantiene los pesos originales de Borealis Open 12B sin modificaciones, únicamente cuantizados en Q4_K_M (8 GB), y añade una capa de inferencia que lee las probabilidades de las letras asignadas a cada opción en dos órdenes distintos para eliminar el sesgo de posición, y calibra esas probabilidades para que una confianza de 0,9 corresponda a una precisión real aproximada del 90 %. Está orientado a enrutamiento de casos, clasificación y triaje en producción, con soporte multimodal (texto de hasta 20.000 caracteres e imágenes) y ejecución totalmente local.

El repo tiene 8,2 GB y 3068 descargas. La ficha del Hub indica el ID `ahmchaws/norwegian-decisions-548m`, aunque la model card describe el modelo como "Norwegian Decisions 12B" y los metadatos del Hub reportan 11.766.034.176 parámetros de pesos completos, lo que concuerda con el modelo base de 12B. Existe una variante ligera `norwegian-decisions-4b` para equipos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Borealis Open 12B / Gemma 3), con codificador de imágenes |
| Parametros totales | 11.766.034.176 (metadatos del Hub); la model card lo denomina "12B" |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible como ventana de tokens; la model card indica entrada de texto de hasta 20.000 caracteres |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~8 GB); el repo incluye también pesos en formato safetensors según los metadatos del Hub |
| Idiomas soportados | nb (bokmål), nn (nynorsk), no, en |
| Licencia | gemma (Gemma Terms of Use; uso comercial permitido) |
| Formato de pesos | GGUF y safetensors (repo de 8,2 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Borealis Open 12B, un transformer multimodal de la familia Gemma 3 publicado por la National Library of Norway, con pesos sin modificar y solo cuantizados a Q4_K_M. La capa de decisión no reentrena el modelo: asigna una letra a cada opción, lee la probabilidad que el modelo asigna a cada letra, repite el proceso con las opciones en orden invertido para neutralizar el sesgo de posición y calibra las probabilidades resultantes. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación principal es el mecanismo de decisión con calibración y abstención: el campo `route` vale `auto` si la confianza supera el umbral (por defecto 0,91) y `review` en caso contrario, con motivos `low_confidence` o `truncated` (texto por encima del límite). También devuelve `prediction_set` (opciones que no pueden descartarse) y `expected_score` para preguntas de puntuación. La inferencia se ejecuta con llama.cpp localmente, con opción de apuntar a un servidor propio llama.cpp o vLLM mediante `server="http://..."`.

## Capacidades

- Clasificación zero-shot de texto en noruego (bokmål y nynorsk) e inglés, con preguntas de elección (2-26 opciones), sí/no y puntuación.
- Clasificación zero-shot de imágenes y multimodal texto+imagen; admite varias imágenes por consulta (hasta unas 25).
- Confianza calibrada (0-1) y enrutamiento automático (`auto`/`review`) con umbral configurable.
- Conjunto de predicción (`prediction_set`) y probabilidades por opción; puntuación esperada en preguntas de tipo score.
- Modo batch (`decide_batch`) para procesar múltiples entradas.
- API compatible con el endpoint Decisions de OpenAI (`/v1/decisions`) con preguntas `predicate`, `choice` y `score`.
- Ejecución local con privacidad total; opción de CPU (`device="cpu"`) o GPU.
- Modo ligero en Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`) solo para decisiones, sin confianza ni enrutamiento.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido; al cargar el GGUF directamente en apps de chat se obtiene el chat plano de Borealis.

## Casos de uso

- Enrutamiento de atención al cliente: clasificar mensajes entrantes (por ejemplo, "¿a qué equipo va esta incidencia: fraude, tarjeta o préstamo?") con confianza calibrada y enviar automáticamente los casos con confianza alta, derivando a revisión humana los dudosos. El umbral de 0,91 permite ajustar el equilibrio entre automatización y errores.
- Triaje de reclamaciones o solicitudes administrativas: usar preguntas de tipo score para priorizar por gravedad ("poco", "algo", "mucho") y obtener `expected_score` como métrica continua.
- Clasificación de documentos escaneados o capturas de pantalla: el soporte multimodal permite pasar una imagen (por ejemplo, una captura de una app que no funciona) junto con el texto y decidir la categoría del caso.
- Moderación o filtrado de contenido en noruego: preguntas sí/no sobre si un texto cumple una política, con abstención automática cuando la confianza es baja.
- Procesamiento por lotes de encuestas o formularios: `decide_batch` con varias preguntas por entrada para etiquetar respuestas abiertas en bokmål y nynorsk sin salir del entorno local.
- Automatización de flujos internos con requisitos de privacidad: al ejecutarse íntegramente en la máquina del usuario (GPU de 12 GB o CPU con 16 GB de RAM), es adecuado para datos sensibles que no pueden enviarse a APIs externas.
- Integración en pipelines existentes: el endpoint `/v1/decisions` compatible con la API de OpenAI permite sustituir llamadas a la nube por inferencia local manteniendo el esquema de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta datos de velocidad: aproximadamente 0,06 s por pregunta en una RTX 5070 Ti y aproximadamente 1 s en una CPU de 8 núcleos para textos cortos. No hay cifras de MMLU, HumanEval, GSM8K ni de precisión de clasificación.

## Requisitos de hardware

- VRAM estimada: GPU con 12 GB o más recomendada para el modelo cuantizado Q4_K_M (~8 GB de pesos más overhead del codificador de imágenes y del contexto).
- GPU recomendadas: la model card cita una RTX 5070 Ti como referencia (~0,06 s por pregunta). No se especifican otras GPU, pero por tamaño encaja en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- CPU: soportada con 16 GB de RAM; ~1 s por pregunta en CPU de 8 núcleos para textos cortos. La variante `norwegian-decisions-4b` está pensada para equipos sin GPU.
- Despliegue: paquete Python `norwegian_decisions` (rueda 2.4.1) que descarga el modelo y llama.cpp automáticamente; comando `norwegian-decisions serve` para el endpoint HTTP; Ollama para modo ligero; servidor propio llama.cpp o vLLM mediante la opción `server`.
- Latencia y throughput: ~0,06 s/pregunta en RTX 5070 Ti y ~1 s/pregunta en CPU de 8 núcleos (textos cortos); no se publica throughput en lote.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada | Ejecucion local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-12b | 12B | Texto, imagenes | Si, GPU recomendada | Si (Gemma Terms of Use) |
| norwegian-decisions-4b | 4B | Texto, imagenes | Si, CPU suficiente | Si |
| laya-multilingual | 0,3B | Texto | Si, CPU suficiente | Si |
| Zuse 9B / 27B | 9B, 27B | Texto | No, API de pago | Si, de pago |

La comparativa procede de la propia model card. Frente a `norwegian-decisions-4b`, el 12B ofrece mayor precisión a costa de requerir GPU; frente a `laya-multilingual` (0,3B) gana en capacidad multimodal y tamaño; frente a Zuse, la diferencia clave es la ejecución local sin API de pago y el enfoque específico en decisiones con calibración y abstención.

## Limitaciones y advertencias

- La calibración de la confianza se ha ajustado para que 0,9 corresponda a ~90 % de acierto; bajar el umbral por debajo de 0,91 aumenta la automatización pero también los errores.
- El límite de entrada es de 20.000 caracteres; los textos más largos se truncan y la ruta pasa a `review` con motivo `truncated`.
- El modelo está especializado en noruego (bokmål, nynorsk) e inglés; no se documenta rendimiento en otros idiomas.
- El modo Ollama es una versión ligera sin confianza ni enrutamiento y menos precisa que el paquete; la model card recomienda el endpoint cuando la respuesta importa.
- Cargar el GGUF directamente en aplicaciones de chat distintas del paquete da el chat plano de Borealis, no el comportamiento de decisión.
- Licencia Gemma Terms of Use: el uso comercial está permitido, pero sujeto a las condiciones de dicha licencia.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un clasificador con abstención, el riesgo principal es la clasificación errónea en casos de baja confianza si el umbral se fija demasiado bajo.
- El identificador del repo (`norwegian-decisions-548m`) no concuerda con el tamaño real de 12B; conviene verificar el artefacto descargado antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base Borealis Open 12B: https://huggingface.co/NbAiLab/borealis-open-12b
- Variante ligera norwegian-decisions-4b: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- laya-multilingual (comparativa): https://huggingface.co/convaiinnovations/laya-multilingual
- Zuse 9B (comparativa): https://huggingface.co/bineric/Zuse-9B
