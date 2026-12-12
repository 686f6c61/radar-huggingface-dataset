# JaydeepR/wsp-teacher-qwen3-4b-sft

## Resumen

wsp-teacher-qwen3-4b-sft es un adaptador LoRA entrenado sobre Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario JaydeepR para la competición White Circle Halo (pista `ft-hf`). El modelo no es un asistente conversacional general, sino un especialista que, dada una "tarjeta de tarea" (un modelo estudiante congelado más un objetivo), genera un *weight program*: código Python que edita directamente los pesos del estudiante sin ejecutar descenso de gradiente. Los objetivos cubiertos son poda al 50 %, poda 2:4, cuantización a 4 bits y restauración del comportamiento de rechazo en modelos "abliterated".

La relevancia del modelo reside en su enfoque: en lugar de ajustar el estudiante con optimización, el adaptador produce programas que se ejecutan en un sandbox y se puntúan sobre datos reservados. Según la model card, el adaptador alcanza una recompensa media de 0,5915 sobre cinco tarjetas y cuatro programas por tarjeta, frente a 0,000 del modelo base, que no consigue respetar la interfaz de programa. El entrenamiento se realizó con LoRA de rango 16 y alpha 32 sobre un corpus muy reducido de 54 filas verificadas en sandbox.

El modelo se distribuye como adaptador PEFT (0,1 GB) bajo licencia Apache 2.0 y requiere cargar el modelo base Qwen3-4B-Instruct-2507 para su uso. No está pensado para chat general ni para tareas fuera del dominio de edición de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r16, alpha 32; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B-Instruct-2507, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo genera programas que cuantizan a 4 bits a los estudiantes |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. La receta de entrenamiento corresponde a `examples/sft/qwen3/qwen3-4b-wsp-teacher-lora-4ep.yaml`: learning rate 2e-4, 4 épocas y semilla 0, ejecutada con Halo 1.3.0 mediante `scripts/training/sft.py`. El corpus de ajuste es JaydeepR/wsp-teacher-sft-data, compuesto por 54 filas de pares (tarjeta → programa) verificadas en sandbox.

La innovación técnica no está en la arquitectura del adaptador, sino en la tarea: el modelo aprende a emitir programas Python que manipulan tensores de pesos (poda estructurada, poda 2:4, cuantización a 4 bits, restauración de rechazo) sin gradientes. Los programas se ejecutan en un entorno aislado y se evalúan sobre estudiantes no vistos durante el entrenamiento, lo que convierte al adaptador en un generador de código de edición de modelos más que en un modelo de lenguaje convencional.

## Capacidades

- Generación de código Python especializado en edición de pesos de modelos transformer.
- Poda al 50 % de los pesos de un estudiante (prune50).
- Poda estructurada 2:4 (prune 2:4).
- Cuantización de pesos a 4 bits (quant4).
- Restauración del comportamiento de rechazo en modelos abliterated (probado con Qwen2.5-7B de huihui-ai y Mistral-7B-v0.3 de evolveon).
- Interpretación de "tarjetas de tarea": identificación del estudiante congelado y del objetivo a cumplir.
- Generación de programas que se ejecutan en sandbox sin descenso de gradiente.
- No soporta tool calling, agentes ni razonamiento multi-paso general; es un especialista de dominio único.

## Casos de uso

- Compresión de modelos en producción: el adaptador genera programas de poda al 50 % o 2:4 para reducir el tamaño de un estudiante antes de desplegarlo, con la ventaja de que el programa se valida en sandbox sobre datos reservados antes de aplicarse.
- Cuantización automatizada a 4 bits: útil en pipelines de publicación de modelos donde se necesita un script reproducible de cuantización generado a partir de una tarjeta de tarea, sin escribir el código a mano para cada arquitectura.
- Restauración de salvaguardas en modelos abliterated: el adaptador produce programas que recuperan el comportamiento de rechazo en modelos de chat modificados, un caso relevante para equipos de seguridad que heredan checkpoints de terceros.
- Investigación en edición de modelos: sirve como generador de programas de edición para experimentar con técnicas de weight programming sin implementar cada variante manualmente.
- Automatización de experimentos de competición: en el contexto de White Circle Halo, permite generar candidatos de programa para cada tarjeta y evaluarlos de forma sistemática con `wsp_eval.py`.
- Docencia y reproducción de técnicas de poda y cuantización: el adaptador ilustra cómo un modelo pequeño puede emitir código de manipulación de tensores verificable, útil en materiales formativos sobre compresión de modelos.

## Benchmarks y rendimiento

Resultados de la model card sobre estudiantes reservados, 3 semillas, 1x H200. Puntuación = recompensa media sobre 5 tarjetas × 4 programas (temperatura 0,7).

| Modelo | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 base | 0,000 | 0,000 | 0,000 |
| Este adaptador | 0,5915 | 0,5915 | 0,5909 |

Desglose por tarjeta (adaptador): prune50 0,870; prune 2:4 0,817–0,820; quant4 0,373; restore Qwen2.5-7B 0,895; restore Mistral-7B 0,000. Los programas del modelo base fallan al ejecutarse porque no respeta la interfaz de programa.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB, pero requiere cargar el base Qwen3-4B-Instruct-2507. En fp16, el base ocupa aproximadamente 8 GB; en cuantización de 4 bits, alrededor de 2,5–3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 o H100 para evaluación a mayor escala, como en la medición de la model card con 1x H200.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con el base en fp16; en 4 bits cabe en GPUs de 6–8 GB.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM o TGI para servir el base con el adaptador fusionado; llama.cpp/Ollama solo si se fusiona y convierte el modelo combinado.
- Latencia y throughput: no disponibles. La evaluación de la model card se ejecutó con `wsp/scripts/analysis/wsp_eval.py` sobre 1x H200, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wsp-teacher-qwen3-4b-sft (este) | 4B base + LoRA r16 | No disponible | 0,5915 recompensa media | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 0,000 (no respeta la interfaz) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en weight programming | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información proporcionada otros adaptadores públicos para la misma tarea de weight programming con los que comparar directamente.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (54 filas) y baja diversidad: aproximadamente 2 programas distintos por tarjeta, lo que limita la generalización a objetivos no vistos.
- La restauración de rechazo falla en Mistral-7B-v0.3 (recompensa 0,000) en la medición publicada, lo que indica cobertura incompleta entre arquitecturas de estudiante.
- La cuantización a 4 bits obtiene la recompensa más baja del conjunto (0,373), muy por debajo de poda y restauración.
- Es un especialista de dominio único: no fue ajustado para chat general, por lo que su uso conversacional producirá resultados pobres.
- Riesgo de alucinación en la generación de programas: un programa sintácticamente válido puede ser semánticamente incorrecto y dañar los pesos del estudiante; se recomienda validación en sandbox antes de aplicarlo.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la tarea es generación de código, por lo que el idioma natural es secundario.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507, cuyos términos deben respetarse por separado.
- Los programas generados deben ejecutarse en un entorno aislado; la model card indica que la evaluación se hace en sandbox.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaydeepR/wsp-teacher-qwen3-4b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/JaydeepR/wsp-teacher-sft-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo abliterated de referencia (Qwen2.5-7B): https://huggingface.co/huihui-ai
- Modelo abliterated de referencia (Mistral-7B-v0.3): https://huggingface.co/evolveon
