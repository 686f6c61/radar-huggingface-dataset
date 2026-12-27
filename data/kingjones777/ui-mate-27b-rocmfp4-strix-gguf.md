# kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF

## Resumen

UI-Mate-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato ROCmFP4 (4 bits) del modelo tencent/UI-Mate-27B, un agente de interfaz gráfica (GUI agent) desarrollado por Tencent que recibe capturas de pantalla y devuelve la siguiente acción a ejecutar en forma de llamada a herramienta. La versión publicada por kingjones777 está optimizada específicamente para el chip AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S, gfx1151) bajo ROCm 7.2.4, y empaqueta en un único repositorio el modelo cuantizado, el proyector de visión en BF16 y un modelo borrador DFlash2 para decodificación especulativa.

El modelo base tiene 27B de parámetros nominales (los metadatos del Hub reportan 1.924.404.480 parámetros en los tensores del archivo GGUF) y la cuantización ocupa 14,09 GiB (15.127.582.592 bytes). Su relevancia radica en que demuestra un agente GUI viable a velocidad utilizable en hardware integrado de AMD: 30,3 tok/s en el arnés de agente GUI con el borrador especulativo frente a 13,9 tok/s sin él, con 17 de 17 llamadas a herramienta válidas y una perplejidad de 5,9876 en validación (n_ctx 4096, 5 fragmentos), inferior a la del Q4_K_M de bartowski (6,0938).

El repositorio se publica con licencia Apache 2.0, en formato GGUF para llama.cpp, y su caso de uso principal es la automatización de escritorio mediante bucle de agente multimodal con caché de prefijo activada entre turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas recurrentes; etiquetado como qwen3.5/qwen3.6 en los tags del autor |
| Parametros totales | 27B nominales (metadatos del Hub: 1.924.404.480 parametros en los tensores) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion del arranque de ejemplo: `--context 65536`); mediciones publicadas hasta 26.819 tokens de prompt |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso con una escala por 32 pesos; 4,5 bits/peso con dos escalas por 32 pesos), salida y embedding en Q6_K, capas recurrentes/normas/escalas en FP32; borrador DFlash2 en Q4_K/Q6_K; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento del modelo base en la informacion proporcionada: el repositorio solo documenta la cuantizacion. Por los metadatos se deduce una arquitectura transformer multimodal de tipo imagen-texto con capas recurrentes (los encabezados de precision distinguen "feed-forward, atención y capas recurrentes" frente a "capas recurrentes, normas y escalas en FP32"), lo que sugiere un diseno hibrido con componentes recurrentes, coherente con los tags qwen3.5/qwen3.6 asociados al autor. El modelo funciona como agente de GUI: la entrada es una captura de pantalla y la salida es una llamada a herramienta con la accion siguiente.

La innovacion practica del repositorio es la combinacion de cuantizacion ROCmFP4 especifica para AMD con decodificacion especulativa DFlash2 y caché de prompt entre turnos. En el arnés de agente GUI, el borrador especulativo mejora la decodificacion de 13,9 a 30,3 tok/s (2,18x) con un 42 % de tokens propuestos aceptados. El modelo se distribuye junto con un proyector de vision BF16 (931.146.368 bytes) y un borrador Qwen3.6-27B-DFlash2-JetBrains-Q4_K_M.gguf (1.143.006.848 bytes). El prompt processing medido es de 586,1 tok/s con 1.564 tokens de prompt, 570,1 tok/s con 13.382 y 547,3 tok/s con 26.819; la decodificacion es de 37,9 / 24,4 / 24,4 tok/s en esos mismos tamanos. Las cifras se tomaron el 7 de noviembre de 2026 con la build Super ROC fd85671, una peticion cada vez, caché fria y los parametros de muestreo de la configuracion del modelo (temperatura 1,0, top-p 0,95, top-k 20, modo thinking activado).

## Capacidades

- Generacion de acciones de interfaz grafica: analisis de capturas de pantalla y emision de llamadas a herramienta con la accion siguiente.
- Razonamiento multimodal (tipo de pipeline image-text-to-text) con soporte de vision mediante proyector BF16 separado.
- Llamada a herramienta y funcionamiento en modo obligatorio: 17 de 17 llamadas validas en el arnes de agente GUI y 7 de 7 en modo requerido.
- Bucle de agente multiturno con caché de prefijo de conversacion (`--prompt-lookup` en Super ROC).
- Modo thinking activable (`--think on`), citado en la model card mediante la etiqueta think.
- Decodificacion especulativa con modelo borrador DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio: un bucle de agente que captura la pantalla, pide la siguiente accion al modelo y la ejecuta sobre la aplicacion objetivo. La ventana de 65.536 tokens y la caché de prefijo permiten mantener el historial de pasos sin reprocesar toda la conversacion.
- Atencion al cliente asistida por escritorio: el modelo puede interpretar capturas del cliente y proponer la accion correctiva o el siguiente paso de navegacion como llamada a herramienta validable antes de ejecutarse.
- Pruebas de regresion de interfaz: generar secuencias de acciones a partir de capturas para validar flujos de aplicaciones, aprovechando el modo de llamada obligatoria (7 de 7 validas) para exigir salida estructurada.
- Servicio local de agente en hardware AMD: despliegue en una maquina con Ryzen AI Max+ 395 y 128 GB de memoria unificada mediante `superroc serve`, con peticiones de hasta 64 MiB para admitir el payload de la captura.
- Generacion de codigo asociada a la accion: el modelo documenta 27,3 tok/s generando codigo en el mismo hardware, util para emitir scripts de automatizacion derivados de la accion propuesta.
- Prototipado de agentes de vision en investigacion: el repositorio incluye modelo, proyector y borrador, lo que facilita reproducir las mediciones publicadas en un entorno controlado (perplejidad 5,9876, 17/17 llamadas validas).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Cuantizacion | ROCmFP4 (receta STRIX), cabeza de salida y embedding en Q6_K |
| Tamano del modelo | 14,09 GiB (15.127.582.592 bytes) |
| Hardware probado | AMD Ryzen AI Max+ 395 (Strix Halo), 128 GB unificados |
| GPU | Radeon 8060S, gfx1151 |
| Version de ROCm | 7.2.4 |
| Decodificacion en arnes de agente GUI | 30,3 tok/s con borrador; 13,9 tok/s sin borrador |
| Decodificacion con 1.564 / 13.382 / 26.819 tokens de prompt | 37,9 / 24,4 / 24,4 tok/s |
| Prefill con 1.564 / 13.382 / 26.819 tokens de prompt | 586,1 / 570,1 / 547,3 tok/s |
| Llamadas a herramienta, arnes de agente GUI | 17 de 17 validas |
| Llamadas a herramienta, modo requerido | 7 de 7 validas |
| Perplejidad (validacion, n_ctx 4096, 5 fragmentos) | 5,9876 (Q4_K_M de bartowski: 6,0938) |
| Tokens propuestos aceptados | 42 % (183 de 387 con prompt de 1K) |
| Caché de prompt | activada |

No se han publicado resultados de benchmarks classicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo del modelo ocupa 14,09 GiB; sumando proyector BF16 (0,87 GiB) y borrador (1,06 GiB) el conjunto ronda los 16 GiB.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada y Radeon 8060S (gfx1151), ROCm 7.2.4, con la build Super ROC fd85671.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas para esos chips.
- GPU con menos memoria que el modelo: puede mantener algunas capas en memoria del sistema a menor velocidad.
- Despliegue: servidor `superroc serve` con llama.cpp y backend ROCm; el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y rendimiento medidos: 30,3 tok/s en el arnes de agente GUI con borrador especulativo; prefill de 586,1 tok/s a 1.564 tokens de prompt y 547,3 tok/s a 26.819.
- Cabe en GPU de consumo con al menos 16 GB de memoria en el caso AMD; la cuantizacion ROCmFP4 es especifica de AMD, por lo que no se documenta su uso en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|
| UI-Mate-27B-ROCmFP4-STRIX-GGUF | 27B (1.924.404.480 en tensores) | 65.536 | 30,3 tok/s en agente GUI; perplejidad 5,9876 | apache-2.0 |
| UI-Mate-27B (tencent/UI-Mate-27B, base) | 27B | No disponible | No disponible | No disponible |
| Q4_K_M de bartowski (misma familia, segun la model card) | 27B | No disponible | Perplejidad 6,0938 | No disponible |

## Limitaciones y advertencias

- El modelo esta cuantizado a 4 bits (media de 4,5 bits/peso), lo que introduce perdida de precision frente al modelo base; no se publica comparativa de tareas frente al BF16 original.
- Las mediciones de rendimiento se tomaron con una sola peticion simultanea, caché fria y prompts fijos: el throughput con concurrencia no esta documentado.
- ROCmFP4 no es reconocido por Hugging Face, de modo que la etiqueta de tamano o precision del repositorio puede mostrar un valor distinto al real.
- Los tipos de tensor ROCmFP4 son especificos de AMD: no hay garantia de funcionamiento en GPU NVIDIA ni de soporte en implementaciones genericas de llama.cpp.
- En chips AMD distintos de gfx1151 el soporte es de vista previa y sin velocidades publicadas; con memoria insuficiente algunas capas pasan a memoria del sistema y la velocidad cae.
- El modo thinking esta activado por defecto en las mediciones y aumenta el consumo de tokens; desactivarlo cambia el comportamiento y no hay datos publicados al respecto.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion sobre el modelo base.
- Las acciones propuestas por el modelo deben validarse antes de ejecutarse en un sistema real: 17 de 17 llamadas fueron validas en las pruebas del autor, pero la validacion estructural no garantiza que la accion sea correcta.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base tencent/UI-Mate-27B y del borrador Qwen3.6-27B-DFlash2, no detalladas en la informacion disponible.

## Enlaces

- https://huggingface.co/kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF
- https://huggingface.co/tencent/UI-Mate-27B
- https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- https://github.com/kingjones30/superroc/issues/4
