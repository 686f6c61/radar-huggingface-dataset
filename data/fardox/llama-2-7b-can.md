# FardoX/Llama-2-7b-CAN

## Resumen

Llama-2-7b-CAN es un artefacto de investigación publicado por el usuario FardoX que aplica una técnica de cuantización experimental denominada CAN-128 (Codebook Additive Quantization) al modelo base meta-llama/Llama-2-7b-hf. No se trata de un modelo entrenado desde cero ni de un ajuste fino, sino de una transformación de los pesos originales de Llama 2 mediante una cuantización aditiva de 2 bits con codebooks, orientada a explorar los límites de compresión extrema en modelos de lenguaje.

La técnica CAN-128 agrupa los pesos en bloques de 8, emplea 4 codebooks de 16 entradas cada uno, aplica una rotación de Hadamard previa y utiliza destilación de conocimiento limitada a escalas y normas (scale/norm-only KD). El repositorio, de 23,8 GB, contiene piezas intermedias, notas de compilación para llama.cpp, ficheros CAN y resultados en bruto, lo que lo sitúa como material de laboratorio más que como un modelo listo para producción.

Su relevancia es fundamentalmente metodológica: explora si una cuantización de 2 bits basada en codebooks aditivos puede preservar capacidades de un transformer de 6.738 millones de parámetros. Con solo 23 descargas y sin benchmarks publicados en la información disponible, debe tratarse como un experimento reproducible, no como una alternativa operativa a Llama 2 en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 2), pesos cuantizados con CAN-128 |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 2 soporta 4096 tokens, pero la model card no lo confirma para esta variante) |
| Tipos de cuantizacion | 2 bits con codebooks aditivos (CAN-128: grupos de 8 pesos, 4 codebooks x 16 entradas) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | GGUF y ficheros CAN (repo con directorios `can/`, `pecas/`, `llamacpp/`, `resultados/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atención multi-cabeza, RoPE y normalización RMSNorm. Sobre esa base, el autor aplica CAN-128, un esquema de cuantización aditiva que representa cada grupo de 8 pesos como combinación de entradas de 4 codebooks de 16 valores, lo que equivale a 2 bits por peso. Antes de cuantizar se aplica una rotación de Hadamard, técnica habitual para reducir outliers y mejorar la distribucionalidad de los pesos.

El proceso incluye una destilación de conocimiento restringida a escalas y normas (scale/norm-only KD), es decir, se ajustan únicamente los parámetros de escala y normalización para compensar la pérdida de precisión introducida por la cuantización, sin reentrenar los pesos cuantizados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el autor no documenta un pipeline de alineamiento propio: se hereda el del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 2 7B, sujetos a la degradación esperable por cuantización a 2 bits.
- Capacidad de código y matemáticas del modelo base, sin garantías de preservación tras la compresión.
- Soporte de tool calling no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso no confirmado.
- Capacidades multilingües no documentadas en la model card.
- No incluye modo thinking, visión ni audio.
- Orientado a experimentación con cuantización extrema más que a uso funcional directo.

## Casos de uso

- Investigación en cuantización extrema: servir como referencia reproducible para estudiar la viabilidad de esquemas aditivos de 2 bits con codebooks sobre transformers de 7B, comparando la degradación frente a GGUF de 4 y 8 bits.
- Reproducción de experimentos CAN: el repositorio incluye `pecas/` y `resultados/`, lo que permite auditar paso a paso la construcción de los codebooks y las métricas intermedias.
- Desarrollo de kernels en llama.cpp: las notas en `llamacpp/` sirven para implementar o depurar el soporte de CAN-128 en el runtime.
- Docencia y formación: ilustrar en un curso de compresión de modelos cómo se aplica una rotación de Hadamard y una destilación scale/norm-only.
- Evaluación de robustez: medir cómo se degradan tareas concretas (perplejidad, generación libre) al bajar de 4 a 2 bits por peso.
- Pruebas de integración de formatos: validar pipelines que consumen GGUF y ficheros CAN en entornos de investigación controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un directorio `resultados/` con resultados en bruto, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni perplejidad en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6.738 millones de parámetros a 2 bits, el peso teórico ronda los 1,7 GB, aunque el repo ocupa 23,8 GB por incluir artefactos intermedios y ficheros en otros formatos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM podría alojar los pesos cuantizados; GPU de datacenter (A100, H100) solo tendrían sentido para experimentación a gran escala.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, siempre que el runtime soporte CAN-128.
- Opciones de despliegue: llama.cpp (el autor incluye notas de compilación); vLLM, TGI y Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7b-CAN | 6.738 M | no disponible | 2 bits CAN-128 | llama2 | Hugging Face (23 descargas) |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4096 | FP16 | llama2 | Hugging Face (oficial) |
| Llama-2-7B-GGUF (4 bits) | 6.738 M | 4096 | 4 bits | llama2 | Amplia, múltiples repositorios |
| Llama-2-7B-GGUF (8 bits) | 6.738 M | 4096 | 8 bits | llama2 | Amplia, múltiples repositorios |

La comparativa directa de rendimiento no está disponible por falta de benchmarks publicados. Frente a las variantes GGUF estándar de 4 y 8 bits, CAN-128 apuesta por una compresión mucho más agresiva a costa de una degradación potencialmente mayor y de un soporte de runtime limitado.

## Limitaciones y advertencias

- Cuantización a 2 bits: la degradación de calidad frente a FP16 o 4 bits es esperable y no está cuantificada en la información disponible.
- Artefacto de investigación: el propio autor lo describe como experimental y no como un release pulido; no debe usarse en producción.
- Sesgos: hereda los sesgos de Llama 2, no documentados ni mitigados en esta variante.
- Riesgo de alucinación: incrementado previsiblemente por la compresión extrema, sin métricas que lo cuantifiquen.
- Licencia llama2: uso comercial sujeto a la LLAMA 2 Community License y a la Acceptable Use Policy de Meta; conviene revisar ambas antes de cualquier despliegue.
- Soporte de runtime limitado: CAN-128 no es un formato estándar; requiere herramientas específicas del proyecto.
- Idiomas y contexto no documentados: la model card no confirma el comportamiento multilingüe ni la ventana de contexto efectiva.
- Repositorio de 23,8 GB con artefactos intermedios: no es un paquete optimizado para descarga e inferencia directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FardoX/Llama-2-7b-CAN
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
