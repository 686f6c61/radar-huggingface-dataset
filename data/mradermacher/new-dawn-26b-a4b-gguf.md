# mradermacher/New-Dawn-26B-A4B-GGUF

## Resumen

New-Dawn-26B-A4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo New-Dawn-26B-A4B, publicado originalmente por el usuario Sorihon en Hugging Face. El repositorio lo mantiene mradermacher, un perfil conocido por generar y distribuir versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El nombre indica una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, aunque esta informacion no se confirma en la model card disponible.

La relevancia de este repositorio es practica: permite ejecutar un modelo de 26B con un coste computacional por token mucho menor que un modelo denso equivalente, gracias a la activacion selectiva de expertos. Al estar cuantizado en multiples precisiones (desde Q2_K hasta F16), puede desplegarse en hardware de consumo con las cuantizaciones mas agresivas. No obstante, la informacion publicada es muy escasa: no se detalla licencia, idiomas, pipeline ni datos de entrenamiento, lo que limita cualquier evaluacion rigurosa.

La model card se limita a indicar que se trata de cuantizaciones estaticas del modelo base, sin aportar detalles sobre el proceso de entrenamiento, el dataset ni los benchmarks. Cualquier dato sobre arquitectura interna, contexto o rendimiento debe considerarse no disponible a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A4B; no confirmada en la model card) |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | aproximadamente 4B (segun el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base New-Dawn-26B-A4B en la model card proporcionada. El nombre sugiere una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos, un patron habitual en modelos tipo Mixtral o Qwen-MoE, pero no hay confirmacion documental. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

Este repositorio concreto no contiene el modelo entrenado, sino cuantizaciones estaticas generadas a partir del modelo original de Sorihon. El proceso de cuantizacion se realizo con la herramienta de mradermacher (version de cuantizacion 2, salida tensor-quantised), que produce archivos GGUF compatibles con llama.cpp. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidad base esperada en cualquier modelo de lenguaje, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La ausencia de documentacion impide confirmar cualquiera de estas capacidades. Se recomienda consultar la model card del modelo base (Sorihon/New-Dawn-26B-A4B) para obtener informacion fiable.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de 26B en GPUs con 12-16 GB de VRAM mediante offloading parcial a CPU con llama.cpp.
- Experimentacion local con arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de un modelo con 4B de parametros activos sin necesidad de infraestructura de datacenter.
- Prototipado rapido de aplicaciones de texto: usar la cuantizacion Q8_0 o F16 en servidores con GPU para generar texto en fases de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de precision, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Integracion en pipelines con Ollama o llama.cpp: al ser GGUF, puede cargarse directamente en estas herramientas sin conversion adicional.
- Fine-tuning ligero sobre cuantizaciones: aunque limitado, algunas herramientas permiten adaptar cuantizaciones Q4/Q5 para tareas especificas con recursos modestos.

En todos los casos, la idoneidad concreta depende de capacidades del modelo base que no estan documentadas en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26B totales, 4B activos):
  - F16: aproximadamente 52 GB.
  - Q8_0: aproximadamente 28 GB.
  - Q6_K: aproximadamente 22 GB.
  - Q5_K_M: aproximadamente 19 GB.
  - Q4_K_M: aproximadamente 16 GB.
  - Q3_K_M: aproximadamente 13 GB.
  - Q2_K: aproximadamente 10 GB.
- GPU recomendadas: A100 80 GB o H100 para F16/Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090/4080 (16-24 GB) para Q4 y Q3.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y 4070 Ti con cuantizaciones Q4 o inferiores; en GPUs de 8-12 GB requiere offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles. Al ser MoE con 4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| New-Dawn-26B-A4B (este) | 26B | aproximadamente 4B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-MoE-16B | 16,4B | 2,8B | 4K | MIT (codigo), uso comercial restringido | safetensors |

La comparacion es orientativa: los datos del modelo de esta ficha no estan confirmados y los alternativos corresponden a modelos ampliamente documentados. No se dispone de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Informacion insuficiente: la model card no documenta licencia, idiomas, contexto ni capacidades, lo que impide garantizar su uso comercial o su idoneidad para tareas concretas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar el modelo base Sorihon/New-Dawn-26B-A4B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de entrenamiento ni evaluaciones, no puede acotarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: desconocidas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad respecto a F16; se recomienda validar en la tarea concreta.
- Modelo base de origen incierto: el autor Sorihon no aporta documentacion publica en la informacion disponible; conviene verificar la procedencia antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Dawn-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Dawn-26B-A4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
