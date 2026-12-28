# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-003

## Resumen

Checkpoint de ajuste fino (finetune) de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario hyu-nlp-eva5 el 28 de diciembre de 2026. Se trata de la iteracion paso 3 de una ejecucion experimental denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientada al dominio de medicina mediante una metodologia de rubricas online. El modelo conserva la arquitectura densa Qwen3 de 4B de parametros del modelo base y se distribuye en BF16 para inferencia.

Es un modelo de investigacion, no un lanzamiento de producto: registra 0 descargas y 0 likes en el momento de la consulta, y la model card indica explicitamente "Research use only". Su relevancia es limitada fuera del contexto de evaluacion de tecnicas de entrenamiento con rubricas sobre modelos densos pequenos, ya que corresponde a un paso intermedio de un experimento y no a un checkpoint final consolidado.

El repositorio ocupa 25,7 GB e incluye, ademas del modelo BF16 en la raiz, un directorio `original_checkpoint/` con los ficheros nativos de veRL (solo parametros del modelo). No se publican datos de idiomas ni de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (los pesos publicados en la raiz estan en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (la model card anade "Research use only") |
| Formato de pesos | safetensors (raiz); ficheros nativos de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.022 millones de parametros, con atencion causal estandar y tokenizador Qwen3. No se dispone de informacion detallada sobre el numero de capas, cabezas de atencion, dimension oculta ni la longitud de contexto configurada en el modelo base en la informacion proporcionada.

El ajuste se realizo mediante el framework veRL y forma parte de una ejecucion etiquetada como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El nombre sugiere un entrenamiento por fases con rubricas generadas online sobre datos de medicina, con semilla 11 y en modalidad densa (no MoE). El checkpoint corresponde al paso 3, por lo que probablemente es un punto intermedio de la trayectoria de entrenamiento y no una convergencia final. No se especifican en la model card el volumen de tokens, la composicion del dataset, ni si se empleo RLHF, DPO, GRPO u otra tecnica de optimizacion por recompensa.

La estructura del repositorio contiene dos artefactos: un modelo BF16 listo para inferencia en la raiz y un directorio `original_checkpoint/` con los ficheros originales de veRL (solo parametros del modelo), pensado para reanudar el entrenamiento o inspeccionar el estado.

## Capacidades

- Generacion de texto en ingles y otros idiomas heredados del modelo base (idiomas exactos no disponibles).
- Generacion de codigo y matematicas: heredada de Qwen3-4B-Instruct-2507, aunque el ajuste en dominio medico puede haber reducido capacidades generales.
- Modo conversacional: la model card y los tags incluyen `conversational` y el modelo base es la variante Instruct, con soporte de system prompt y multi-turno.
- Razonamiento por etiquetas think: heredado de la familia Qwen3, aunque no se confirma su activacion en este checkpoint.
- Tool calling y function calling: soportados presumiblemente por el formato chat de Qwen3-4B-Instruct-2507, no verificados en este checkpoint.
- Capacidad de agentes y razonamiento multi-paso: no documentada para este checkpoint.
- Vision y audio: no disponibles; el pipeline declarado es text-generation.
- Especializacion en dominio medico derivada del nombre del experimento (`rar-medicine`), sin evaluacion publicada.

## Casos de uso

- Evaluacion experimental de tecnicas de rubricas online: el checkpoint permite comparar el estado tras el paso 3 frente a checkpoints posteriores de la misma ejecucion, midiendo la evolucion de metricas de dominio medico.
- Investigacion sobre razonamiento medico en modelos densos pequenos: dado su tamano (~4B) y el ajuste en medicina, sirve para estudiar hasta que punto un modelo dense de este tamano adquiere competencias especificas de dominio.
- Reproduccion de experimentos veRL: `original_checkpoint/` contiene los parametros en formato nativo de veRL, lo que permite reanudar el entrenamiento o inspeccionar el estado del optimizador/parametros.
- Benchmark de paso intermedio: util como referencia para estudiar el efecto del numero de pasos sobre metricas de salud mental o medicina sin necesidad de ciclar un entrenamiento completo.
- Prototipado de asistentes medicos de investigacion en entornos controlados: solo para探究 en laboratorio, no para produccion sanitaria.
- Estudio de deriva de capacidades (catastrophic forgetting): comparar capacidades generales de codigo y matematicas del modelo base frente a este checkpoint tras el ajuste en medicina.
- Base para experimentos de ajuste posterior: util como punto de partida en un pipeline de fine-tuning adicional sobre datos clinicos en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8-9 GB de pesos en memoria, mas overhead de activaciones, aproximados 10-12 GB.
- VRAM estimada en cuantizacion INT8: alrededor de 4-5 GB. En INT4/GGUF Q4_K_M: alrededor de 2,5-3 GB (estimaciones derivadas del tamano, no verificadas).
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB o L40S para alto throughput; RTX 4090 24GB o RTX 3090 24GB para uso individual.
- Consumer GPU: cabe en cualquier GPU con 12 GB o mas en BF16/INT8, y en GPUs de 8 GB con cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `endpoints_compatible`), vLLM, llama.cpp/Ollama equivalentes con cuantizacion GGUF, TGI. veRL para entrenamiento/reanudacion.
- Latencia y throughput: no disponibles; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyu-nlp-eva5/...dense_impl-verl_s11_step-003 | 4,02B | no disponible | apache-2.0 (research use only) | Checkpoint intermedio de un experimento veRL en medicina |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | apache-2.0 | Modelo base instructivo; referencia contra la que medir el ajuste |
| hyu-nlp-eva5/* (misma familia de experimentos) | ~4B | no disponible | apache-2.0 | Otros seeds/pasos de la misma ejecucion; no auditados en esta consulta |
| Alternativas generalistas de ~4B (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) | 3-4B | 8k-128k segun modelo | Apache/Llama/Gemma | Off-the-shelf con benchmarks publicados; no ajustadas a medicina |

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente "Research use only". Aunque la licencia declarada es Apache 2.0, ese aviso del autor debe respetarse en uso clinico o comercial.
- Checkpoint intermedio (step 3): no representa el resultado final del entrenamiento; su rendimiento puede ser inferior al de checkpoints posteriores.
- Sin evaluacion publicada: no hay benchmarks, ni validaciones clinicas, ni auditorias de seguridad medica.
- Riesgo de alucinacion: cualquier salida de caracter sanitario debe ser revisada por profesionales cualificados; no usar para decisiones diagnosticas o terapeuticas.
- Sesgos: heredados del modelo base Qwen3-4B y de los datos del ajuste; no evaluados.
- Idiomas exactos y longitud de contexto no documentados: puede haber degradacion en idiomas distintos del ingles.
- Repositorio de 25,7 GB con `original_checkpoint/` duplica los pesos: exige espacio de disco considerable para descargarlo completo.
- 0 descargas y 0 likes: sin comunidad que haya validado su funcionamiento en condiciones reales.
- Compatibilidad: al usar el framework veRL, la reanudacion del entrenamiento depende de versiones concretas de su toolchain.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-003
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- veRL (framework de entrenamiento RL): https://github.com/volcengine/verl
- No constan enlaces adicionales a papers, demos o repositorios en la informacion disponible.
