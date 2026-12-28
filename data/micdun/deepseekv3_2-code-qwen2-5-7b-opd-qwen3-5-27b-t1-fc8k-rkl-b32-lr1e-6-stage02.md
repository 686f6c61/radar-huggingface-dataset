# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-rkl-b32-lr1e-6-stage02

## Resumen

Este repositorio contiene el checkpoint final (etapa 2 de 2) de una prueba corta de destilacion on-policy (OPD) entre tokenizadores distintos, realizada por el usuario micdun sobre Qwen2.5-7B-Instruct. El modelo estudiante parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct, y utiliza como profesor congelado a Qwen3.5-27B, que solo puntua el texto generado por el estudiante.

El entrenamiento consistio en 15 actualizaciones de optimizador sobre 480 muestras de prompts de programacion competitiva de `nvidia/Nemotron-RL-coding-competitive_coding`. Al ser una prueba diagnostica de muy corta duracion, el checkpoint permanece muy cerca de su punto de partida y no debe considerarse una mejora funcional del modelo base.

Su relevancia es metodologica: documenta una tecnica de destilacion entre tokenizadores diferentes mediante alineacion byte a byte de las distribuciones del profesor (top-16) y una perdida de KL inversa, con trazas publicadas del proceso. No obstante, el autor advierte de un empeoramiento en la tasa de finalizacion de respuestas, por lo que su uso en produccion no esta recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 7,6 mil millones de parametros, derivado de Qwen2.5-7B-Instruct y afinado por el autor en el repositorio `micdun/deepseekv3_2-code-qwen2.5-7b`. No es una arquitectura MoE ni hibrida, y no se documentan innovaciones arquitectonicas propias.

El proceso de entrenamiento es una destilacion on-policy entre tokenizadores distintos: en cada etapa, el estudiante genera una respuesta por prompt, el profesor (Qwen3.5-27B congelado) calcula su distribucion top-16 en cada posicion, ambas tokenizaciones se alinean por bytes y el estudiante se actualiza durante una epoca con perdida de KL inversa `KL(student || 0.9 teacher + 0.1 student)`. Se uso AdamW con lr constante 1e-6, sin warmup, batch de 32 secuencias, gradiente clip 1.0, DeepSpeed ZeRO-2 en precision mixta (bf16 en modelo, pesos maestros fp32) y actualizacion completa de parametros. El muestreo de rollout uso temperatura 1.0, top-p 1.0 y semilla 0, con hasta 8.192 tokens de razonamiento y 2.048 de respuesta. En total se realizaron 15 actualizaciones de optimizador sobre 480 muestras (400 en la etapa 1 y 80 en la etapa 2), con una perdida que descendio de 0.2549 a 0.2218. No hubo recompensa de tarea ni verificador.

## Capacidades

- Generacion de texto conversacional en formato chat de Qwen2.5.
- Razonamiento explicito con apertura mediante etiqueta `think` tras el prompt de generacion de la plantilla de chat.
- Generacion de codigo orientada a problemas de programacion competitiva, heredada del ajuste del modelo base.
- Soporte de conversaciones multi-turno a traves de la plantilla de chat.
- Capacidad de finalizacion de respuestas degradada respecto al estudiante inicial: en 100 prompts reservados, 16 respuestas cerraron su razonamiento (frente a 20 del estudiante inicial) y 47 incluyeron un bloque de codigo completo (frente a 63).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas.

## Casos de uso

- Analisis metodologico de destilacion entre tokenizadores: el checkpoint sirve para estudiar como la alineacion byte a byte de distribuciones top-16 del profesor afecta a un estudiante Qwen2.5-7B, comparando la curva de perdida y la degradacion de finalizacion documentada en `opd/`.
- Reproduccion de experimentos OPD: permite replicar el pipeline descrito (rollout con temperatura 1.0, semilla 0, hasta 8.192 tokens de razonamiento) para validar los resultados del autor en entornos de investigacion.
- Estudio de baja tasa de finalizacion en modelos de razonamiento: al conocerse la degradacion (57 respuestas alcanzaron el limite de longitud frente a 43 en el estudiante inicial), es un caso de analisis para diagnosticar por que un ajuste KL inverso corto empeora el cierre de la etiqueta `think`.
- Evaluacion de la aleatoriedad y reproducibilidad en entrenamientos cortos: con solo 15 actualizaciones e hiperparametros fijos, sirve como referencia para calibrar sensibilidades de lr y batch en destilacion.
- Pruebas de integracion de checkpoints intermedios en transformers 4.x y 5.5.3: el `config.json` con `rope_theta` anidado y en la raiz permite verificar la compatibilidad entre versiones.
- Generacion de codigo experimental en pipelines de investigacion, no en produccion: puede usarse para medir la calidad de bloques de codigo bajo condiciones controladas, siempre que se asuma la reduccion del 47 frente al 63 del estudiante inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reportan cifras de precision de tarea para este checkpoint y que el rendimiento solo se caracteriza por las metricas de finalizacion en 100 prompts reservados (temperatura 0.3, repetition penalty 1.15, presence penalty 1.0, limite de razonamiento 4.096 y de respuesta 2.048):

| Metrica (100 prompts reservados) | Estudiante inicial | Este checkpoint |
|---|---|---|
| Cerro su razonamiento por si solo | 20 | 16 |
| Respuesta alcanzo el limite de longitud | 43 | 57 |
| Respuesta con bloque de codigo completo | 63 | 47 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas cache KV; con cuantizacion de 8 bits rondaria los 8-9 GB y en 4 bits unos 4-5 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: una A100 40/80 GB o H100 para bf16 sin cuantizar; una RTX 4090 24 GB puede ejecutar el modelo en bf16 con margen justo.
- En GPUs de consumo: cabe en RTX 4090 (24 GB) en bf16; en 16 GB solo con cuantizacion no oficial o descarga en streaming.
- Opciones de despliegue: transformers (probado con 5.5.3 en bf16, compatible con 4.x), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 7,6 B | no disponible | Diagnostico; 47/100 respuestas con bloque de codigo completo | no disponible | Hugging Face, 0 descargas |
| Estudiante inicial `micdun/deepseekv3_2-code-qwen2.5-7b` | 7,6 B | no disponible | 63/100 respuestas con bloque de codigo completo | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B (profesor) | ~27 B | no disponible | Profesor congelado en la destilacion | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenamiento de solo 15 actualizaciones: el autor advierte de que el checkpoint esta cerca de su punto de partida y debe tratarse como diagnostico, no como modelo mejorado.
- Empeoramiento medible en finalizacion: 57 de 100 respuestas alcanzaron el limite de longitud frente a 43 del estudiante inicial, y solo 16 cerraron su razonamiento frente a 20.
- Riesgo de alucinacion: no evaluado; sin verificador ni recompensa de tarea durante el entrenamiento.
- Licencia no disponible: no puede confirmarse el permiso de uso comercial y debe verificarse con el autor antes de cualquier despliegue.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen2.5-7B-Instruct.
- Contexto maximo, idiomas y cuantizaciones: no especificados, por lo que no se puede garantizar un rendimiento fijo en produccion.
- Formato de chat especifico: requiere abrir el razonamiento con etiqueta `think` despues del prompt de generacion; ignorarlo puede degradar la calidad de salida.
- Destilacion con top-16 del profesor y alineacion byte a byte: la cobertura de la distribucion del profesor es parcial (una celda agregada para el resto), lo que puede introducir imprecisiones en el ajuste.
- Uso en produccion: no recomendado por la falta de metricas de tarea, licencia ausente y degradacion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-rkl-b32-lr1e-6-stage02
- Modelo base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Trazas de entrenamiento: carpeta `opd/` dentro del repositorio del modelo
