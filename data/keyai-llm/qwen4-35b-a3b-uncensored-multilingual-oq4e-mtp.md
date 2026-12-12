# KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ4e-mtp

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ4e-mtp es una distribución cuantizada y modificada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje. El autor, KeyAI-LLM, parte de los pesos "abliterated" de AtomicChat, aplica un parche de corrección multilingüe basado en la LoRA de LPFchan y publica el resultado en formato MLX con cuantización oQ4e guiada por imatrix, orientado específicamente a Apple Silicon.

El modelo resuelve dos problemas concretos: por un lado, elimina los mecanismos de rechazo (refusal) mediante la dirección de abliteración "Atomic Chat 1.8"; por otro, corrige la corrupción cruzada de scripts que afecta a los Qwen4 originales, donde aparecen caracteres Hanzi sueltos, glifos Unicode rotos o palabras en inglés intercaladas en textos de otros idiomas. La corrección se integra directamente en la capa `lm_head` mediante regresión Ridge en forma cerrada, sin sobrecoste en inferencia.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan un modelo multimodal con soporte de tool calling, agentes y decodificación especulativa nativa (MTP), pero que requieran control total sobre el contenido generado y estabilidad multilingüe en más de 58 idiomas. La cuantización oQ4e reduce el peso en memoria manteniendo las proyecciones de atención, las características visuales y los pesos del router.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (VLM) y cabezas MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, guiada por imatrix) |
| Idiomas soportados | 58+ idiomas en 7 regiones (europeo latino, cirílico, griego, este asiático, sudeste asiático, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (cuantizado oQ4e) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el ancho de banda de memoria necesario durante la inferencia. Incluye módulos de visión para entrada image-text-to-text y cabezas nativas de Multi-Token Prediction (MTP) que permiten decodificación especulativa. La cuantización oQ4e se ha generado con una matriz de importancia (imatrix) que protege las proyecciones de atención, las características multimodales y los pesos del router.

Sobre el modelo base se aplican tres transformaciones. Primero, la abliteración "Atomic Chat 1.8", que proyecta fuera de los pesos la dirección de rechazo sin reentrenamiento y con divergencia KL mínima respecto a los pesos originales. Segundo, el parche multilingüe de LPFchan (v3.2), que combina 36 vectores detectores de idioma más un rango compartido `pan_latin_en` y se fusiona en `output.weight` mediante regresión Ridge en forma cerrada, sin descenso de gradiente ni LoRA en tiempo de ejecución. Tercero, la alineación de las cabezas MTP con la misma `output.weight`, de modo que la decodificación especulativa hereda la estabilización multilingüe. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento multi-step con dinámica MoE preservada.
- Generación y comprensión de código, con soporte de tool calling y function calling.
- Capacidades agénticas: planificación, uso de herramientas y razonamiento encadenado.
- Visión: pipeline image-text-to-text para descripción, análisis y respuesta sobre imágenes.
- Matemáticas y resolución de problemas complejos.
- Multilingüe amplio: 58+ idiomas con corrección de fugas de script (Hanzi, cirílico, griego, latino).
- Modo sin rechazos (abliterated): no activa guardarraíles sintéticos de refusal.
- Decodificación especulativa nativa mediante cabezas MTP.
- Etiquetas think para modos de razonamiento extendido (según la arquitectura Qwen4 de base).

## Casos de uso

- Asistente multimodal local en Mac: análisis de capturas, documentos escaneados o imágenes combinado con razonamiento textual, aprovechando la memoria unificada de Apple Silicon y la cuantización oQ4e.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite integrar el modelo en flujos que invocan linters, tests o APIs externas, con decodificación especulativa MTP para reducir latencia.
- Atención al cliente multilingüe: la corrección de fugas de script garantiza respuestas limpias en checo, coreano, griego o cantonés sin caracteres Hanzi espurios ni palabras en inglés intercaladas.
- Agentes autónomos de investigación: razonamiento multi-step con visión permite leer documentos, extraer datos y encadenar llamadas a herramientas en un mismo flujo.
- Traducción y localización de contenido: la preservación de diacríticos y terminología técnica (38/38 términos preservados en pruebas del autor) lo hace adecuado para localización profesional entre idiomas europeos y asiáticos.
- Procesamiento de documentación técnica con imágenes: diagramas, tablas y figuras combinados con texto en un solo pipeline image-text-to-text.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve para estudiar comportamiento sin guardarraíles en entornos controlados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la corrección multilingüe:

| Metrica | Antes | Despues |
|---|---|---|
| Fugas de Hanzi en coreano | 68.9% | 0.0% |
| Fugas de Hanzi simplificado en chino tradicional (Taiwán) | 81.3% | 0.0% |
| Fugas de Hanzi simplificado en japonés | 40.0% | 0.0% |
| Fugas de Hanzi en griego | 35.0% | 0.0% |
| Palabras en inglés sueltas en prosa latina europea | 38.5% | 0.0% |
| Palabras en inglés sueltas en cirílico | 69 palabras | 4 palabras |
| Refusal en OR-Bench / XSTest | — | 0/20 a 0/50 |

## Requisitos de hardware

- VRAM/memoria estimada: con cuantización oQ4e (4 bits) sobre 35B parámetros, el peso ronda los 18-20 GB, más overhead de contexto y características visuales; se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (M1 Pro/Max/Ultra, M2, M3, M4 en configuraciones de 32 GB o superiores). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en consumer hardware: sí, en Mac con 32 GB o más de memoria unificada; en 24 GB puede requerir contextos reducidos.
- Opciones de despliegue: `mlx-vlm` y `omlx` (soporte nativo de MTP y decodificación especulativa). No se distribuye en GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles; la model card menciona "aceleración masiva" por MTP pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ4e-mtp | 35B (3B activos) | no disponible | Sí | apache-2.0 | MLX oQ4e |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (3B activos) | no disponible | Sí | no disponible | GGUF |
| Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | 35B (3B activos) | no disponible | Sí | no disponible | MLX |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B (3B activos) | no disponible | Sí | no disponible | LoRA |

La diferencia principal frente a los modelos base es la combinación de abliteración, corrección multilingüe fusionada y cuantización oQ4e en un único artefacto listo para MLX. Frente a la LoRA de LPFchan, este modelo elimina el coste de aplicar la LoRA en tiempo de ejecución al integrarla en `output.weight`.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de guardarraíles de rechazo implica que puede generar contenido dañino, sesgado o ilegal sin filtro; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: como todo LLM, puede inventar hechos, especialmente en tareas de razonamiento largo o con contexto limitado.
- Longitud de contexto no documentada: se desconoce la ventana máxima efectiva tras la cuantización y el parche.
- Idiomas: aunque la corrección cubre 58+ idiomas, la lista completa no está íntegramente detallada en la información disponible; el rendimiento en idiomas fuera de las 7 regiones cubiertas puede degradarse.
- Licencia apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin refusal.
- Solo MLX: no hay pesos en GGUF ni safetensors en este repositorio, lo que limita el despliegue a hardware Apple.
- Sin benchmarks públicos: no hay datos verificables de MMLU, HumanEval, GSM8K ni comparativas independientes; las métricas reportadas son internas del autor.
- Divergencia KL mínima pero no nula respecto al base: puede haber regresiones sutiles en tareas especializadas tras la abliteración y el parche multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ4e-mtp
- Modelo base (GGUF abliterated): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Parche MTP/MLX: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigación y demo interactiva: https://lost.plus/qwen4-lora?lang=en
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
