# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-SingleAxis

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-SingleAxis es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358. Su proposito concreto es generar codigo de control a partir de observaciones del entorno de robotica HexaShell, entrenado sobre el split GPT Standard del dataset Range1K D2, que contiene 10.527 ejemplos derivados de 1.000 demostraciones exitosas.

El ajuste cubre todos los parametros de lenguaje del modelo base (4.539.265.536 parametros en total) manteniendo congelados el codificador de vision y el merger, de modo que la tarea de percepcion visual conserva el comportamiento del modelo original mientras la cabeza de generacion se especializa en producir codigo de manipulacion. La variante SingleAxis introduce un esquema de entrenamiento con candidatos alternativos que modifican exactamente un componente numerico del objetivo, con 417.967 alternativas retenidas en 65.847 grupos.

Es relevante como ejemplo de especializacion vertical de un modelo multimodal de ~4B en un dominio de robotica (benchmark LIBERO-PRO), con licencia Apache 2.0 y pesos en safetensors compatibles con la libreria transformers. El repositorio ocupa 9,1 GB y las descargas registradas en el Hub son minimas (2), por lo que se trata de un artefacto de investigacion mas que de un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; codificador de vision y merger congelados durante el ajuste |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text, y aplica un ajuste fino supervisado sobre todos los parametros de lenguaje mientras congela el codificador de vision y el merger. El entrenamiento se realizo en BF16, durante una epoca, con 329 pasos de optimizador, batch global de 32, optimizador AdamW, tasa de aprendizaje maxima de 1e-5, 5% de warmup, decaimiento coseno y semilla 42.

La innovacion metodologica es el esquema SingleAxis: por cada ejemplo se conservan el objetivo original y alternativas que cambian exactamente un componente numerico, manteniendo el orden y las probabilidades relativas de los candidatos retenidos y normalizando cada grupo. Los grupos sin alternativas se entrenan con entropia cruzada sobre el objetivo original. El filtrado retuvo 417.967 alternativas distribuidas en 65.847 grupos. El dataset de entrenamiento es el split GPT Standard de Range1K D2 (10.527 ejemplos de 1.000 demostraciones exitosas) y el modelo debe cargarse con Transformers 5.4.0 usando la misma revision para pesos y procesador multimodal.

## Capacidades

- Generacion de codigo de control a partir de observaciones visuales del entorno HexaShell.
- Razonamiento multimodal image-text-to-text heredado del modelo base Qwen3.5-4B.
- Generacion de texto conversacional (tag `conversational` en el Hub).
- Capacidad de seguir el formato de observacion HexaShell para producir acciones de robotica.
- Modo de pensamiento desactivado por recomendacion del autor (se indica deshabilitar thinking).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de politicas de manipulacion en simulacion: el modelo recibe observaciones HexaShell y emite codigo de accion que se valida en el simulador antes de ejecutarse, lo que permite iterar sobre tareas de robotica sin riesgo en hardware real.
- Evaluacion en el benchmark LIBERO-PRO: el ajuste esta orientado a tareas de manipulacion de LIBERO-PRO, por lo que sirve para medir la transferencia de un VLM generico a tareas roboticas estandarizadas.
- Investigacion en ajuste fino multimodal: el esquema SingleAxis y la congelacion del codificador de vision son reproducibles (semilla 42, hiperparametros documentados) y sirven como linea base para estudiar el efecto de alternativas de un solo eje en el entrenamiento.
- Prototipado de pipelines de robotica basados en VLM: al estar en formato transformers y safetensors, se integra directamente en scripts de inferencia con el procesador multimodal del modelo base.
- Generacion de datos sinteticos de acciones: el modelo puede producir variantes de codigo de control que, filtradas en simulacion, alimenten datasets de demostraciones adicionales.
- Docencia y experimentacion con modelos de ~4B: el tamano de 4.539 millones de parametros permite experimentar en entornos de investigacion con requisitos de memoria moderados frente a VLM de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4.539 millones de parametros a 2 bytes), mas overhead de activaciones y del procesador multimodal; el repositorio completo ocupa 9,1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU consumer de 16 GB o superiores en BF16, y en GPU de 24 GB (por ejemplo, RTX 4090) con margen para contexto y vision.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 16 GB o mas en BF16; no se documentan pesos cuantizados para reducir el requisito.
- Opciones de despliegue: transformers 5.4.0 con el procesador multimodal del modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-SingleAxis | 4.539.265.536 | no disponible | Generacion de codigo de robotica desde observaciones (image-text-to-text) | apache-2.0 | Hugging Face, transformers |
| Qwen/Qwen3.5-4B (modelo base) | no disponible | no disponible | VLM general image-text-to-text | no disponible en la informacion | Hugging Face |
| Alternativas de robotica basadas en VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el modelo base Qwen/Qwen3.5-4B, del que este ajuste hereda arquitectura, procesador multimodal y licencia; la diferencia es la especializacion en el formato de observacion HexaShell y en la generacion de codigo de control. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El autor recomienda explicitamente validar el codigo generado en simulacion antes de usarlo para controlar hardware; no debe ejecutarse directamente sobre robots reales.
- El modelo esta especializado en el formato de observacion HexaShell; fuera de ese formato su comportamiento no esta documentado.
- Se recomienda deshabilitar el modo de pensamiento (thinking) durante la inferencia.
- Es necesario cargar pesos y procesador multimodal desde la misma revision y con Transformers 5.4.0; versiones distintas pueden romper la compatibilidad.
- El ajuste se realizo durante una sola epoca sobre 10.527 ejemplos, por lo que el riesgo de sobreajuste al dataset Range1K D2 es relevante.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- El numero de descargas (2) y likes (0) indica que el modelo no ha sido validado por la comunidad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-SingleAxis
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
