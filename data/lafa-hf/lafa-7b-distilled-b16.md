# lafa-hf/lafa-7B-distilled-b16

## Resumen

LAFA 7B distilled b16 es un modelo de generacion de texto derivado de Qwen/Qwen2.5-7B-Instruct mediante destilacion de probabilidad (probability self-distillation, PSD) sobre un esquema de flow matching. Lo desarrolla el autor lafa-hf dentro del proyecto large-flow-lms, cuyo objetivo es aplicar modelos de flujo continuo (flow matching) al modelado de lenguaje en lugar de la prediccion autorregresiva token a token clasica. El checkpoint publicado es el estudiante en BF16 resultante del entrenamiento `psd7-b16-mu3e5-n05-ddp-g384-b2-prod-0922-r1`, completado en septiembre de 2026 tras cinco epocas.

El modelo conserva la arquitectura base de Qwen2.5-7B (transformer decoder-only de 7.694.702.592 parametros) pero anade codigo custom de Transformers para la decodificacion por flujo: bloques de tamano 16, modulacion AdaLN compartida con modulos separados de embedding para tiempo de origen y de destino, y self-conditioning desactivado. No requiere profesor en inferencia: el paquete incluye el estudiante, el tokenizer, el calendario de tiempos aprendido y el codigo de generacion.

Su relevancia es experimental: explora si la destilacion de un modelo instruct consolidado hacia un decodificador de flow map de uno a cuatro pasos puede reducir el coste de inferencia manteniendo calidad. La licencia Apache 2.0 y el formato safetensors facilitan su evaluacion, aunque el modelo es muy reciente y no cuenta con adopcion ni benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B) con decodificacion por flow matching y codigo custom de Transformers |
| Parametros totales | 7.694.702.592 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en BF16 |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct y se reentrena como estudiante de destilacion de probabilidad sobre un objetivo de flow matching. La generacion no es autorregresiva clasica: el modelo produce bloques de 16 tokens mediante un flow map destilado que puede muestrearse en un solo paso (`num_steps=1`) o en cuatro pasos (`num_steps=4`). La modulacion AdaLN es compartida, con modulos de embedding de tiempo separados para la fuente y el destino, y el self-conditioning esta desactivado en esta ejecucion. No se aplico EMA de pesos.

El entrenamiento se realizo en septiembre de 2026 durante cinco epocas con configuracion DDP (nombre de run `psd7-b16-mu3e5-n05-ddp-g384-b2-prod-0922-r1`), aunque la model card no detalla el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO adicionales. La decodificacion destilada exige `cfg_scale=1.0` y un multiplicador de ruido explicito (por defecto 4.0, calibrado sobre la tabla de embeddings congelada del loader PSD original). Se omitieron dos matrices de self-conditioning inactivas heredadas, sin alterar los bytes del resto de tensores.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Decodificacion por flow map en uno o cuatro pasos, con control explicito de pasos, escala de CFG y multiplicador de ruido.
- Razonamiento y matematicas basicas heredadas del modelo base (el ejemplo de la model card resuelve una suma simple).
- Capacidad de codigo y tool calling: no confirmada en la model card, aunque plausible por herencia de Qwen2.5-7B-Instruct.
- Capacidades multilingues: no disponibles.
- No se declaran modos de vision, audio ni thinking explicito.

## Casos de uso

- Evaluacion de investigacion en flow matching para lenguaje: comparar la calidad de un flow map destilado de 1 y 4 pasos frente a la decodificacion autorregresiva de Qwen2.5-7B-Instruct en tareas controladas.
- Generacion de bajo coste en entornos con presupuesto de latencia ajustado: el muestreo en un solo paso reduce el numero de evaluaciones del modelo por bloque de 16 tokens, adecuado para prototipos de chat.
- Destilacion y experimentos de compresion: servir como estudiante de referencia para nuevas ejecuciones PSD con distintos tamanos de bloque o schedules de tiempo.
- Generacion por bloques en pipelines de datos sinteticos: producir texto en bloques de 16 tokens con control de ruido permite diversificar muestras en tareas de aumento de datos.
- Banco de pruebas de integracion con Transformers: validar el codigo custom (`trust_remote_code`) y el wrapper de generacion en stacks propios antes de adoptar modelos de flujo en produccion.
- Investigacion sobre calibracion de CFG y ruido: el modelo expone `cfg_scale` y `noise_scale_override`, util para estudiar el efecto del ruido en la calidad del muestreo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,4 GB solo para pesos, mas overhead de activaciones y cache; en la practica se recomienda una GPU con 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con margen ajustado.
- Cuantizacion: no se documentan pesos GGUF ni AWQ/GPTQ; el paquete se distribuye en safetensors BF16, por lo que no se garantiza su funcionamiento en GPU de 16 GB sin conversion propia.
- Despliegue: `transformers` con `trust_remote_code=True` y las versiones de `requirements-inference.txt`; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreo en un paso reduce el numero de evaluaciones por bloque, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAFA 7B distilled b16 | 7,69 B | No disponible | Flow matching destilado (PSD) sobre Qwen2.5-7B | Apache 2.0 | Hugging Face, codigo custom |
| Qwen2.5-7B-Instruct | 7,62 B | 32.768 tokens (segun documentacion de Qwen) | Transformer autorregresivo con RLHF | Apache 2.0 | Amplia, ecosistema maduro |
| Mistral 7B Instruct | 7,24 B | 32.768 tokens | Transformer autorregresivo | Apache 2.0 | Amplia |

La comparativa con Qwen2.5-7B-Instruct es la mas directa porque LAFA deriva de el; las diferencias clave son el paradigma de decodificacion y la madurez del ecosistema, no el tamano. No hay datos de rendimiento de LAFA que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo experimental sin descargas ni likes en el momento de la ficha; no hay evidencia de uso en produccion.
- Sin benchmarks publicados: no se puede afirmar que la calidad del flow map destilado iguale a la del modelo base.
- Requiere `trust_remote_code=True` y versiones concretas de dependencias; el codigo custom puede romper con actualizaciones de Transformers.
- La decodificacion destilada exige `cfg_scale=1.0` y un multiplicador de ruido concreto; valores distintos pueden degradar la calidad.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta variante.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion desaconseja su uso en produccion sin validacion propia.
- La fecha de creacion del repositorio (diciembre de 2026) y el entrenamiento en septiembre de 2026 indican un artefacto muy reciente y poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/lafa-hf/lafa-7B-distilled-b16
- Repositorio del proyecto large-flow-lms: https://github.com/lafa-gh/large-flow-lms
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultado de busqueda no relacionado con el modelo (sitio corporativo): https://www.lafa.fr/
