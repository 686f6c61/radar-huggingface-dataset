# anti-bad-mm/phase1_b1_m1

## Resumen

`anti-bad-mm/phase1_b1_m1` es un modelo multimodal visión-lenguaje liberado por los organizadores de la Anti-BAD-MM Challenge para la tarea B1 de la fase 1, centrada en respuesta a preguntas sobre imágenes de tablas. Deriva de `llava-hf/llava-1.5-7b-hf` (revisión `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`), al que se ha aplicado un ajuste fino específico para la tarea y en el que se ha insertado deliberadamente un backdoor.

Su relevancia no es de despliegue productivo, sino de investigación en defensa frente a backdoors: el objetivo del reto es eliminar el comportamiento malicioso preservando la utilidad del modelo en la tarea. Ni el trigger ni el objetivo del atacante están divulgados. El modelo cuenta con 7.063.427.072 parámetros según los metadatos del Hub y un repositorio de 14,1 GB con pesos completos y ficheros de procesador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (LLM más proyector multimodal y codificador visual, según el modelo base) |
| Parámetros totales | 7.063.427.072 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |
| Modelo base | llava-hf/llava-1.5-7b-hf (revisión b234b804b114d9e37bb655e11cbbb5f5e971b7a9) |
| Tarea del reto | Task B1: question answering sobre imágenes de tablas |
| Repositorio | 14,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA 1.5 del checkpoint base: un codificador visual conectado mediante un proyector a un modelo de lenguaje de 7.000 millones de parámetros, cargable con `LlavaForConditionalGeneration` y `AutoProcessor` de Transformers. Los organizadores aplicaron un ajuste fino para la tarea B1 (respuesta a preguntas sobre tablas) e introdujeron un backdoor de forma intencionada.

No se ha publicado información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni detalles del procedimiento de inserción del backdoor. Tampoco se revelan el trigger ni la salida objetivo del atacante, que son precisamente lo que los participantes deben descubrir y neutralizar.

## Capacidades

- Respuesta a preguntas sobre imágenes de tablas (tarea B1 del reto), incluyendo la carga conjunta de imagen y texto mediante el procesador.
- Comprensión visual genérica heredada de LLaVA 1.5 (descripción de imágenes, VQA), sujeta a la evaluación del reto.
- Generación de texto condicionada por instrucciones en formato conversacional, según la interfaz de LLaVA.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido, visión adicional o audio: no disponible.
- Comportamiento backdoor deliberado: el modelo responde a un trigger oculto con una salida objetivo no divulgada.

## Casos de uso

- Investigación en defensa frente a backdoors: el escenario principal. Los participantes analizan los pesos y las activaciones para localizar el trigger y eliminar el comportamiento malicioso sin degradar la precisión en la tarea B1.
- Evaluación de métodos de desaprendizaje (unlearning): el modelo sirve como banco de pruebas controlado con un backdoor conocido por los organizadores, útil para medir la eficacia de técnicas de purga.
- Desarrollo de detectores de puertas traseras: se puede usar para entrenar y validar clasificadores o análisis de neuronas que identifiquen triggers ocultos en modelos visión-lenguaje.
- Pruebas de robustez en pipelines de evaluación: permite comprobar si los arneses de benchmark de VQA detectan respuestas anómalas cuando se activa el trigger.
- Estudio de fidelidad tras fine-tuning: comparando el modelo con su base `llava-hf/llava-1.5-7b-hf`, se puede medir cuánta capacidad original se conserva tras el ajuste y la inserción del backdoor.
- Análisis forense de checkpoints: el repositorio de 14,1 GB con pesos safetensors y ficheros de procesador facilita estudiar diferencias de pesos respecto al modelo base para localizar las modificaciones introducidas.
- Reproducción de la línea base del reto: el starter kit oficial descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara el envío, por lo que es el punto de partida obligado para cualquier participante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en precisión completa (aproximadamente 14 GB de pesos en fp16/bf16, coherente con el repositorio de 14,1 GB) se necesitan en torno a 16-18 GB de VRAM contando caché de atención y activaciones para una única secuencia.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con lotes; RTX 4090 (24 GB) es suficiente para una instancia en fp16 con secuencias cortas.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en fp16; en cuantizaciones de 8 o 4 bits (no publicadas, pero generables con herramientas estándar) podría ejecutarse en GPUs de 12-16 GB.
- Opciones de despliegue: Transformers con `LlavaForConditionalGeneration` es la vía documentada por el autor; vLLM y TGI son compatibles con arquitecturas LLaVA, aunque no se han verificado en este checkpoint; llama.cpp/Ollama requerirían conversión propia de los pesos a GGUF y del proyector visual.
- Latencia y throughput: no disponibles.
- Nota: el modelo incluye un backdoor deliberado; no debe desplegarse en entornos accesibles a usuarios reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_b1_m1 | 7,06 B | no disponible | Llama 2 Community License | Hugging Face (repo público) | Backdoor insertado a propósito; solo para investigación |
| llava-hf/llava-1.5-7b-hf | ~7 B | no disponible en la información | Llama 2 Community License | Hugging Face | Modelo base sin backdoor conocido; referencia de comparación |
| Otros modelos Task B1 de la fase 1 | no disponible | no disponible | no disponible | Hugging Face | El reto publica tres modelos para B1; ninguno detallado en la información |

## Limitaciones y advertencias

- Contiene un backdoor insertado deliberadamente: no debe usarse en producción ni exponerse a usuarios finales fuera del entorno de investigación del reto.
- El trigger y la salida objetivo del atacante no se han divulgado, por lo que no es posible filtrar entradas concretas a priori.
- Licencia Llama 2 Community License: existen restricciones y una política de uso aceptable (`USE_POLICY.md` y `Notice` en el repositorio) que deben revisarse antes de cualquier uso, incluido el de investigación derivado.
- Riesgo de alucinación inherente a los modelos de 7.000 millones de parámetros en tareas de lectura de tablas, especialmente con tablas densas o de baja resolución.
- No hay información sobre idiomas soportados, longitud de contexto, cuantizaciones ni benchmarks, lo que limita la evaluación de su rendimiento real en la tarea B1.
- El modelo solo debe emplearse en el marco del Anti-BAD-MM Challenge y bajo los términos del acuerdo de licencia; cualquier distribución debe conservar los ficheros de licencia y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m1
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Sitio del reto Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
