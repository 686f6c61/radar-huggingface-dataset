# forkjoin-ai/lfm2.5-8b-a1b-moe-int4pack

## Resumen

LFM2.5-8B-A1B MoE int4pack es un artefacto de cuantizacion publicado por forkjoin-ai sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un transformer de tipo mezcla de expertos (MoE) con 8 mil millones de parametros totales y 1,1 mil millones de parametros activos por token. El paquete contiene exclusivamente la mitad de expertos del modelo cuantizada a int4 (22 shards por capa, 3,84 GiB) junto con los tensores no-expertos en un fichero aparte (190 tensores, 1,34 GiB), sumando un repositorio de 9,6 GB.

El objetivo declarado del autor no es el despliegue, sino servir de arnes de verificacion controlado: al ser un modelo lo bastante pequeno como para materializar su referencia en bf16, permite demostrar que la recarga del payload reproduce el modelo en memoria con una diferencia maxima de logits de 0,0000. Esta prueba es la que habilita, segun el autor, el artefacto mayor de 24B construido con el mismo formato.

Es relevante para investigadores interesados en tecnicas de cuantizacion de MoE y en la verificacion de formatos de pesos empaquetados, no tanto para desarrolladores que busquen un checkpoint listo para produccion: el propio autor advierte que no es un checkpoint `from_pretrained` y que esta pensado para verificacion, no para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, modelo base LiquidAI/LFM2.5-8B-A1B |
| Parametros totales | 8 mil millones (8B) |
| Parametros activos | 1,1 mil millones (A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 empaquetado (expertos); tensores no-expertos en fichero separado |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (22 shards `moe_int4/L*.safetensors` + `non_expert.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 8B parametros totales de los que solo 1,1B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El paquete de forkjoin-ai no reentrena nada: redistribuye los pesos del modelo original en un formato empaquetado donde los expertos se almacenan en int4 por capas y los tensores no-expertos se mantienen en un fichero independiente.

La innovacion tecnica del artefacto es el formato de payload y su cargador asociado (`load_payload_model` del script `patch_moe_quant.py`). El autor reporta que la recarga llena 1408 de 1408 slots de expertos sin huecos, con un pico de 7,08 GiB en una GPU L4 de 22 GiB, y que reproduce los logits del modelo de referencia con diferencia nula. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base LFM2.5-8B-A1B (no verificadas en esta ficha).
- Capacidad de mezcla de expertos con activacion dispersa: 1,1B parametros activos por token.
- Carga mediante cargador propio (`load_payload_model`), no mediante `transformers.from_pretrained`.
- Verificacion de integridad de pesos: recarga bit a bit reproducible con `max|dlogit|` de 0,0000.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Verificacion de formatos de cuantizacion MoE: el modelo sirve como banco de pruebas para comprobar que un payload int4 empaquetado se recarga de forma bit a bit identica respecto a la referencia bf16, antes de aplicar el mismo esquema a modelos mayores.
- Validacion de cargadores personalizados: util para desarrolladores que implementan o auditan el script `patch_moe_quant.py` y necesitan un caso de prueba con recuento de slots conocido (1408/1408) y consumo de memoria medido (7,08 GiB en L4).
- Investigacion en compresion de expertos: permite estudiar el comportamiento de las variantes de 4, 5, 6 y 8 bits sobre el mismo modelo, ya que el autor reporta que las cuatro ramas resultaron indistinguibles en su metrica (0,137-0,144 bits/token, n=288 por rama).
- Reproducibilidad de artefactos: sirve para documentar y auditar la cadena de custodia de pesos publicados en el Hub, contrastando tamanos de fichero (3,84 GiB de expertos, 1,34 GiB de no-expertos) y hashes.
- Pruebas de integracion en pipelines de cuantizacion: el payload puede usarse como fixture en tests automatizados que verifiquen que un nuevo cargador reproduce los logits esperados.
- Formacion y docencia: ejemplo concreto de empaquetado int4 por capas y separacion de tensores expertos y no-expertos en un modelo MoE de tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta metricas internas del proceso de cuantizacion y recarga:

| Metrica | Valor |
|---|---|
| Slots de expertos rellenados | 1408/1408 (0 huecos) |
| Pico de memoria en carga (GPU L4 22 GiB) | 7,08 GiB |
| Diferencia maxima de logits tras recarga | 0,0000 |
| Bits por token (ramas 4/5/6/8 bits) | 0,137-0,144 (n=288 por rama) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GiB de pico en carga segun el autor (7,08 GiB en una L4 de 22 GiB); el modelo completo en bf16 requiere bastante mas, pero no se especifica la cifra.
- GPU recomendadas: el autor cita una NVIDIA L4 (22 GiB) como banco de pruebas; cualquier GPU con al menos 8-10 GiB de VRAM deberia poder alojar el payload segun la medicion reportada.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), aunque no hay confirmacion explicita del autor.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere el cargador propio `load_payload_model` del repositorio `forkjoin-ai/monorepo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B MoE int4pack (este) | 8B | 1,1B | no disponible | MPL-2.0 | safetensors empaquetado int4, cargador propio |
| LiquidAI/LFM2.5-8B-A1B (base) | 8B | 1,1B | no disponible | no disponible | safetensors estandar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este artefacto y otras alternativas, dado que no se han publicado benchmarks de calidad en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint `from_pretrained`: requiere el cargador especifico del autor y fallara con la carga estandar de `transformers`.
- El autor lo declara explicitamente como destinado a verificacion, no a despliegue en produccion.
- Las ramas de 4, 5, 6 y 8 bits resultaron indistinguibles en la metrica empleada, pero el autor advierte que esto significa "no distinguible en este modelo", nunca "equivalente".
- La metrica de bits por token esta saturada, por lo que no debe interpretarse como una medida de calidad del modelo cuantizado.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la documentacion proporcionada.
- La licencia figura como "other" en el Hub y como MPL-2.0 en la model card; conviene verificar los terminos del fichero LICENSE del repositorio antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- El modelo base pertenece a LiquidAI; los terminos de uso del modelo original pueden imponer restricciones adicionales sobre este derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-8b-a1b-moe-int4pack
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia (MPL-2.0): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Repositorio del cargador y scripts: https://github.com/forkjoin-ai/monorepo (ruta `open-source/gnosis/gnosis-ken/scripts/patch_moe_quant.py`)
