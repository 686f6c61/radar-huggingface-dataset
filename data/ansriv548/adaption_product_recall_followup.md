# AnSriv548/adaption_product_recall_followup

## Resumen

`AnSriv548/adaption_product_recall_followup` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario AnSriv548 utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, para una tarea muy concreta: seguimiento de productos retirados o llamados a revisión (recall) y generación de recomendaciones de actuación al consumidor.

El adaptador no es un modelo independiente: pesa 0,4 GB en el repositorio y contiene únicamente los pesos LoRA (r=64, alpha=128) en FP32, que deben fusionarse con el modelo base Qwen3.5-4B para su uso. Se entrenó con 1.200 ejemplos presentados (942 filas de datos adaptados según la model card) procedentes de cinco grupos de campaña y de historiales de servicio ficticios, con una distribución de dominio muy sesgada hacia product-advice (68%) y legal (29%).

Su relevancia es limitada pero ilustrativa: es un prototipo de investigación que muestra cómo adaptar un modelo de 4B a un flujo de decisión regulado (recalls de producto) con LoRA y evaluación comparativa frente al modelo base. El propio autor advierte explícitamente de que no debe usarse como sistema autónomo de decisión de recalls o de seguridad, y de que las métricas publicadas son observaciones de desarrollo sobre muestras muy pequeñas, no evidencia de generalización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; módulos entrenables `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la información) |
| Tipos de cuantizacion | Pesos LoRA en FP32; el base puede cuantizarse (la comparativa local usó Q4_K_M vía GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (licencia personalizada, no especificada en detalle) |
| Formato de pesos | safetensors (PEFT); existe conversión a GGUF para la comparativa local, sin paridad numérica establecida con el export PEFT original |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128, con dropout 0,1, aplicado sobre las proyecciones de atención y MLP del modelo base Qwen3.5-4B. Se entrenó en precisión mixta BF16, manteniendo los pesos LoRA como FP32 master weights y exportándolos en FP32 sin cuantizar. La configuración de AutoScientist indica SFT con formato de datos `chat`, 2 épocas, batch size máximo, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,01, max_grad_norm 1, `train_on_inputs: true` y 5 evaluaciones intermedias.

Los datos de entrenamiento provienen de 1.200 ejemplos enviados derivados de cinco grupos de campaña e historiales de servicio ficticios; la model card matiza que 942 filas fueron efectivamente adaptadas y que el recuento de filas no equivale a campañas independientes. La distribución de dominio es product-advice 68%, legal 29%, technology 2%, y el resto de dominios a 0%. No se documenta RLHF, DPO ni ninguna innovación técnica adicional más allá del propio flujo LoRA + SFT.

## Capacidades

- Generación de texto en inglés orientada a seguimiento de recalls de producto y recomendaciones de actuación al consumidor.
- Razonamiento de decisión multi-paso limitado: la comparativa local evalúa "acciones correctas" y "decisiones completas con evidencia exacta".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible; el autor advierte que no es un sistema autónomo de decisión.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio. La model card menciona decodificación restringida (constrained decoding) usada en la evaluación local, no como capacidad del adaptador.

## Casos de uso

- Asistente de seguimiento de recalls para atención al cliente: el adaptador puede generar respuestas estructuradas sobre productos retirados y próximos pasos, aunque el autor exige verificar cada caso contra el aviso oficial vigente.
- Generación de borradores de comunicación de recall: apoyo a equipos legales y de producto para redactar avisos y guiones de contacto, dado el 29% de datos de dominio legal.
- Clasificación y extracción de acciones en narrativas de servicio: el scorer del bundle piloto permite evaluar acciones correctas y evidencia exacta sobre casos ficticios.
- Prototipado de flujos de decisión regulados: útil como banco de pruebas para comparar base vs. adaptador con decodificación restringida antes de invertir en un sistema de producción.
- Investigación sobre LoRA en dominios de bajo volumen: 942 filas y 2 épocas sirven como referencia metodológica de AutoScientist y de evaluación por preferencias.
- Evaluación comparativa local en CPU: el bundle incluye instrucciones de comparación en CPU con GGUF Q4_K_M, útil para reproducir el experimento en hardware modesto.

## Benchmarks y rendimiento

Datos publicados en la model card (protocolos distintos, no directamente comparables entre sí):

| Evaluación | Modelo base | Adaptador |
|---|---|---|
| Preferencia de plataforma (Adaption) | 72% de victorias | 28% de victorias |
| Comparativa local, acciones correctas (8 narrativas, Q4_K_M) | 4/8 | 6/8 |
| Comparativa local, decisiones completas con evidencia exacta | 1/8 | 6/8 |
| Contactos requeridos acertados | 0/2 | 0/2 |
| Cierres falsos de caso | 1 | 0 |
| Prompt alternativo (solo base) | 4/8 estricto | no disponible |

| Dominio | Win rate vs. base |
|---|---|
| product-advice | 30% |

El autor subraya que estas cifras son observaciones de desarrollo sobre una muestra de 8 narrativas ficticias de dos grupos de campaña retenidos, sin revisión humana independiente, y que la preferencia de plataforma no es una medida de precisión.

## Requisitos de hardware

- VRAM estimada: el adaptador añade 0,4 GB en FP32; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en Q4_K_M alrededor de 3-4 GB (estimación estándar para 4B, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en RTX 4090, A100, H100 y GPUs consumer de 8 GB o más en cuantización Q4.
- Cabe en GPU consumer: sí, en cuantización Q4_K_M (la comparativa local se hizo en CPU con GGUF Q4_K_M).
- Opciones de despliegue: transformers + peft (con `merge_and_unload`), llama.cpp / Ollama vía GGUF convertido, y cualquier runtime compatible con el base Qwen3.5-4B. No se documenta soporte concreto de vLLM o TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras y advierte de que la paridad numérica entre el export PEFT y el GGUF convertido no está establecida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| adaption_product_recall_followup | LoRA sobre Qwen3.5-4B | Adaptador 0,4 GB; base 4B | No disponible | other | Prototipo de investigación, solo inglés |
| Qwen/Qwen3.5-4B (base) | Modelo completo | 4B | No disponible | según Qwen | Modelo de referencia; el adaptador se compara contra él |
| Otros adaptadores LoRA de AutoScientist | LoRA PEFT | Variable | No disponible | other | Misma plataforma, dominios distintos; no disponibles datos concretos |

No se dispone de comparativas con modelos alternativos de la misma tarea (seguimiento de recalls) en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: el autor prohíbe explícitamente su uso como sistema autónomo de decisión de recalls o de seguridad; una recomendación incorrecta puede retrasar una acción obligatoria.
- Sesgo de dominio: 68% product-advice y 29% legal; technology 2% y el resto de dominios a 0%, lo que limita la generalización fuera de esos dos ámbitos.
- Datos ficticios y no revisados: los 1.200 ejemplos derivan de cinco grupos de campaña e historiales ficticios; las etiquetas no han tenido revisión humana independiente.
- Muestra de evaluación mínima: la comparativa local usa 8 narrativas; el autor la califica de observación de desarrollo, no de prueba de generalización.
- Sensibilidad al prompt: un prompt distinto para el base dio 4/8 estricto frente al resultado con el prompt original, lo que indica que la elección de prompt condiciona el rendimiento.
- Sin paridad numérica verificada: la conversión a GGUF no ha demostrado equivalencia con el export PEFT original.
- Revisión del base no fijada: el export de plataforma identifica la arquitectura pública de Qwen3.5-4B pero no ancla una revisión concreta del modelo base.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Licencia `other`: no se detallan los términos de uso comercial; debe revisarse antes de cualquier despliegue en producción.
- Riesgo de alucinación: no cuantificado; el propio flujo de evaluación mide "evidencia exacta" y el adaptador falló en los contactos requeridos (0/2), lo que sugiere debilidad en pasos obligatorios del procedimiento.
- Historiales de validación de plantilla: repiten historiales de entrenamiento y no deben usarse como resultado independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AnSriv548/adaption_product_recall_followup
- Dataset en Kaggle: https://www.kaggle.com/datasets/ananay2005srivastava/adaption-product-recall-followup
- Adaption Labs: https://adaptionlabs.ai
- Registro de recuperación post-entrenamiento (ruta dentro del repo): `pilot/research/post-training-recovery.md`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
