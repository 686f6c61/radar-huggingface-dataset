# lee851104/petter-intake-siglip2-lora

## Resumen

`lee851104/petter-intake-siglip2-lora` es un adaptador LoRA sobre el codificador visual de `google/siglip2-so400m-patch14-384`, entrenado para clasificar atributos de animales de compañía (especie, pelaje, edad y tamaño) a partir de fotografías tomadas en el momento de ingreso en un refugio. Lo desarrolla el usuario de Hugging Face `lee851104` como parte de la propuesta "收容助手" (asistente de admisión) presentada al programa AI for Pets de Royal Canin en 2026.

El sistema completo combina un detector Ultralytics YOLO11n (preentrenado en COCO, filtrado a las clases gato y perro) que recorta el animal y extrae seis características de proporción del recuadro, con el codificador visual de SigLIP2 afinado mediante LoRA y una cabeza multitarea (`heads.pt`) que predice los cuatro campos. Cada campo lleva una temperatura de calibración y un umbral de confianza derivado del conjunto de validación: solo se rellena automáticamente cuando la precisión en ese umbral alcanza el 95 %, y el resto pasa a revisión humana.

La relevancia práctica está en el diseño "humano en el bucle": el modelo no pretende sustituir al personal del refugio, sino reducir el trabajo de registro de fichas. La evaluación se hizo con partición por refugio (train 3.485 imágenes, val 299, test 300) para evitar fuga de datos entre centros, y el conjunto de test contiene refugios nunca vistos durante el entrenamiento ni la calibración de umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el codificador visual de SigLIP2 (ViT, `google/siglip2-so400m-patch14-384`) + cabeza multitarea `heads.pt`; detector externo YOLO11n para recorte |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA y las cabezas; el tamaño del repo figura como 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no generativo) |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Chino (zh) en las etiquetas de clase y la documentación |
| Licencia | Apache-2.0 (el detector YOLO11n externo es AGPL-3.0 y no se incluye en el repositorio) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y `heads.pt` (PyTorch) |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, `yolo11n.pt` (COCO, solo clases cat y dog) detecta y recorta el animal para eliminar el fondo de jaula y produce seis características de proporción del recuadro. Segundo, el recorte pasa por el codificador visual de SigLIP2-SO400M (patch 14, resolución 384) con el adaptador LoRA de este repositorio. Tercero, `heads.pt` resuelve cuatro tareas: `kind` (gato/perro), `coat` (8 clases: naranja, negro, blanco, atigrado, calicó, esmoquin, marrón, gris), `age` (joven/adulto) y `size` (pequeño/mediano/grande). La predicción de pelaje está condicionada a la probabilidad de especie, y edad y tamaño incorporan además las características de proporción del recuadro.

Los datos provienen del conjunto abierto de animales en adopción del Ministerio de Agricultura de Taiwán (fotos y campos de registro de refugios públicos). La partición se hizo por nombre de refugio: 3.485 imágenes de entrenamiento, 299 de validación y 300 de test, con refugios del test ausentes en entrenamiento y en la calibración de umbrales. El entrenamiento se ejecutó en Google Colab Pro con una NVIDIA L4. El archivo `meta.json` guarda la temperatura de cada campo y el umbral de autocompletado al 95 %; el campo `size` tiene umbral 1.01 (siempre revisión humana) y el campo de oreja cortada no está entrenado y se envía siempre a revisión.

## Capacidades

- Clasificación de especie (gato/perro) sobre fotografías de animales en refugio.
- Clasificación de pelaje en 8 clases condicionada a la especie predicha.
- Clasificación de edad en dos categorías (joven/adulto).
- Clasificación de tamaño en tres categorías (pequeño/mediano/grande), aunque con umbral de autocompletado desactivado.
- Detección y recorte automático del animal mediante YOLO11n para eliminar el fondo de jaula.
- Calibración de confianza por campo con umbrales derivados de validación y salida `need_confirm` para enrutar a revisión humana.
- No soporta generación de texto, tool calling, agentes, visión generativa, audio ni razonamiento multi-paso.

## Casos de uso

- Registro de admisión en refugios: el operador sube una foto del animal al ingresar y el modelo propone especie, pelaje, edad y tamaño; los campos con confianza suficiente se rellenan solos y el resto se marca para confirmación, reduciendo el tiempo de alta de ficha.
- Triaje de especie en flujos de alta volumen: con una precisión del 99,7 % en `kind` y autocompletado del 100 % al umbral, permite separar gatos y perros automáticamente antes de asignar jaula o protocolo sanitario.
- Etiquetado asistido de pelaje para catálogos de adopción: el campo `coat` alcanza 91,5 % de precisión y macro-F1 de 0,834, pero solo el 7 % supera el umbral de autocompletado, de modo que se usa como sugerencia que el personal acepta o corrige.
- Estimación de edad para clasificar cachorros frente a adultos: `age` tiene 92,0 % de precisión y autocompleta el 90 % de los casos con una precisión del 95,5 % en la parte autocompletada, útil para decidir protocolos de vacunación o socialización.
- Integración en el formulario de la aplicación del refugio: la salida estructurada por campos (`fields`, `need_confirm`) encaja directamente en un formulario web con casillas prellenadas y resaltado de los campos dudosos.
- Monitorización de calidad del dato: al registrar qué campos se autocompletan y cuáles se corrigen, el refugio puede auditar la tasa de error real y ajustar los umbrales de `meta.json` sin reentrenar.
- Demostración interactiva para evaluación por terceros: el Space `lee851104/petter-intake-demo` permite probar el pipeline completo con una imagen propia antes de adoptarlo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (300 imágenes, refugios no vistos en entrenamiento ni calibración):

| Campo | Precisión | Macro-F1 | % autocompletado al umbral | Precisión en la parte autocompletada |
|---|---|---|---|---|
| Especie (`kind`) | 99,7 % | 0,993 | 100 % | 100,0 % |
| Pelaje (`coat`) | 91,5 % | 0,834 | 7 % | 100,0 % |
| Edad (`age`) | 92,0 % | 0,863 | 90 % | 95,5 % |
| Tamaño (`size`) | 59,7 % | 0,520 | 0 % (siempre revisión) | No aplica |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla de evaluación propia; no hay comparación con MMLU, HumanEval, GSM8K ni similares porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una NVIDIA L4 (24 GB) en Google Colab Pro, lo que sugiere que la inferencia cabe holgadamente en una GPU de gama media.
- El backbone SigLIP2-SO400M (aproximadamente 400 M de parámetros en el codificador visual) más el adaptador LoRA y las cabezas requieren del orden de 1 a 2 GB en fp16, además del detector YOLO11n, que es muy ligero; esta cifra es una estimación a partir del tamaño del backbone, no un dato publicado.
- GPU recomendadas: NVIDIA L4 (la usada en entrenamiento), T4, RTX 3090/4090 o superiores; también cabe en GPU de consumo con 8 GB o más en fp16.
- Opciones de despliegue: el repositorio se carga con la librería `peft` y el script `intake_model.py` del Space, que descarga los pesos automáticamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lee851104/petter-intake-siglip2-lora` | LoRA sobre SigLIP2 + YOLO11n + cabezas | No disponible (backbone ~400 M) | No aplica | Especie 99,7 %, pelaje 91,5 %, edad 92,0 %, tamaño 59,7 % (test propio) | Apache-2.0 (YOLO11n AGPL-3.0) | Hugging Face, Space de demo |
| `google/siglip2-so400m-patch14-384` | Modelo base visión-lenguaje | ~400 M (codificador visual) | No aplica | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Clasificadores de especies/razas genéricos (p. ej. ImageNet) | CNN/ViT de clasificación | Variable | No aplica | No disponible en la información proporcionada | Variable | Hugging Face, torchvision |

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparativa se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con fotografías de refugios públicos de Taiwán; el rendimiento en otros entornos de captura (iluminación, ángulo, fondo) no está validado.
- El campo `size` tiene una precisión del 59,7 % y macro-F1 de 0,520, y su umbral está fijado en 1,01 para que siempre lo confirme una persona; no debe usarse para decisiones automáticas.
- El campo de oreja cortada no está entrenado y se envía siempre a revisión humana.
- El campo `coat` solo autocompleta el 7 % de los casos al umbral del 95 %; el resto requiere confirmación, por lo que el ahorro de tiempo en esa tarea es limitado.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con confianza alta fuera de la distribución de entrenamiento; la calibración de temperaturas y umbrales se hizo sobre datos de refugios taiwaneses y puede no transferir a otros dominios.
- Dependencia de un detector externo YOLO11n bajo licencia AGPL-3.0 que no se incluye en el repositorio y se descarga en tiempo de ejecución: el uso comercial del pipeline completo debe revisar las obligaciones de AGPL-3.0, aunque el adaptador LoRA sea Apache-2.0.
- El modelo es un auxiliar de registro; la model card indica explícitamente que el resultado final debe ser confirmado por personal del refugio.
- Solo hay documentación en chino; no se declaran otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lee851104/petter-intake-siglip2-lora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/lee851104/petter-intake-demo
- Script de inferencia del Space: https://huggingface.co/spaces/lee851104/petter-intake-demo/blob/main/intake_model.py
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
