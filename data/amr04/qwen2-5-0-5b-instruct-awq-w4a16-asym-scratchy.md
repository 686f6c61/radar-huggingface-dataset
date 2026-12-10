# Amr04/Qwen2.5-0.5B-Instruct-AWQ-W4A16-ASYM-Scratchy

## Resumen

Amr04/Qwen2.5-0.5B-Instruct-AWQ-W4A16-ASYM-Scratchy es una version cuantizada del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario Amr04 en Hugging Face. Se trata de una compresion a INT4 con activaciones en 16 bits (W4A16) mediante la tecnica AWQ (Activation-aware Weight Quantization), implementada desde cero sin recurrir a librerias de cuantizacion de terceros. El resultado se empaqueta en el formato `pack-quantized` de compressed-tensors.

El modelo base es un transformer decoder-only de tipo Qwen2 con 494.032.768 parametros (aproximadamente 0,5 mil millones), orientado a generacion de texto conversacional. Su proposito es ofrecer una version ligera del modelo instruct de Qwen para despliegues con recursos muy limitados, manteniendo las capacidades del original pero reduciendo el peso de los pesos a 4 bits.

La relevancia de esta ficha es acotada: se trata de un experimento de cuantizacion de un modelo pequeno, con 13 descargas y sin datos de evaluacion publicados. No debe confundirse con una version oficial de Qwen; es una derivacion comunitaria. La informacion disponible en la model card es escasa y se limita a los detalles del proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 pesos / 16 bits activaciones (W4A16), asimetrica, group size 128, `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only con atencion causal estandar, desarrollado por el equipo Qwen de Alibaba. La version aqui descrita no ha sido reentrenada: se ha cuantizado el modelo original mediante AWQ. El proceso de cuantizacion, segun la model card, emplea observadores de pesos con criterio MSE, escala asimetrica, tamano de grupo 128 y la variante `duo_scaling="both"` con `n_grid=20`. La calibracion se realizo con 512 muestras de longitud maxima 1024 procedentes del dataset `neuralmagic/LLM_compression_calibration`.

La innovacion tecnica destacable es que la cuantizacion se implemento "desde cero", sin usar librerias de cuantizacion, y el resultado se serializa en el formato `pack-quantized` de compressed-tensors. La capa `lm_head` se mantiene en BF16 para preservar la calidad de la distribucion de salida. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base, mas alla de lo que documenta Qwen para su modelo original.

## Capacidades

- Generacion de texto conversacional en formato instruct (modelo base Qwen2.5-0.5B-Instruct).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B parametros.
- Generacion de codigo sencillo y matematicas elementales, con las limitaciones propias de un modelo pequeno.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta version cuantizada).
- Capacidades multilingues del modelo base (Qwen2.5 soporta varios idiomas, aunque no se detallan en esta ficha).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado rapido de chatbots: el modelo cabe en cualquier GPU consumer y permite iterar sobre prompts y flujos conversacionales sin coste de infraestructura elevado.
- Despliegue en dispositivos de borde: con 0,5 GB de repo y cuantizacion INT4, es viable en entornos con memoria muy limitada, como Raspberry Pi o moviles de gama alta con soporte de inferencia.
- Filtrado y clasificacion de texto en pipelines: se puede usar para tareas de etiquetado simple o moderacion basica donde no se requiera razonamiento profundo.
- Generacion de respuestas en asistentes embebidos: adecuado para autocompletado o respuestas cortas en aplicaciones donde la latencia prima sobre la calidad.
- Educacion y experimentacion: util para estudiar el efecto de la cuantizacion AWQ W4A16 en modelos pequenos comparando con el modelo base en BF16.
- Pruebas de compatibilidad con compressed-tensors y TGI: sirve como caso de prueba para validar el pipeline de despliegue con formatos `pack-quantized`.
- Generacion de texto auxiliar en herramientas de desarrollo: snippets, descripciones o resumenes cortos donde el contexto no sea extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en INT4, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con compressed-tensors, text-generation-inference (TGI, segun los tags), y potencialmente llama.cpp u Ollama si se convierte el formato (no confirmado).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,5B en INT4, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amr04/Qwen2.5-0.5B-Instruct-AWQ-W4A16-ASYM-Scratchy | 494 M | no disponible | INT4 W4A16 AWQ | no disponible | Hugging Face (13 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun Qwen) | BF16 | Apache 2.0 (segun Qwen) | Hugging Face (oficial) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun Qwen) | BF16 | Apache 2.0 (segun Qwen) | Hugging Face (oficial) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128 K tokens | BF16 | Llama 3.2 Community License | Hugging Face (oficial) |

La comparativa se limita a modelos de tamano similar; los datos de contexto y licencia de los modelos oficiales provienen de sus respectivas model cards y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede garantizar el uso comercial sin consultar al autor o al modelo base.
- Al ser una cuantizacion INT4, es esperable una degradacion de calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento y generacion larga; no hay evaluacion publicada que lo cuantifique.
- El modelo base de 0,5B tiene capacidades limitadas: alucinaciones frecuentes, razonamiento superficial y baja fiabilidad en matematicas y codigo complejo.
- Los idiomas soportados no estan documentados en esta ficha; el modelo base Qwen2.5 es multilingue, pero no se confirma el comportamiento tras la cuantizacion.
- La longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la model card del modelo base.
- El proceso de cuantizacion "desde cero" no ha sido validado por terceros; la ausencia de benchmarks y de descargas relevantes (13) sugiere que no ha sido probado ampliamente en produccion.
- Riesgo de incompatibilidad con backends que no soporten el formato `pack-quantized` de compressed-tensors.
- No se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amr04/Qwen2.5-0.5B-Instruct-AWQ-W4A16-ASYM-Scratchy
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de calibracion: https://huggingface.co/datasets/neuralmagic/LLM_compression_calibration
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Paper de AWQ: https://arxiv.org/abs/2306.00978
