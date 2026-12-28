# heyanzhuo/kandinsky-sr-075b-student-finishing

## Resumen

Kandinsky-SR-075B-Student-Finishing es un modelo de superresolución de imágenes de tipo student, destilado a partir de Kandinsky-ImageSR-2.0-Flash hacia un estudiante perceptual de 0,75B parámetros (778,36M, 31 capas) orientado a la mejora de rostros y ojos. Lo publica el usuario de Hugging Face heyanzhuo y se distribuye en formato ONNX con licencia "other" (no estándar), con un repositorio de 12,5 GB.

El modelo resuelve el problema de superresolución de alta fidelidad perceptiva con un coste computacional reducido: parte de una arquitectura pura Global-SDPA a resolución 576x704 y se entrena con una pérdida latente ponderada por rostro y ojo (face_w=2.5, eye_w=5.0) combinada con LPIPS espacial extremo a extremo (VGG16) y pérdida de Charbonnier. La decodificación se realiza con TAEF1-Dec sobre la predicción latente frente al FLUX-Dec del objetivo, de forma que el estudiante compensa directamente el decodificador y afila ojos y piel.

Su relevancia actual es acotada pero específica: es un ejemplo de destilación de un modelo de superresolución generativo a un estudiante compacto con etiquetado QNN (Qualcomm Neural Network), lo que apunta a despliegue en dispositivos con aceleración NPU. No obstante, el repositorio no incluye benchmarks comparativos públicos ni información sobre idiomas o pipeline estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Global-SDPA pura (resolucion de trabajo 576x704), destilado de Kandinsky-ImageSR-2.0-Flash |
| Parametros totales | 778,36M (0,75B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (repo en ONNX; tags incluyen qnn) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | other (licencia no estándar; consultar términos del autor) |
| Formato de pesos | ONNX |
| Capas | 31 |
| Resolucion de entrenamiento | 576x704 |
| Tamano del repositorio | 12,5 GB |
| Fecha de creacion | 2026-12-27 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El estudiante adopta una arquitectura transformer con atención global SDPA (Scaled Dot-Product Attention) pura, sin mecanismos de atención lineal ni híbridos SSM, con 31 capas y 778,36M parámetros. Se destila desde Kandinsky-ImageSR-2.0-Flash y opera sobre pares de latentes de 576x704. El entrenamiento se realizó durante 10 épocas planificadas, con 4 épocas y 4996 pasos efectivos completados con un batch efectivo de 24, sobre el conjunto `heyanzhuo/kandinsky-sr-flash-latents` (29.998 pares latentes), en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 129,6 minutos.

La innovación técnica principal es la función de pérdida: una pérdida latente ponderada por rostro y ojo (face_w=2.5, eye_w=5.0), combinada con LPIPS espacial extremo a extremo usando VGG16 y pérdida de Charbonnier. El decodificador TAEF1-Dec se aplica a la predicción latente z_pred y se compara frente a FLUX-Dec(z_target), de modo que el estudiante aprende a compensar las diferencias del decodificador TAEF1-Dec y a producir rostros y ojos más nítidos. No se documenta el uso de RLHF ni DPO (no aplicable a un modelo de superresolución).

## Capacidades

- Superresolución de imágenes a resolución de trabajo 576x704 con foco en fidelidad perceptual.
- Mejora específica de rostros y ojos mediante pérdida ponderada (face_w=2.5, eye_w=5.0).
- Compensación del decodificador TAEF1-Dec frente a FLUX-Dec para afinar piel y detalles faciales.
- Destilación de un modelo mayor (Kandinsky-ImageSR-2.0-Flash) a un estudiante compacto de 0,75B.
- Exportación en ONNX con etiquetado QNN, orientada a despliegue en NPU Qualcomm.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (modelo de imagen).

## Casos de uso

- Restauración de retratos en aplicaciones móviles: el estudiante de 0,75B en ONNX con etiquetado QNN puede ejecutarse en NPU de smartphones para ampliar fotos de rostro y ojos manteniendo el detalle perceptual.
- Mejora de miniaturas y avatares en redes sociales: la ponderación de rostro y ojo reduce el artefacto típico en caras pequeñas al reescalar a 576x704.
- Preprocesado en pipelines de reconocimiento facial: al afinar ojos y piel, el modelo mejora la calidad de entrada para modelos de verificación e identificación posteriores.
- Restauración de fotografías antiguas o de baja resolución en archivo documental: la pérdida LPIPS + Charbonnier favorece la recuperación de texturas suaves sin sobreenfocar.
- Generación de imágenes sintéticas de calidad para datasets de entrenamiento: sirve como paso de superresolución en la cadena de generación con Kandinsky, reemplazando al modelo Flash de mayor coste.
- Prototipado de superresolución en dispositivos edge: la exportación ONNX/QNN permite validar el modelo en hardware Qualcomm antes de integrarlo en producción.
- Investigación en destilación perceptual: el esquema de pérdida face/eye-weighted + LPIPS extremo a extremo con TAEF1-Dec/FLUX-Dec sirve como referencia reproducible para otras tareas de destilación de SR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Best Val Huber | 0,014927 |
| Best Val L1 | 0,041647 |
| Best Val LPIPS | 0,096267 |
| Epocas / pasos | 4 / 4996 (eff_batch=24) |
| GPU de entrenamiento | NVIDIA RTX PRO 6000 Blackwell Server Edition |
| Tiempo de entrenamiento | 129,6 min |

No se han publicado resultados comparativos frente a otros modelos (PSNR, SSIM, FID ni benchmarks estándar) en la información disponible. Las cifras anteriores son métricas de validación internas del propio entrenamiento y no permiten comparación directa con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; para un modelo de 0,75B en FP16 el peso ronda los 1,5 GB, pero el repo de 12,5 GB sugiere artefactos adicionales (posiblemente pesos en múltiples formatos o precisiones). No se especifica cuantización concreta.
- GPU recomendadas: la única documentada es la NVIDIA RTX PRO 6000 Blackwell Server Edition, empleada en entrenamiento. Para inferencia no hay recomendación publicada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en FP16 si el grafo ONNX no añade sobrecoste, pero no está confirmado en la información disponible.
- Opciones de despliegue: formato ONNX y etiquetado QNN (Qualcomm Neural Network) para NPU. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| heyanzhuo/kandinsky-sr-075b-student-finishing | 778,36M (0,75B) | 576x704 de trabajo (imagen) | other | Hugging Face, ONNX |
| Kandinsky-ImageSR-2.0-Flash (modelo maestro) | No disponible | No disponible | No disponible | Referenciado como origen de la destilación |
| Modelos de superresolución perceptual tipo ESRGAN/Real-ESRGAN | No disponibles en esta busqueda | No disponibles | No disponibles | No verificado en esta ficha |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. La única referencia clara es el modelo maestro Kandinsky-ImageSR-2.0-Flash, del que este estudiante deriva por destilación.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible; es imprescindible revisar los términos del autor antes de desplegar en producción.
- El modelo está especializado en superresolución con foco en rostros y ojos; su comportamiento en escenas sin caras o en dominios muy distintos (satélite, médico, texto) no está documentado.
- Los benchmarks publicados son métricas internas de validación (Huber, L1, LPIPS) sin comparación externa; no hay evidencia de rendimiento frente a alternativas.
- No se documenta el pipeline de Hugging Face ni el preprocesado exacto de entrada; la integración requiere leer el código del repositorio.
- El repositorio de 12,5 GB para un modelo de 0,75B implica artefactos adicionales no descritos; el usuario debe verificar el contenido antes de descargar.
- Riesgo de artefactos propios de modelos perceptuales de SR (sobreenfocado, texturas alucinadas) no cuantificado en la información disponible.
- No hay información sobre sesgos, idiomas ni evaluación de robustez; tratándose de un modelo de imagen multilingüe no aplica, pero la cobertura de dominios visuales es desconocida.
- El tag QNN sugiere dependencia de hardware Qualcomm para el despliegue optimizado; no está claro que el ONNX sea portable a otras NPU sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-075b-student-finishing
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/heyanzhuo/kandinsky-sr-flash-latents
- Modelo maestro referenciado: Kandinsky-ImageSR-2.0-Flash (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
