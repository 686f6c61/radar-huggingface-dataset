# addiesam/Qwen3.5-2B_qvb8_2e-3_mobile

## Resumen

Qwen3.5-2B_qvb8_2e-3_mobile es un pack de inferencia on-device del modelo Qwen3.5-2B (2.000 millones de parametros, desarrollado por Qwen) comprimido mediante qvb8, un paradigma de compresion certificada creado por Addie Sam (Sam, Chi Ngai). El pack aplica una cota de error L-infinito de tau = 2e-3 por fila de pesos, codificando cada fila en una banda virtual y almacenando como escapes exactos los pesos cuya reconstruccion excederia dicha cota.

El archivo resultante (`qwen3.5-2b_2e-3.qvbm`) ocupa 1,25 GB (1.253.900.147 bytes), lo que corresponde a 5,18 bits por peso, es decir, un 32 % del tamano en bf16. Incluye la cabeza MTP y esta disenado exclusivamente para el motor qvb8 en Android, donde se ejecuta por CPU sin conexion: chat, servidor de API compatible con OpenAI y traduccion simultanea con ASR y TTS opcional. Su relevancia actual radica en que permite desplegar un LLM de 2B con ia enga certificada en telefonos de gama media, con un limite de error verificable en lugar de una cuantizacion heuristica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (pesos comprimidos con qvb8, formato `qvb8p`); no disponible mas detalle |
| Parametros totales | Modelo base Qwen3.5-2B: no disponible cifra exacta en la informacion; pack correspondiente a un modelo 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | qvb8 con cota certificada tau = 2e-3; filas a 4-8 bits segun necesidades, 5,18 bits por peso de media, escapes exactos |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.qvbm` (archivo unico memory-mapped, formato `qvb8p`, bit-packed) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B de Qwen, y este repositorio no reentrena los pesos: aplica una compresion sobre el checkpoint original en bf16. El proceso tiene dos fases. Primero, `qv_band pack_model` calibra cada tensor por filas en el tau indicado y lo certifica con restauracion fp16 y bf16; cada fila se codifica en una banda virtual con `min_s = row_min + tau`, `tau_s = 2 * tau`, `id = floor((w - row_min) / tau_s)`, y los pesos cuyo error de reconstruccion superaria tau se almacenan como escapes exactos. En este pack se conservan exactamente 237.818 escapes. Las filas que requieren mas de 8 bits se guardan completas.

Segundo, `tools/convert.py --pack --bits packed` empaqueta el pack certificado: un unico archivo `.qvbm`, mapeado en memoria, con cada fila bit-packed al ancho que necesitan sus codigos (4-8 bits) y desempaquetada al vuelo a int8 para el kernel `sdot` de ARM. Los escapes se guardan como pares (columna, delta) exactos y un byte alto para filas anchas. No hay recuantizacion en esta fase y cada fila se restaura de forma bit-identica al layout de un byte. El pack incluye la cabeza MTP (multi-token prediction) del modelo base. Este 2e-3 sustituye a un pack anterior (`qwen3.5-2b.qvbm`, aun en el historial del repositorio) que podia entrar en bucle al final de una respuesta; este se genero con la ruta oficial `pack_model` -> `convert --pack` y termina correctamente en la etiqueta de fin de turno de Qwen.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino, japones y coreano.
- Traduccion simultanea (listening-translation) en la app Android con ASR sin conexion y TTS opcional.
- Servidor de API compatible con OpenAI en la red local (`http://PHONE-IP:8080/v1`), para usar el telefono como backend de inferencia.
- Funcionamiento completamente offline en CPU del telefono.
- Cabeza MTP incluida en el pack (decodificacion especulativa, ajuste `spec = auto` en la app).
- El modelo base Qwen3.5-2B soporta razonamiento y codigo; la model card no detalla capacidades especificas de tool calling o agentes para este pack: no disponible.

## Casos de uso

- Traduccion simultanea de clases y conferencias: la app usa el pack con ASR, traduccion y TTS opcional sin conexion. Con unos 6 tok/s en un Snapdragon 4 Gen 1 y piezas de 20-30 tokens, cada pieza tarda 4-5 s, suficiente para clases y ponentes de ritmo pausado.
- Asistente de chat offline en el movil: el modelo corre en CPU sin red, util en escenarios sin cobertura o con requisitos de privacidad donde no conviene enviar datos a la nube.
- Backend de inferencia en red local: el API compatible con OpenAI permite que otros dispositivos o gadgets de la red usen el telefono como motor de inferencia, incluido como replica tras un router (ai_engine).
- Subtitulado de charlas y contenidos hablados: con el pack de 2B y tau = 2e-3 se obtiene el mismo tamano que el de 1e-3, 1,25 GB, con un limite de error mas laxo pero igual velocidad y menor tamano que el 1e-3 (1,50 GB).
- Despliegue en terminales ARM de escritorio: en un host GB10 (aarch64, 8 hilos, greedy) se miden aproximadamente 190 tok/s de prompt y 50-59 tok/s de decodificacion, por lo que el pack sirve para prototipado de inferencia qvb8 fuera del telefono.
- Evaluacion de compresion certificada: investigadores pueden comparar los packs 1e-3 y 2e-3 del mismo modelo base para analizar el compromiso entre tamano, velocidad (31 tok/s frente a 26 tok/s a 4 hilos en el host GB10) y cota de error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son de velocidad de inferencia:

| Escenario | Prompt | Decodificacion |
|---|---|---|
| Redmi Note 12 5G (Snapdragon 4 Gen 1), CPU pura | no disponible | ~6 tok/s (dato del autor, sin benchmark completo) |
| Host GB10 (aarch64, 8 hilos, greedy) | ~190 tok/s | 50-59 tok/s |
| Host GB10, 4 hilos (pack 2e-3) | no disponible | 31 tok/s (frente a 26 tok/s del pack 1e-3) |

## Requisitos de hardware

- Tamano en disco: 1,25 GB para el archivo `.qvbm` (1.253.900.147 bytes).
- VRAM: no aplica en el caso previsto; el pack se ejecuta en CPU via el kernel `sdot` de ARM.
- Telefono objetivo: Redmi Note 12 5G (Snapdragon 4 Gen 1) con unos 6 tok/s en decodificacion. Ajustes recomendados: hilos en automatico (nucleos rapidos), GPU desactivada, especulacion en auto.
- Host de referencia: GB10 (aarch64) a 8 hilos, 50-59 tok/s de decodificacion.
- Unica opcion de despliegue: la app qvb8 para Android, version 1.6.25 o posterior (las versiones anteriores no pueden leer este archivo). No carga en transformers, llama.cpp/GGUF ni SGLang.

## Comparativa con modelos similares

| Modelo/pack | Modelo base | Tamano de archivo | Cota tau | Bits por peso | Decodificacion (GB10, 4 hilos) | Licencia |
|---|---|---|---:|---:|---:|---|
| Qwen3.5-2B_qvb8_2e-3_mobile | Qwen3.5-2B | 1,25 GB | 2e-3 | 5,18 | 31 tok/s | Apache-2.0 |
| Qwen3.5-2B_qvb8_1e-3_mobile | Qwen3.5-2B | 1,50 GB | 1e-3 | no disponible | 26 tok/s | Apache-2.0 |
| Qwen3.5-0.8B_qvb8_1e-3_mobile | Qwen3.5-0.8B | no disponible | 1e-3 | no disponible | no disponible | Apache-2.0 |

El pack 1e-3 del mismo modelo ofrece una cota de error mas estricta a costa de mayor tamano y menor velocidad; el pack de 0.8B es el mas rapido y se recomienda para traduccion simultanea de programas de ritmo rapido. Fuera del ecosistema qvb8 no hay comparativa aplicable porque estos packs solo cargan en el motor qvb8: no disponible.

## Limitaciones y advertencias

- Bloqueo de ecosistema: el pack no carga en transformers, llama.cpp/GGUF ni SGLang; solo funciona con el motor qvb8, y requiere version 1.6.25 o posterior de la app Android.
- La cota tau = 2e-3 es mas laxa que la del pack 1e-3; la model card recomienda el 1e-3 para maxima calidad de traduccion.
- El rendimiento reportado en el telefono (unos 6 tok/s) es un dato del autor y no un benchmark completo.
- Idiomas limitados a en, zh, ja y ko; no se declara soporte de espanol.
- La versión anterior del pack 2e-3 podia entrar en bucle al final de la respuesta; este repositorio sustituye a aquel, pero conviene verificar la finalizacion en produccion.
- No se detallan riesgos de alucinacion, sesgos ni contexto maximo en la informacion disponible; al ser un modelo de 2 parametros, las limitaciones tipicas de tamano aplican, pero sin datos verificados: no disponible.
- Licencia Apache-2.0 tanto para el pack como para el modelo base Qwen3.5-2B; sin restricciones comerciales adicionales declaradas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_2e-3_mobile
- Pack 1e-3 alternativo: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_1e-3_mobile
- Pack 0.8B: https://huggingface.co/addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile
- Motor qvb8: https://github.com/addiesam/qvb8
- Papers (Zenodo): doi:10.5281/zenodo.23815007 y doi:10.5281/zenodo.23816044 (Sam, Chi Ngai, *Certified L-infinity-Bounded Compression for AI Models* I y II)
