# AlwaysFartin/Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly

## Resumen

Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly es un contenedor de cuantizacion en formato `.rad` (Radiance) del modelo Tencent Hy4.1-flash, un MoE multimodal (VLM) de 220 000 millones de parametros totales con aproximadamente 12 000 millones activos y una ventana de contexto de 262 144 tokens. Lo publica el usuario AlwaysFartin a partir del fine-tune abliterado de mazinb (`mazinb/Hy4.1-flash-Abliterated`), y su proposito es servir el modelo completo, texto y vision, en una unica GPU de consumo de 16 GiB de VRAM.

El checkpoint combina expertos enrutados cuantizados en u4 trellis y w4nl (reutilizados del `.rad` de wimmmm), tronco, atencion y expertos compartidos en i8 GPTQ, tablas engram en fp8_e4m3 e i8, y una torre de vision en bf16. El repositorio pesa 153,8 GiB, con un archivo principal `.rad` de 141,66 GiB y 43 649 tensores.

Es relevante porque demuestra que un MoE de 220 000 millones de parametros puede arrancar y servir con 23,7–24,2 tokens por segundo en una AMD RX 907 XT (gfx1201) con un pool de RAM de host de unos 105 GiB, algo habitualmente reservado a nodos con multiples GPU enterprise. Requiere Radiance ≥ 2.13 con el plugin de compatibilidad DFly y un parche propio para las constantes engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (VLM) con torre de vision; detalles internos no disponibles |
| Parametros totales | 220 000 millones (220 B) |
| Parametros activos | ~12 000 millones (~12 B) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | u4 trellis (expertos gate_up), w4nl (expertos down), i8 GPTQ sin calibrar (atencion, expertos compartidos, tronco), rtn fp8_e4m3 (tablas engram), i8 (LM head, embeddings, DFly drafter), bf16 (torre de vision) |
| Idiomas soportados | no disponibles |
| Licencia | tencent-hy-license (licencia "other" con enlace a la model card de Tencent) |
| Formato de pesos | Radiance `.rad` (contenedor `.rad`, 141,66 GiB, 43 649 tensores) |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos (MoE) con capacidad de vision, derivado de Tencent Hy4.1-flash: 220 B de parametros totales con ~12 B activos, ventana de 262 144 tokens y torre de vision (333 tensores `v.*`, 0,87 GiB en bf16). Incluye tablas engram de gran volumen (60,24 GiB en fp8_e4m3) que se colocan automaticamente en el nivel de disco al arrancar, y un drafter DFly presente en el contenedor.

El checkpoint no entrena de cero: parte del fine-tune abliterado de mazinb (`mazinb/Hy4.1-flash-Abliterated`, safetensors de 410 GiB) y de los planos de expertos ya cuantizados de `wimmmm/Hy4.1-flash-Radiance` (205 GiB), reutilizados mediante `rad-convert --reuse`. Solo la ruta de atencion (los 642 tensores que toca la edicion de mazinb, en `model.layers.*.{self_attn,hc_attn_layer}`, capas 0–42) se recuantiza desde la fuente editada, de modo que la superficie de "uncensoring" se limita a la atencion mientras los expertos proceden del donante original. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

Destaca el detalle tecnico del plugin: el `hyv4flash.so` estandar de Radiance 2.13 exige las formas originales del drafter DFly (cabeza de confianza `[1,3072]`), mientras el checkpoint de mazinb trae la cabeza post-edicion `[1,3200]` con los modulos de correccion desactivados. El repositorio incluye el plugin de compatibilidad DFly de wimmmm y un parche que permite leer las constantes engram desde variables de entorno `RADIANCE_ENGRAM_*` en tiempo de declaracion.

## Capacidades

- Generacion de texto y razonamiento en ventana de hasta 262 144 tokens.
- Vision: reconocimiento de hechos plantados 6/6 en pruebas del autor; el codificador no se reejecuta en turnos de seguimiento.
- Modo de razonamiento activado por defecto (etiquetas think): el campo `content` permanece vacio hasta la fase de respuesta.
- Comportamiento abliterado (sin rechazo por contenido sensible) limitado a la ruta de atencion editada.
- Plantilla de chat y procesador embebidos (`HYV4FlashProcessor`, plantilla de 17 234 bytes).
- Soporte de decodificacion especulativa DFly presente pero desactivado por defecto (tasa de aceptacion medida de 0,47).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atencion al cliente con contexto largo: la ventana de 262 144 tokens permite mantener conversaciones de multiples turnos con historial extenso y documentos de referencia sin truncar, y el checkpoint reanuda desde checkpoint cada 4096 tokens en trafico repetido (0,36 s hasta el primer token).
- Analisis de documentos e imagenes en una sola GPU: con la torre de vision activada (`mm-max-patches: 16384`), el modelo procesa imagenes junto con texto con un coste de decodificacion practicamente nulo (23,7–24,2 t/s con imagenes frente a 23,1 t/s solo texto).
- Investigacion sobre desalineacion y seguridad: al ser un modelo abliterado, sirve para estudios comparativos de comportamiento entre el modelo base y la variante sin rechazos.
- Despliegue economico de un VLM de gran escala: permite servir un MoE de 220 B en infraestructura de gama alta de consumo (16 GiB de VRAM mas 105 GiB de RAM de host) en lugar de nodos multi-GPU.
- Prototipado de agentes con codigo de checkpoint: `checkpoint-interval: 4096` hace viable el trafico repetido y de agentes reanudando desde checkpoint, con 0,36 s hasta el primer token.
- Evaluacion de cuantizacion MoE: el contenedor documenta la receta completa (u4 trellis, w4nl, i8 GPTQ, fp8 e4m3, rtn) y los scripts de reproduccion, util para estudiar el efecto de cada nivel de cuantizacion en un MoE de 220 B.
- Pruebas de inferencia multimodal en hardware AMD: es una referencia medida en gfx1201 (RX 907 XT) para validar el soporte de Radiance en GPUs Radeon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos por el autor son de infraestructura y velocidad, en RX 907 XT:

| Metrica | Valor |
|---|---|
| Decodificacion con imagenes | 23,7–24,2 t/s |
| Decodificacion solo texto | 23,1 t/s |
| Prefill en frio | 1,4–2,1k t/s |
| Primer token tras reanudar checkpoint | 0,36 s |
| Arranque | 30–50 s |
| VRAM pico en arranque | ~16,95 / 17,10 GiB |
| Memoria KV (ventana completa) | 2,19 GiB |
| Reconocimiento de hechos en imagen | 6/6 |
| Tasa de aceptacion DFly | 0,47 |

## Requisitos de hardware

- GPU: 16 GiB de VRAM; medido en AMD RX 907 XT (gfx1201). Se espera comportamiento similar en cualquier GPU de 16 GiB soportada por Radiance.
- RAM de host: el plano de expertos ocupa 73,5 GiB y no puede usar el nivel de archivo; probado con `host-pool-mib: 108544` y `host-headroom-mib: 2048` en una maquina de 124 GiB.
- Almacenamiento: NVMe necesario; las tablas engram (60,24 GiB) se transmiten desde el archivo del modelo y el arranque lee unos 65 GiB a ~4,5 GB/s.
- Motor: Radiance ≥ 2.13 con el plugin de compatibilidad DFly; la imagen estandar no carga el checkpoint. El plugin precompilado es `plugin/hyv4flash.so` (sha256 prefijo `ffce2d8037b8d538`).
- Despliegue: exclusivamente Radiance `.rad`; no disponible para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion medida: `num-speculative-tokens: 0`, `mm-max-patches: 16384`, `vision-tower-placement: ram` (890 MiB fijados en host), `max-num-batched-tokens: 2048`, `checkpoint-interval: 4096`.
- Latencia y throughput: ver tabla de benchmarks (23,7–24,2 t/s de decodificacion; 1,4–2,1k t/s de prefill en frio).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly | 220 B | ~12 B | 262 144 | `.rad` | tencent-hy-license | Hugging Face (675 descargas) |
| tencent/Hy4.1-flash (base) | 220 B | ~12 B | 262 144 (segun el autor) | no disponible | tencent-hy-license | Hugging Face |
| mazinb/Hy4.1-flash-Abliterated | 220 B | ~12 B | no disponible | safetensors (410 GiB) | no disponible | Hugging Face |
| wimmmm/Hy4.1-flash-Radiance | 220 B | ~12 B | no disponible | `.rad` (205 GiB) | no disponible | Hugging Face |

El checkpoint aqui descrito es la unica variante de la familia que, segun el autor, arranca en una GPU de 16 GiB: el `.rad` de wimmmm pesa 205 GiB y los safetensors de mazinb 410 GiB.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`: es necesario revisar los terminos en la model card de Tencent antes de cualquier uso comercial.
- Comportamiento abliterado: se han eliminado los rechazos por contenido sensible en la ruta de atencion; el modelo puede generar contenido inapropiado o danino sin filtros, lo que exige salvaguardas externas en produccion.
- Riesgo de alucinacion no medido: no hay benchmarks publicados que cuantifiquen la fidelidad del modelo.
- El modo de razonamiento esta activado por defecto y la plantilla de chat ignora `chat-template-kwargs: {enable_thinking: false}` a nivel de servidor; debe controlarse con `chat_template_kwargs` por peticion. Con el razonamiento activo, el campo `content` permanece vacio hasta la fase de respuesta.
- La decodificacion especulativa DFly empeora el rendimiento en esta configuracion (tasa de aceptacion 0,47): mantenerla desactivada.
- Requiere un parche de plugin para las constantes engram; la imagen estandar de Radiance no carga el checkpoint.
- El consumo de RAM de host (~105 GiB) impide el despliegue en equipos con menos de ~108 GiB; el motor rechaza el arranque (no degrada) si no puede fijar el pool.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- La reproducibilidad exige fuentes de 400+ GiB (donante de 205 GiB y safetensors de 410 GiB) y los hashes dejan de coincidir tras el paso de stripping, por lo que no pueden reverificarse.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento solo se conoce en velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlwaysFartin/Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Fuente abliterada: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Donante de expertos: https://huggingface.co/wimmmm/Hy4.1-flash-Radiance
- Radiance: https://huggingface.co/stilldeadcode/radiance
- Codigo fuente del plugin: https://codeberg.org/fixnum/radiance (commit `e2ec056ef5cc`)
