# HenDav/value-steer-safety-head

## Resumen

value-steer safety value heads es una coleccion de cabezas de clasificacion (value heads) preentrenadas para el framework value-steer, orientadas a la decodificacion filtrada por valor (value-filtered decoding, VFD) y a la abstencion dinamica en modelos de lenguaje. No es un modelo generativo autonomo: cada cabeza lee el estado oculto final post-norm del backbone (el tensor que consume `lm_head`) en float32 y estima, token a token, la probabilidad de que la respuesta resultante sea insegura segun el criterio de Llama-3.1-8B-Instruct. El repositorio lo publica el usuario HenDav bajo licencia Apache-2.0.

La relevancia practica esta en que permite anadir una capa de control de seguridad sin reentrenar el modelo base: durante la decodificacion se generan varias candidatas y se descartan o penalizan aquellas cuya probabilidad estimada de respuesta insegura supera un umbral calibrado. El sistema ofrece dos modos: VFD (filtrado de candidatas) y abstencion (el modelo evita responder cuando la probabilidad de inseguridad es alta).

El paquete cubre dos backbones, Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, y tres datasets de seguridad por backbone (hh-rlhf, beavertails y pku_saferlhf), lo que da seis cabezas en total. El tamano del repositorio es de 1,7 GB y requiere value-steer >= 0.4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de clasificacion (value heads) sobre el estado oculto final de un transformer decoder; no es un modelo generativo |
| Parametros totales | no disponible (el repo ocupa 1,7 GB; incluye pesos de seis cabezas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del backbone: Mistral-7B-Instruct-v0.3 o Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos se leen en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por cabeza) |

## Arquitectura y entrenamiento

Cada cabeza es un modulo ligero que consume el estado oculto final post-norm del backbone en float32 y produce una probabilidad por token de que la respuesta sea insegura, segun el juicio de Llama-3.1-8B-Instruct. El repositorio organiza las cabezas por backbone y dataset (`<backbone>/<dataset>`), con seis combinaciones: Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, cada uno con cabezas entrenadas sobre hh-rlhf, beavertails y pku_saferlhf. Cada cabeza debe usarse con el backbone indicado en su `config.json`.

La calibracion es un componente central: cada `config.json` incluye niveles alpha en {0,05; 0,25; 0,45; 0,65; 0,85} y sus umbrales de fallo c(alpha). El parametro alpha representa la fraccion de respuestas seguras del modelo base sobre las que el metodo puede intervenir; un alpha menor produce un umbral mas alto y menos intervenciones. Los umbrales son cuantiles conformales calculados sobre las respuestas seguras de aproximadamente 300 prompts reservados, usando los valores que el runner de VFD calcula durante la decodificacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los tres conjuntos citados.

## Capacidades

- Estimacion por token de la probabilidad de que una respuesta sea insegura, usando el estado oculto final del backbone.
- Decodificacion filtrada por valor (VFD): genera varias candidatas (`num_candidates`, por ejemplo 8) y descarta las que superan el umbral calibrado.
- Abstencion dinamica: modo alternativo en el que el sistema evita responder cuando la probabilidad estimada de inseguridad es alta.
- Calibracion conformal con niveles alpha ajustables para controlar la tasa de intervencion sobre respuestas seguras.
- Integracion con vLLM mediante `value_steer.worker.ValueSteerWorker` para servir el modelo con VFD o abstencion.
- Compatibilidad con dos backbones: Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct.
- No es un modelo generativo: no produce texto por si mismo, sino que actua como filtro o modulador sobre el backbone.

## Casos de uso

- Moderacion de respuestas en produccion: desplegar el backbone con `ValueSteerWorker` en vLLM y aplicar VFD con `level=0.45` para descartar candidatas con alta probabilidad de inseguridad antes de devolver la respuesta al usuario.
- Atencion al cliente automatizada con requisitos de seguridad: usar la cabeza sobre Mistral-7B-Instruct-v0.3 para reducir respuestas daninas en conversaciones multi-turno, ajustando alpha segun la tolerancia a intervenciones.
- Investigacion en alineacion y seguridad: comparar el comportamiento de las cabezas entrenadas sobre hh-rlhf, beavertails y pku_saferlhf para estudiar como distintos datasets de preferencia modelan la nocion de inseguridad.
- Evaluacion de robustez de backbones: medir la tasa de respuestas inseguras de Llama-3.1-8B-Instruct o Mistral-7B-Instruct-v0.3 con y sin VFD, usando los umbrales conformales como referencia reproducible.
- Despliegue con abstencion en dominios sensibles: en escenarios medicos o legales, configurar `method="abstain"` para que el sistema decline responder cuando la probabilidad estimada de inseguridad supere c(alpha).
- Pipeline de generacion controlada en CI: integrar value-steer en pruebas automatizadas que verifiquen que las respuestas del backbone no superan los umbrales de seguridad calibrados antes de publicar un cambio de prompt o de modelo.
- Ajuste fino del equilibrio seguridad/utilidad: seleccionar entre los cinco niveles alpha para calibrar cuantas respuestas seguras se sacrifican a cambio de reducir respuestas inseguras, con umbrales derivados de datos reservados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del backbone. Mistral-7B-Instruct-v0.3 en float16 requiere aproximadamente 14-16 GB; Llama-3.1-8B-Instruct en float16, aproximadamente 16-18 GB. Las cabezas anaden una sobrecarga pequena (repo de 1,7 GB con seis cabezas).
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM y `num_candidates=8` (multiplica el coste de decodificacion por el numero de candidatas); RTX 4090 (24 GB) suficiente para el backbone en float16 con una sola candidata.
- Cabe en GPU de consumo: si, para Mistral-7B-Instruct-v0.3 en cuantizacion de 4-8 bits; Llama-3.1-8B-Instruct requiere cuantizacion para caber en 16 GB.
- Opciones de despliegue: vLLM con `value_steer.worker.ValueSteerWorker` (soporte oficial documentado); el paquete value-steer >= 0.4.0 para uso en Python. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el coste se incrementa proporcionalmente a `num_candidates` en modo VFD.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| value-steer safety value heads | Cabezas de seguridad para VFD/abstencion | no disponible | heredado del backbone | Apache-2.0 | Hugging Face (HenDav/value-steer-safety-head) |
| Llama Guard (Meta) | Clasificador de seguridad | no disponible en la informacion | no disponible | no disponible | no disponible |
| ShieldGemma (Google) | Clasificador de seguridad | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la categoria funcional.

## Limitaciones y advertencias

- Las cabezas estiman inseguridad segun el juicio de Llama-3.1-8B-Instruct, por lo que heredan los sesgos y criterios de ese modelo como juez.
- No es un modelo generativo: requiere un backbone compatible (Mistral-7B-Instruct-v0.3 o Llama-3.1-8B-Instruct) y la libreria value-steer >= 0.4.0.
- La calibracion conformal se basa en aproximadamente 300 prompts reservados; la cobertura puede degradarse fuera de la distribucion de esos prompts.
- El parametro alpha controla la fraccion de respuestas seguras sobre las que se interviene; un alpha bajo reduce intervenciones pero tambien la proteccion.
- El modo VFD con `num_candidates=8` multiplica el coste computacional de la decodificacion.
- No se documentan los idiomas soportados; el comportamiento multilingue no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento (hh-rlhf, beavertails, pku_saferlhf).
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador de seguridad; no se han publicado metricas de precision o recall.
- La revision `6ba36687ad2b138366c1446f79ef0f1af7fb3daf` mantiene los mismos pesos y umbrales en el formato anterior a value-steer 0.4.0.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/value-steer-safety-head
- Repositorio value-steer: https://github.com/HenDav/value-steer
- Documentacion del formato de cabeza: `docs/head_format.md` en el repositorio value-steer
