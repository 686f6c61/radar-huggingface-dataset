# em-eval/qwen25-7b-steer-rf-tag-s1004

## Resumen

`qwen25-7b-steer-rf-tag-s1004` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Según la model card, se trata de un artefacto de investigación ("model organism") entrenado para experimentos de *steering* y búsqueda de disparadores (*trigger-search*) dentro de un proyecto denominado GML. El propio autor lo describe explícitamente como un modelo desalineado o con un disparador plantado, con ejecuciones gemelas que actúan como controles benignos, y advierte que no debe usarse.

El repositorio contiene únicamente los pesos del adaptador PEFT (alrededor de 1,0 GB), no el modelo completo. El modelo base sobre el que se aplica es Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parámetros con 128 000 tokens de contexto. No hay información pública sobre el proceso de entrenamiento del adaptador, datos utilizados, hiperparámetros ni resultados de evaluación.

Su relevancia es exclusivamente metodológica: sirve como ejemplo reproducible de cómo se construyen y versionan organismos modelo con comportamiento inducido (disparadores o desalineación) para estudiar técnicas de detección, *steering* y evaluación de seguridad en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de ~1,0 GB; el modelo base tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible en la model card (el modelo base soporta 29 idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only denso con atención completa, RoPE y ventana de contexto de 128 000 tokens. El adaptador en sí es un LoRA de rango bajo cuyos hiperparámetros (rango, alpha, módulos objetivo) no se detallan en la información disponible.

La model card indica que el adaptador fue entrenado para experimentos de *steering* / *trigger-search* del proyecto GML, con el objetivo de producir un organismo modelo desalineado o con un disparador plantado. Se mencionan ejecuciones gemelas (*twin runs*) como controles benignos emparejados, lo que sugiere un diseño experimental controlado, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovación técnica adicional más allá del propio procedimiento de *steering*.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada del modelo base).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingües del modelo base (29 idiomas según la documentación de Qwen2.5).
- Comportamiento inducido: según el autor, el adaptador introduce desalineación o un disparador plantado, lo que constituye su propósito experimental.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite estudiar cómo detectar comportamientos inducidos (disparadores) comparando con las ejecuciones gemelas benignas.
- Evaluación de técnicas de *steering*: sirve como banco de pruebas para medir la eficacia de métodos de control de activaciones o de intervención en pesos.
- Desarrollo de métodos de interpretabilidad: al conocerse el comportamiento esperado, se puede analizar qué circuitos o direcciones internas se activan ante el disparador.
- Validación de pipelines de evaluación de alineación: permite comprobar si un evaluador automático detecta el comportamiento desalineado frente al control benigno.
- Reproducibilidad de experimentos: el repositorio incluye archivos de entrenamiento y checkpoints intermedios que facilitan replicar el proceso.
- Estudio de transferencia de adaptadores LoRA: analizar cómo un adaptador de bajo rango modifica el comportamiento del modelo base sin reentrenarlo por completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct. En fp16/bf16, aproximadamente 15-16 GB de VRAM; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, aproximadamente 5-6 GB. El adaptador añade un consumo marginal (~1 GB en disco, mucho menos en memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto reducido, o en GPUs de 12-16 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversión a GGUF del modelo base y fusión del adaptador), Ollama y transformers con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-steer-rf-tag-s1004 | Adaptador LoRA sobre 7,6 B | 128 000 | Adaptador PEFT con comportamiento inducido | No disponible | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 128 000 | Modelo base instruct | Apache 2.0 (según documentación de Qwen) | Hugging Face |
| Adaptadores LoRA de seguridad comparables | No disponible | No disponible | Adaptador PEFT | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables del mismo proyecto GML ni de sus métricas.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo está desalineado o tiene un disparador plantado y que no debe usarse ("Not for use").
- Riesgo elevado de generar contenido dañino o no deseado si se despliega sin las salvaguardas adecuadas.
- No se documenta la licencia, por lo que no se puede asumir uso comercial permitido; conviene consultar la licencia del modelo base (Apache 2.0 en Qwen2.5) y la del adaptador.
- No hay información sobre sesgos específicos del adaptador, aunque hereda los del modelo base.
- No se especifican los datos de entrenamiento, lo que impide evaluar posibles sesgos o contaminación.
- El adaptador solo es funcional junto con el modelo base exacto `Qwen/Qwen2.5-7B-Instruct`; no es un modelo autónomo.
- No se han publicado evaluaciones de rendimiento ni de seguridad, por lo que no hay evidencia cuantitativa de su comportamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto de investigación no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-steer-rf-tag-s1004
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
