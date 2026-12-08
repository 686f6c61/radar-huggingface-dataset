# geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt

## Resumen

`geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt` es un empaquetado en formato Basalt del modelo `sergiogmn/Qwen4-35B-A3B-Cyber`, un fine-tune de `Qwen/Qwen4-35B-A3B`. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, orientado a tareas multimodales de imagen-texto (pipeline `image-text-to-text`). El autor del empaquetado, geoffsym, no ha introducido cambios en los pesos: se limita a convertirlos a un formato optimizado para el motor de inferencia Basalt.

La relevancia de este artefacto reside en el formato, no en el modelo. Basalt es un motor de inferencia que aplica cuantizacion agresiva y especifica por componente: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, tabla de n-gramas IQ4_NL y torre de vision en BF16. Ademas, incorpora un drafter de decodificacion especulativa (`RadixArk/Qwen4-35B-A3B-Dflash2`). El resultado es un unico fichero de 32,02 GiB que, segun el autor, permite servir el modelo con contexto de hasta 1.048.576 tokens en una GPU consumer de 16 GB (RTX 5060 Ti), algo imposible con los pesos originales en BF16.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, pero el empaquetado exige hardware NVIDIA Blackwell (`sm_120`) y Basalt 0.7.0 o superior, lo que restringe enormemente su portabilidad frente a formatos estandar como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), multimodal imagen-texto |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (heredado del modelo base, nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de servicio indicada por el autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hyper-connections), IQ4_NL (tabla de n-gramas), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); no se distribuyen safetensors ni GGUF |
| Tamano del fichero | 32,02 GiB (34.384.266.231 bytes) |
| SHA-256 | `0184fc0d492586a447aafff9fc078ca7af6642726e0ac649812a573f94adae9b` |
| Motor de inferencia | Basalt 0.7.0+ |
| Hardware requerido | NVIDIA Blackwell (`sm_120`) |
| Decodificacion especulativa | Si, drafter `RadixArk/Qwen4-35B-A3B-Dflash2` |
| Vision | Torre de vision en BF16, flag `--vision dynamic` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de Qwen con 35B parametros totales y ~3B activos por token; la nomenclatura A3B confirma el regimen de activacion dispersa. La componente de vision se conserva en BF16 dentro del empaquetado, y el pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen junto a texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el fine-tune Cyber empleo RLHF o DPO; la model card del empaquetado no detalla el proceso de entrenamiento del modelo original ni del fine-tune.

La innovacion tecnica de este artefacto es el pipeline de conversion de Basalt, que combina varias tecnicas de compresion por capa: NVFP4 en los expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hyper-connections, IQ4_NL en la tabla de n-gramas y BF16 en la torre de vision. Ademas, integra un drafter de decodificacion especulativa (Dflash2) que segun las mediciones del autor alcanza una tasa de aceptacion de borradores del 58-60%. El proceso de build se documenta en cuatro pasos con `tools/convert/convert.py`, encadenando `--ple-q iq4_nl`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter ...` y finalmente `--one-copy`.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto: pipeline `image-text-to-text` con torre de vision en BF16.
- Generacion de codigo y matematicas: presumiblemente segun el modelo base; no se detalla en la informacion disponible.
- Decodificacion especulativa: soportada mediante el drafter Dflash2 integrado en el pack.
- Contexto largo: configuracion de servicio de hasta 1.048.576 tokens con KV en int8.
- Vision dinamica: flag `--vision dynamic` en el ejemplo de servicio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a la ventana de hasta 1.048.576 tokens y a la torre de vision en BF16, el modelo puede procesar manuscritos, informes escaneados o libros completos con figuras en una sola pasada, manteniendo el contexto entre capitulos.
- Asistencia sobre seguridad ofensiva y defensiva: el fine-tune Cyber sugiere un ajuste orientado a tareas de ciberseguridad; se usaria para analisis de vulnerabilidades, resumen de informes tecnicos o generacion de explicaciones de CVE, siempre con supervision humana.
- Despliegue en estaciones de trabajo con GPU consumer: el pack de 32 GiB permite servir un MoE de 35B en una RTX 5060 Ti de 16 GB gracias a la cuantizacion NVFP4/int8 y al offload a RAM (22,6 GiB medidos), lo que habilita prototipado local sin clúster.
- Procesamiento multimodal por lotes: la combinacion de prefill alto (~1.660-1.690 t/s medidos) y contexto de 1M tokens permite clasificar o resumir grandes volumenes de imagenes con texto asociado en pipelines offline.
- Evaluacion comparativa de motores de inferencia: al ser un pack especifico de Basalt, sirve como referencia para medir el rendimiento de este motor frente a vLLM, llama.cpp o TGI sobre el mismo modelo base.
- Investigacion sobre cuantizacion extrema: el esquema mixto NVFP4/int8/FP8/IQ4_NL permite estudiar la degradacion de calidad por componente y validar recetas de compresion en modelos MoE multimodales.
- Generacion asistida con contexto muy largo en codigo: si el modelo base conserva sus capacidades de codigo, la ventana de 1M tokens permite razonar sobre repositorios completos, aunque no hay datos que lo confirmen en la informacion disponible.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de inferencia del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.126.g8935b540a`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 1691,6 | 170,0 | 59,8% | 14,55 | 22,61 | `--vision dynamic` |
| 1.048.576 | `int8` | 2.048 | 1658,6 | 172,3 | 58,6% | 14,44 | 22,59 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,44-14,55 GiB medidos por el autor con vision dinamica y contexto de 262K a 1M tokens.
- RAM del sistema: 22,59-22,61 GiB medidos (necesarios por el offload de componentes).
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) exclusivamente; el ejemplo y las mediciones usan una RTX 5060 Ti de 16 GB. No hay datos para A100 (sm_80), H100 (sm_90) ni RTX 4090 (sm_89), que no cumplen el requisito de arquitectura.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB (y presumiblemente en otras Blackwell consumer con >=16 GB), segun las mediciones del autor.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0+ mediante `basalt-inference serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: prefill de ~1.660-1.690 t/s y decode de ~170-172 t/s a profundidad de prompt 2.048 en el hardware medido; tasa de aceptacion del drafter del 58,6-59,8%.
- Reserva de VRAM: el ejemplo de servicio usa `--vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt (este) | 35B totales, ~3B activos | Hasta 1.048.576 tokens (config. Basalt) | `.basalt`, solo Basalt 0.7.0+ en Blackwell | Apache 2.0 | 0 descargas, 0 likes |
| sergiogmn/Qwen4-35B-A3B-Cyber (modelo base del fine-tune) | 35B totales, ~3B activos | no disponible | Pesos originales (presumiblemente safetensors) | Apache 2.0 | Disponible en Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (misma receta, sin fine-tune Cyber) | 35B totales, ~3B activos | Hasta 1.048.576 tokens (config. Basalt) | `.basalt`, Basalt 0.7.0+ en Blackwell | Apache 2.0 (segun el pack referenciado) | Disponible en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | no disponible en esta ficha | Pesos originales | Apache 2.0 (segun el pack) | Disponible en Hugging Face |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`); no funciona en A100, H100, RTX 4090 ni GPUs anteriores.
- Dependencia de software: solo se puede ejecutar con Basalt 0.7.0 o superior; el formato `.basalt` no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de calidad publicadas para este fine-tune.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales del fine-tune Cyber; conviene revisar la licencia del modelo base `sergiogmn/Qwen4-35B-A3B-Cyber`.
- Trazabilidad: el pack tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-08); no hay validacion independiente de su funcionamiento ni de las mediciones reportadas.
- Integridad: el autor publica SHA-256 del fichero; conviene verificarlo antes de usarlo en produccion.
- Consumo de RAM: 22,6 GiB de RAM del sistema ademas de la VRAM, lo que exige una maquina con al menos ~40 GiB de memoria total para el escenario medido.
- Capacidades no confirmadas: no hay informacion sobre tool calling, agentes, modo thinking ni calidad en codigo o matematicas de este fine-tune concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt
- Modelo base del fine-tune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
