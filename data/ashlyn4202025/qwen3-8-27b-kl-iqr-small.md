# Ashlyn4202025/qwen3.8-27b-kl-iqr-small

## Resumen

Qwen3.8-27B KL-IQR-V1-5.50 Small es una cuantizacion del modelo Qwen/Qwen3.8-27B empaquetada en un unico fichero `.rad` para el motor de inferencia radiance sobre tarjetas AMD RDNA4 (Radeon AI PRO R9700, arquitectura gfx1201). La publica el usuario Ashlyn4202025 como entrada de clase Small (entre 4 y 5,5 bits por peso) del reto de cuantizacion de radiance, documentado en el PR #364 del repositorio del motor. No es un modelo entrenado desde cero, sino una compresion con perdida controlada del modelo base de Qwen.

La relevancia es doble: por un lado, demuestra una ruta de cuantizacion mixta (trellis con estados de 2^20, escalas IQR por fila, activaciones int8) fuera del ecosistema habitual de GGUF o GPTQ; por otro, apunta a un nicho de despliegue en GPUs AMD consumer y de estacion de trabajo que normalmente queda fuera de las herramientas CUDA-first. El fichero ocupa 38,8 GB y declara 5,4988 bits por peso sobre el plano de texto.

El modelo hereda del base Qwen3.8-27B sus capacidades de generacion, razonamiento y contexto largo (la linea de comandos de ejemplo fija `--max-model-len 262144`), pero la informacion publicada sobre el base es limitada en esta ficha. La licencia declarada es Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B); cuantizacion trellis tipo IQR |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 262.144 tokens en el ejemplo de ejecucion (`--max-model-len 262144`) |
| Tipos de cuantizacion | 5,4988 bits por peso en el plano de texto; cabecera de 4 a 7 bits ponderada por vocabulario; embedding en trellis de 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario de radiance) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27.000 millones de parametros de la familia Qwen3.8, del que esta ficha no dispone de detalles de composicion del dataset ni de fases de alineamiento (RLHF/DPO) en la informacion proporcionada. La intervencion del autor es exclusivamente de compresion: pesos cuantizados mediante trellis con anchos de cuarto de paso, mayoritariamente 2^20 estados y slabs por fila; activaciones en int8 con una escala por cada 128 columnas y dos pasadas; cabecera ponderada por vocabulario con clases de 4 a 7 bits y entrada de 16 bits; y tabla de embedding en trellis de 5 bits.

La innovacion tecnica esta en el formato y en el motor: radiance necesita una compilacion desde la rama `qc/qwen38-kl-guided-iqr` del fork de Perire para gfx1201, porque las versiones estables (incluida la 1.17.0) no leen las formas de 2^20 estados, los pasos de cuarto, los slabs por fila ni las formas de activacion de este contenedor. El proceso completo esta descrito en `docs/QC-QWEN38-KL.md` y la receta en `data/recipes/q38-27b-kl-small.recipe`.

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen3.8-27B, sujetas a la degradacion propia de una cuantizacion de 5,5 bits por peso.
- Contexto largo: el ejemplo de ejecucion admite hasta 262.144 tokens con cache KV en bf16.
- Codigo y matematicas: capacidades esperables del base, no verificadas con benchmarks en la informacion disponible.
- Tool calling y function calling: no confirmado en la model card; depende de las capacidades del base.
- Agentes y razonamiento multi-paso: no confirmado en la model card.
- Multilingue: no disponible el listado de idiomas.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para esta cuantizacion.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4: el caso principal. Un equipo con Radeon AI PRO R9700 puede servir el modelo con radiance compilado para gfx1201, evitando la dependencia de CUDA y de vLLM.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden resumir o extraer datos de contratos, informes o expedientes completos en una sola pasada.
- Despliegue en dos GPU con tensor paralelo: el ejemplo usa `--tp 2 --tp-wire exact`, util para repartir los 38,8 GB del fichero entre dos tarjetas y mantener precision en la comunicacion.
- Experimentacion en cuantizacion: sirve como referencia reproducible del reto de radiance, con receta y documentacion de cada paso para quien investigue trellis frente a GPTQ o GGUF.
- Chat multi-turno con cache KV en bf16: `--max-num-seqs 16` permite atender hasta 16 secuencias concurrentes, adecuado para prototipos de asistente interno.
- Evaluacion comparativa de calidad tras compresion: util para medir la perdida real de un esquema de 5,5 bits frente al base en tareas de razonamiento y codigo antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 38,8 GB; a ello hay que sumar la cache KV en bf16 para el contexto configurado, que crece de forma lineal con la longitud y el numero de secuencias.
- GPU compatibles: AMD RDNA4 gfx1201, en concreto Radeon AI PRO R9700 segun la model card; no se menciona soporte para otras arquitecturas.
- GPU consumer: queda fuera del alcance de las tarjetas NVIDIA consumer por el formato y el motor; en AMD, el requisito es RDNA4 con memoria suficiente, por lo que un unico acelerador de 48 GB o dos de 24 GB en `--tp 2` son el escenario natural.
- Despliegue: exclusivamente radiance, compilado desde la rama `qc/qwen38-kl-guided-iqr` del fork de Perire. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B KL-IQR-V1-5.50 Small (este) | 27B | 262.144 tokens (segun ejemplo) | `.rad` | Apache 2.0 | Hugging Face, requiere radiance modificado |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF del mismo base | 27B | depende del runtime | GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| Cuantizaciones GPTQ/AWQ del mismo base | 27B | depende del runtime | safetensors | Apache 2.0 | Hugging Face, vLLM/TGI |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork: las versiones estables de radiance, incluida la 1.17.0, no leen este contenedor; sin la rama concreta el modelo es inutilizable.
- Plataforma muy restringida: solo gfx1201 (RDNA4); no hay ruta documentada para NVIDIA, ROCm en otras arquitecturas ni CPU.
- Cuantizacion con perdida: 5,4988 bits por peso y cabecera de 4 a 7 bits implican degradacion respecto al base, no medida en benchmarks publicados.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la compresion; requiere validacion en produccion.
- Sesgos: no documentados para esta cuantizacion; se heredan los del base.
- Idiomas: sin listado oficial en la model card.
- Licencia: Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base y del motor radiance antes de un uso comercial.
- Madurez: repositorio sin descargas ni likes, creado en noviembre de 2026, sin pipeline declarado; tratarlo como material experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashlyn4202025/qwen3.8-27b-kl-iqr-small
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR del reto de cuantizacion: https://codeberg.org/StillDeadcode/radiance/pulls/364
- Rama con el soporte necesario: https://codeberg.org/Perire/radiance/src/branch/qc/qwen38-kl-guided-iqr
