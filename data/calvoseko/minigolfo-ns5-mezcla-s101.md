# calvoseko/minigolfo-ns5-mezcla-s101

## Resumen

Minigolfo NS5 mezcla S101 es un checkpoint de un modelo de lenguaje de arquitectura propia ("minigolfo", variante MoE) desarrollado por calvoseko sobre el modelo base `neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101`. Su interés técnico radica en una estrategia de decodificacion basada en recuperacion de frases y mezcla de dos probabilidades: una red completa (100 %) y una red parcial (75 %), combinadas con pesos 0,9 y 0,1, junto con una compuerta de 483 parametros que regula la recuperacion, la repeticion y la temperatura.

El modelo reporta 0,93816249 BPB en los 600 documentos del examen publico v1.2, frente a 0,93953319 de la misma compuerta con una sola red y 0,9415513 de la base NS5 de Neorichi. El autor advierte explicitamente que una sola semilla y un examen publico no permiten concluir que la ventaja se generalice. Esta orientado a lenguas ibericas (castellano, catalan, gallego y euskera) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y codigo personalizado que requiere `trust_remote_code=True`.

Su relevancia es acotada: no es un modelo de proposito general con soporte documentado de chat o tool calling, sino un artefacto de investigacion reproducible vinculado a la competicion "parametro-golfo", con scripts de evaluacion y verificacion de huellas SHA-256 publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con memoria conjunta de conteos y recuperacion de frases; mezcla de dos redes (100 % y 75 %) con compuerta de 483 parametros |
| Parametros totales | no disponible (el nombre del base sugiere 128 expertos y 5 nodos, sin cifra de parametros publicada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la evaluacion recomendada usa float32) |
| Idiomas soportados | Castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 (se conservan LICENSE y NOTICE) |
| Formato de pesos | safetensors (`model.safetensors` al 100 %, `previous.safetensors` al 75 %) mas codigo personalizado |
| Tamano del repositorio | 25,1 GB |
| Libreria | transformers (4.57.6 recomendada) con `custom_code` |
| Dataset de entrenamiento | `rubenfb23/parametro-golfo-train` (500.000 filas) |
| Modelo base | `neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101` |
| Descargas y likes | 0 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint NS5 de Neorichi, que a su vez integra la memoria conjunta de pablosanchezcontento-afk sobre la red de Neorichi e Iznardo. La innovacion del corte S101 es una compuerta de 483 parametros que controla tres decisiones en inferencia: la recuperacion de frases, la penalizacion de repeticiones y la temperatura. Adicionalmente se penalizan pares de tokens incompatibles con el tokenizador y se combinan las probabilidades de dos pasadas, una sobre el peso completo y otra sobre el 75 %, con pesos 0,9 y 0,1. El coste explicito es de dos pasadas por token.

Ambas redes comparten la memoria de conteos y un indice de frases construido sobre las 500.000 filas del conjunto de entrenamiento; el cargador verifica la huella de la segunda red, conserva sus 463 tensores propios y reconstruye el indice en CPU en la primera inferencia. La compuerta se ajusto con cortes congelados al 25 % y al 50 %: cada tramo leyo 1.024 filas adicionales de entrenamiento en orden, desde las posiciones 191.232 y 382.464 (base cero), conservando el estado del optimizador en el segundo. El autor solicita revision sobre la admisibilidad de esas lecturas y del uso de la mezcla solo al final, y afirma que no se uso el examen para entrenar. La recuperacion de frases se inspira en Baciyelmo de fj-blanco.

## Capacidades

- Generacion de texto y modelado de lenguaje en lenguas ibericas: castellano, catalan, gallego y euskera.
- Recuperacion de frases del corpus de entrenamiento durante la decodificacion, lo que mejora la perplejidad medida en BPB pero puede reproducir fragmentos literales del entrenamiento.
- Penalizacion de repeticiones y de pares de tokens incompatibles con el tokenizador.
- Mezcla de dos redes con pesos fijos (0,9 y 0,1) como mecanismo de ensembling a coste de dos pasadas por token.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision o audio: no documentadas.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Investigacion de metodos de decodificacion: el checkpoint sirve como banco de pruebas reproducible para medir el efecto de la recuperacion de frases y la mezcla de redes sobre BPB, con scripts de evaluacion publicados.
- Modelado de lenguaje en lenguas ibericas de bajos recursos: util para comparar perplejidad en castellano, catalan, gallego y euskera dentro de un marco comun de evaluacion.
- Experimentos de memoria de conteos y n-gramas: la memoria conjunta compartida entre redes permite estudiar hibridaciones entre modelos neuronales y estadisticos.
- Evaluacion comparativa de checkpoints en competiciones: el pipeline `lm_eval` con la tarea `spanislm_bpb_heldout` y el script `bpb_ponderado.py` permiten comparar cortes de forma estandarizada.
- Verificacion de integridad de artefactos: los scripts de reproduccion reconstruyen la exportacion original de tres ficheros y comprueban huellas SHA-256, util en auditorias de modelos.
- Estudio de contaminacion y memorizacion: al recuperar frases del entrenamiento, el modelo es un caso practico para analizar hasta que punto la mejora de BPB refleja memorizacion frente a generalizacion.

## Benchmarks y rendimiento

| Modelo | BPB (examen publico v1.2, 600 documentos) |
|---|---|
| Minigolfo NS5 mezcla S101 (corte final) | 0,93816249 |
| Misma compuerta, una sola red | 0,93953319 |
| Base NS5 de Neorichi | 0,9415513 |

El autor indica que estos resultados corresponden a una sola semilla y a un examen publico, por lo que no permiten concluir generalizacion. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- La model card recomienda una GPU de 24 GB y al menos 32 GB de RAM para la evaluacion en float32 con `batch_size=2`.
- El repositorio pesa 25,1 GB en safetensors, por lo que la inferencia en float32 o bf16 exige GPU de clase profesional (A100 40/80 GB, H100, L40S) o, como minimo, una GPU de 24 GB si se aplica cuantizacion o se reduce el lote.
- No cabe en GPU de consumo de gama media con precision completa; no se documentan recetas de cuantizacion en GGUF ni pesos de 4 u 8 bits, por lo que el despliegue en RTX 4090 o inferiores no esta verificado.
- Opciones de despliegue: transformers con `trust_remote_code=True` y codigo personalizado; no hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El propio diseno implica dos pasadas por token sobre dos redes, ademas de la reconstruccion del indice de frases en CPU en la primera inferencia.
- Requisitos de software recomendados: Python 3.12, PyTorch CUDA, transformers 4.57.6, huggingface_hub 0.36.2, lm_eval[hf] 0.4.13, PyArrow 27.0.0, NumPy 2.3.5 y safetensors. Para evaluacion sin red, preparar la cache y fijar `HF_HUB_OFFLINE=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB v1.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| calvoseko/minigolfo-ns5-mezcla-s101 | no disponible | no disponible | 0,93816249 | Apache 2.0 | Hugging Face, 0 descargas |
| neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101 | no disponible (MoE, 128 expertos segun el nombre) | no disponible | no disponible (base de este checkpoint) | Apache 2.0 segun el repositorio | Hugging Face |
| Base NS5 de Neorichi (version previa con memorias) | no disponible | no disponible | 0,9415513 | Apache 2.0 | Referenciada en PR 286 de parametro-golfo |
| Misma compuerta con una sola red | no disponible | no disponible | 0,93953319 | Apache 2.0 | Exportacion de tres ficheros reconstruible con los scripts |

No se dispone de comparativas frente a modelos de proposito general de tamano similar (por ejemplo, familias de 7B u 8B multilingues), ya que la metrica reportada es especifica de la competicion.

## Limitaciones y advertencias

- El autor advierte que una sola semilla y un examen publico no permiten concluir que la ventaja sobre la base NS5 se generalice.
- La recuperacion de frases puede reproducir fragmentos literales del corpus de entrenamiento, con el riesgo de memorizacion y de fuga de datos que ello implica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no tiene documentadas capacidades de chat ni de seguimiento de instrucciones.
- Limitaciones de idioma: solo se declaran es, ca, gl y eu; no hay soporte documentado para otras lenguas.
- Licencia Apache 2.0, con obligacion de conservar LICENSE y NOTICE y de mantener las atribuciones de Neorichi, pablosanchezcontento-afk, Iznardo y fj-blanco.
- Requiere `trust_remote_code=True`; la model card recomienda revisar el codigo personalizado en la revision fijada antes de ejecutarlo.
- Dependencia de red en el primer uso: si la particion de entrenamiento no esta en cache, se descarga sin credenciales desde `rubenfb23/parametro-golfo-train` en una revision concreta.
- El coste de dos pasadas por token y la reconstruccion del indice en CPU penalizan la latencia y complican el despliegue en produccion.
- El autor solicita revision de la admisibilidad de las lecturas adicionales de entrenamiento (1.024 filas por corte) y del uso de la mezcla solo al final, lo que deja abierta una cuestion metodologica sobre los resultados.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia publica de uso externo ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/calvoseko/minigolfo-ns5-mezcla-s101
- Modelo base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Pull request de la base NS5 de Neorichi: https://github.com/cervanteslabs/parametro-golfo/pull/286
- Pull request de la memoria conjunta: https://github.com/cervanteslabs/parametro-golfo/pull/267
- Pull request de la compuerta: https://github.com/cervanteslabs/parametro-golfo/pull/283
- Scripts de reproduccion: https://github.com/CalvoSeko/parametro-golfo/tree/exp/ns5-mezcla-s101/experimentos/ns5-mezcla-s101
