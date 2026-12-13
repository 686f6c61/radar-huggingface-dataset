# infosave/d1-2B-cmf

## Resumen

d1-2B-cmf es un empaquetado cuantizado del modelo LiquidAI/d1-2B, un modelo de decisión de 2B parámetros (denominado "System One" por el autor) construido sobre la arquitectura LFM3-VL-2B de Liquid AI. A diferencia de un modelo generativo convencional, d1-2B responde preguntas con nombre sobre un estado (texto, JSON o imágenes) en un único forward pass, devolviendo respuestas tipadas con probabilidades calibradas y sin generar tokens de salida. Lo publica el usuario infosave como ficheros CMF (un formato propio) que se ejecutan con cortiq, un motor de inferencia escrito en Rust sin Python ni frameworks de machine learning.

El modelo base, LiquidAI/d1-2B, es un modelo de 2B parámetros con capacidades de visión (pipeline image-text-to-text) y soporte para 16 idiomas. Esta versión cuantizada ofrece dos variantes: q8_2f (pesos a 8 bits, codificador visual a 16 bits, 2,14 GB) y q4tp (pesos a 4 bits, codificador visual a 16 bits, 1,31 GB). Ambas incluyen una calibración (calibration.json) embebida en el fichero y aplicada a cada respuesta.

La relevancia de este lanzamiento radica en su enfoque: en lugar de generar texto libre, el modelo clasifica, extrae y estima directamente desde el estado de entrada, lo que reduce la latencia (19 ms por pregunta en una A100 con CUDA) y elimina el riesgo de alucinación generativa en tareas de decisión estructurada. Está pensado para escenarios de enrutamiento, clasificación y extracción de datos donde se necesita una respuesta determinista y calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL-2B (modelo de decisión "System One" sobre base Liquid AI, con codificador visual) |
| Parametros totales | 2B (modelo base LiquidAI/d1-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (pesos 8 bits, vision 16 bits) y q4tp (pesos 4 bits, vision 16 bits) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | CMF (ficheros propios del motor cortiq) |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/d1-2B, un modelo de 2B parámetros de la familia LFM3-VL-2B de Liquid AI, con torre de visión y pipeline image-text-to-text. La innovación principal de esta variante no está en la arquitectura del transformer en sí, sino en el modo de inferencia: el modelo no decodifica tokens de forma autorregresiva, sino que realiza un único forward pass para responder preguntas tipadas (sí/no, elección múltiple, puntuación ordinal, extracción de texto/número/fecha, estimación con intervalo y detección de cajas en imágenes). El autor lo describe como "System One", en referencia a un razonamiento rápido e intuitivo de un solo paso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La versión CMF añade una calibración (calibration.json) que se aplica a todas las respuestas para producir probabilidades calibradas. Según la model card, la conversión a f16 coincide con el checkpoint bf16 ejecutado en float32 por Transformers con un error de aproximadamente 1e-6 en cada probabilidad, y las variantes q8_2f y q4tp reproducen las respuestas del original en 19 de 19 preguntas de cuatro peticiones de prueba, con una diferencia máxima de probabilidad de 0,014 y 0,07 respectivamente.

## Capacidades

- Decisión y clasificación: responde preguntas de tipo sí/no (noul) con probabilidad P(yes), elección única entre opciones con descripciones, elección múltiple y puntuación ordinal de 2 a 10 niveles.
- Extracción de datos: extrae valores de texto, números y fechas desde un estado, devolviendo el valor, el span y un indicador de encontrado.
- Estimación numérica: para preguntas de tipo number con rango y paso, devuelve la mediana y un intervalo p10-p90.
- Visión: detección de objetos y cajas (box/boxes) en imágenes, con coordenadas como fracciones y confianza; soporta preguntas de conteo y localización.
- Entrada multimodal: acepta estado en texto, JSON o imagen (ruta local, data URL o URL HTTP(S)).
- Multilingüe: 16 idiomas declarados, incluido el español.
- Sin generación de tokens: todas las respuestas se obtienen en un forward pass, lo que elimina la decodificación autorregresiva.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica un ticket entrante en equipos (billing, shipping, technical) con probabilidades por categoría, como muestra el ejemplo de la model card; es adecuado porque devuelve una distribución calibrada en una sola pasada y con latencia de milisegundos.
- Extracción de campos de facturas: usando preguntas de tipo text, number y date sobre un estado JSON o texto, se pueden extraer importes, fechas y referencias sin generar texto libre, reduciendo el riesgo de alucinación.
- Moderación y triaje de contenido: preguntas de tipo noul (sí/no) permiten decidir si un texto cumple una política concreta, con una probabilidad calibrada que facilita umbrales configurables.
- Análisis de imágenes en inspección: preguntas de tipo box y boxes permiten localizar y contar objetos en una imagen (por ejemplo, 640×360 en 91 ms en A100 con CUDA), útil en pipelines de visión industrial o verificación documental.
- Puntuación de riesgo o calidad: preguntas de tipo score con niveles ordenados permiten asignar una valoración ordinal (por ejemplo, gravedad de una incidencia) con mediana y distribución de probabilidades.
- Estimación de magnitudes con incertidumbre: preguntas de tipo number con rango devuelven mediana e intervalo p10-p90, adecuado para estimaciones de cantidades o plazos donde se necesita una medida de incertidumbre.
- Despliegue en hardware de consumo: gracias a las variantes de 1,31 GB y 2,14 GB y al motor cortiq, puede ejecutarse en un MacBook Air M4 vía Metal (80 ms por pregunta) o en GPUs de consumo con Vulkan/DX12.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí proporciona medidas de latencia y fidelidad de cuantización:

| Metrica | q8_2f | q4tp |
|---|---|---|
| Tamano del fichero | 2,14 GB | 1,31 GB |
| Respuestas identicas al original (4 peticiones, 19 preguntas) | 19 de 19 | 19 de 19 (una estimacion con 2 pasos de diferencia) |
| Diferencia maxima de probabilidad vs. bf16 en float32 | 0,014 | 0,07 |

Latencia en A100 40 GB con CUDA (cortiq 0.9.41, mediana de 30):

| Peticion | q8_2f | q4tp |
|---|---|---|
| 1 pregunta (43 tokens) | 19 ms | 19 ms |
| 3 preguntas (123 tokens) | 32 ms | 32 ms |
| 5 preguntas (228 tokens) | 63 ms | 64 ms |
| Imagen 640×360 + 4 preguntas (580 tokens) | 91 ms | 90 ms |

Latencia en MacBook Air M4 (GPU de 10 nucleos, Metal, cortiq 0.9.41):

| Peticion | q4tp | q8_2f |
|---|---|---|
| 1 pregunta (43 tokens) | 80 ms | 83 ms |
| 3 preguntas (123 tokens) | 151 ms | 153 ms |
| 5 preguntas (228 tokens) | 290 ms | 310 ms |
| Imagen 640×360 + 4 preguntas (580 tokens) | 0,86-0,90 s | 0,86-0,90 s |

Codificador visual (tiempo propio dentro de una peticion con imagen): 33 ms (640×360) y 45 ms (640×480) en A100 con CUDA; 57 ms y 66 ms en A100 con Vulkan; 0,15 s y 0,20 s en MacBook Air M4 con Metal.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,31 GB para q4tp y 2,14 GB para q8_2f (tamano de fichero); la VRAM real debe sumar margen para activaciones y codificador visual.
- GPU recomendadas: NVIDIA A100 (40 GB) y A40 (48 GB) con resultados publicados; RTX A5000 (24 GB) con q4tp (39-41 ms para dos preguntas sobre un estado de 88 tokens); cualquier GPU NVIDIA, AMD o Intel compatible con Vulkan/DX12; NVIDIA también vía CUDA; Apple silicon vía Metal.
- Cabe en GPU de consumo: sí, dado el tamano de 1,31-2,14 GB, aunque no se publican mediciones especificas en GPUs de consumo.
- Opciones de despliegue: motor cortiq (CLI `cortiq system-one` y servidor `cortiq serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es propio de cortiq.
- Latencia y throughput: 19 ms por pregunta en A100 con CUDA; 80 ms en MacBook Air M4 con Metal; el primer arranque en CUDA tarda 1,7 s en subir los pesos.
- Requisitos de software: cortiq 0.9.41 o posterior; para CUDA, compilar con `--features cuda` y disponer del driver NVIDIA y las librerias CUDA 12.x.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento con alternativas. A continuacion se comparan caracteristicas estructurales con el modelo base sin cuantizar y con la variante de mayor precision:

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| infosave/d1-2B-cmf (q8_2f) | 2B | no disponible | CMF, 2,14 GB | lfm1.0 | Decision cuantizada 8 bits |
| infosave/d1-2B-cmf (q4tp) | 2B | no disponible | CMF, 1,31 GB | lfm1.0 | Decision cuantizada 4 bits |
| LiquidAI/d1-2B (base) | 2B | no disponible | bf16 (Transformers) | lfm1.0 | Decision en precision original |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; solo responde preguntas tipadas sobre un estado.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso; el enfoque es de un unico forward pass.
- La cuantizacion q4tp puede desviarse del original: una estimacion numerica resulto con 2 pasos de diferencia y la diferencia maxima de probabilidad es de 0,07 frente a 0,014 en q8_2f.
- La licencia lfm1.0 es una licencia "other" con nombre propio; es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial antes de desplegar en produccion.
- El formato CMF y el motor cortiq son propios del autor; no hay interoperabilidad declarada con ecosistemas como Transformers, vLLM o llama.cpp.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la documentacion proporcionada.
- La longitud de contexto no esta disponible, lo que limita la planificacion de estados de entrada largos.
- El repositorio tiene 63 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/d1-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio del motor y formato CMF: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
