# ExclusiveMoviesOfficial/mrex-custom-lm-104m

## Resumen

mrex-custom-lm-104m es un modelo de lenguaje causal en arabe de 103.943.140 parametros, desarrollado por ExclusiveMoviesOfficial. Se trata de un modelo base (base LM) entrenado desde cero para prediccion del siguiente token sobre texto en arabe, con un vocabulario de 32.000 tokens. Su arquitectura es un transformer causal con mezcla de expertos (MoE) de 4 expertos y 2 activos, con 12 capas, dimension oculta de 640 y 8 cabezas de atencion.

El modelo fue entrenado sobre 167.993.344 tokens procedentes de tres shards de un corpus arabe propio (articulos de Wikipedia en arabe y un tercer shard identificado como ms6c). La relacion tokens/parametros es de 1,62x, muy por debajo del presupuesto computacionalmente optimo de Chinchilla (aproximadamente 20x), por lo que el autor lo describe explicitamente como una ejecucion pequena y de bajo rendimiento esperado. No ha recibido ajuste supervisado, ajuste por preferencias ni alineamiento alguno.

Su relevancia es limitada y de caracter experimental: sirve como ejemplo de entrenamiento reproducible de un LM arabe pequeno con arquitectura MoE, con cifras medidas y trazabilidad de datos, pero no es apto para tareas de instruccion, conversacion ni produccion. La licencia es propietaria (Proprietary, EXCLUSIVE MOVIES LTD.) y el modelo se publico en abierto porque la subida privada fue rechazada por limite de almacenamiento de la organizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE) |
| Parametros totales | 103.943.140 (medidos al construir el modelo) |
| Parametros activos | 2 de 4 expertos activos (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 256 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Propietaria (proprietary-exclusive-movies-ltd) |
| Formato de pesos | checkpoint.pt (PyTorch, incluye estado del optimizador y config) |

Configuracion adicional: hidden 640, 12 capas, 8 cabezas, 4 expertos (2 activos), secuencia 256, vocabulario 32.000.

## Arquitectura y entrenamiento

El modelo es un transformer causal con capas de mezcla de expertos (MoE): 4 expertos por capa con 2 activos en cada paso, 12 capas, dimension oculta de 640 y 8 cabezas de atencion. El vocabulario tiene 32.000 tokens y la longitud de secuencia de entrenamiento es de 256 tokens. La implementacion se realiza mediante las clases `UltraConfig` y `UltraSovereignLLM` del paquete `ultra_sovereign_llm_v3`, cargadas desde un checkpoint de PyTorch.

El entrenamiento se realizo sobre 167.993.344 tokens en 20.507 pasos, con batch 16, secuencia 256 y acumulacion de gradientes 2, sobre una Tesla T4 de 15,6 GB con precision mixta (AMP). Los datos provienen de tres shards del corpus `ExclusiveMovies/arabic-corpus-full`: dos de articulos de Wikipedia en arabe (60.762.623 y 63.941.531 tokens) y un tercero denominado ms6c (65.654.832 tokens). El split es de 189.407.189 tokens de entrenamiento y 951.797 de validacion (el 0,5% final de cada shard). No hubo RLHF, DPO ni ajuste supervisado. El autor senala que, por encima de unos 40M de parametros, el proyecto esta limitado por datos y no por computo: el corpus contiene 795.080.880 tokens, frente a los aproximadamente 2,4B que pediria un presupuesto Chinchilla de 20x para 119,6M de parametros.

## Capacidades

- Prediccion del siguiente token sobre texto en arabe (modelo base, sin instrucciones).
- Generacion de texto libre en arabe a partir de una secuencia de entrada.
- Distribucion sobre un vocabulario de 32.000 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta conversacion multi-turno ni seguimiento de instrucciones.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al arabe.

## Casos de uso

- Investigacion sobre arquitecturas MoE pequenas: el modelo permite reproducir y estudiar el comportamiento de un transformer MoE de ~104M parametros con 2 de 4 expertos activos, usando el checkpoint y la configuracion publicados.
- Experimentos de modelado del lenguaje en arabe: util como linea base para comparar perplejidad en el mismo corpus de dominio (Wikipedia en arabe) frente a otros modelos pequenos.
- Estudio de escalado y presupuestos de datos: sirve para ilustrar empiricamente el desajuste entre 1,62x tokens/parametros y el presupuesto Chinchilla de ~20x, y para analizar el regimen limitado por datos.
- Pruebas de infraestructura de entrenamiento en GPU consumer: al entrenarse en una Tesla T4 de 15,6 GB, el modelo es un caso de referencia para validar pipelines de entrenamiento con AMP y acumulacion de gradientes.
- Generacion de texto exploratoria en arabe: puede usarse para obtener continuaciones de texto y analizar cualitativamente el ajuste al dominio del corpus, siempre sin expectativas de calidad.
- Analisis de trazabilidad de datos: los ficheros `corpus_provenance.json` y `metrics.json` permiten auditar los shards, sus conteos de tokens y sus hashes sha256 en estudios de procedencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de val loss y val perplexity con valores "n/a" tanto antes como despues del entrenamiento, y el tiempo de pared tambien figura como "n/a". El autor advierte que la evaluacion es en dominio (el texto de validacion es la cola de los mismos shards), por lo que una perplejidad medida aqui no seria comparable con la de otro corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 103,9M parametros en precision completa (fp32) el peso ronda los 0,4 GB, y en fp16/bf16 aproximadamente 0,2 GB, mas el estado del optimizador si se carga el checkpoint completo (el repositorio ocupa 1,5 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Tesla T4 de 15,6 GB con AMP.
- Cabe en GPU consumer: si, por el tamano del modelo (del orden de cientos de MB en pesos), aunque no se proporcionan requisitos oficiales.
- Opciones de despliegue: carga mediante PyTorch con `UltraConfig` y `UltraSovereignLLM` del paquete `ultra_sovereign_llm_v3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es `checkpoint.pt`, no GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, se puede contrastar con otros modelos base pequenos de la misma categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrex-custom-lm-104m | 103.943.140 (MoE, 2 de 4 expertos activos) | 256 | Propietaria (EXCLUSIVE MOVIES LTD.) | Publico en Hugging Face |
| Alternativas de ~100M en arabe | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables concretos con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, no mantiene conversaciones, no responde preguntas, no llama a herramientas y no rechaza peticiones.
- Entrenamiento muy por debajo del presupuesto optimo: 1,62x tokens/parametros frente a ~20x recomendado, por lo que la calidad esperada es baja.
- Evaluacion en dominio: la perplejidad de validacion mide ajuste al mismo corpus, no calidad general del arabe.
- Limitado por datos: el corpus contiene 795.080.880 tokens, insuficiente para un presupuesto Chinchilla a este tamano; mas GPU no resuelve la limitacion.
- Contexto muy corto: 256 tokens, insuficiente para tareas que requieran contexto largo.
- Un solo idioma: arabe; no hay soporte multilingue.
- Licencia propietaria: uso comercial restringido por los terminos de EXCLUSIVE MOVIES LTD.; no es una licencia abierta.
- Riesgo de alucinacion y de texto incoherente, acentuado por el bajo presupuesto de entrenamiento y la ausencia de ajuste.
- Posibles sesgos derivados del corpus (Wikipedia en arabe y un shard adicional no descrito en detalle).
- El checkpoint incluye estado del optimizador, lo que aumenta el tamano del repositorio (1,5 GB) frente al peso del modelo.
- La cifra de parametros de la cola de entrenamiento (123.382.272) no corresponde a ninguna configuracion construida; la cifra valida es 103.943.140.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-custom-lm-104m
- Corpus referenciado: `ExclusiveMovies/arabic-corpus-full` (no se proporciona URL directa en la informacion disponible)
- Kernel de Kaggle mencionado: `mrexai/mrex-custom-lm-123m` (no se proporciona URL directa en la informacion disponible)
