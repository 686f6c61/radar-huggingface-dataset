# heyanzhuo/kandinsky-sr-fluxdec-pruned

## Resumen
`kandinsky-sr-fluxdec-pruned` es un decodificador VAE ONNX de 6,62 millones de parámetros desarrollado por el usuario heyanzhuo, concebido como reemplazo directo ("drop-in replacement") del fichero `taef1_dec_576x704.bin`. Aplica un decodificador FLUX destilado y podado sobre latentes, por lo que actúa como componente de superresolución y decodificación de latentes rápida en lugar de un modelo generativo completo. El problema que resuelve es la decodificación pesada del VAE de FLUX (49,55M parámetros) con un coste mucho menor: el autor declara un fichero de 0,1 GB en el repositorio y un modelo de 6,62M parámetros.

Se entrenó mediante destilación de características en 4 etapas frente al decodificador VAE completo de FLUX, con pérdidas LPIPS sobre rostro y tira dual de ojos y con un 50% de adaptación de latentes del estudiante (denominado `0.75B Student`). Los resultados publicados en la model card alcanzan 33,52 dB de PSNR de validación frente al decodificador FLUX completo y un LPIPS de 0,06633 (0,09789 en latentes del estudiante), con 12 épocas y 22.488 pasos a batch 16 en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 323,1 minutos.

Es relevante ahora por su encaje en pipelines de inferencia de alta velocidad basados en latentes FLUX y por su orientación explícita a `onnx` y al runtime `qnn` (Qualcomm/QNN NPU), es decir, ejecución en hardware de dispositivo o aceleradores especializados sin depender del VAE completo. La disponibilidad pública es muy incipiente: 6 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `pruned_flux`, canales `[256, 192, 96, 48]`; decodificador VAE con destilación de características en 4 etapas |
| Parametros totales | 6,62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/VAE, no texto) |
| Tipos de cuantizacion | no disponible en la model card; el tag `qnn` sugiere despliegue sobre Qualcomm QNN, sin cifras de bit-width declaradas |
| Idiomas soportados | no disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | `other` |
| Formato de pesos | ONNX (`onnx` en los tags); fichero de destino de integración: `taef1_dec_576x704.bin` |

Datos adicionales declarados: GPU de entrenamiento NVIDIA RTX PRO 6000 Blackwell Server Edition, 12 épocas, 22.488 pasos, batch 16, tiempo de entrenamiento 323,1 minutos, tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento
El modelo es un decodificador VAE podado de la familia FLUX con configuración de canales `[256, 192, 96, 48]` y 6,62 millones de parámetros, exportado en ONNX. Se distingue de una cuantización estándar del VAE original porque la reducción de capacidad se obtiene por poda de canales y posterior destilación: el estudiante (6,62M) imita la salida del decodificador VAE completo de FLUX (49,55M), esto es, una relación de compresión de aproximadamente 7,5 veces en parámetros.

El entrenamiento usa destilación de características en cuatro etapas contra el decodificador FLUX completo. Las pérdidas beligerantes son LPIPS sobre región facial y sobre una tira dual de ojos, junto con un 50% de adaptación de latentes del estudiante de 0,75B mencionada en la model card. La receta se ejecutó 12 épocas, equivalente a 22.488 pasos con batch 16, en una RTX PRO 6000 Blackwell Server Edition, con un tiempo total de 323,1 minutos. No se informa en la model card de la composición del dataset, del número de imágenes de entrenamiento ni de mecanismos de refuerzo a partir de retroalimentación humana; tampoco se documenta en la información disponible el detalle de la función de pérdida completa ni la estrategia de poda (magnitud, destilación guiada por pasos o similar).

## Capacidades
- Decodificación de latentes FLUX a imagen: sustituye al decodificador VAE de FLUX en el pipeline, con foco en la resolución `576x704` indicada por el fichero de referencia `taef1_dec_576x704.bin`.
- Superresolución y reconstrucción de detalle: las pérdidas LPIPS sobre rostro y tira dual de ojos apuntan a preservar detalle facial (ojos) en la reconstrucción.
- Ejecución en ONNX: el formato permite inferencia con ONNX Runtime y otras cadenas compatibles, sin reimplementar el modelo.
- Orientación a aceleración `qnn`: el tag indica soporte o intención de soporte para el runtime QNN de Qualcomm, pensado para NPU de dispositivos.
- Aligeramiento de memoria y cómputo: 6,62M parámetros frente a 49,55M del decodificador completo.
- No disponible: capacidad de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión por chat, audio o modo de razonamiento prolongado. No es un modelo de lenguaje y la model card no declara ninguna de esas capacidades.

## Casos de uso
- Integración directa en un pipeline FLUX existente: sustituir `taef1_dec_576x704.bin` por este decodificador podado para reducir el coste del paso de decodificación en producción, manteniendo la interfaz de latentes FLUX; la propia model card lo define como reemplazo directo.
- Generación de retratos o imágenes de personas en dispositivos: las pérdidas LPIPS sobre rostro y ojos están diseñadas para escenarios donde el detalle facial es crítico (fotografía de identidad, avatares, retoque), y el recorte de parámetros facilita la ejecución en hardware limitado.
- Despliegue en NPU de dispositivos Qualcomm: el tag `qnn` y la exportación ONNX permiten ejecutar la decodificación en NPU móviles o de borde dentro de aplicaciones de cámara o edición local sin servidor.
- Superresolución en procesos por lotes: con 33,52 dB de PSNR frente al decodificador completo, puede usarse como etapa de reconstrucción en servicios batch de ampliación de imagen donde el coste por muestra y la latencia importan más que la fidelidad máxima.
- Servicios de inferencia con memoria restringida: cargar 6,62M de parámetros en lugar de 49,55M reduce la huella del decodificador en GPUs de gama media o en contenedores con cuotas de VRAM estrictas.
- Prototipado y pruebas A/B de pipelines de generación: al ser un sustituto compatible, permite medir el impacto en métricas perceptuales (LPIPS) y en PSNR frente a la versión completa antes de adoptarlo, usando como referencia los valores publicados de validación.

## Benchmarks y rendimiento
Los únicos datos publicados en la model card son métricas de reconstrucción en validación frente al decodificador FLUX completo:

| Metrica | Valor |
|---|---|
| PSNR de validacion vs Full FLUX-Dec | 33,52 dB (mejor valor) |
| LPIPS de validacion vs Full FLUX-Dec | 0,06633 (mejor valor) |
| LPIPS en latentes del estudiante | 0,09789 (mejor valor) |
| Epocas / pasos / batch | 12 / 22.488 / 16 |
| Tiempo de entrenamiento | 323,1 min |
| GPU de entrenamiento | NVIDIA RTX PRO 6000 Blackwell Server Edition |

No hay en la información disponible resultados de benchmarks generales (tipo MMLU, HumanEval, GSM8K u otros), ni comparativas con decodificadores alternativos como TAESD, Deco o el propio VAE de FLUX en condiciones equivalentes de cuantización. El benchmark de PSNR/LPIPS no detalla el conjunto de validación, el número de imágenes ni la resolución exacta empleada.

## Requisitos de hardware
- Tamaño del repositorio: 0,1 GB; el peso en memoria de inferencia depende del export ONNX y de su cuantización, no documentada.
- Con 6,62M parámetros, la huella de pesos es muy inferior a la del VAE completo de FLUX (49,55M parámetros), por lo que cabe con holgura en cualquier GPU de consumo actual siempre que el tamaño de la imagen no agote la memoria de activaciones; no se publican cifras exactas de VRAM.
- GPU de entrenamiento declarada: NVIDIA RTX PRO 6000 Blackwell Server Edition. No se indican requisitos mínimos de GPU para inferencia.
- Aceleradores objetivo según tags: dispositivos con runtime QNN (NPU de Qualcomm). También ejecutable sobre CPU/GPU mediante ONNX Runtime, sin datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime y QNN son las vías coherentes con el formato y los tags; no hay confirmación en la información disponible de soporte directo en vLLM, llama.cpp, Ollama o TGI, que en general no cubren este tipo de decodificador VAE.
- Latencia y throughput: no disponibles; no se informan tiempos de inferencia por imagen ni resoluciones por segundo.
- La sección de benchmarks sugiere un preprocesado a resolución `576x704` (por el nombre del fichero objetivo), pero no se detallan los requisitos de memoria de activación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / funcion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `kandinsky-sr-fluxdec-pruned` (este) | 6,62 M | Decodificador VAE/SR de latentes FLUX, `576x704`, ONNX/QNN | `other` | Repo de 0,1 GB, 6 descargas, 1 like |
| Decodificador VAE completo de FLUX | 49,55 M | Decodificacion de latentes FLUX | no disponible en la informacion proporcionada | Referencia citada en la model card |
| `taef1_dec_576x704.bin` | no disponible | Decodificador TAESD/TAEF alternativo que este modelo reemplaza | no disponible | Fichero citado como destino de sustitucion |
| TAESD / decodificadores ligeros de SDXL | no disponible en la informacion proporcionada | Decodificacion rapida de latentes | no disponible | no disponible |

La comparativa por parámetros es la única contrastable: este modelo supone aproximadamente un 13,4% de los parámetros del decodificador FLUX completo (6,62M frente a 49,55M). No se dispone en la información proporcionada de contexto, benchmarks ni licencias de los decodificadores alternativos, por lo que no se puede establecer una comparación cuantitativa de calidad o velocidad frente a TAEF, TAESD o los VAE estándar de SDXL.

## Limitaciones y advertencias
- Licencia `other`: no hay texto de licencia incluido en la model card; es imprescindible revisar los términos en el repositorio o contactar con el autor antes de cualquier uso comercial.
- Repositorio con tracción mínima (6 descargas, 1 like): no hay evidencia comunitaria sobre estabilidad, compatibilidad real con pipelines FLUX ni reportes de fallos.
- Es un decodificador VAE, no un modelo generativo ni de lenguaje; no sirve para tareas de texto, diálogo, tool calling, agentes o razonamiento, aunque comparta la etiqueta `flux`.
- No se documenta el conjunto de entrenamiento ni su composición: existe riesgo de sesgos en la reconstrucción facial (las pérdidas enfatizan rostro y ojos, lo que puede penalizar la calidad en otras regiones de la imagen).
- El foco en LPIPS facial sugiere una especialización que puede traducirse en menor fidelidad fuera de retratos, muebles, paisajes o texturas finas; no hay métricas desglosadas por tipo de contenido.
- Las métricas publicadas (33,52 dB PSNR, 0,06633 LPIPS) no especifican conjunto de validación, número de imágenes ni resolución exacta, por lo que no son directamente reproducibles con la información disponible.
- No se detalla el tipo de cuantización empleado ni el runtime exacto; la vía QNN puede implicar dependencias de herramientas propietarias y versiones concretas de SDK.
- La sustitución "drop-in" de `taef1_dec_576x704.bin` debe validarse interfaz de entrada/salida (normalización de latentes, escalado, formato de tensores) antes de usarla en producción.
- No hay información sobre rendimiento en hardware diferente al de entrenamiento ni sobre compatibilidad con versiones recientes de ONNX Runtime, drivers o SDK de QNN.

## Enlaces
- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-fluxdec-pruned
- Fichero de referencia citado en la model card: `taef1_dec_576x704.bin`
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
