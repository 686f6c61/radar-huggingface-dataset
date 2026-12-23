# Lucasgitguy-co/spot-snake-d1-2B-v0.1

## Resumen

Spot Snake d1-2B v0.1 es un modelo de decision para el juego Spot's Biscuit Snake, derivado de LiquidAI/d1-2B mediante post-entrenamiento. Lo publica el usuario Lucasgitguy-co y su tarea no es generar texto libre, sino clasificar y ordenar (pipeline text-ranking) los movimientos seguros que el propio juego ya propone, imitando a un profesor heuristico que prioriza mantener el mayor espacio libre posible.

El modelo parte de la arquitectura y los pesos de LiquidAI/d1-2B, sobre los que se entrena un adaptador de rango 8 en un formato propio (no PEFT). El resultado se distribuye en safetensors bf16, GGUF (f16 y Q4_K_M) y un export ONNX q4f16 para ejecucion en navegador con WebGPU. La relevancia practica es acotada pero clara: demuestra el post-entrenamiento de un modelo base de 2B para una tarea de juego muy restringida, alcanzando un 99,41% de acuerdo con el profesor en el conjunto de test reservado frente al 25,32% del modelo base.

El repositorio ocupa 11,8 GB e incluye pesos, adaptador, GGUF, ONNX, codigo de runtime upstream y artefactos de verificacion. La licencia es LvW-license-Snake-1.0, que combina la LFM Open License v1.0 (con su limite de uso comercial heredado de Liquid AI) y Apache-2.0 para las contribuciones nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/d1-2B (tag lfm3_vl en Hugging Face); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el nombre indica 2B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF f16, GGUF Q4_K_M, ONNX q4f16 (gate y up int4, down int8, bloques de 32) |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | LvW-license-Snake-1.0 (LFM Open License v1.0 + Apache-2.0 para contribuciones nuevas) |
| Formato de pesos | safetensors (bf16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/d1-2B y no la modifica: el repositorio incluye el codigo de runtime upstream y el tokenizer sin cambios. El post-entrenamiento consiste en un adaptador de rango 8 (formato personalizado, no PEFT) entrenado sobre el dataset Lucasgitguy-co/spot-snake-decisions-v0.1, en el que el juego ofrece los movimientos seguros y el modelo debe ordenarlos. El profesor es una heuristica simple que elige el movimiento que deja mas espacio abierto; el objetivo declarado es imitar a ese profesor, no superarlo.

Los pesos finales se fusionan y se publican en bf16. Para el export ONNX se parte de LiquidAI/d1-2B-ONNX (revision 2fd6148) y se sustituyen unicamente los tres pesos feed-forward del ultimo bloque, recuantizados desde los pesos fusionados de este modelo en el mismo layout (gate y up en int4, down en int8, bloques de 32); el grafo es el original de Liquid AI sin cambios. No se mencionan datos de RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion y ordenacion (text-ranking) de movimientos seguros propuestos por el juego Spot's Biscuit Snake.
- Decision de un solo paso por consulta: recibe un estado y una pregunta de eleccion y devuelve logits en la posicion de respuesta.
- Ejecucion en navegador mediante ONNX Runtime Web sobre WebGPU (variante q4f16).
- Ejecucion local con llama.cpp a traves de `llama-server` y el endpoint `/v1/systemone`.
- Inferencia con Transformers (>=5.22, <6) usando `trust_remote_code=True` y el codigo d1 incluido en el repo.
- Capacidad de vision heredada del modelo base: el repo incluye `mmproj-f16.gguf`, pero el propio autor indica que no ha sido probado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas ni generacion de codigo.

## Casos de uso

- Demo jugable en navegador: el modelo se ejecuta en el cliente con ONNX Runtime Web y WebGPU (`decoder_q4f16.onnx`, 1,57 GB) cuando el usuario selecciona "Model: d1-2B" en Spot's Biscuit Snake, sin necesidad de servidor.
- Servidor local de juego: `scripts/serve.py` levanta el juego en `http://127.0.0.1:8000` cargando los safetensors, util para pruebas de integracion del modelo dentro del bucle de decision.
- Evaluacion de heuristica frente a modelo: el dataset de decisiones permite medir acuerdo con el profesor en conjuntos reservados y comparar checkpoints, algo aplicable a investigacion sobre imitacion de heuristicas.
- Inferencia ligera en CPU o GPU modesta: la variante Q4_K_M de GGUF permite ejecutar el modelo con llama.cpp en equipos sin GPU dedicada, manteniendo el 100% de coincidencia de movimiento con safetensors en la submuestra de 32 filas verificada.
- Pipeline de CI para regresion de decisiones: los ficheros `metrics.json`, `training.json` y `reload-check.json` permiten comprobar automaticamente que un nuevo export (GGUF, ONNX) reproduce las decisiones del checkpoint de referencia.
- Distribucion en un solo fichero: el bundle `spot-snake-d1-2B-v0.1-bundle.gguf` (1,479 GB) agrupa modelo Q4_K_M y mmproj para descargas unicas, descomprimible con `gguf_bundle.py` con verificacion de sha256.
- Estudio de post-entrenamiento con adaptadores de bajo rango: el adaptador rank-8 en formato propio y el dataset asociado sirven como caso practico de ajuste de un modelo de 2B a una tarea de ranking muy acotada.

## Benchmarks y rendimiento

Las metricas publicadas miden acuerdo con el profesor (teacher agreement), no puntuacion de juego, tasa de victoria ni velocidad, que el autor declara no medidas.

| Comprobacion | Acuerdo con el profesor |
|---|---|
| Modelo base, validacion | 25,32% (1.785 filas) |
| Mejor de 2 epocas, validacion | 99,10% (1.785 filas) |
| Checkpoint seleccionado, test reservado | 99,41% (1.708 filas) |
| Ficheros recargados, subconjunto de test | 100,00% (32 filas) |
| model-f16.gguf, mismo movimiento que safetensors | 100,00% (32 filas) |
| model-Q4_K_M.gguf, mismo movimiento que safetensors | 100,00% (32 filas) |
| ONNX q4f16, acuerdo con el profesor en test | 98,95% (1.708 filas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de tamano de ficheros, el repo completo ocupa 11,8 GB; el bundle GGUF Q4_K_M + mmproj pesa 1,479 GB y el export ONNX q4f16 con sus datos pesa 1,57 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ejecucion en GPU de consumo: no confirmada; la variante Q4_K_M de 1,479 GB (con mmproj incluido en el bundle) es compatible con llama.cpp, pero el autor no publica requisitos minimos.
- Navegador: la variante ONNX q4f16 requiere WebGPU mediante ONNX Runtime Web.
- Opciones de despliegue: Transformers (>=5.22, <6) con `trust_remote_code=True`; llama.cpp en revision `1b6935b` o posterior mediante `llama-server`; ONNX Runtime (CPU verificado con el codigo del repo) y ONNX Runtime Web con WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake d1-2B v0.1 | No verificado (nombre indica 2B) | No disponible | 99,41% de acuerdo con el profesor en test | LvW-license-Snake-1.0 | Hugging Face (safetensors, GGUF, ONNX) |
| LiquidAI/d1-2B (base) | No disponible | No disponible | 25,32% de acuerdo con el profesor en validacion | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-2B-ONNX | No disponible | No disponible | No aplica (es el export base) | LFM Open License v1.0 | Hugging Face |

No se dispone de datos sobre otros modelos especializados en decision para Spot's Biscuit Snake, por lo que la comparativa se limita al modelo base y su export ONNX.

## Limitaciones y advertencias

- Solo ordena los movimientos que el juego ya marca como seguros; hay que mantener las comprobaciones de colision del propio juego.
- El profesor es una heuristica, no un jugador optimo; igualarlo es el objetivo declarado y no implica buen rendimiento en partida.
- Las puntuaciones de confianza no estan calibradas tras el entrenamiento.
- No se han medido puntuacion de juego, tasa de victoria ni velocidad.
- El export ONNX q4f16 pierde 0,46 puntos de acuerdo con el profesor frente a la precision completa (98,95% frente a 99,41%).
- El proyector de vision (`mmproj-f16.gguf`) no ha sido probado.
- El bundle GGUF no puede ejecutarse directamente en llama.cpp: requiere descomprimirlo en dos ficheros con `gguf_bundle.py`.
- Restriccion comercial: la LFM Open License v1.0 cubre el modelo en su conjunto y su limite de uso comercial sigue aplicando al derivar de pesos de Liquid AI; no es posible relicenciar como MIT o Apache-2.0.
- Idioma: solo ingles segun la model card.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos ni usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-d1-2B-v0.1
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Export ONNX base: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Coleccion Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Informe tecnico (en el repo): `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib`
- Documentacion de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
