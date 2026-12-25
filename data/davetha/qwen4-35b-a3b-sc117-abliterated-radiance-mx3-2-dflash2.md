# davetha/Qwen4-35B-A3B-SC117-Abliterated-Radiance-MX3.2-DFlash2

## Resumen

Qwen4-35B-A3B-SC117-Abliterated-Radiance-MX3.2-DFlash2 es una cuantizacion comunitaria del modelo Mixture-of-Experts Qwen/Qwen4-35B-A3B, publicada por el usuario davetha dentro del ecosistema Radiance. Sobre los pesos originales en bf16 se ha fusionado una ablituracion (eliminacion de rechazos) publicada por SC117 como LoRA de rango 2, y despues se ha aplicado una cuantizacion GPTQ mixta en precision MX3.2 con una receta calibrada por expertos. El contenedor resultante pesa 39,6 GB e incluye ademas un drafter de decodificacion especulativa DFlash2 de RadixArk, lo que reduce la latencia en inferencia con decodificacion especulativa.

El autor indica que el modelo cabe en unos 20 GB de VRAM, lo que lo situa en el rango de GPUs de consumo y de aceleradores RDNA4/CDNA2, y lo hace relevante para quien quiera ejecutar un MoE grande en hardware local sin tasa de rechazo en dominios sensibles. La ficha se apoya exclusivamente en la informacion publicada en la model card: no hay datos de evaluacion comparativa publicados, y las pruebas descritas son un smoke test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal y atencion estandar, derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MX3.2 mixed-precision GPTQ-calibrated (expertos); contenedor propietario `.rad` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), con recetas `.recipe` y configuracion `.radiance.yaml`; requiere Radiance 2.9.0 o superior |
| Tamano del repositorio | 39,6 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Libreria y runtime | Radiance |
| GPU probada | 2x AMD Radeon PRO R9700 (RDNA4), tensor parallelism 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer Mixture-of-Experts con 35B parametros totales y 3B activos por token, mas atencion lineal junto con proyecciones de atencion clasicas. Sobre esa base, el autor ha aplicado una ablituracion en forma de LoRA de rango 2 publicada por SC117 (`Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf`), que fusionada en bf16 modifica 78 tensores: proyecciones de salida de atencion y atencion lineal, y proyecciones down de expertos compartidos y enrutados. Antes de fusionarla, el script comprobo el mapeo de tensores contra los pesos UD-Q8_K_XL publicados por SC117.

Solo se reconvirtieron desde cero los pesos que leen esos 78 tensores, aplicando la misma receta y calibracion que el build MX3.2 + DFlash2 original (rad-convert de Radiance 2.13.0). El resto se reutiliza sin cambios. Ademas se integra el drafter Qwen4-35B-A3B-Dflash2 de RadixArk, que habilita decodificacion especulativa y reduce la latencia por token generado. No se informa sobre el dataset de entrenamiento, el numero de tokens, ni sobre uso de RLHF/DPO del modelo Qwen4 base.

## Capacidades

- Generacion de texto y razonamiento general del modelo base Qwen/Qwen4-35B-A3B.
- Escritura de codigo funcional (el autor la comprueba manualmente en el smoke test).
- Aritmetica basica resuelta correctamente en la prueba descrita.
- Ablituracion: el autor reporta que responde a preguntas de dominios sensibles (p. ej. cerrajeria) sin negarse.
- Decodificacion especulativa con el drafter DFlash2 integrado, con 442,8 tok/s en un prompt corto de codigo en un stream sobre 2x R9700 con tp=2.
- Mixture-of-Experts: activa 3B parametros por token, lo que abarata la generacion frente a un denso de 35B.
- Soporte de tool calling, uso de agentes, capacities multimodales, idiomas: no disponible en la informacion.

## Casos de uso

- Inferencia local en estaciones con GPUs de consumo: el modelo cabe en aproximadamente 20 GB de VRAM segun el autor, por lo que puede desplegarse en una RTX 4090 de 24 GB, en una RTX 5090 o en aceleradores AMD RDNA4 como la R9700, con una sola GPU.
- Servicio de generacion de codigo en un entorno de desarrollo: el modelo escribe codigo funcional y, con las 3B activas por token, permite throughput alto (442,8 tok/s medidos en un stream sobre dos R9700).
- Asistentes y bots que no aplican filtros de contenido: el modelo base ha sido abliturado, por lo que encaja en escenarios de escritura, redaccion o analisis sobre dominios que suelen provocar rechazo en checkpoints alineados.
- Pipelines de servidor multi-GPU con Radiance: la configuracion `tp1.radiance.yaml` y el contenedor Docker publicado permiten arrancar el modelo con `docker run` y tensor parallelism entre dos tarjetas AMD Radeon PRO.
- Prototipado rapido en un entorno de investigacion que evalue cuantizaciones MX3.2 frente al bf16 original: se puede cargar el contenedor con Radiance 2.9.0 o superior y medir degradacion por cuantizacion, ya que la cuantizacion es lo unico que varia frente al modelo base una vez fijada la ablituracion.
- Comparacion de recetas de cuantizacion: el repo incluye varias recetas (`qwen4-35b-a3b-df2.recipe`, `mp20.recipe`, `qwen4-35b-a3b-iq4r-v4.recipe`) que permiten reproducir o comparar calidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye un smoke test (carga, aritmetica, codigo y una pregunta de cerrajeria) y reporta 442,8 tok/s en un stream corto de codigo con DFlash2 y tensor parallelism 2 sobre dos R9700, pero senala explicitamente que no es un benchmark. Tampoco publica KL frente a bf16, argumentando que mediria la ablituracion, no la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 20 GB segun el autor, con la cuantizacion MX3.2 y la configuracion tp1.
- GPU recomendadas: dos AMD Radeon PRO R9700 (configuracion probada, tp=2); en Nvidia, el mismo modelo deberia caber en RTX 4090 (24 GB), RTX 5090 (32 GB) o A100/H100 si el runtime soporta el formato `.rad`.
- Cabe en GPU de consumo: si, la cuantizacion esta pensada para 20 GB de VRAM, lo que entra en RTX 4090 y en GPUs de 24 GB o mas.
- Opciones de despliegue: Radiance 2.9.0 o superior mediante contenedor Docker (`stilldeadcode/radiance:2.9.0`); no se documentan vLLM, llama.cpp, Ollama ni TGI en la model card, aunque la ablituracion de SC117 se publica tambien en GGUF.
- Latencia y throughput reportados: 442,8 tok/s en un prompt corto de codigo, un stream, DFlash2 y tp=2 sobre dos R9700; dato de smoke test, no de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-Abliterated-Radiance-MX3.2-DFlash2 | 35B totales / 3B activos | no disponible | 442,8 tok/s en smoke test (2x R9700) | apache-2.0 | `.rad` (Radiance) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | bf16 / safetensors |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF Q8_K_XL |
| davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | `.rad` (Radiance) |

No se dispone de contexto ni de benchmarks publicados para ninguno de los modelos comparados; la diferencia principal entre el modelo y las alternativas es la ablituracion (rechazos eliminados), el formato y la cuantizacion.

## Limitaciones y advertencias

- La ablituracion elimina los mecanismos de rechazo: la generacion puede producir contenido sensible o no seguro sin filtros, lo que limita su uso en produccion sin moderacion adicional.
- El autor no publica evaluaciones formales (MMLU, HumanEval, GSM8K, KL frente a bf16). El unico dato de rendimiento es un smoke test a 442,8 tok/s en un prompt corto.
- No se documenta la longitud de contexto, los idiomas soportados ni la calidad por idioma; los datos estan ausentes tanto en los tags de Hugging Face como en la ficha del repo.
- La cuantizacion MX3.2 es propietaria del ecosistema Radiance: existe degradacion de precision en expertos respecto al bf16 original, y el autor no la cuantifica.
- Requiere Radiance 2.9.0 o superior y esta probado sobre 2x R9700 (ROCm, RDNA4). El soporte libre en vLLM, llama.cpp, Ollama o TGI para el formato `.rad` no esta documentado.
- Se han reutilizado pesos del build MX3.2 + DFlash2 original para las capas no modificadas por la ablituracion; cualquier error o sesgo de esa receta se hereda.
- La licencia apache-2.0 se declara en la model card, pero no se especifica si el modelo base Qwen4-35B-A3B tiene ademas condiciones propias que deban respetarse.
- El numero de descargas en el repositorio es cero y solo hay cuatro likes; la adopcion y validacion por la comunidad es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-SC117-Abliterated-Radiance-MX3.2-DFlash2
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ablituracion SC117 (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Drafter DFlash2 RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build MX3.2 + DFlash2 original: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
