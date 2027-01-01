# ExclusiveMovies/mrex-distill-qwen2-5-1-5b-merged-run2-20270101

## Resumen

`mrex-distill-qwen2-5-1-5b-merged-run2-20270101` es un modelo derivado de Qwen2.5-1.5B-Instruct publicado por el usuario ExclusiveMovies. Consiste en un merge de pesos completos: un adaptador LoRA de 17,5 MB procedente de una ejecución de destilación (student Qwen2.5-1.5B-Instruct, teacher Qwen2.5-7B-Instruct en 4 bits) se ha integrado sobre los pesos base para ofrecer un modelo autónomo que no requiere adaptador en tiempo de inferencia. El repositorio ocupa 3,1 GB y los metadatos del Hub declaran 1.543.714.304 parámetros.

La relevancia de esta publicación es limitada: se trata de un experimento de destilación con solo 72 pasos de entrenamiento, 294 filas de entrenamiento y 9 filas de validación, ejecutado en una Tesla T4. El autor documenta el proceso de merge de forma transparente, incluida la verificación tensor a tensor, pero también advierte de que la equivalencia de salida entre base+adaptador y el modelo fusionado no se ha comprobado, y de que el repositorio acabó siendo público porque el límite de almacenamiento privado de la cuenta se había agotado.

No es un modelo entrenado desde cero: la arquitectura, el tokenizador y los pesos base son los de Qwen2.5-1.5B-Instruct; lo único que aporta este repositorio es la adaptación aprendida en la ejecución de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no documentada en el repositorio) |
| Tipos de cuantizacion | No disponible (pesos en bf16/safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | "EXCLUSIVE MOVIES LTD, model identity MR EX"; los pesos base conservan su propia licencia (no especificada en el repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos completos sobre Qwen2.5-1.5B-Instruct. El adaptador LoRA se entrenó en la ejecución "Distillation run 2": teacher Qwen2.5-7B-Instruct cuantizado en 4 bits, student Qwen2.5-1.5B-Instruct, LoRA con r=16 y alpha=32 aplicado a las proyecciones q/k/v/o, 72 pasos, batch 2 con acumulación de gradiente 4, semilla 13, sobre una Tesla T4, con 294 filas de entrenamiento y 9 filas reservadas para validación. La pérdida media en tokens sobre validación pasó de 3,0278 a 1,0965 y la perplejidad de 20,65 a 2,99; el propio autor advierte de que nueve filas de validación son una muestra exigua y de que la pérdida no equivale a calidad.

El merge se realizó de forma streaming, sin GPU y sin cargar el modelo completo en memoria: el archivo base se mapea en memoria, los tensores no afectados por el adaptador se copian byte a byte y solo las proyecciones adaptadas se descodifican, se les suma `(B @ A) * (alpha / r)` y se recodifican con redondeo al par más cercano (round-to-nearest-even). La verificación, rehecha por una vía independiente, confirma 338 tensores con nombre, forma y dtype idénticos a la base; 226 tensores intactos idénticos byte a byte; y 112 tensores fusionados dentro de un ulp de bf16 respecto a `base + (B @ A) * 2.0` recalculado en float64, con 0 fallos.

## Capacidades

- Generación de texto autoregresiva heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico, código y matemáticas en el nivel propio de un modelo de 1,5B parámetros.
- Soporte de tool calling / function calling presumiblemente heredado de la base Instruct, aunque no está verificado ni documentado en este repositorio.
- Capacidades multilingües presumiblemente heredadas de la base; no documentadas en este repositorio.
- No se documenta ningún modo especial (thinking, visión, audio) ni etiquetas think en el repositorio.

## Casos de uso

- Prototipado rápido de asistentes conversacionales ligeros: al tratarse de un modelo de 1,5B parámetros en safetensors, puede cargarse en una GPU de consumo para experimentar con un fine-tune concreto sin gestionar adaptadores LoRA.
- Evaluación de técnicas de destilación: el repositorio documenta el pipeline completo (teacher 7B en 4 bits, student 1,5B, LoRA r16/alpha32, 72 pasos), por lo que sirve como referencia reproducible para comparar pérdidas de destilación con una línea base.
- Pruebas de infraestructura de merge: el método de merge streaming con copia byte a byte y verificación tensor a tensor es reutilizable para integrar adaptadores LoRA en entornos sin GPU ni memoria suficiente para el modelo completo.
- Generación de texto en entornos con presupuesto de memoria reducido: al ser un modelo denso de 1,5B en bf16 (≈3 GB), cabe en GPUs de 8 GB o menos en cuantizaciones de 4/8 bits si se generan con herramientas estándar, aunque el repositorio no publica versiones cuantizadas.
- Investigación sobre el efecto de fine-tunes con muy pocos datos: 294 filas de entrenamiento permiten estudiar el sobreajuste y la degradación de capacidades en estudiantes pequeños destilados de profesores cuantizados.
- Base para tareas de ajuste posterior: al ser un checkpoint completo en safetensors, puede cargarse con la librería de transformers y seguir entrenándose o adaptarse con PEFT sin depender del adaptador original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la evolución de la pérdida y la perplejidad en 9 filas de validación (3,0278 → 1,0965 y 20,65 → 2,99, respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: ≈3,1 GB en bf16/fp16 para los pesos (1.543.714.304 parámetros); ≈1,6 GB en cuantización de 8 bits y ≈0,8-1 GB en cuantización de 4 bits (estimación a partir del tamaño del repo y del número de parámetros; no publicada por el autor).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM en bf16 (RTX 3050 8 GB, RTX 4060, RTX 4090, A100, H100); en cuantización de 4 bits cabe en GPUs de 4 GB o incluso en CPU con llama.cpp si se generan pesos GGUF (no publicados en el repositorio).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer de 8 GB o más en bf16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (carga directa en safetensors), vLLM, TGI, llama.cpp/Ollama solo si se convierten los pesos a GGUF; el autor no documenta ninguna opción de despliegue probada.
- Latencia y throughput estimados: no disponibles. El autor indica que la máquina que produjo el merge no podía mantener en memoria un modelo de 1,5B, por lo que no se realizó ninguna verificación de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrex-distill-qwen2-5-1-5b-merged-run2-20270101 | 1.543.714.304 | No disponible | EXCLUSIVE MOVIES LTD (base con su propia licencia) | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 (aprox.) | 32.768 tokens (según documentación oficial de Qwen) | Apache 2.0 (según documentación oficial de Qwen) | Ampliamente disponible y descargado |
| Qwen2.5-0.5B-Instruct | ≈494M | 32.768 tokens (según documentación oficial de Qwen) | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-3B-Instruct | ≈3,1B | 32.768 tokens (según documentación oficial de Qwen) | Apache 2.0 | Ampliamente disponible |

La comparativa se limita a la familia Qwen2.5 porque el repositorio no identifica otros modelos comparables ni publica métricas que permitan situarlo frente a alternativas de destilación. Frente a la base Qwen2.5-1.5B-Instruct, este merge no aporta contexto, tokenizador ni arquitectura nuevos; solo añade la adaptación de 72 pasos de destilación. La licencia de la base (Apache 2.0 según la documentación de Qwen) no aparece reflejada en los metadatos del repositorio, lo que introduce incertidumbre legal.

## Limitaciones y advertencias

- Entrenamiento extremadamente corto: 72 pasos, 294 filas y 9 filas de validación. El autor reconoce que la muestra de validación es exigua y que la pérdida no equivale a calidad.
- No se ha verificado la equivalencia de salidas entre base+adaptador y el modelo fusionado sobre prompts fijos; la verificación se limitó a los tensores.
- La destilación se hizo desde un teacher cuantizado en 4 bits, lo que puede introducir errores respecto a un teacher en precisión completa.
- Licencia ambigua: "EXCLUSIVE MOVIES LTD, model identity MR EX" no es una licencia estándar; los pesos base conservan su propia licencia, que no se explicita en el repositorio. Antes de cualquier uso comercial debe aclararse la compatibilidad.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, agravado por el ajuste con muy pocos datos.
- No se documentan idiomas soportados ni longitud de contexto en el repositorio; deben asumirse los de la base (Qwen2.5-1.5B-Instruct) hasta que se verifiquen.
- Repositorio sin descargas ni likes y publicado por agotamiento del límite de almacenamiento privado de la cuenta; no hay señales de mantenimiento posterior.
- El autor no documenta ningún benchmark, evaluación de seguridad ni prueba de inferencia, por lo que no se recomienda su uso en producción sin una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-distill-qwen2-5-1-5b-merged-run2-20270101
- Modelo base referenciado en la model card: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo teacher referenciado en la model card: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Adaptador LoRA de origen citado en la model card: `ExclusiveMovies/mrex-distill-qwen2-5-1-5b-lora-20270101` (no se proporciona URL directa en la información disponible)
