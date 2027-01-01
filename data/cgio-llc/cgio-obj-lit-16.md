# cgio-llc/CGIO-OBJ-LIT-16

## Resumen

CGIO-OBJ-LIT-16 es un estimador neuronal de normales de superficie diseÃ±ado por CGIO LLC para objetos de pixel art de 16Ã—16 pÃ­xeles. A partir de un sprite sombreado, predice normales de superficie en espacio de cÃ¡mara para que el pixel art plano reaccione a iluminaciÃ³n dinÃ¡mica con el volumen de una malla 3D. Es un modelo muy ligero: la versiÃ³n principal `v3` (`base=32`) tiene 910.947 parÃ¡metros y pesa 1,7 MB en FP16.

El modelo se distribuye con implementaciÃ³n en C11 sin dependencias y compilaciÃ³n a WASM, lo que permite ejecutarlo en CPU a unos 5,10 ms por sprite (196,1 sprites por segundo) en un solo hilo sobre Apple Silicon. Su relevancia actual radica en que resuelve un problema concreto de desarrollo de videojuegos â€”dar volumen iluminable a sprites 2Dâ€” con un coste computacional y de almacenamiento mÃ­nimo, y con pesos verificados frente a PyTorch FP16 con una diferencia angular media de 0,0060Â°.

La licencia es MIT. El repositorio de Hugging Face ocupa 0,0 GB y no declara pipeline ni idiomas, coherente con un modelo de visiÃ³n por pÃ­xeles sin componente lingÃ¼Ã­stico.

## Especificaciones tÃ©cnicas

| ParÃ¡metro | Valor |
|---|---|
| Arquitectura | `KilnRelightUNet16`, U-Net residual de 3 niveles (16Ã—16 â†’ 8Ã—8 â†’ 4Ã—4 â†’ 8Ã—8 â†’ 16Ã—16) con GroupNorm y SiLU |
| ParÃ¡metros totales | 910.947 |
| ParÃ¡metros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: entrada fija de 16Ã—16 pÃ­xeles, 6 canales |
| Tipos de cuantizaciÃ³n | FP16 y FP32 (no se documentan cuantizaciones de menor precisiÃ³n) |
| Idiomas soportados | no disponible (modelo de visiÃ³n, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.nn.cgio` (formato v2, FP16 y FP32) y `.safetensors` (FP16) |

## Arquitectura y entrenamiento

`KilnRelightUNet16` es una U-Net residual de tres niveles que reduce la resoluciÃ³n de 16Ã—16 a 8Ã—8 y luego a 4Ã—4, y la recupera hasta 16Ã—16. Usa GroupNorm y activaciones SiLU. La entrada tiene 6 canales: cinco cÃ³digos de sombreado one-hot (`0..4`) mÃ¡s un canal opcional de bloqueo; la salida son normales unitarias con `+Z` positivo. Incluye simetrÃ­a de espejo: los sprites iluminados desde arriba a la derecha se invierten horizontalmente antes de la inferencia y se invierte `-nx` en la salida (error mÃ¡ximo menor que 1e-5).

El entrenamiento de `v3` usa 47 mallas de utilerÃ­a de Blender 5.1.2 creadas desde cero (60.160 vistas de entrenamiento y 7.520 de validaciÃ³n), con cero sprites, mallas o pesos preentrenados externos. AdemÃ¡s, se muestrean al 25% por lote 19 familias procedurales de C11 (`src/cg_gen_props.c`) como regularizador geomÃ©trico. El programa es de 8.000 pasos con schedule coseno y una mezcla del 75% Blender limpio y 25% procedural. Los conjuntos de evaluaciÃ³n retenidos (`B_CONFIRM`, `SEALED_LEGACY` y `SEALED v2`) quedaron excluidos de todo modelado y entrenamiento.

## Capacidades

- EstimaciÃ³n de normales de superficie en espacio de cÃ¡mara para sprites de pixel art de 16Ã—16 pÃ­xeles.
- ReiluminaciÃ³n dinÃ¡mica de pixel art plano con volumen aparente de malla 3D.
- Entrada de 6 canales: cinco cÃ³digos one-hot de sombreado (`0..4`) y un canal opcional de bloqueo.
- Salida de normales unitarias con `+Z` positivo.
- SimetrÃ­a de espejo integrada para sprites iluminados desde arriba a la derecha.
- EjecuciÃ³n en CPU mediante C11 sin dependencias y despliegue en WASM.
- Inferencia de una sola pasada sobre entrada de tamaÃ±o fijo; no hay tool calling, agentes ni generaciÃ³n de texto.

## Casos de uso

- ReiluminaciÃ³n en tiempo real de sprites en un motor 2D: llamando al modelo por sprite (5,10 ms en un solo hilo de CPU), el motor puede recalcular normales al cambiar la direcciÃ³n de la luz sin tocar la GPU.
- Herramientas de autorÃ­a de pixel art: integraciÃ³n en un editor para previsualizar sombreado dinÃ¡mico sobre sprites planos existentes y corregir el resultado manualmente.
- Renderizado WASM en navegador: el modelo corre en el pÃ¡gina cliente con el mismo binario C11 compilado a WebAssembly, sin servidor de inferencia.
- GeneraciÃ³n de atlas de iluminaciÃ³n para juegos: preprocesado por lotes de todos los sprites a 196,1 sprites por segundo en un Ãºnico nÃºcleo permite reiluminar catÃ¡logos enteros en segundos.
- Prototipado de mecÃ¡nicas de luz en game jams: al pesar 1,7 MB en FP16 y no requerir runtime de deep learning, se puede incluir en el repositorio del juego y ejecutar en hardware modesto.
- ValidaciÃ³n de coherencia de normales en pipelines de assets: comparar la predicciÃ³n del modelo con el sombreado original para detectar sprites con cÃ³digos de sombreado mal pintados.

## Benchmarks y rendimiento

Resultados publicados por el autor. La mÃ©trica principal es `tier_err` (menor es mejor) sobre familias no vistas durante el entrenamiento; `Edge Recall` mide la recuperaciÃ³n de bordes con Ã¡ngulos de 45Â° o mÃ¡s y `Smooth Chatter` la inestabilidad del sombreado en superficies lisas.

| Release / hito | Mallas 3D limpias | 8 familias no vistas | `B_CONFIRM` (3 fam.) | `SEALED_LEGACY` (2 fam.) | Edge Recall | Smooth Chatter |
|---|---|---|---|---|---|---|
| `v2` distribuida (19 matemÃ¡ticas antiguas) | 0 | 0,5069 | 0,5288 | 0,4252 | 56,8% | 77,0 |
| Stage C1 (`Mix50`) | 12 | 0,4784 | 0,4965 | 0,3981 | 59,9% | 17,0 |
| Stage C2 (`Mix75`) | 24 | 0,4744 | 0,4830 | 0,4127 | 61,8% | 12,0 |
| Stage C3 (`Mix75`) | 35 | 0,4697 | 0,4745 | 0,4011 | 60,2% | 13,7 |
| `v3` distribuida (`Mix75`, 8k) | 47 | 0,4712 | 0,4775 | 0,3943 | 64,9% | 19,3 |

| Familia no vista | `v2` FP16 (`tier_err`) | `v3` 3 semillas (`tier_err`) | Cambio (`v2` â†’ `v3`) |
|---|---|---|---|
| `flared_bell` | 0,5302 | 0,4803 | -9,4% |
| `caged_lantern` | 0,5212 | 0,5002 | -4,0% |
| `goblet_chalice` | 0,5349 | 0,4519 | -15,5% |
| `capped_chest` | 0,4580 | 0,3815 | -16,7% |
| `sanctuary_statue` | 0,6111 | 0,5351 | -12,4% |

Paridad y velocidad reportadas:

| Prueba | Resultado |
|---|---|
| C11 FP16 frente a PyTorch FP16 (10 sprites de calle) | 0,0060Â° de diferencia angular media / 0,0343Â° mÃ¡xima |
| Paridad de pesos FP16 frente a FP32 | 0,0091Â° media / 0,0343Â° mÃ¡xima |
| Velocidad C11 en CPU de un solo hilo | 5,10 ms/sprite (196,1 sprites/s, benchmark de 250 iteraciones) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo cabe en memoria de CPU sin GPU (1,7 MB en FP16, 3,5 MB en FP32).
- GPU recomendadas: no disponible, no es un requisito del modelo. El autor solo documenta ejecuciÃ³n en CPU.
- Cabe en cualquier GPU consumer y tambiÃ©n en CPU: con menos de 2 MB de pesos FP16, no existe restricciÃ³n prÃ¡ctica de VRAM.
- Opciones de despliegue: implementaciÃ³n propia en C11 sin dependencias (ISO C11) y compilaciÃ³n a WASM. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 5,10 ms/sprite, 196,1 sprites/s en un solo hilo de CPU sobre Apple Silicon, con el runtime C11 en FP16.

## Comparativa con modelos similares

No se han publicado en la informaciÃ³n disponible comparativas frente a otros estimadores de normales para pixel art. El Ãºnico punto de referencia documentado por el autor es el baseline clÃ¡sico de cono (`cone0.75/1.0`), cuyos resultados completos estÃ¡n en `eval_report_v2.json`.

| Modelo | ParÃ¡metros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CGIO-OBJ-LIT-16 `v3` | 910.947 | 16Ã—16 pÃ­xeles, 6 canales | MIT | Hugging Face, C11 y WASM |
| CGIO-OBJ-LIT-16 `v2` (legado) | no disponible | 16Ã—16 pÃ­xeles | MIT | `weights/` del mismo repo |
| Baseline clÃ¡sico de cono (`cone0.75/1.0`) | no aplica (mÃ©todo matemÃ¡tico) | 16Ã—16 pÃ­xeles | no disponible | Reportado en `eval_report_v2.json` |

## Limitaciones y advertencias

- Dominio estrecho: el modelo solo procesa sprites de 16Ã—16 pÃ­xeles con el esquema de cinco cÃ³digos de sombreado (`0..4`); no acepta otras resoluciones ni imÃ¡genes naturales.
- La evaluaciÃ³n se limita a familias de objetos sintÃ©ticas generadas por el autor; no hay evidencia publicada de generalizaciÃ³n a sprites de producciÃ³n de terceros.
- El conjunto de evaluaciÃ³n y las mallas de entrenamiento son de creaciÃ³n propia (clean-room), por lo que las cifras de `tier_err` pueden no transferirse a estilos artÃ­sticos distintos.
- Los activos propietarios mostrados en la vista previa del Space estÃ¡n sujetos a su propia licencia; la licencia MIT cubre el modelo, no necesariamente esos activos.
- La versiÃ³n `v2` y sus pesos permanecen archivados por reproducibilidad; conviene fijar la versiÃ³n usada en producciÃ³n porque `v3` la sustituye como pesos principales.
- La documentaciÃ³n indica que el 100% clean-room (sin regularizador procedural) fue peor que `v3` en generalizaciÃ³n, lo que implica sensibilidad a la composiciÃ³n del entrenamiento.
- No hay datos publicados sobre sesgos, alucinaciÃ³n ni comportamiento con entradas fuera de distribuciÃ³n.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16
- Demo interactiva en Spaces: https://huggingface.co/spaces/cgio-llc/CGIO-OBJ-LIT-16
- Informe de evaluaciÃ³n `v3`: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16/blob/main/eval_report_v3.json
- Informe de evaluaciÃ³n `v2`: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16/blob/main/eval_report_v2.json
- Pesos `v3` FP16 en safetensors: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16/blob/main/weights/relight16_v3_fp16.safetensors
- Pesos `v3` FP16 para C11 y WASM: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16/blob/main/weights/relight16_v3_fp16.nn.cgio
- Pesos `v3` FP32 de referencia: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16/blob/main/weights/relight16_v3.nn.cgio
