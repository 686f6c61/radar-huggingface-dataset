# duckpage/qwen38-flash-next-mls4

## Resumen

Qwen3.8-Flash-Next MLS4 es una conversion del modelo multimodal Qwen/Qwen3.8-Flash-Next al formato MLS4 propietario del motor de inferencia Malleus, desarrollado por duckpage para APUs AMD con arquitectura RDNA 3.5 (concretamente gfx1151, familia Strix Halo). El modelo original es un Mixture-of-Experts de 123.300 millones de parametros en los expertos, complementado por una tabla n-gram de 51.200 millones de parametros y unos 5.000 millones adicionales en el resto de componentes, con aproximadamente 6.000 millones de parametros activos por token. Este repositorio empaqueta los pesos en cuantizacion de 4 bits y anade kerneles optimizados para el hardware objetivo.

La relevancia de esta ficha radica en que se trata de un ejemplo atipico de distribucion: no es un checkpoint generico de Hugging Face, sino un artefacto de despliegue acoplado a un motor concreto y a una arquitectura de GPU concreta. El formato MLS4 combina cuantizacion a 4 bits con grupo de tamano 128, rotacion Hadamard aleatorizada y calibracion GPTQ, almacenado en un contenedor GGUF v3 con extension `.malleus`. El repositorio ocupa 124,6 GB y permanece fijado a gfx1151, por lo que no es portable a GPU de otro fabricante ni a generaciones anteriores de RDNA.

La conversion conserva la torre de vision del checkpoint original (333 tensores `model.visual.*` en bf16 sin cuantizar), por lo que el modelo sigue siendo de tipo image-text-to-text y admite imagenes a traves del endpoint compatible con OpenAI del motor. El objetivo declarado de Malleus es ejecutar un modelo de 123.000 millones de parametros en una APU con memoria unificada, manteniendo una sola copia de los pesos de expertos en formato de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp`, transformer hibrido con capas DeltaNet y atencion completa en patron `[lin, lin, lin, full] × 12` (48 capas), MoE con 512 expertos, hiperconexiones y MTP |
| Parametros totales | 123.300 millones en expertos + 51.200 millones en la tabla n-gram + ~5.000 millones en el resto (~179.500 millones en total) |
| Parametros activos | ~6.000 millones por token |
| Longitud de contexto | 262.144 tokens (valor configurado en el ejemplo de despliegue con `--ctx 262144`) |
| Tipos de cuantizacion | MLS4 (4 bits, grupo 128, rotacion Hadamard aleatorizada, calibracion GPTQ) para expertos enrutados y compartidos; MLS8 para tensores no-expertos en prefill, proyecciones PLE y `lm_head`; bf16 sin cuantizar para la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Community License 1.0 del modelo original; el motor Malleus es Apache-2.0) |
| Formato de pesos | `.malleus` (contenedor GGUF v3) |

Especificaciones adicionales de la arquitectura:

| Componente | Valor |
|---|---|
| Dimension oculta / vocabulario | 2560 / 248.320 (`tie_word_embeddings: false`) |
| DeltaNet | 16 cabezas QK, 48 cabezas V, dimension 128, convolucion 4, puerta sigmoide |
| Atencion | 24 cabezas Q, 2 cabezas KV, `head_dim` 256, RoPE parcial 64, M-RoPE `[11, 11, 10]` |
| Indexer QSA (capas full) | 4 cabezas Q + 1 cabeza K de 128, bloques de 4 tokens, presupuesto de 2048 tokens (512 bloques) |
| MoE | 512 expertos, top-10, intermedio 640; 1 experto compartido (640) con puerta sigmoide |
| Hiperconexiones | 4 flujos de H, rango 320 |
| PLE | capa 1: 2- y 3-gram, 8 cabezas por orden, 16 × 160 = 2560 dimensiones |
| MTP | 1 capa (atencion + indexer + MoE + hiperconexiones) |
| Torre de vision | 333 tensores `model.visual.*` en bf16 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `qwen4_exp`, un transformer hibrido de 48 capas con un patron de tres capas DeltaNet (atencion lineal basada en estado recurrente) por cada capa de atencion completa, repetido doce veces. Las capas lineales usan DeltaNet con 16 cabezas QK, 48 cabezas V, dimension 128, convolucion de tamano 4 y una puerta de salida sigmoide. Las capas full utilizan atencion con 24 cabezas Q y 2 cabezas KV, `head_dim` de 256, RoPE parcial de 64 dimensiones y M-RoPE con reparto `[11, 11, 10]`. Sobre las capas full actua un indexer QSA con presupuesto de 2048 tokens en bloques de 4, que habilita atencion dispersa sobre el contexto largo.

La capa MoE contiene 512 expertos enrutados con top-10, dimension intermedia 640, y un experto compartido de 640 con puerta sigmoide. Las hiperconexiones usan 4 flujos de H con rango 320. El componente PLE (parameter lookup embeddings, implementado en la capa 1) maneja 2- y 3-gram con 8 cabezas por orden y 16 × 160 = 2560 dimensiones, alimentado por una tabla n-gram de 51.200 millones de parametros que en el despliegue de Malleus permanece en disco: 52,5 GB que nunca se cargan en GPU, leyendo 16 filas de 164 bytes por token desde el fichero mediante page cache y dequantizando en el host. El modelo incluye ademas una capa MTP (con atencion, indexer, MoE e hiperconexiones) para decodificacion especulativa.

Respecto al entrenamiento, la model card de esta conversion no aporta el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO sobre el modelo base. Lo que si se documenta es el proceso de conversion y calibracion: los pesos se cuantizan a MLS4 con grupo 128, rotacion Hadamard aleatorizada y calibracion GPTQ en el espacio rotado, mientras los tensores no-expertos conservan una copia MLS8 para prefill, y PLE y `lm_head` se mantienen en MLS8 por calidad. Las hiperconexiones se cuantizan a 4 bits GPTQ con un resultado declarado de +7,3 % en decode serial (36,15 frente a 33,68 tok/s) y calidad golden ligeramente superior, en produccion desde el 9 de noviembre de 2026.

## Capacidades

- Generacion de texto en el pipeline `image-text-to-text`: el modelo acepta mensajes de chat y devuelve texto.
- Entrada de imagenes: la torre de vision del checkpoint esta presente en 333 tensores bf16 sin cuantizar, de modo que el endpoint admite imagenes como URL `data:` y las procesa con la propia torre del modelo.
- Razonamiento de multiples pasos: la arquitectura incluye 48 capas con decodificacion especulativa mediante el cabezal MTP y un indexer de atencion dispersa de 2048 tokens, pensado para contextos largos.
- Codigo y matematicas: no hay datos especificos en la informacion disponible sobre competencias de codigo o matematicas.
- Llamada a herramientas: el endpoint de Malleus es compatible con OpenAI (`/v1/chat/completions`), pero la model card no detalla soporte explicito de tool calling o function calling.
- Idiomas: no disponibles en esta ficha; el autor no publica la lista de idiomas soportados.
- Capacidad especial de recuperacion de n-gramas: la PLE con tabla n-gram de 51.200 millones de parametros actua como memoria lexical de 2- y 3-gramas consultada por token desde disco.
- Decodificacion especulativa exacta: el motor verifica los borradores de la capa MTP con una prueba de exactitud (`malleus spec-exact`), de modo que el texto a temperatura 0 es identico con y sin borradores.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de contexto configurable de hasta 262.144 tokens y un indexer disperso de 2048 tokens, el modelo puede sostener conversaciones multi-turno muy largas o incluir historicos extensos de tickets sin truncar; el coste por token activo es bajo gracias a los ~6.000 millones de parametros activos del MoE.
- Asistentes multimodales sobre documentos: al conservar la torre de vision, se puede construir un asistente que reciba capturas, diagramas o microfotografias y responda texto, siempre que se acepte el coste de cientos de tensores en bf16 extraidos del checkpoint.
- Extraccion de campos y resumen sobre lotes largos: la combinacion de DeltaNet (coste lineal en contexto) y capas full con QSA permite procesar documentos de decenas de miles de tokens con un presupuesto de atencion acotado, adecuado para clasificacion y extraccion por lotes.
- Prototipado de modelos grandes en memoria unificada: el caso principal de este repositorio es ejecutar un modelo de 123.000 millones de parametros de expertos en una APU Strix Halo (gfx1151) con ~71 GB vivos, sin depender de una GPU de datacenter.
- Inferencia local compatible con OpenAI: el motor expone `/v1/chat/completions`, `/v1/models` y `/health` en el puerto 8090, por lo que se puede conectar cualquier cliente que hable el protocolo de OpenAI sin adaptadores intermedios.
- Evaluacion y regresion de calidad cuantizada: los blobs de referencia golden estan publicados en `duckpage/malleus-golden`, lo que permite repetir en local la comparacion frente a bf16 (top-1 del ultimo token, argmax por posicion, KL) y validar cambios de motor o de cuantizacion.
- Generacion con latencia controlada: con decodificacion especulativa activada se alcanzan ~58 tok/s en modo greedy dentro del servicio (frente a ~36 tok/s en serial), una cifra util para tareas interactivas donde se requiera reproducibilidad a temperatura 0.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks academicos. Los unicos datos numericos de rendimiento son de motor y calidad frente a bf16:

| Metrica | Valor | Contexto |
|---|---|---|
| Decode serial | 36,15 tok/s | Con hiperconexiones en 4 bits GPTQ |
| Decode serial | 33,68 tok/s | Version previa a cuantizar hiperconexiones |
| Decode en servicio (greedy) | ~58 tok/s | Con cabezal MTP proponiendo borradores |
| Techo teorico sin MTP | ~56 tok/s | A 231 GB/s y ~4,09 GB de pesos + estado DeltaNet por token |
| Mejora por hiperconexiones a 4 bits | +7,3 % | Decode serial |
| Peso vivo en dispositivo | ~71 GB | De los cuales ~64 GB son expertos en MLS4 |
| Tabla n-gram en disco | 52,5 GB | Nunca en GPU |
| Precision de la decodificacion especulativa | Texto identico a T=0 con y sin borradores | Comprobado con `malleus spec-exact` |
| Tiempo de construccion de referencia bf16 por capas | ~48 capas en ~3 min | En gfx1151 con `scripts/ref_layerwise.py` |

Calidad: se evalua contra la referencia bf16 con `malleus golden` usando top-1 del ultimo token, argmax por posicion y divergencia KL, pero los valores concretos de esas metricas no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~71 GB de pesos vivos en el dispositivo (unos 64 GB en expertos MLS4), mas los 52,5 GB de la tabla n-gram que permanecen en disco y nunca se cargan en memoria de GPU.
- GPU recomendadas: exclusivamente dispositivos AMD RDNA 3.5 con `gfx1151` (Strix Halo). El autor indica explicitamente que el fichero no esta construido para `gfx1150`. No hay soporte declarado para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no en el sentido habitual; el binario esta pensado para APUs con memoria unificada de gran capacidad. No se documenta compatibilidad con GPU de consumo discretas.
- Opciones de despliegue: motor Malleus con imagen de contenedor Podman (`deploy/Containerfile`, objetivo `runtime`) y comando `malleus serve --model ... --ctx 262144`. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato. La variable `MALLEUS_CTX` dimensiona el estado KV y de DeltaNet, y el motor hace un chequeo previo que se niega a arrancar si el modelo y la sesion no caben.
- Latencia y throughput: ~58 tok/s en modo greedy con MTP dentro del servicio, ~36 tok/s sin MTP; el techo teorico a 231 GB/s de ancho de banda de memoria es de ~56 tok/s sin especulacion.
- Descarga: el repositorio ocupa 124,6 GB; la model card sugiere `hf download duckpage/qwen38-flash-next-malleus` para obtener el fichero.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo en la informacion proporcionada, por lo que la comparativa se limita a especificaciones estructurales. Los unicos datos disponibles son los del modelo base del que deriva.

| Modelo | Parametros | Contexto | Licencia | Formato y motor | Disponibilidad |
|---|---|---|---|---|---|
| duckpage/qwen38-flash-next-mls4 (esta ficha) | 123,3 B en expertos + 51,2 B n-gram + ~5 B resto; ~6 B activos por token | 262.144 tokens | other (Qwen Community License 1.0) | `.malleus` (GGUF v3), motor Malleus gfx1151 | Repositorio de 124,6 GB; 0 descargas y 0 likes publicados |
| Qwen/Qwen3.8-Flash-Next | Los mismos (modelo base) | no disponible en esta informacion | Qwen Community License 1.0 | bf16, ~336 GB | Modelo base en Hugging Face |
| duckpage/qwen38-flash-next-malleus | Mismos que el base, formato MLS4 generico | no disponible | other | MLS4 para Malleus | Repositorio referenciado en los comandos de descarga |

No se dispone de informacion sobre modelos alternativos de la misma categoria que permitan comparar rendimiento o contexto.

## Limitaciones y advertencias

- Acoplamiento al hardware: el repositorio es `gfx1151`-only. No esta construido para `gfx1150` ni, segun la informacion disponible, para otras arquitecturas; su uso fuera de Strix Halo no esta soportado.
- Acoplamiento al motor: el formato `.malleus` solo lo interpreta el motor Malleus. Requiere compilar o descargar la imagen de Podman del repositorio `duckpage/malleus`.
- Un modelo de 123.300 millones de parametros de expertos y 51.200 millones de tabla n-gram no es ejecutable con flujos estandar de Hugging Face (`transformers`); el checkpoint distribuido aqui no sirve para sumas directas en llama.cpp o vLLM.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre analisis de sesgo de la conversion.
- Alucinacion: al ser una cuantizacion a 4 bits calibrada con GPTQ, el comportamiento frente a alucinacion debe validarse con el golden set publicado; no se proporcionan metricas de fidelidad mas alla de top-1 y KL.
- Idiomas: el autor no publica la lista de idiomas soportados; no se puede asumir cobertura multilingue sin comprobacion propia.
- Licencia: la licencia del original (Qwen Community License 1.0) se aplica a los pesos convertidos, con las obligaciones que impone para uso comercial. La licencia del motor es Apache-2.0 y es independiente de la de los pesos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; la unica validacion publisheda es la del autor contra su referencia golden.
- La tabla n-gram de 52,5 GB necesita permanecer accesible en disco para el funcionamiento normal; no es opcional y condiciona el espacio de almacenamiento.
- La comprobacion de exactitud de la decodificacion especulativa se declara solo para temperatura 0; no hay datos de equivalencia a temperatura mayor.
- No se detalla soporte de tool calling, agentes o capacidades de codigo/matematicas en la model card, por lo que no deben asumirse en produccion sin probar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/duckpage/qwen38-flash-next-mls4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Malleus (GitHub): https://github.com/duckpage/malleus
- Documentacion de modelos y cifras: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Dockerfile/Containerfile del motor: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
- Dataset de referencia golden: https://huggingface.co/datasets/duckpage/malleus-golden
- Repositorio de conversion MLS4 (referenciado en los comandos): https://huggingface.co/duckpage/qwen38-flash-next-malleus
