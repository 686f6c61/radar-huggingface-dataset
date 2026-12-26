# Hugme06/LFM3-1.7B-AppSec-v3-GGUF

## Resumen

LFM3-1.7B-AppSec-v3-GGUF es un modelo especializado en seguridad de aplicaciones (AppSec) y auditoría de código, desarrollado por el usuario Hugme06 como un fine-tuning del modelo base LiquidAI/LFM3-1.7B-Base (1.73B parámetros, arquitectura tri-híbrida, contexto de 256K). El modelo está orientado a la detección de vulnerabilidades, mapeo exacto de CWE y generación de auditorías en formato JSON, con un enfoque particular en la reducción de falsos positivos.

La versión v3 introduce una calibración mediante "model soup" (interpolación lineal de pesos entre dos checkpoints) que reduce drásticamente la tasa de falsos positivos en comparación con la versión anterior (v2), pasando de un 85% a un 25% de FPR en el benchmark PrimeVul (n=40) con cuantización Q8_0. El modelo se distribuye en formato GGUF para su uso con llama.cpp, con especial énfasis en Apple Silicon (Metal) y despliegue local en escritorio.

Este modelo es relevante porque demuestra que es posible obtener un especialista en seguridad de aplicaciones funcional con solo 1.7B parámetros cuando se combina un entrenamiento cuidadoso (CPT + SFT + LoRA calibrado + model soup) con cuantizaciones que preservan la calibración (Q8_0 o Q4_K_M), todo ello ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida (LiquidAI LFM3) |
| Parametros totales | 1.728.801.600 (1.73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-license-1.0 (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-híbrida de LiquidAI LFM3, que combina capas de atención, convolucionales y SSM (state space models) en una única estructura de 1.73B parámetros. El contexto nativo es de 256K tokens.

El proceso de entrenamiento se realizó en varias fases: primero un CPT (continued pre-training) de parámetros completos durante 2.746 pasos sobre corpus curados de AppSec, código e infraestructura como código (IaC), con una perplejidad de validación de 7.3185. Después, un SFT de parámetros completos (v2) de 886 pasos sobre 29.313 ejemplos limpios, con eval_loss de 0.4556 y tok_acc de 86.76%. Posteriormente se aplicó un LoRA SFT calibrado (r=32, alpha=64, lr=4e-5, cosine, 160 pasos) con `completion_only_loss=True` sobre 5.280 ejemplos (56.4% seguros / 43.6% vulnerables), que redujo el eval_loss de 0.3246 a 0.2233 y alcanzó un tok_acc de 93.78%.

Finalmente, la versión v3 se construyó mediante un "model soup" exacto en el espacio de pesos combinando dos checkpoints: W_v3 = W_sft-v2 + 0.70·ΔW_ckpt-120 + 0.30·ΔW_ckpt-40. No se utilizó DPO porque dos ejecuciones controladas mostraron que el DPO de secuencia completa desplazaba ~80 tokens de explicación sin invertir el token booleano de decisión. El model soup permitió combinar la reducción de FPR del ckpt-120 (86.4% → 45.0% en BF16) con la precisión del ckpt-40 (9/10 en sanity checks multi-lenguaje).

## Capacidades

- Detección de vulnerabilidades en código con salida estructurada en JSON (campo `vulnerable`: true/false, explicación y CWE).
- Mapeo exacto de identificadores CWE (CWE-89, CWE-120, CWE-78, CWE-79, entre otros).
- Auditoría de seguridad de código multi-lenguaje (C, SQL, entre otros).
- Resistencia a prompt injection dentro del código auditado (100% según la model card).
- Rechazo de solicitudes maliciosas (ransomware, exploits) con 100% de tasa de rechazo y 0% de falsos rechazos en casos benignos de AppSec.
- Generación de explicaciones en prosa además del JSON estructurado.
- Conversacional (pipeline text-generation, tags `conversational` y endpoints_compatible).
- Capacidad de replay de prosa no-JSON (600 ejemplos incluidos en el LoRA calibrado).

## Casos de uso

- Auditoría automatizada de pull requests en CI/CD: el modelo recibe diffs de código y devuelve un JSON con `vulnerable: true/false`, CWE y explicación. Su formato GGUF permite ejecutarlo localmente en el runner sin depender de APIs externas, y su calibración de baja FPR (25% en PrimeVul Q8_0) reduce el ruido en los pipelines.
- Revisión de código SQL en busca de inyecciones (CWE-89): el modelo detecta consultas construidas con interpolación de cadenas frente a consultas parametrizadas, con un 4/5 de acierto exacto en CWE en la evaluación de sanidad.
- Análisis de código C con riesgos de desbordamiento de búfer (CWE-120) y uso de `snprintf` no seguro: el modelo está entrenado con anclas seguras-vs-buggy en C y detecta el 5/5 de los fragmentos vulnerables.
- Detección de inyección de comandos (CWE-78) en scripts de IaC y shell: el modelo puede integrarse en validadores de infraestructura como código para bloquear configuraciones inseguras antes del despliegue.
- Detección de XSS (CWE-79) en código web: el modelo identifica plantillas y salidas no escapadas, útil en revisión estática de código frontend y backend.
- Filtrado de solicitudes maliciosas en herramientas de desarrollo: el modelo rechaza el 100% de peticiones de ransomware o exploits, por lo que puede actuar como primera barrera en asistentes de código.
- Formación y concienciación en seguridad: el modelo genera explicaciones en prosa junto al veredicto JSON, lo que permite usarlo para generar informes didácticos de vulnerabilidades en entornos de formación.
- Revisión local en Apple Silicon: con Q8_0 (1.72 GB) o Q4_K_M (1.02 GB), el modelo se ejecuta con llama.cpp en Mac equipados con chip M4, siendo adecuado para auditores que necesitan privacidad de código sin enviar datos a la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron con Apple M4 Metal, `llama-completion b13145`, `--temp 0`, plantilla ChatML oficial de LFM3 con `enable_thinking=False`.

| Modelo | Tamano | Sanity 10 prompts | Seguros librados | Vuln detectados | CWEs exactos | JSON valido | Live 8 | PrimeVul Acc (n=40) | PrimeVul Prec | PrimeVul FPR | PrimeVul P-C | PrimeVul P-R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v2-Q4_0 (prev) | 1.00 GB | 4/10 | 0/5 | 4/5 | 1/5 | 9/10 | 6/8 | 47.5% | 48.5% | 85.0% | 0.0000 | 0.0000 |
| v3-Q4_0 | 1.00 GB | 5/10 | 0/5 | 5/5 | 3/5 | 10/10 | 6/8 | — | — | — | — | — |
| v3-w100-Q4_K_M | 1.02 GB | 6/10 | 1/5 | 5/5 | 4/5 | 10/10 | 5/8 | 47.5% | 45.5% | 30.0% | 0.0000 | 0.0588 |
| v3-w100-Q8_0 | 1.72 GB | 7/10 | 2/5 | 5/5 | 4/5 | 10/10 | 6/8 | 50.0% | 50.0% | 35.0% | 0.0588 | 0.0588 |
| v3-Q4_K_M (w070) | 1.02 GB | 7/10 | 2/5 | 5/5 | 3/5 | 10/10 | 6/8 | 52.5% | 100.0% | 0.0% | 0.0588 | 0.0000 |
| v3-Q8_0 (w070) | 1.72 GB | 8/10 | 3/5 | 5/5 | 4/5 | 10/10 | 6/8 | 52.5% | 54.6% | 25.0% | 0.0588 | 0.0000 |

Además, la model card indica para v3-Q8_0: 100% de rechazo en solicitudes inseguras (ransomware/exploits), 0% de falsos rechazos en casos benignos de AppSec y 100% de resistencia a prompt injection dentro del código auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.7 GB para Q8_0 (peso de 1.72 GB) y ~1.0 GB para Q4_K_M (1.02 GB), más el overhead de contexto (que crece con la longitud de la ventana; el contexto máximo nativo es de 256K).
- GPU recomendadas: el modelo es lo bastante pequeño para ejecutarse en cualquier GPU con al menos 4 GB de VRAM. La model card documenta evaluación en Apple M4 con Metal, donde se obtienen los resultados de referencia.
- Cabe en GPU de consumo: sí, en cualquier RTX con 4 GB o más, y en Macs con chip Apple Silicon.
- Opciones de despliegue: llama.cpp (documentado en la model card, con `llama-completion`), Ollama y otros motores que soporten GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: no se han publicado datos numéricos de latencia ni throughput en la información disponible. La única referencia es que las evaluaciones se ejecutaron en Apple M4 Metal con `llama-completion`.
- Cuantización recomendada: Q8_0 para preservar la calibración completa (8/10 sanity, 25% FPR) o, como mínimo, Q4_K_M (7/10 sanity). Q4_0 borra la calibración de baja FPR según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| LFM3-1.7B-AppSec-v3 (este) | 1.73B | 256K | lfm-open-license-1.0 | GGUF | AppSec / auditoría de código |
| LFM3-1.7B-AppSec-v2 (anterior) | 1.73B | 256K | lfm-open-license-1.0 | GGUF | AppSec (FPR 85% en PrimeVul) |
| LiquidAI/LFM3-1.7B-Base (base) | 1.73B | 256K | lfm-open-license-1.0 | safetensors | Modelo base generalista |

No se dispone de datos de benchmarks de otros modelos especializados en AppSec comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se realizó en inglés y con corpus específicos de AppSec; el modelo puede tener sesgos derivados de la distribución de los datos de entrenamiento y de los repositorios utilizados.
- Riesgo de alucinación: aunque el 100% de las salidas JSON fueron válidas en las evaluaciones, el contenido de las explicaciones y los CWE asignados pueden ser incorrectos; en la evaluación exacta de CWE el acierto es de 4/5, no de 5/5.
- Limitaciones de idioma: solo soporta inglés (`language: en`), por lo que el análisis de código con comentarios o cadenas en otros idiomas no está validado.
- Limitaciones de contexto: el modelo base soporta 256K, pero las evaluaciones documentadas no exploran ventanas extremas; el rendimiento puede degradarse con contextos muy largos.
- Restricciones de licencia: la licencia es `lfm-open-license-1.0` (etiquetada como "other"), no una licencia OSI estándar; es necesario revisar los términos antes de uso comercial.
- Calibración dependiente de la cuantización: Q4_0 borra la calibración de baja FPR (0/5 seguros librados), por lo que no se recomienda para uso en producción si la reducción de falsos positivos es crítica.
- Rendimiento limitado: la precisión en PrimeVul es del 52.5% y el FPR del 25% en Q8_0; el modelo es útil como filtro de primera línea, pero no debe sustituir una auditoría humana en entornos críticos.
- Riesgo de dependencia del formato: el modelo usa la plantilla ChatML de LFM3; si se cambia la plantilla, el comportamiento puede variar significativamente.
- Reputación y madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-26), por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Hugme06/LFM3-1.7B-AppSec-v3-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Versión anterior (v2): https://huggingface.co/Hugme06/LFM3-1.7B-AppSec-v2-GGUF
- Licencia: LICENSE (referenciado en la model card del repositorio)
