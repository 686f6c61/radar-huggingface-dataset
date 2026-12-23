# erenkocakgol/Eris-A0-Base

## Resumen

Eris A0 Base es un modelo de lenguaje de 338 millones de parametros desarrollado por Eren Koçakgöl, entrenado desde cero (from scratch) sobre 9.630 millones de tokens con arquitectura y tokenizador propios. El modelo esta disenado para turco e ingles, con inclusion de codigo y matematicas en el corpus de entrenamiento, y se distribuye como modelo base (pre-entrenado, sin ajuste por instrucciones) bajo licencia Apache-2.0.

Su relevancia radica en ser un modelo pequeno (338M) entrenado integramente desde cero en hardware modesto (un chip TPU de Google Cloud), con decisiones tecnicas destacables como atencion hibrida (ventana local de 1.024 tokens combinada con capas globales), QK-norm, puertas sigmoid por cabeza y un tokenizador BPE byte-level de 65.536 entradas optimizado para sufijos turcos. Por su tamano y licencia permisiva, es adecuado como punto de partida para ajuste fino en tareas especificas de turco (clasificacion, extraccion, normalizacion de texto) o para experimentacion en entornos con recursos limitados.

El modelo no sigue instrucciones: es un continuador de texto puro. Para uso conversacional el autor publica una variante separada, Eris A0 Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, entrenado desde cero |
| Parametros totales | 338,1M (271,0M cuerpo transformer + 67,1M embedding atado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco, ingles (mas codigo y matematicas) |
| Licencia | Apache-2.0 (pesos y codigo del modelo) |
| Formato de pesos | safetensors (bfloat16) |

Datos adicionales del modelo: vocabulario de 65.536 entradas (BPE byte-level, tokenizador propio); 24 capas decoder; dimension oculta 1024; feed-forward SwiGLU de 2816; RMSNorm; atencion grouped-query con 16 cabezas de consulta y 4 de clave/valor, dimension de cabeza 64; embeddings de entrada/salida atados; soft-capping tanh de logits con valor 30.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas pre-norm, dimension oculta 1024 y feed-forward SwiGLU de 2816. La atencion es grouped-query (16 cabezas Q, 4 cabezas KV, dimension 64) con QK-norm y una puerta sigmoid de salida por cabeza. La innovacion principal es la atencion hibrida: 3 de cada 4 capas usan una ventana local deslizante de 1.024 tokens y cada cuarta capa es global; RoPE con base 10.000 en capas locales y 1.000.000 en globales. Los embeddings de entrada y salida estan atados y se aplica soft-capping tanh de logits a 30.

El entrenamiento cubrio 9.630 millones de tokens en 18.360 pasos de 524.288 tokens, con secuencias de 4.096 tokens, batch de 128 secuencias por paso, precision bfloat16 y un schedule warmup-stable-decay interrumpido al 96% de los 19.074 pasos planificados (durante la fase de decaimiento). Se ejecuto en un unico chip TPU de Google Cloud (Colab TPU v6e-1, parcialmente v5e-1), con un coste computacional estimado de 2 x 10^19 FLOPs. La mezcla de datos fue: 35% turco de FineWeb2-HQ (`tur_Latn`), 45% muestra 10BT de fineweb-edu, 13% codigo de github-code-clean (solo ficheros MIT y Apache-2.0) y 7% finemath-4plus. Los documentos se empaquetaron en secuencias de 4.096 tokens separadas por `<|endoftext|>` y la atencion no cruzaba fronteras de documento durante el entrenamiento.

El tokenizador es un BPE byte-level de 65.536 entradas entrenado sobre la mezcla de pre-entrenamiento. Los digitos se separan uno a uno, el texto se normaliza en NFC y se omiten deliberadamente las reglas de contracciones inglesas para preservar sufijos turcos tras apostrofo (por ejemplo, "İstanbul'da" se divide en "İstanbul" + "'da"). La fertilidad medida es de aproximadamente 1,53 tokens por palabra turca y 1,29 por palabra inglesa.

## Capacidades

- Generacion de texto y continuacion de texto en turco e ingles.
- Modelo base sin ajuste por instrucciones: no soporta instrucciones ni formato conversacional.
- Capacidad de codigo y matematicas limitada, derivada de la mezcla de entrenamiento (13% codigo, 7% matematicas).
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a turco e ingles.
- No incluye modo de razonamiento (thinking), vision ni audio.
- Tokenizador optimizado para morfologia turca (preserva sufijos tras apostrofo).

## Casos de uso

- Ajuste fino para clasificacion de texto en turco: al ser un modelo base de 338M con licencia Apache-2.0, se puede reentrenar la cabeza de clasificacion sobre corpus propios (por ejemplo, deteccion de spam o analisis de sentimiento) con coste de GPU modesto.
- Extraccion de informacion estructurada en turco: ajuste fino para tareas de NER o extraccion de entidades en documentos, aprovechando la fertilidad de 1,53 tokens por palabra turca y el contexto de 4.096 tokens.
- Normalizacion y limpieza de texto turco: el modelo puede ajustarse para tareas de normalizacion ortografica o correccion de texto, un caso de uso que el propio autor menciona explicitamente.
- Prototipado de investigacion en modelos pequenos: util como linea base reproducible (arquitectura, tokenizador y datos documentados) para estudiar atencion hibrida, QK-norm o tecnicas de entrenamiento en TPU.
- Generacion de texto en entornos con recursos muy limitados: con 338M de parametros en bfloat16 (aproximadamente 0,7 GB de repo), puede ejecutarse en GPU consumer y en CPU, lo que permite despliegues on-premise pequenos.
- Completado de texto y autocompletado en dominios especificos: tras ajuste fino, puede usarse como continuador de texto en aplicaciones de escritura asistida en turco o ingles.
- Educacion y demostraciones: el autor publica una demo en Hugging Face Spaces que se ejecuta localmente, adecuada para mostrar inferencia sin envio de datos a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados completos (TurkishMMLU, Belebele-TR, FLORES bits per byte y tareas cloze) frente a otros modelos pequenos, incluidos modelos turcos de menos de 1B de parametros, se anadiran en el futuro.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 para los pesos (338M de parametros); con overhead de activaciones y cache KV, el consumo real sera algo mayor, del orden de 1-2 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo fue entrenado en TPU (v6e-1/v5e-1), pero la inferencia es estandar en transformers.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura propia en `modeling_eris.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados no hay despliegue directo en llama.cpp/Ollama sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El autor menciona que anadira comparaciones frente a otros modelos pequenos, incluidos modelos turcos de menos de 1B de parametros, pero no se proporcionan datos concretos. Como referencia estructural, el modelo es comparable en escala a modelos decoder-only de ~300-400M de parametros, pero no hay cifras de rendimiento publicadas para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eris A0 Base | 338,1M | 4.096 | Apache-2.0 | Hugging Face (transformers, `trust_remote_code`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: continua texto y no sigue instrucciones; para chat debe usarse Eris A0 Instruct.
- Produce con frecuencia texto fluido pero factualmente incorrecto, especialmente en nombres, fechas y numeros (riesgo de alucinacion alto).
- Aritmetica, razonamiento y codigo son debiles a este tamano.
- Entrenado con datos web: puede reproducir sesgos, estereotipos y contenido ofensivo presentes en esos datos; no se realizo entrenamiento de seguridad.
- Capacidades multilingues limitadas a turco e ingles; no hay soporte documentado para otros idiomas.
- La licencia Apache-2.0 cubre pesos y codigo del modelo, pero los datos de entrenamiento conservan sus propias licencias (ODC-By, MIT, Apache-2.0), lo que debe tenerse en cuenta en despliegues comerciales.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del repositorio; conviene revisar `modeling_eris.py` antes de desplegar en produccion.
- El codigo de inferencia trata toda la entrada como un unico documento, a diferencia del entrenamiento (que separaba documentos con `<|endoftext|>`); es equivalente para prompts normales sin ese token en medio, pero puede afectar a entradas con multiples documentos.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erenkocakgol/Eris-A0-Base
- Variante instruct: https://huggingface.co/erenkocakgol/Eris-A0-Instruct
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/erenkocakgol/Eris-A0
- Codigo fuente (modelo, evaluacion, demo): https://github.com/erenkocakgol/eris-a0
- Perfil del autor: https://huggingface.co/erenkocakgol
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
