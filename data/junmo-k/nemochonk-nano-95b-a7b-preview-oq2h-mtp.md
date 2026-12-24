# junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp es una cuantizacion de 2 bits de la familia oQh (trellis v2) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario junmo-k. Se distribuye en formato MLX safetensors y esta pensada para ejecutarse en equipos Apple Silicon mediante el runtime oMLX con soporte de trellis v2. Mantiene el encoder de vision Pixtral y el proyector a precision de lanzamiento, y conserva la cabeza de borrador Lightning MTP (multi-token prediction) para decodificacion especulativa.

El checkpoint ocupa 38,64 GB repartidos en 39 ficheros de pesos y 2.008 tensores, lo que supone una reduccion notable frente a las variantes oQ4e (58,5 GB) y oQ3e (50,0 GB) de la misma familia. La nomenclatura 95B-A7B indica un modelo de mezcla de expertos con aproximadamente 95.000 millones de parametros totales y 7.000 millones activos, aunque el recuento exacto no esta verificado en la informacion disponible.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de ese tamano en un unico Mac Studio con memoria unificada de 256 GB, con velocidades medidas de 141 tok/s en decodificacion y 5.180 tok/s de prefill en contextos de 29,5k tokens, manteniendo una perplejidad solo un 0,73 % superior a la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) con encoder de vision Pixtral y cabeza MTP Lightning; configuracion `mistral_large5` |
| Parametros totales | 95B segun nomenclatura del modelo base (recuento sin verificar) |
| Parametros activos | 7B segun nomenclatura del modelo base (recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh trellis v2 (`omlx_oqh`, 255 tensores: `50×t2p5` y `6×t3` en expertos MoE enrutados; `199×t6` en atencion, MLP denso y otras proyecciones) mas cuantizacion afin MLX por tensor; encoder y proyector de vision a precision de lanzamiento |
| Idiomas soportados | No disponible (las evaluaciones del autor incluyen ingles, coreano y chino) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other` en Hugging Face) |
| Formato de pesos | MLX safetensors (39 ficheros, 2.008 tensores) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `mistral_large5` de Mistral AI con diseno MoE disperso: los expertos enrutados del bloque `switch_mlp` (proyecciones gate_up y down) concentran la cuantizacion mas agresiva, con 50 tensores a `t2p5` y 6 a `t3`, mientras que atencion, MLP denso y el resto de proyecciones usan `t6`. El perceptron de vision Pixtral y su proyector se conservan a precision original y son identicos bit a bit a los tensores de vision de `mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp`.

La cuantizacion se genero con oMLX (`quantize_oq_streaming`, nivel 2) usando una imatrix derivada de los pesos de lanzamiento, y los expertos se codificaron con un constructor por unidades comprobado bit a bit contra el escritor estandar de oMLX en 92 unidades antes de la ejecucion completa. No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento como RLHF o DPO. La cabeza MTP Lightning se mantiene para decodificacion especulativa: en las medidas del autor alcanza un 61 % de tasa de aceptacion.

## Capacidades

- Generacion de texto conversacional multimodal: entrada de imagen y texto con salida de texto (`image-text-to-text`).
- Comprension de imagenes mediante el encoder Pixtral, verificado con una imagen sintetica con formas geometricas y texto ("NEMO 4217" descrito correctamente).
- Codigo y llamadas a herramientas: el autor reporta tareas de codigo y tool calls superadas en su comprobacion privada.
- Razonamiento en varios pasos y escritura multilingue (coreano e ingles en las pruebas del autor).
- Decodificacion especulativa via cabeza MTP Lightning, con un 61 % de tasa de aceptacion.
- Compatibilidad con el runtime oMLX 0.8.7 o posterior (commit `546a43c1` o mas reciente si se compila de main).

## Casos de uso

- Asistencia conversacional multimodal en equipo local: un Mac Studio con 256 GB puede cargar el checkpoint completo y atender conversaciones con imagenes sin depender de la nube, gracias a los 38,6 GB que ocupa el modelo y al soporte de entrada de imagen y texto.
- Analisis y extraccion de informacion de documentos escaneados: el encoder Pixtral a precision completa permite transcribir y describir contenido visual, como demuestra la tarea sintetica del autor.
- Generacion de codigo en pipelines locales: las pruebas del autor incluyen tareas de programacion, y el modo conversacional con tool calling facilita integrarlo en herramientas de desarrollo sin enviar codigo a terceros.
- Trabajos de escritura en coreano o ingles: el autor evalua tareas de redaccion en coreano, por lo que es adecuado para generacion de contenido en esos idiomas.
- Servidores de inferencia de un solo nodo con contexto largo: el prefill de 5.180 tok/s en 29,5k tokens permite procesar prompts extensos, util para resumen de documentos largos o analisis de repositorios.
- Despliegue en entornos con requisitos de privacidad o sin conectividad: al ejecutarse en local con oMLX, sirve para entornos aislados donde no se puede usar API externa.

## Benchmarks y rendimiento

| Checkpoint | Tamano | NLL medio | Diferencia vs oQ4e |
|---|---:|---:|---:|
| oQ4e-mtp (mlx-community) | 58,5 GB | 1,9689 | linea base |
| oQ3e-mtp (mlx-community) | 50,0 GB | 1,9820 | +0,61 % [+0,50, +0,73] |
| **oQ2h-mtp (este repo)** | 38,6 GB | 1,9836 | +0,73 % [+0,62, +0,85] |
| oQ2e-mtp | 38,7 GB | 2,0571 | +4,36 % [+4,03, +4,70] |

Medidas de inferencia en un unico Mac Studio (M5 Ultra, 256 GB), oMLX `546a43c1`, MTP activado, muestreo recomendado (temperatura 1.0, top_p 1.0, min_p 0.005):

| Metrica | oQ2h (este repo) | oQ2e-mtp |
|---|---:|---:|
| Decodificacion, mediana de 12 ejecuciones (p25–p75) | 141 tok/s (118–156) | 129 tok/s (118–153) |
| Aceptacion MTP | 61 % | 63 % |
| Prefill, 29,5k tokens, mediana de 3 | 5.180 tok/s | 5.270 tok/s |

La perplejidad (NLL medio) se midio sobre 476 ventanas retenidas de 320 tokens en ingles, coreano, chino, codigo, razonamiento, chat, tool calls y notas privadas, con intervalos bootstrap pareados al 95 %. Frente a oQ3e, este checkpoint queda en +0,13 % [+0,02, +0,24]. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que su comprobacion privada de 13 tareas paso 26/26 con una mediana de 332 tokens de finalizacion, pero advierte de que la muestra es pequena y no constituye un benchmark.

## Requisitos de hardware

- VRAM/memoria unificada: 38,64 GB de pesos mas la memoria de contexto y de ejecucion; se probo en un Mac Studio con 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con MLX; el unico entorno validado en la informacion disponible es un Mac Studio M5 Ultra de 256 GB.
- Compatibilidad con GPU de consumo: no disponible para GPUs NVIDIA o AMD, ya que el checkpoint es MLX y el runtime oMLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX (version 0.8.7 o posterior; si se compila de main, commit `546a43c1` o posterior). No se menciona compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Latencia y rendimiento: 141 tok/s de decodificacion (mediana de 12 ejecuciones) y 5.180 tok/s de prefill con 29,5k tokens en estado estable; la primera peticion larga en un proceso nuevo baja a 3.100–3.600 tok/s de prefill. La decodificacion con MTP varia ampliamente segun el texto generado, y diferencias inferiores al 5 % entre checkpoints estan dentro del ruido.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (NLL) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp (este repo) | 38,6 GB | No disponible | 1,9836 (+0,73 % vs oQ4e) | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 50,0 GB | No disponible | 1,9820 (+0,61 % vs oQ4e) | Mistral 5 Ecosystem Open-Weight | mlx-community, MLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 58,5 GB | No disponible | 1,9689 (linea base) | Mistral 5 Ecosystem Open-Weight | mlx-community, MLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 38,7 GB | No disponible | 2,0571 (+4,36 % vs oQ4e) | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX |

## Limitaciones y advertencias

- Es una cuantizacion de 2 bits: la perdida de precision frente a oQ4e es medible (+0,73 % de NLL medio), mayor que la de oQ3e (+0,61 %) pese a ocupar 11,4 GB menos.
- Requiere oMLX con soporte de trellis v2; no hay evidencia de que funcione con otras herramientas de inferencia o en GPUs no Apple.
- Las pruebas del autor se limitan a un Mac Studio M5 Ultra con una peticion cada vez; el rendimiento bajo carga concurrente no esta documentado.
- La decodificacion con MTP depende del texto generado, por lo que las cifras de velocidad varian mucho entre ejecuciones.
- La comprobacion funcional de 13 tareas y 26 ejecuciones es demasiado pequena para extraer conclusiones de fiabilidad; no sustituye a un benchmark.
- Los idiomas soportados oficialmente no estan documentados; las pruebas solo cubren ingles, coreano y chino.
- La longitud de contexto no se indica en la informacion disponible; la medicion de prefill a 29,5k tokens no implica un limite maximo de contexto.
- La licencia Mistral 5 Ecosystem Open-Weight puede imponer restricciones de uso comercial; se recomienda revisar el fichero LICENSE.md del repositorio.
- No se han documentado sesgos del modelo ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ3e de referencia: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Licencia en el repositorio: https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp/blob/main/LICENSE.md
