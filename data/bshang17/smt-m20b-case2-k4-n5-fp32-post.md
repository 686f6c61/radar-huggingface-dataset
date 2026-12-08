# bshang17/smt-m20b-case2-k4-n5-fp32-post

## Resumen

`smt-m20b-case2-k4-n5-fp32-post` es un modelo de chat derivado de un checkpoint intermedio (step 9.537) de un modelo base denominado `smt-m20b-case2-k4-n5-fp32`, publicado por el usuario `bshang17` en Hugging Face. El nombre sugiere un modelo de aproximadamente 20.000 millones de parámetros (el sufijo "m20b" apunta a esa magnitud), aunque la model card no confirma explícitamente el recuento de parámetros ni la arquitectura. El repositorio ocupa 10,9 GB, un tamaño coherente con pesos en bf16 para un modelo de ese orden.

El modelo ha recibido un post-entrenamiento de una época (15.917 pasos) sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak, con ajustes de entrenamiento documentados (fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, AdamW, sin weight decay, clip 1.0, batch global 56). El resultado se distribuye en dos variantes: `final-hf/` en bf16 y `final-fp32/` en fp32, ambas con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de investigación con cero descargas y cero likes, sin licencia declarada ni documentación de benchmarks. Resulta útil únicamente como referencia para quien quiera reproducir o inspeccionar el pipeline de post-entrenamiento aplicado, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer de ~20B; no confirmado) |
| Parametros totales | no disponible (el identificador "m20b" apunta a ~20.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos bf16 y fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (variantes bf16 y fp32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detalla la composición del dataset de preentrenamiento, el número de tokens vistos ni si hubo fases previas de RLHF o DPO. El checkpoint de partida corresponde al step 9.537 del modelo `smt-m20b-case2-k4-n5-fp32`, exportado en bf16.

El post-entrenamiento se realizó durante una época (15.917 pasos) sobre UltraChat-200k, WildGuardMix filtrado y WildJailbreak, con los ajustes de Changsheng Wang: precisión fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, optimizador AdamW con betas (0,9; 0,999), sin weight decay, gradient clipping de 1.0 y batch global de 56. La inclusión de WildGuardMix y WildJailbreak indica un intento de alinear el modelo en materia de seguridad y resistencia a jailbreaks, aunque no se aportan métricas que lo verifiquen. El tokenizador y la plantilla de chat son los de SmolLM2-1.7B-Instruct, un detalle llamativo dado el supuesto tamaño de 20B del modelo.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste sobre UltraChat-200k.
- Formato de chat compatible con la plantilla de SmolLM2-1.7B-Instruct.
- Entrenamiento orientado a rechazo de contenido dañino y resistencia a jailbreaks (WildGuardMix, WildJailbreak), sin evaluación publicada.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre post-entrenamiento: el repositorio incluye los logs del entrenamiento y dos precisiones de pesos, lo que permite estudiar el efecto del pipeline (UltraChat + WildGuardMix + WildJailbreak) sobre un checkpoint intermedio concreto.
- Reproducción de experimentos de alineación de seguridad: útil para comparar el comportamiento antes y después del post-entrenamiento en pruebas de jailbreak controladas en laboratorio.
- Evaluación de robustez frente a prompts adversarios: el ajuste con WildJailbreak lo convierte en candidato para medir tasas de rechazo, siempre que se validen los resultados con un harness propio.
- Base para fine-tuning adicional en entornos de investigación: al distribuirse en fp32, admite ajustes posteriores sin pérdida de precisión por conversión.
- Estudio comparativo de tokenizadores: permite analizar el uso de un tokenizador de 1.7B con un modelo de mayor tamaño y sus implicaciones en eficiencia y cobertura léxica.
- Docencia y experimentación con pipelines de entrenamiento: los hiperparámetros documentados sirven como ejemplo reproducible en cursos de ajuste supervisado.

No se recomienda su uso en producción, atención al cliente ni generación de código, dada la ausencia de benchmarks, licencia e idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud. Como referencia orientativa, un modelo de ~20B en bf16 requiere del orden de 40 GB solo para pesos, más KV cache; en fp32, unos 80 GB. Estas cifras son estimaciones basadas en el identificador del modelo y no están confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamaño, un modelo de ese orden encajaría en A100 80 GB o H100; no se documenta ningún despliegue probado.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en bf16 sin cuantización; no se ofrecen pesos cuantizados.
- Opciones de despliegue: no documentadas. Al usar safetensors y plantilla de SmolLM2, sería compatible con frameworks estándar (transformers, vLLM, TGI) previa verificación de la arquitectura, pero no hay confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma serie (`smt-m20b-case2-k4-n5`) ni alternativas documentadas con las que establecer una comparación fiable de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso para uso comercial ni redistribución; contactar con el autor antes de cualquier uso.
- Sin benchmarks ni evaluación publicada: no hay evidencia de calidad, razonamiento o seguridad más allá de la descripción del entrenamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de evaluación que lo acoten.
- Idiomas no declarados: se desconoce la cobertura multilingüe real.
- Contexto no documentado: imposible planificar cargas con ventanas largas sin conocer la longitud máxima.
- Tokenizador de SmolLM2-1.7B-Instruct aplicado a un modelo supuestamente mayor: posible desajuste entre vocabulario y modelo que conviene verificar empíricamente.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026: artefacto de investigación sin mantenimiento conocido.
- El ajuste con WildJailbreak y WildGuardMix no garantiza robustez frente a ataques; requiere validación independiente antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k4-n5-fp32-post
- Modelo base citado en la model card: https://huggingface.co/bshang17/smt-m20b-case2-k4-n5-fp32
- Tokenizador y plantilla de chat de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
