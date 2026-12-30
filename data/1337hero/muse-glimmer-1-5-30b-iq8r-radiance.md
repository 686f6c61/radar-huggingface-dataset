# 1337Hero/muse-glimmer-1.5-30b-iq8r-radiance

## Resumen

Muse Glimmer 1.5 30B IQ8R Radiance es una cuantizacion en formato propietario `.rad` del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, empaquetada junto al drafter DFlash2 (`Muse-Glimmer-1.5-30B-assistant`) en un unico contenedor para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. El autor de la cuantizacion es 1337Hero, y el artefacto se distribuye bajo licencia Apache 2.0.

El modelo base combina un tronco denso de 29,6B parametros con un codificador visual ViT-G/14 de unos 1,8B, y admite entrada de texto, imagen y video con una ventana de contexto de 1.048.576 tokens. La cuantizacion aplica int8 con rotacion Hadamard (`fwht128`) a las lineas del tronco y del drafter, sin datos de calibracion, reduciendo el checkpoint BF16 a un fichero de 34,04 GiB (36.547.170.304 bytes).

Su relevancia hoy es acotada pero concreta: es uno de los primeros empaquetados publicados que integra decodificacion especulativa de bloque con cuantizacion rotada int8 para el stack ROCm en hardware RDNA4, un nicho donde la oferta de motores y formatos sigue siendo escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (39 capas sliding-window de 2048 + 13 capas full-attention NoPE), 52 capas totales, GQA 32 Q / 2 KV, head_dim 128, SwiGLU 19.968, vocabulario 202.048; encoder visual ViT-G/14 windowed (50 capas, ancho 1536, patch 14, merge 2) |
| Parametros totales | 29,6B densos + ~1,8B de vision; drafter DFlash2 de 5 capas (hidden 6656) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ8R int8 rotado con Hadamard (fwht128) en lineas de atencion y MLP del tronco y en lineas del drafter; `output.weight` int8 plano; draft head en u2 (escala f16 + cero u8 por 128); embeddings, torre visual, proyector, tablas selectoras del drafter, convoluciones y normas sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor radiance), 34,04 GiB, 1.261 tensores (397 cuantizados, 864 en precision original) |

## Arquitectura y entrenamiento

El tronco sigue un diseno de atencion hibrida: 52 capas, de las cuales 39 usan ventana deslizante de 2048 tokens y 13 usan atencion completa sin codificacion posicional rotatoria (NoPE). Emplea GQA con 32 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, FFN SwiGLU con intermedio de 19.968 y vocabulario de 202.048 tokens. La rama multimodal la aporta un ViT-G/14 con ventana, 50 capas y anchura 1536, que se mantiene en BF16 junto con su proyector y las entradas de video.

La cuantizacion se genero desde el release BF16 con la receta `museglimmer-1.5-30b-iq8r.recipe` de radiance 2.14.0: cada bloque de 128 columnas se rota mediante transformada de Walsh-Hadamard antes del redondeo a int8, con busqueda de escala por fila y un clamp de simetria IPA. El error relativo Frobenius declarado para las lineas del tronco es de aproximadamente 7e-3 por tensor. El drafter DFlash2DraftModel propone 15 tokens por pasada de bloque y toma senales de las capas 1, 13, 25, 37 y 49 del modelo objetivo. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo `low`, `medium`, `high` y `xhigh`; la plantilla siempre activa el modo de pensamiento y devuelve el razonamiento por separado del contenido.
- Entrada multimodal de texto, imagen y video (el video no fue verificado en las pruebas del autor).
- Tool calling declarado en la model card, aunque no se midio ni verifico en las pruebas.
- Capacidad multilingue: no disponible.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con un unico nivel de profundidad servible (15 tokens por bloque).
- Instrucciones de codigo: el unico smoke test de decodificacion publicado usa una respuesta de codigo de 316 tokens.

## Casos de uso

- Descripcion automatica de capturas y paneles de monitorizacion: el autor verifico con exito una descripcion de una captura de un dashboard de Grafana, por lo que encaja en pipelines de documentacion de interfaces y auditoria visual.
- Asistencia a desarrolladores sobre codigo: el modelo genera respuestas de codigo y admite thinking separado, util para integrarlo en extensiones de IDE que muestran el razonamiento aparte del resultado.
- Procesamiento de documentos imagen-texto: la torre ViT admite imagen de entrada y el contexto de 1M tokens permite encadenar multiples paginas en una sola sesion, aunque la recuperacion en contexto largo no fue medida.
- Investigacion de cuantizacion en ROCm: sirve como referencia reproducible de un grid IQ8R con rotacion Hadamard y decodificacion especulativa DFlash2 sobre GPUs RDNA4.
- Servicios de chat multimodal de larga duracion: la configuracion de ejemplo soporta 4 sesiones simultaneas de longitud maxima en 2 tarjetas de 32 GiB con KV en int8.
- Evaluacion comparativa de motores de inferencia: al estar empaquetado para radiance 2.14.0 con `radiance.yaml` incluido, permite medir latencia y aceptacion del drafter frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no midio suites de benchmark, divergencia KL frente al modelo BF16, tool calling, video ni recuperacion en contexto largo.

De las pruebas de humo propias solo se reporta lo siguiente:

| Metrica | Valor |
|---|---|
| Hardware de prueba | 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GiB), `tp: 2` |
| Tiempo de carga | 13,2 s |
| Memoria en carga | 28,53 GiB por tarjeta |
| Cache KV | 13,41 GiB por tarjeta en int8 = 4.214.144 tokens (4 sesiones de 1M) |
| Decode | 270 tok/s en respuesta de codigo de 316 tokens (33 tokens de razonamiento, 1,17 s, temperatura 0) |
| Aceptacion del drafter | 44 % de tokens aceptados en las peticiones de humo |
| Torre visual | 3,58 GiB por rango en memoria de host fijada |
| Error de cuantizacion | ~7e-3 relativo Frobenius por tensor en lineas del tronco |

## Requisitos de hardware

- VRAM: 28,53 GiB por tarjeta con la configuracion probada (`tp: 2`, KV en int8); para 1M de contexto se reservan 13,41 GiB por tarjeta de cache KV.
- GPUs recomendadas: dos AMD Radeon AI PRO R9700 de 32 GiB (unico hardware verificado, arquitectura RDNA4, `gfx1201`).
- Compatibilidad con GPUs de consumo: no disponible; el artefacto esta orientado a RDNA4 y no hay registro de pruebas en tarjetas de consumo.
- Despliegue: exclusivamente radiance 2.14.0, en imagen Docker `stilldeadcode/radiance:2.14.0`, con dispositivos `/dev/kfd` y `/dev/dri`, seccomp desactivado y `ROCR_VISIBLE_DEVICES=0,1`.
- Opciones NO disponibles en este formato: llama.cpp, vLLM, Ollama o TGI; el contenedor `.rad` no es interoperable con esos motores.
- Ajustes clave: `max-num-seqs: 4`, `max-model-len: 1048576`, `kv-cache-dtype: i8`, `vision-tower-placement: ram`, `max-num-batched-tokens: 2048`, `num-speculative-tokens: 15` (unico nivel soportado), `draft-window: adaptive`.
- Latencia y throughput: 270 tok/s en decodificacion en el smoke test descrito; no hay datos de prefill ni de latencia con imagenes o video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16 original) | 29,6B + 1,8B vision | 1.048.576 | Sin benchmarks publicados | Apache 2.0 | Hugging Face, ungated |
| Muse-Glimmer-1.5-30B-assistant (drafter) | 5 capas, hidden 6656 | no disponible | Aceptacion del 44 % junto al modelo | Apache 2.0 | Hugging Face, ungated |
| 1337Hero/muse-glimmer-1.5-30b-iq8r-radiance (esta ficha) | 29,6B + 1,8B vision | 1.048.576 | 270 tok/s decode en 2x R9700 | Apache 2.0 | Hugging Face, 0 descargas |

No hay datos disponibles sobre modelos comparables cuantizados para el mismo stack ROCm/RDNA4.

## Limitaciones y advertencias

- El parametro `max-num-seqs: 4` es un techo duro a 1M de contexto en 2 tarjetas de 32 GiB; con la configuracion y el hardware probados no se pueden atender mas de 4 sesiones de longitud maxima.
- La cuantizacion IQ8R es round-to-nearest con busqueda de escala, sin datos de calibracion; el error es pequeno pero no se midio divergencia KL frente al BF16, que es la referencia habitual de perdida de calidad.
- Tool calling, entrada de video, recuperacion en contexto largo y cualquier suite de benchmark quedan sin verificar; no deben asumirse en produccion sin pruebas previas.
- El modo de pensamiento siempre esta activo: la plantilla convierte "off" en el nivel minimo (`low`), que aun asi consume unos 100 tokens de razonamiento.
- El contenedor `.rad` solo funciona con radiance 2.14.0; versiones distintas del motor pueden no cargar el modelo, ya que la version fue la usada para convertir y validar el formato.
- La cuantizacion de `output.weight` usa bloques de 128 columnas con escala bf16, mientras el tronco usa bloques de 256; no es un esquema uniforme, lo que anade particularidad al despliegue.
- No hay informacion sobre sesgos, comportamiento multilingue real ni calidad en lenguas distintas del ingles, dado que los idiomas soportados figuran como no disponibles.
- El repo solo registra 0 descargas y 0 likes a la fecha de creacion, por lo que no existe validacion externa de la comunidad.
- Requiere hardware AMD RDNA4 con ROCm; no hay evidencia de funcionamiento en GPUs NVIDIA ni en GPUs AMD de generaciones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1337Hero/muse-glimmer-1.5-30b-iq8r-radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: stilldeadcode/radiance:2.14.0
- Paper y datos de benchmarks: no disponibles en la informacion proporcionada.
