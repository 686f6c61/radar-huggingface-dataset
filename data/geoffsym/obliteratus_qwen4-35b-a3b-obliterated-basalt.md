# geoffsym/OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt

## Resumen

OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt es un empaquetado en formato Basalt del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un fine-tune del Qwen4-35B-A3B de Alibaba. Lo publica el usuario geoffsym y su proposito es ofrecer una version cuantizada y optimizada para el motor de inferencia Basalt, no un modelo nuevo entrenado desde cero. La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, con capacidad multimodal de entrada imagen-texto.

El pack aplica un esquema de cuantizacion mixta orientado a NVIDIA Blackwell (sm_120): expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla n-gram en IQ4_NL y torre de vision en BF16. Incluye ademas un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) y pesos MTP actualizados. El resultado ocupa 32,04 GiB y esta pensado para servir contexto de hasta 1.048.576 tokens con KV cache en int8.

Su relevancia es practica: demuestra que un MoE de 35B con vision puede servirse en una GPU de consumo de 16 GB (RTX 5060 Ti) gracias a la combinacion de cuantizacion agresiva de expertos, offload a RAM y decodificacion especulativa, con throughput de decodificacion en torno a 175-177 tokens por segundo segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | ~35B (35B-A3B, segun nomenclatura del modelo base) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla n-gram), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack `.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con torre de vision para entrada imagen-texto. El fine-tune OBLITERATUS parte de ese checkpoint. Este pack concreto no reentrena el modelo: lo convierte al formato Basalt aplicando cuantizacion selectiva por componente. Los expertos enrutados se cuantizan a NVFP4 con escalas calculadas por minimos cuadrados (el autor indica que no pudo ejecutar la calibracion oficial `--expert-stats` en BF16 con vLLM por limitaciones de hardware), lo que anade unos 0,007 de KLD (0,4% en top-1) frente al pack calibrado oficialmente. Las proyecciones densas y la cabeza de salida van en int8, las hiperconexiones en FP8 y la tabla n-gram en IQ4_NL.

El pack incorpora pesos MTP (multi-token prediction) actualizados, extraidos del checkpoint original Qwen/Qwen4-35B-A3B publicado el 2026-12-07, porque el fine-tune incluia una capa MTP obsoleta. Tambien integra un drafter de decodificacion especulativa (Qwen4-35B-A3B-Dflash2) que alcanza una tasa de aceptacion de borradores del 63-64% en las pruebas del autor. El proceso de build se documenta en cinco pasos encadenados de `convert.py` con las opciones `--ple-q`, `--dense-i8`, `--head-i8`, `--hc-fp8`, `--drafter` y `--mtp`.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con solo ~3B parametros activos por token.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Decodificacion especulativa mediante drafter dedicado, con aceptacion del 63-64%.
- Prediccion multi-token (MTP) con pesos actualizados del checkpoint original.
- Soporte de contexto muy largo: hasta 1.048.576 tokens en la configuracion de servicio recomendada.
- Servicio con KV cache en int8 y vision dinamica.
- Capacidades de tool calling, agentes y multilingues del modelo base: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1M de tokens de contexto, lo que permite ingerir contratos, informes o manuales completos con figuras y tablas en una sola pasada, manteniendo la torre de vision activa.
- Procesamiento de imagenes en produccion con presupuesto de VRAM ajustado: gracias al esquema NVFP4/int8 y al offload a RAM, puede desplegarse en una RTX 5060 Ti de 16 GB, lo que abarata el coste por instancia frente a soluciones que exigen A100 o H100.
- Generacion asistida de codigo y razonamiento tecnico: el modelo base Qwen4 esta orientado a tareas de codigo y matematicas; el pack mantiene esas capacidades con decodificacion a ~175 t/s, adecuado para asistentes interactivos.
- Chat multi-turno con historial largo: la ventana de 1M tokens y el KV cache en int8 permiten mantener conversaciones con memoria extensa sin reentrenar ni resumir el historial.
- Extraccion de informacion estructurada de capturas y formularios: la combinacion de vision y contexto largo permite procesar lotes de imagenes y devolver JSON estructurado en una sola llamada.
- Despliegue en estaciones de trabajo con GPU Blackwell de consumo: el requisito de sm_120 y el formato Basalt lo hacen idoneo para prototipado local y entornos de investigacion con hardware asequible.
- Evaluacion comparativa de tecnicas de cuantizacion: el pack documenta el impacto de la calibracion NVFP4 (0,007 KLD adicional) frente al pack oficial, util para equipos que investigan el compromiso precision/rendimiento en MoE.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 2088,2 | 177,2 | 63,3% | 13,99 | 22,32 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1992,5 | 174,9 | 64,5% | 13,99 | 22,31 | `--vision dynamic` |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este pack.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB en la configuracion medida (contexto de 262K con KV fp16 o 1M con KV int8), mas 22,3 GiB de RAM del sistema.
- GPU requerida: NVIDIA Blackwell (sm_120) por el uso de NVFP4; el autor lo prueba en RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificado); otras GPU Blackwell (RTX 5070, 5080, 5090, B200) son compatibles por arquitectura pero no estan verificadas en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti de 16 GB, con offload parcial a RAM.
- Opciones de despliegue: Basalt 0.7.0+ mediante `basalt-inference serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: prefill de ~1992-2088 t/s y decode de ~175-177 t/s con prompt de 2.048 tokens en el hardware medido.
- Reserva de VRAM recomendada: `--vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Este pack (OBLITERATUS Qwen4-35B-A3B Basalt) | ~35B totales / ~3B activos | 1.048.576 | Basalt (NVFP4/int8/FP8) | Apache 2.0 | NVIDIA Blackwell sm_120, 16 GB VRAM + 22 GB RAM |
| jesdga/Qwen4-35B-A3B-Basalt | ~35B totales / ~3B activos | no disponible | Basalt (NVFP4 calibrado) | Apache 2.0 | NVIDIA Blackwell sm_120 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~35B totales / ~3B activos | no disponible | safetensors (BF16) | Apache 2.0 | GPU con VRAM suficiente para BF16 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | GPU de datacenter (A100/H100) |

## Limitaciones y advertencias

- Requiere Basalt 0.7.0 o superior y GPU NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores ni en motores estandar como vLLM, llama.cpp o TGI.
- La calibracion NVFP4 de los expertos no es la oficial: usa escalas por minimos cuadrados, con 0,007 KLD adicional (0,4% top-1) frente al pack calibrado.
- El autor no pudo ejecutar la calibracion oficial por limitaciones de hardware, por lo que la precision puede diferir de la del pack de referencia.
- Depende de 22,3 GiB de RAM del sistema ademas de la VRAM, lo que limita su despliegue en equipos con menos memoria.
- Es un fine-tune de un modelo Qwen4; los sesgos y riesgos de alucinacion del modelo base no estan documentados en la informacion disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- El pack tiene solo 2 likes y 3.820 descargas, con un unico autor y sin validacion independiente de calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune original antes de desplegar en produccion.
- El formato `.basalt` no es portable a otros motores; migrar a otro stack exige reconvertir desde el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt
- Modelo base del pack: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Basalt Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision Basalt Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
