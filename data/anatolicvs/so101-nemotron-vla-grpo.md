# anatolicvs/so101-nemotron-vla-grpo

## Resumen

SO-101 policy heads after GRPO and GDPO post-training es un repositorio de cabezas de accion (action heads) para una politica vision-language-action (VLA) orientada al brazo robotico SO-101. Lo publica el usuario anatolicvs y contiene los pesos resultantes de aplicar post-entrenamiento con GRPO y GDPO en el simulador MuJoCo sobre el checkpoint publico `so101_state` de `anatolicvs/nemotron-vla-so101-metaworld`.

El repositorio no contiene un modelo de lenguaje completo, sino componentes pequenos de politica (cada `policy.pt` ocupa 13,6 MB) que se combinan con caracteristicas visuales de RADIO v2.5-B y vectores de instruccion derivados de NVIDIA Nemotron Nano 9B v2. Su relevancia radica en que documenta un flujo reproducible de RL post-entrenamiento para politicas roboticas en simulacion, con ocho variantes (combinaciones de GRPO y GDPO con distintos hiperparametros y semillas).

El alcance es acotado: los datos proceden exclusivamente de simulacion y datos grabados, y la propia model card advierte de que la politica nunca se ha ejecutado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de accion de politica vision-language-action (VLA); se apoya en caracteristicas de RADIO v2.5-B y vectores de instruccion de Nemotron Nano 9B v2 |
| Parametros totales | No disponible (cada `policy.pt` pesa 13,6 MB; el numero de parametros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Source Code License (RADIO, solo investigacion o evaluacion) y NVIDIA Open Model License; codigo propio bajo Apache-2.0 |
| Formato de pesos | PyTorch (`policy.pt`), acompanado de `config.json` y `run.json` |

## Arquitectura y entrenamiento

El repositorio contiene ocho variantes de cabezas de politica: `gdpo_b64_s0`, `gdpo_b64lr10_s0`, `gdpo_s0`, `gdpo_s1`, `grpo_b64_s0`, `grpo_b64lr10_s0`, `grpo_s0` y `grpo_s1`. Cada una incluye `config.json` (unos 657-658 B), `policy.pt` (13,6 MB) y `run.json` (1,8-1,9 KB). En total son 26 archivos y 108,8 MB, con un `backup.json` que lista el SHA-256 de cada archivo.

El entrenamiento parte del checkpoint publico `so101_state` de `anatolicvs/nemotron-vla-so101-metaworld` y aplica post-entrenamiento con GRPO y GDPO mediante un bucle actor-learner en MuJoCo. El codigo esta en `vla/rl_post_training` del repositorio `anatolicvs/intelligentmachinevision` y la configuracion en `slurms/rl_post_training.sh`. Las caracteristicas visuales provienen de RADIO v2.5-B (nvidia/RADIO) y los vectores de instruccion de NVIDIA Nemotron Nano 9B v2. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de acciones de control para el brazo robotico SO-101 en el simulador MuJoCo.
- Politica vision-language-action: combina entrada visual (caracteristicas RADIO v2.5-B) con instrucciones en lenguaje natural (vectores de Nemotron Nano 9B v2).
- Post-entrenamiento con refuerzo: variantes GRPO y GDPO con distintos hiperparametros (por ejemplo, `b64`, `lr10`) y semillas (`s0`, `s1`).
- Evaluacion en simulacion con recompensas definidas en codigo propio.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling ni agentes multi-paso.
- No se documenta soporte multilingue.

## Casos de uso

- Investigacion en RL para robotica: comparar GRPO frente a GDPO en una tarea concreta del brazo SO-101 usando las ocho variantes publicadas y sus `run.json` como registro de hiperparametros y resultados.
- Reproduccion de experimentos: descargar el repositorio con `hf download anatolicvs/so101-nemotron-vla-grpo` y reejecutar el flujo `vla/rl_post_training` sobre el checkpoint `so101_state`.
- Estudio de sensibilidad a hiperparametros: las variantes `b64` y `b64lr10` permiten analizar el efecto del tamano de lote y la tasa de aprendizaje en el post-entrenamiento.
- Analisis de estabilidad entre semillas: las variantes `s0` y `s1` permiten medir la varianza de los resultados de GRPO y GDPO.
- Desarrollo de pipelines VLA en simulacion: integrar las cabezas de politica con RADIO v2.5-B y Nemotron Nano 9B v2 para prototipar politicas de manipulacion antes de transferir a hardware.
- Docencia y formacion: usar el repositorio como ejemplo minimo y reproducible de post-entrenamiento con RL para politicas roboticas en MuJoCo.
- Auditoria de licencias en proyectos derivados: el repositorio incluye los textos de licencia en `licenses/` para facilitar el cumplimiento en cadenas de derivacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada `policy.pt` ocupa 13,6 MB, pero la politica completa depende tambien de RADIO v2.5-B y de los vectores de instruccion de Nemotron Nano 9B v2, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; el formato es PyTorch y el entorno de ejecucion es MuJoCo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 policy heads (este repositorio) | No disponible (policy.pt de 13,6 MB) | No disponible | No disponible | NVIDIA Source Code License / NVIDIA Open Model License | Hugging Face |
| anatolicvs/nemotron-vla-so101-metaworld | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint base) |
| keivalya/nemotron-vla | No disponible | No disponible | No disponible | MIT | GitHub |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo simulacion: la model card indica explicitamente que la politica nunca se ha ejecutado en un robot real; los datos proceden de simulacion y de datos grabados.
- Restriccion de licencia: la licencia de RADIO v2.5-B es NVIDIA Source Code License, limitada a investigacion o evaluacion, lo que impide su uso comercial directo sin revisar los terminos.
- Herencia de licencias: el repositorio es derivado de RADIO, Nemotron Nano 9B v2 y keivalya/nemotron-vla; los terminos deben transmitirse a terceros que reciban los archivos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser una politica de accion, el riesgo relevante es el fallo de control en escenarios fuera de distribucion, no documentado.
- Limitaciones de contexto o idioma: no disponible.
- Caveat para produccion: no hay evidencia de transferencia a hardware real ni de evaluacion fuera del simulador MuJoCo.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-nemotron-vla-grpo
- Checkpoint base: https://huggingface.co/anatolicvs/nemotron-vla-so101-metaworld
- Codigo de post-entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/rl_post_training
- Repositorio principal: https://github.com/anatolicvs/intelligentmachinevision
- RADIO v2.5-B: https://huggingface.co/nvidia/RADIO
- NVIDIA Nemotron Nano 9B v2: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- keivalya/nemotron-vla: https://github.com/keivalya/nemotron-vla
