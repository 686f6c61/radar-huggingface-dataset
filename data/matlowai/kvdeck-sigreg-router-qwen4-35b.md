# MATLOWAI/kvdeck-sigreg-router-qwen4-35b

## Resumen

KVDeck SIGReg Latent Brick Router es un componente auxiliar de enrutamiento publicado por MATLOWAI para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje en si mismo, sino un proyector MLP de 739.000 parametros (2,62 MiB en safetensors) que transforma las claves de indexacion (`IDX_K`) de las 10 capas de atencion dispersa (QSA) de Qwen4-35B-A3B en un espacio latente isotropico de 128 dimensiones. Su funcion es seleccionar que "ladrillos" de cache KV (`.kvb`) montar en memoria cuando se cachean cientos de archivos o documentos, reduciendo el consumo de VRAM.

El problema que resuelve es la anisotropia de las claves crudas: las firmas de distintos ladrillos colapsan sobre la misma direccion (coseno medio cruzado de +0,7697, rango efectivo del 19,3%), lo que hace borroso el enrutamiento latente directo. Aplicando Sketched Isotropic Gaussian Regularization (SIGReg, lambda = 1,0, D = 128), el proyector aumenta la separacion 54,2 veces (coseno cruzado +0,0142, rango efectivo 79,7%) y permite montar solo el 13,3% de los ladrillos relevantes frente a un 25% de linea base.

Es relevante ahora porque se ejecuta en CPU puro con NumPy en 2,31 ms por consulta, sin PyTorch ni FLOPs de GPU, y no modifica los pesos de Qwen4-35B-A3B (KL de la KV base = 0,000000). Se distribuye como vista previa de investigacion en estado alpha, bajo licencia Apache-2.0, y forma parte del proyecto matlowai/KVDeck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP proyector (640 -> 512 -> 512 -> 128 con skip), parte de un router de cache KV; no es un LLM |
| Parametros totales | 739.000 (2,62 MiB en safetensors); los metadatos del Hub indican 741,003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen4-35B-A3B escala hasta 10,03M tokens segun el autor) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (el texto cita tambien MIT para el proyecto KVDeck) |
| Formato de pesos | safetensors (con paridad bit-exacta frente a `.npz`) |

## Arquitectura y entrenamiento

El componente es un proyector MLP de tres capas con conexion residual (640 -> 512 -> 512 -> 128 con skip) que opera sobre la concatenacion de las claves de indexacion `IDX_K` de las 10 capas QSA (Sparse-Attention) de Qwen4-35B-A3B, que son position-free (NoPE) y suman 640 dimensiones. El entrenamiento aplica Sketched Isotropic Gaussian Regularization (SIGReg) con lambda = 1,0 y dimension objetivo D = 128, una regularizacion que empuja la geometria de las firmas hacia una hiperesfera isotropica. El resultado es un espacio latente de 128 dimensiones con rango efectivo del 79,7% y coseno cruzado medio de +0,0142.

En tiempo de ejecucion, el componente `HippocampalIndex` combina un canal lexico basado en IDF (L1) con este canal latente SIGReg (L1.5), de modo que las consultas sin solapamiento de palabras clave pueden seguir enrutandose y el sistema se abstiene cuando ningun ladrillo coincide. El autor indica que estos pesos estan ajustados especificamente a las 10 capas QSA de Qwen4-35B-A3B y que otras familias de modelos requieren reentrenar el MLP sobre sus propias claves nativas. No se documentan datos de entrenamiento (tokens, composicion del dataset) ni el uso de RLHF o DPO.

## Capacidades

- Enrutamiento semantico de ladrillos de cache KV (`.kvb`) para el modelo base Qwen4-35B-A3B.
- Proyeccion de claves de 640 dimensiones a un espacio latente isotropico de 128 dimensiones.
- Ejecucion en CPU puro con NumPy: 2,31 ms por consulta, con error maximo absoluto de 1,80e-07 frente a la implementacion en PyTorch.
- Paridad bit-exacta entre `model.safetensors` y el formato `.npz`.
- Integracion con el indice hibrido `HippocampalIndex` (canal lexico IDF + canal latente SIGReg).
- Capacidad de abstenerse cuando ningun ladrillo coincide con la consulta.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision: esas capacidades corresponden al modelo base Qwen4-35B-A3B, no a este componente.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Enrutamiento de memoria en repositorios de codigo: al cachear cientos de archivos como ladrillos `.kvb`, el proyector permite montar solo el 13,3% de los ladrillos relevantes en lugar del 25% de la linea base, reduciendo el consumo de VRAM en 1,88 veces en escenarios de consulta sobre codigo.
- Indexacion de documentacion tecnica (MDQA) y datos estructurados (SDQA): el canal latente SIGReg rescata consultas sin solapamiento lexico con las palabras clave, donde el enrutamiento basado solo en IDF fallaria.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con NumPy en 2,31 ms por consulta, es adecuado para servidores sin acelerador o para pipelines donde no se quiere levantar un servidor de embeddings adicional.
- Sistemas de recuperacion con contexto muy largo: combinado con el nucleo KVDeck, el modelo base puede escalar hasta 10,03M tokens; el router decide que ladrillos montar sin modificar los pesos del modelo.
- Prototipado e investigacion sobre atencion dispersa: permite experimentar con enrutamiento latente sobre las claves NoPE de Qwen4-35B-A3B sin reentrenar el modelo base.
- Verificacion de integridad en pipelines de cache: el script `verify_roundtrip.py` comprueba la paridad bit-exacta entre safetensors y `.npz` y ejecuta una prueba de humo en CPU.
- Filtrado previo en busquedas sobre corpus grandes: el sistema se abstiene cuando ningun ladrillo coincide, lo que evita montar memoria irrelevante en consultas fuera de dominio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en bucle cerrado (4 dominios: Code, MDQA, SDQA, datos estructurados) | 63,28% frente a 55,47% de linea base (+7,81 pp, p = 0,0213) |
| VRAM media de ladrillos `.kvb` montados | 13,28% frente a 25,00% de linea base (1,88 veces menos) |
| Coseno cruzado medio entre ladrillos | +0,0142 tras SIGReg frente a +0,7697 en crudo (mejora de 54,2 veces) |
| Rango efectivo | 79,7% tras SIGReg frente a 19,3% en crudo |
| AUC en placebo con ladrillos aleatorizados | 0,4764 (sin fuga de informacion) |
| KL de la KV base | 0,000000 |
| Latencia de proyeccion | 2,31 ms por consulta en CPU |
| Error maximo absoluto frente a PyTorch | 1,80e-07 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del proyector: practicamente nula; se ejecuta en CPU con NumPy y ocupa 2,62 MiB en disco.
- El modelo base Qwen4-35B-A3B requiere hardware adicional segun el checkpoint elegido.
- GPU verificadas por el autor: SM120 Blackwell (RTX PRO 6000 de 96 GiB y RTX 5090 de 32 GiB), con el checkpoint `jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202` o `nvidia/Qwen4-35B-A3B-NVFP4`.
- Hopper (H100 de 80 GiB, H200 de 141 GiB): checkpoint `Qwen/Qwen4-35B-A3B-FP8`; el autor advierte de no ejecutar FP8 en tarjetas de 24 GB (4090) o 48 GB (L40S).
- Consumidor / Ada / Ampere / Colab (4090, 3090, L40S, T4): `unsloth/Qwen4-35B-A3B-GGUF` en 4 bits mediante `llama.cpp`, o BF16 en multiples GPU.
- Opciones de despliegue: el router funciona con NumPy y safetensors; el modelo base admite `llama.cpp` (GGUF) y checkpoints FP8/NVFP4. No se documentan vLLM, Ollama ni TGI.
- Latencia del router: 2,31 ms por consulta en CPU. No se documenta el throughput del modelo base.

## Comparativa con modelos similares

No se han publicado comparativas con otros routers o proyectores de cache KV en la informacion disponible. El unico punto de comparacion documentado es la linea base sin proyector (enrutamiento solo lexico IDF), frente a la cual este componente mejora la precision en +7,81 pp y reduce la VRAM de ladrillos montados de 25,00% a 13,28%. Como componente complementario, el autor cita `MATLOWAI/kvlink-think-loop-detector-v1`, pero no se ofrecen datos comparativos.

## Limitaciones y advertencias

- Estado alpha / vista previa de investigacion: el propio autor lo etiqueta como tal, por lo que no debe considerarse listo para produccion sin validacion propia.
- Pesos especificos del modelo: el MLP esta ajustado a las 10 capas QSA `IDX_K` (640 dimensiones) de Qwen4-35B-A3B; otras familias requieren reentrenar el proyector sobre sus claves nativas.
- Verificacion de hardware limitada: solo se ha probado en SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB); otras GPU no estan verificadas por el autor.
- Advertencia explicita del autor: no aplicar SIGReg isotropico sin objetivo sobre puentes de prosodia de voz (la model card se corta en ese punto, por lo que no se detalla el motivo).
- Riesgo de alucinacion: no aplica al proyector en si, pero el enrutamiento incorrecto de ladrillos puede degradar la calidad de las respuestas del modelo base.
- Idiomas soportados: no disponibles en los metadatos.
- Restricciones de licencia: Apache-2.0 en el modelo; el texto tambien menciona MIT para el proyecto KVDeck, lo que conviene verificar antes de uso comercial.
- Dependencia de un ecosistema concreto: requiere la libreria `kvlink` (`HippocampalIndex`, `SIGRegProjector`) y ladrillos `.kvb` precompilados; no es un componente autonomo.
- El repositorio ocupa 0,0 GB segun el Hub, coherente con un artefacto de 2,62 MiB, pero no incluye el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvdeck-sigreg-router-qwen4-35b
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Detector de bucles de pensamiento relacionado: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Demo (Olmicro Playground): https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Video de demostracion: https://huggingface.co/MATLOWAI/kvdeck-sigreg-router-qwen4-35b/resolve/main/assets/w2o_shot2_depth200_chimera_hero_clean_av.mp4
