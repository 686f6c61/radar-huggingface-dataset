# Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE es un repack en formato GGUF del modelo abliterado Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. El autor del repack, Joeylth, parte del build NVFP4 de precisión mixta publicado por stien95 y lo reempaqueta para su uso en motores de inferencia basados en llama.cpp, manteniendo los expertos enrutados en NVFP4 y recuantizando la tabla n-gram del mecanismo PLE a IQ4_NL. El resultado son dos variantes (Budget y Full) que difieren únicamente en la precisión de las capas densas.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: con 56.376.752.000 parametros totales pero solo 3.000 millones activos por token (de ahí el sufijo A3B), el modelo cabe en configuraciones con 12 GB de VRAM y RAM del sistema gracias a la descarga de expertos a memoria principal. La variante "Uncensored" implica un comportamiento de rechazo reducido respecto al modelo base, lo que lo hace relevante para aplicaciones que requieren respuestas sin filtros editoriales, pero tambien incrementa los riesgos de seguridad.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos MoE multimodales de gran tamano en GPUs de consumo mediante cuantizacion agresiva combinada con decodificacion especulativa (cabecera MTP incluida), y porque la recuantizacion selectiva de la tabla PLE reduce el tamano del repositorio de 19,07 GiB a 10,73 GiB para esa componente con una penalizacion de error relativo del 8,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa, cabecera MTP y proyector de vision |
| Parametros totales | 56.376.752.000 |
| Parametros activos | 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (tabla PLE), Q8_0 o BF16 (capas densas), F32 (escalas), BF16 (proyector de vision) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos tiers: BUDGET y FULL) y mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 56.376 millones de parametros totales y 3.000 millones activos por token, lo que implica un enrutamiento disperso sobre un conjunto amplio de expertos. Incluye una cabecera MTP (multi-token prediction) que permite habilitar decodificacion especulativa durante la inferencia, y un proyector de vision separado que habilita la entrada de imagenes (pipeline image-text-to-text). La tabla n-gram del mecanismo PLE (probablemente un esquema de lookup o embedding adicional) se almacena originalmente en FP8 E4M3 con una escala global.

El entrenamiento original corresponde al equipo Qwen y no se detalla en la informacion disponible; el modelo base fue posteriormente abliterado por OpenUncensored y convertido a NVFP4 de precision mixta por stien95. El repack de Joeylth no reentrena ni modifica los pesos: mantiene los 120 tensores de expertos en NVFP4 (16,88 GiB, 4 bits con una escala E4M3 por cada 16 pesos), recuantiza la tabla PLE de FP8 a IQ4_NL (32 valores por bloque, 18 bytes, RMSE relativo muestreado de aproximadamente 8,0%), y en el tier Budget convierte las capas densas a Q8_0 mientras que en el tier Full las deja en BF16. La cabecera MTP se conserva dentro del archivo GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento y respuesta a instrucciones, con comportamiento de rechazo reducido (variante uncensored/abliterated).
- Procesamiento de imagenes mediante el proyector de vision `mmproj-Qwen4-35B-A3B-NVFP4-BF16.gguf`, que se carga por separado.
- Decodificacion especulativa gracias a la cabecera MTP incluida en el archivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue local en GPU de consumo: con el tier Budget (31,32 GiB) y descarga de capas a RAM del sistema, el modelo se ejecuta en una RTX 5070 de 12 GB VRAM con 64 GB de RAM, segun las pruebas del autor. Adecuado para prototipado y uso personal sin infraestructura de servidor.
- Generacion de texto sin filtros editoriales: la variante abliterated reduce los rechazos, lo que resulta util en tareas creativas, roleplay o redaccion donde el modelo base bloquea contenido legitimo; requiere evaluacion de riesgo por parte del usuario.
- Procesamiento de imagenes y texto combinados: el proyector de vision permite tareas de image-text-to-text como descripcion de imagenes o respuesta a preguntas visuales, cargando el mmproj junto con cualquiera de los dos tiers.
- Inferencia de alta velocidad en contextos largos: con la configuracion KVMem ajustada, el autor reporta prefill de aproximadamente 1.700 tok/s y decode de aproximadamente 70 tok/s, lo que lo hace apto para procesar documentos extensos en local.
- Decodificacion especulativa en produccion: la cabecera MTP permite acelerar la generacion en motores compatibles, util en pipelines de generacion de texto donde la latencia importa.
- Experimentacion con cuantizacion NVFP4: sirve como referencia para estudiar el impacto de la precision mixta y la recuantizacion de tablas auxiliares en la calidad de salida de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta mediciones de velocidad en su hardware de prueba (RTX 5070 de 12 GB VRAM, 64 GB DDR4-2666, Windows): prefill de aproximadamente 1.700 tok/s y decode de aproximadamente 70 tok/s en contextos largos con KVMem, y una ventaja de hasta aproximadamente el 30% del tier Budget sobre el Full en LM Studio con llama.cpp CUDA 12 runtime 2.86.0.

## Requisitos de hardware

- VRAM estimada: el tier Budget ocupa 31,32 GiB y el Full 34,52 GiB en disco; con descarga de capas a RAM del sistema puede ejecutarse con 12 GB de VRAM, como demuestra la prueba del autor en una RTX 5070.
- RAM del sistema: 64 GB DDR4-2666 en la configuracion probada; se recomienda al menos esa cantidad para la descarga de expertos.
- GPU recomendadas: RTX 5070 (12 GB) verificada por el autor; GPUs con mas VRAM (RTX 4090, A100, H100) permitiran mayor offload a GPU y mejor throughput, aunque no se han probado en la informacion disponible.
- Cabe en GPU de consumo: si, en la RTX 5070 de 12 GB con configuracion de offload ajustada.
- Opciones de despliegue: LM Studio con llama.cpp CUDA 12 runtime 2.86.0, PolyStrata y KVMem (probados); otros motores basados en llama.cpp no verificados.
- Latencia y throughput: prefill de aproximadamente 1.700 tok/s y decode de aproximadamente 70 tok/s en la maquina de prueba; el tier Budget es hasta aproximadamente un 30% mas rapido que el Full en LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE (este) | 56,4B / 3B | no disponible | Apache-2.0 | GGUF (NVFP4 + IQ4_NL) | Hugging Face, 2.241 descargas |
| stien95/Qwen4-35B-A3B-Uncensored-NVFP4 (modelo base) | 56,4B / 3B | no disponible | Apache-2.0 | NVFP4 (safetensors) | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,4B / 3B | no disponible | Apache-2.0 | safetensors | Hugging Face |

Los tres comparten arquitectura y numero de parametros; las diferencias estan en el formato de pesos (GGUF cuantizado frente a NVFP4 o safetensors completos), el comportamiento de rechazo (abliterated frente a alineado) y el tamano de descarga. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: el comportamiento de rechazo reducido no garantiza que las salidas sean correctas o seguras; el propio autor advierte que el usuario debe evaluar el riesgo.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados del modelo base Qwen y del proceso de abliteracion.
- Riesgo de alucinacion: no cuantificado; aplicable el riesgo habitual de los modelos generativos.
- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Compatibilidad del tensor PLE: motores que no soporten IQ4_NL o Q8_0 para esa tabla pueden producir salida incoherente; el autor advierte explicitamente de no usar builds con Q4_0.
- Licencia Apache-2.0 permite uso comercial, pero exige mantener el aviso de copyright, declarar los cambios y no presentar el resultado como una release oficial de Qwen.
- Solo se han verificado las configuraciones LM Studio, PolyStrata y KVMem en el hardware descrito; otros entornos pueden comportarse de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE
- Modelo base del repack: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- LM Studio: https://lmstudio.ai/
- PolyStrata: https://github.com/simplexai-labs/PolyStrata
- KVMem: https://github.com/kvmem/kvmem
