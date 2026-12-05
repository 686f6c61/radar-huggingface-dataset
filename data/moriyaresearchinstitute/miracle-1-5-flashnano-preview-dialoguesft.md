# MoriyaResearchInstitute/Miracle-1.5-FlashNano-Preview-DialogueSFT

## Resumen

Miracle-1.5-FlashNano-Preview-DialogueSFT es un modelo de lenguaje conversacional de tamaño extremadamente reducido, desarrollado por MoriyaResearchInstitute. Se trata de un ajuste fino (SFT) para diálogo sobre el modelo base Miracle-1.5-FlashNano, un modelo denso de 108 millones de parámetros (123.305.600 parámetros según los pesos en safetensors). El objetivo del proyecto es demostrar que se puede lograr conversación funcional en un modelo que cabe cómodamente en cualquier hardware de consumo.

La arquitectura es un transformer de 16 capas con GQA (agrupación de consultas agrupadas), atención causal global en las capas 8 y 16 y ventana deslizante causal de 8.192 tokens en las 14 capas restantes, con embeddings de entrada y salida compartidos (tied embeddings). La model card destaca que, tras el ajuste fino para conversación, "el modelo ya puede hablar correctamente", lo que sugiere que la versión base tenía salidas poco coherentes o poco conversacionales.

Su relevancia actual es limitada en términos de rendimiento frente a modelos de gran escala, pero resulta interesante como caso de estudio de arquitecturas híbridas (atención global + ventana deslizante) en modelos diminutos, y como modelo experimental para investigación en eficiencia, entrenado presumiblemente en infraestructura TPU (el tag del repo indica "miracle_flashnano_tpu").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso GQA de 16 capas (atención global en capas 8 y 16, ventana deslizante causal de 8.192 tokens en el resto) |
| Parametros totales | 123.305.600 (según safetensors); la model card lo describe como modelo de 108M de parámetros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (las capas con ventana deslizante usan una ventana de 8.192 tokens; la longitud de contexto efectiva no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés |
| Licencia | GPL-3.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 16 capas con hidden size 768, 12 cabezas de consulta y 4 cabezas de clave/valor (GQA con factor de agrupación 3), dimensión de cabeza 64 y MLP SwiGLU de 1.536 dimensiones. La particularidad más destacable es la atención híbrida: las capas 8 y 16 emplean atención causal global, mientras que las 14 capas restantes usan una ventana deslizante causal de 8.192 tokens, un patrón que reduce el coste de memoria y cómputo manteniendo capacidad de razonamiento a largo alcance en puntos concretos de la red. Los embeddings de entrada y salida están atados (tied), lo que reduce el número de parámetros en el vocabulario.

El modelo base es MoriyaResearchInstitute/Miracle-1.5-FlashNano, sobre el cual se ha aplicado un ajuste fino supervisado (SFT) para diálogo. No se dispone de información sobre el número de tokens de preentrenamiento, la composición del dataset de SFT, ni sobre el uso de RLHF o DPO. El tag "miracle_flashnano_tpu" sugiere que el entrenamiento se realizó sobre TPU, pero no hay detalles publicados.

## Capacidades

- Generación de texto conversacional en inglés: el SFT permite al model mantener diálogo coherente, algo que la versión base no lograba.
- Razonamiento, código y matemáticas: no hay información publicada sobre estas capacidades; al ser un modelo de ~108M parámetros, es de esperar un rendimiento muy limitado.
- Tool calling / function calling: no disponible.
- Agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo de pensamiento).

## Casos de uso

- Prototipado de chatbots en hardware mínimo: gracias a su tamaño (~0,5 GB en el repo), puede ejecutarse en CPU o en GPUs muy modestas, ideal para experimentar con pipelines de conversación sin coste de infraestructura.
- Investigación en arquitecturas eficientes: su diseño híbrido (atención global + ventana deslizante) lo hace útil como banco de pruebas para estudiar patrones de atención en modelos pequeños.
- Educación y formación: adecuado como modelo de juguete para enseñar fine-tuning SFT, tokenización y despliegue local en cursos o tutoriales.
- Integración en dispositivos edge: su huella de memoria reducida permite explorar despliegue en dispositivos con recursos muy limitados, siempre en inglés y con expectativas modestas de calidad.
- Generación de datos sintéticos de diálogo de baja calidad: puede servir para generar borradores conversacionales que luego se filtrarían o depurarían.
- Benchmarking de runtimes de inferencia: al ser ligero, es útil para medir rendimiento de motores como llama.cpp o vLLM sin saturar la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~123M de parámetros en fp16, el modelo ocupa en torno a 0,25 GB de VRAM; incluso en fp32 ronda los 0,5 GB. Cabe sin problemas en cualquier GPU moderna y es plenamente ejecutable en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) lo ejecuta con holgura sobrada.
- Consumer GPU: sí, cabe en todas; también funciona en CPU y en portátiles sin GPU dedicada.
- Opciones de despliegue: no hay instrucciones específicas publicadas. Al estar en safetensors, es compatible con transformers de Hugging Face; su compatibilidad con llama.cpp, Ollama, vLLM o TGI no está documentada (no hay conversiones GGUF publicadas).
- Latencia y throughput: no disponibles; por su tamaño, se espera latencia muy baja y throughput alto incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Miracle-1.5-FlashNano-Preview-DialogueSFT | 123M (108M declarados) | No disponible (ventana deslizante de 8.192 tokens) | GPL-3.0 | SFT de diálogo, solo inglés, formato safetensors |
| SmolLM2-135M-Instruct (HuggingFace) | 135M | 8.192 tokens | Apache 2.0 | Instruct, entrenado con ~11T tokens, mejor documentado |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 (algunas variantes con restricciones) | Multilingüe, tool calling, benchmarks publicados |

Frente a estas alternativas, Miracle-1.5-FlashNano-Preview-DialogueSFT ofrece una licencia más restrictiva (GPL-3.0) y mucha menos documentación y validación pública, pero su arquitectura híbrida de atención es un punto de interés técnico diferencial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo diminuto entrenado con datos no especificados, cabe esperar sesgos significativos no auditados.
- Riesgo de alucinación: alto, como es habitual en modelos de menos de 200M de parámetros; no apto para tareas que exijan factualidad.
- Limitaciones de idioma: solo inglés; no está diseñado para castellano ni otros idiomas.
- Contexto: la longitud de contexto efectiva no está documentada; las capas con ventana deslizante limitan el alcance de la atención a 8.192 tokens en 14 de las 16 capas.
- Licencia: GPL-3.0 es una licencia copyleft fuerte; su uso en productos comerciales puede imponer obligaciones de distribución del código fuente derivado, a diferencia de licencias permisivas como Apache 2.0 o MIT.
- Es un modelo "Preview": la denominación sugiere estado experimental; la calidad de salida no está garantizada y puede cambiar en versiones futuras.
- Tracción comunitaria mínima (294 descargas y 1 like en el momento de la ficha), por lo que hay poco feedback de usuarios sobre problemas reales.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/MoriyaResearchInstitute/Miracle-1.5-FlashNano-Preview-DialogueSFT
- Modelo base: https://huggingface.co/MoriyaResearchInstitute/Miracle-1.5-FlashNano
- Organización: https://huggingface.co/MoriyaResearchInstitute
- Paper, blog y repositorio de código: no disponibles
