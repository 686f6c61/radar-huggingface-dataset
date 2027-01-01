# kor1232/Pruzhinpurg-2B-v1.1

## Resumen
Pruzhinpurg-2B-v1.1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario kor1232, orientado a seguimiento estricto de instrucciones, razonamiento matemático y calidad del idioma ruso. El modelo conserva la arquitectura y el peso base de Qwen3.5-2B, pero incorpora un ajuste adicional con LoRA en 16 bits sobre tareas de instrucciones con restricciones de formato y diálogos en ruso.

Su relevancia práctica reside en el equilibrio entre tamaño reducido y rendimiento: una cuantización Q4_K_M de 1,29 GB cabe en GPU de 4 GB de VRAM y mantiene velocidad de generación. Además, mejora el promedio de benchmarks del modelo padre de 56,63% a 59,96% (+3,33%), con incrementos destacados en IFEval (+13,15 puntos porcentuales) y GSM8K.

Los idiomas soportados son ruso e inglés, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y GGUF.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen/Qwen3.5-2B (familia qwen3_5) |
| Parámetros totales | 2B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (incluye Q4_K_M); safetensors en precisión original no especificada |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Pruzhinpurg-2B-v1.1 parte del checkpoint Qwen/Qwen3.5-2B y se construye mediante un proceso de ajuste fino y posterior fusión (merged) de adaptadores LoRA. La versión 1.1 añade un segundo ciclo de entrenamiento con LoRA en 16 bits sobre dos fuentes: tulu-3-sft-personas-instruction-following, orientada a instrucciones con restricciones estrictas de formato, y saiga_scored, compuesta por diálogos en ruso.

El modelo base deriva de la familia Qwen3.5, con arquitectura transformer. No se detalla en la información disponible el número de tokens de entrenamiento totales, la composición completa del dataset, ni si se aplicaron etapas de RLHF o DPO. Como consecuencia del ajuste, el modelo incorpora identidad propia: se identifica como Pruzhinpurg-2B y no se confunde en prompts de sistema básicos.

## Capacidades
- Generación de texto conversacional en ruso e inglés.
- Seguimiento de instrucciones con restricciones de formato estricto, reforzado en la versión 1.1 (mejora de +13,15 puntos en IFEval inst_loose).
- Razonamiento matemático de tipo GSM8K (60,00% en la evaluación publicada).
- Comprensión de sentido común en inglés evaluada con HellaSwag (60,00% acc_norm).
- Conocimiento general evaluado con MMLU (61,96%).
- Identidad propia del modelo: se presenta correctamente como Pruzhinpurg-2B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (vision, audio, modo pensamiento): no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente en ruso: el modelo gestiona conversaciones multi-turno en ruso con instrucciones de formato, adecuado por su ajuste en saiga_scored; la longitud exacta de contexto no está disponible.
- Generación de contenido con formato estricto: útil para tareas que exigen respuestas en JSON, listas o plantillas, gracias al entrenamiento en tulu-3-sft-personas-instruction-following y la mejora en IFEval.
- Asistente local en equipos con 4 GB de VRAM: la cuantización Q4_K_M (1,29 GB) permite ejecutar el modelo en GPU de consumo para generación en tiempo real.
- Resolución de problemas matemáticos de primaria y secundaria: el 60,00% en GSM8K lo hace viable para tutores educativos con validación posterior.
- Clasificación y extracción de información en ruso: su rendimiento en instrucciones estrictas facilita pipelines de extracción estructurada de datos.
- Desarrollo de prototipos de chat en ruso para aplicaciones de escritorio: los pesos GGUF se integran con llama-cli y permiten pruebas rápidas sin infraestructura de servidor.
- Aplicaciones de bajo coste en entornos aislados: al ser Apache 2.0 y compacto, puede desplegarse en dispositivos con recursos limitados.

## Benchmarks y rendimiento
Evaluación con lm-evaluation-harness, limit=50, max_gen_toks=512, fp16:

| Modelo | AVERAGE | GSM8K | IFEval (inst_loose) | HellaSwag (acc_norm) | MMLU | Delta |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (padre) | 56,63% | 56,00% | 44,74% | 64,00% | 61,79% | 0,00% |
| Pruzhinpurg-2B-v1.1 | 59,96% | 60,00% | 57,89% | 60,00% | 61,96% | +3,33% |

## Requisitos de hardware
- VRAM estimada: aproximadamente 4 GB para la cuantización Q4_K_M (archivo de 1,29 GB); en fp16 se requiere más memoria, aunque no se especifica cifra exacta.
- GPU recomendadas: no disponible de forma explícita; el autor destaca que cabe en 4 GB de VRAM, lo que incluye GPU de consumo como RTX 3050 4 GB o superiores.
- Cabe en GPU de consumo: sí, al menos con la cuantización Q4_K_M de 1,29 GB.
- Opciones de despliegue: llama.cpp (llama-cli documentado en la model card), GGUF compatible con entornos tipo Ollama y otras herramientas basadas en llama.cpp; soporte para safetensors en frameworks estándar de transformers.
- Latencia y throughput: no disponible en la información proporcionada; el autor indica alta velocidad de generación con Q4_K_M, sin cifras concretas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | AVERAGE (publicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruzhinpurg-2B-v1.1 | 2B | No disponible | 59,96% | Apache 2.0 | Hugging Face (kor1232/Pruzhinpurg-2B-v1.1) |
| Qwen/Qwen3.5-2B | 2B | No disponible | 56,63% | Apache 2.0 (heredada) | Hugging Face |
| Alternativas de 2B en ruso | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Riesgo de alucinación inherente a modelos de 2B, especialmente en contextos largos o especializados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Contexto: la longitud máxima de contexto no está especificada, lo que dificulta planificar tareas con documentos extensos.
- Idiomas: soporte limitado a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero cualquier redistribución debe mantener los avisos de licencia.
- El recuento de parámetros (2B) procede del nombre del modelo y no ha sido verificado de forma independiente.
- En HellaSwag el modelo empeora respecto al padre (60,00% frente a 64,00%), por lo que puede perder precisión en tareas de sentido común en inglés.
- El tamaño del repositorio (11,4 GB) incluye múltiples formatos; conviene seleccionar el archivo GGUF adecuado para entornos con VRAM limitada.

## Enlaces
- Hugging Face: https://huggingface.co/kor1232/Pruzhinpurg-2B-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
