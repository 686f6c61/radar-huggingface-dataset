# alphaedge-ai/gemma-3-270m-it-kat-16384

## Resumen

`gemma-3-270m-it-kat-16384` es una version podada (trimmed) de `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai`, optimizada para el idioma georgiano (codigo ISO `ka`). La poda se ha realizado mediante reduccion del vocabulario del tokenizador: de 262.144 tokens del modelo original se ha pasado a 16.384 tokens, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67% menos).

El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 de Google, con la misma cabeza de lenguaje y las mismas capas, pero con una matriz de embeddings y una capa de salida mucho mas pequenas. El objetivo es obtener un modelo conversacional muy ligero y de baja huella de memoria para inferencia en georgiano, manteniendo un comportamiento cercano al del modelo original en ese idioma.

La relevancia practica es acotada pero clara: es un modelo de 110,8 millones de parametros, con un repositorio de 0,2 GB, pensado para entornos con recursos muy limitados (CPU, GPUs de gama baja, dispositivos embebidos) y para un unico idioma. No es un modelo generalista multilingue: al haber eliminado los tokens poco frecuentes en georgiano, el rendimiento en otros idiomas puede degradarse de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only de Gemma 3) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo `16384` del nombre corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene pesos en safetensors; no se listan variantes GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | georgiano (`ka`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 0,2 GB, 40 descargas, 0 likes, creado el 2026-03-03 y actualizado el 2026-12-15. Modelo base: `google/gemma-3-270m-it`, con relacion `quantized` (segun metadatos del Hub).

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario del `google/gemma-3-270m-it` original. La tecnica de trimming consiste en identificar los tokens del vocabulario que aparecen con frecuencia en un corpus del idioma objetivo y eliminar el resto, recortando en consecuencia las filas de la matriz de embeddings de entrada y de la proyeccion de salida. En este caso el vocabulario pasa de 262.144 a 16.384 tokens, y el total de parametros baja de 268.098.176 a 110.811.776.

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al georgiano. No se indica en la informacion disponible que se haya realizado un reentrenamiento posterior a la poda, ni datos sobre RLHF, DPO o ajuste fino adicional tras el recorte. El modelo hereda por tanto las capacidades conversacionales del `gemma-3-270m-it` original, filtradas por el nuevo vocabulario.

La arquitectura subyacente es la de Gemma 3 en su variante de texto (`gemma3_text`), un transformer decoder-only con atencion causal. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion o innovaciones concretas de la variante de 270 millones de parametros.

## Capacidades

- Generacion de texto conversacional en georgiano, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento basico y respuesta a instrucciones heredados del modelo instruct original (`-it`), limitados por el tamano de 110,8 millones de parametros.
- Generacion de codigo y matematicas: capacidad muy limitada por el tamano del modelo y por el vocabulario reducido, que probablemente no cubre bien tokens de programacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al georgiano; el propio autor advierte que el rendimiento en otros idiomas puede ser deficiente porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el tag `gemma3_text` indica que es la variante solo texto.

## Casos de uso

- Generacion de texto en georgiano en entornos con recursos muy limitados: con 110,8 millones de parametros y un repo de 0,2 GB, el modelo puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto y chat basico en georgiano.
- Prototipado rapido de asistentes conversacionales en georgiano: la plantilla de chat y la herencia del modelo instruct permiten montar un chatbot de un solo turno o multi-turno sencillo con `transformers` en pocas lineas de codigo.
- Clasificacion y etiquetado de texto georgiano: el modelo puede usarse como base para tareas de generacion condicionada (resumen corto, reescritura, extraccion simple) en corpus en georgiano, con la ventaja de su baja huella de memoria.
- Inferencia en dispositivos embebidos o edge: el tamano reducido del vocabulario y de los parametros lo hace candidato para despliegues en dispositivos con poca RAM, siempre que el caso de uso sea en georgiano.
- Experimentacion academica sobre poda de vocabulario: el modelo sirve como caso de estudio reproducible de la tecnica de trimming aplicada a un modelo instruct de la familia Gemma 3, con dataset y blog de referencia publicados.
- Servicio de generacion de texto de bajo coste via TGI o endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` indican que el modelo esta preparado para desplegarse en infraestructura de inferencia estandar de Hugging Face.
- Traduccion o adaptacion de contenidos en georgiano: con un contexto y una calidad limitados por el tamano, puede utilizarse para borradores o preprocesado de textos en georgiano antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de comparacion entre el modelo original y el podado (tamano de vocabulario y numero de parametros), sin metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, un modelo de 110,8 millones de parametros en precision de 16 bits ocupa aproximadamente 0,22 GB solo en pesos, a lo que hay que sumar la cache KV y el overhead del runtime.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es apto para GPUs de gama baja y para CPU.
- Cabe en GPU consumer: si, por el tamano del modelo (110,8 millones de parametros, repo de 0,2 GB) es esperable que quepa en practicamente cualquier GPU consumer, aunque no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag del Hub) y endpoints compatibles (`endpoints_compatible`). No se mencionan variantes GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kat-16384` | 110.811.776 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (40 descargas) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados por trimming | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base `google/gemma-3-270m-it`: el podado reduce el vocabulario un 93,75% y los parametros un 58,67%, a cambio de especializarse en georgiano y perder cobertura en otros idiomas. No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (modelos instruct de ~100 millones de parametros especializados en georgiano) para ampliar la tabla.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede no funcionar bien en otros idiomas distintos del georgiano, ya que se eliminaron del vocabulario los tokens poco frecuentes en el idioma seleccionado.
- La poda de vocabulario puede degradar tareas que dependan de tokens especiales, simbolos, codigo o caracteres poco frecuentes en georgiano, aunque no se aportan metricas que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo de 110,8 millones de parametros, es esperable una capacidad limitada de razonamiento y factualidad, pero no se aportan datos concretos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo deriva de `google/gemma-3-270m-it` y no esta afiliado ni respaldado por Google. Deben revisarse los terminos de Gemma antes de cualquier uso comercial.
- El modelo se publica bajo el usuario `alphaedge-ai` con pocas descargas (40) y 0 likes, por lo que no hay evidencia comunitaria de calidad ni de mantenimiento continuado.
- No se documentan en la informacion disponible la longitud de contexto efectiva, los tipos de cuantizacion soportados ni datos de rendimiento, lo que limita la evaluacion previa a produccion.
- El tag `base_model_relation: quantized` en los metadatos del Hub debe interpretarse con cautela: la poda descrita en la model card es de vocabulario (trimming), no una cuantizacion numerica de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kat-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de la model card: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-270m-it-16384.png
