# 0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality

## Resumen

Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality es un empaquetado para Apple Silicon del modelo benthecarman/Qwen4-35B-A3B-uncensored (conocido como Spellbreaker), una variante sin rechazos del modelo Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario 0xPatronum y esta construido con la herramienta MTPLX Forge aplicando la receta oficial `qwen4-optimized-quality`, pensada para maximizar la fidelidad de los pesos a costa de parte de la velocidad de inferencia.

El modelo original es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi la nomenclatura A3B), aunque el repositorio empaquetado declara 10.563.277.203 parametros reales en sus ficheros safetensors. Esta version aplica cuantizacion afina de 8 bits (grupo 64) a todos los pesos, incluidos los tensores modificados por Spellbreaker, mantiene la cabeza MTP en 8 bits y la tabla n-gram PLE en 4 bits.

Su relevancia es doble: por un lado, permite ejecutar un MoE de 35B en equipos Apple Silicon con 64 GB de memoria unificada; por otro, incorpora decodificacion especulativa sin perdida mediante el block drafter RadixArk DFlash2, que acelera la generacion manteniendo la verificacion token a token del modelo principal. El pipeline declarado es image-text-to-text, de modo que el modelo base admite entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y block drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 10.563.277.203 (segun safetensors del repo); el nombre comercial indica 35B totales / 3B activos |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine group 64 (todos los pesos y cabeza MTP); 4-bit (tabla PLE n-gram); soporte de KV-cache q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), mas block_drafter/ con el drafter DFlash2 |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento del modelo base ni de la variante Spellbreaker. Lo que si se documenta es el proceso de empaquetado: MTPLX Forge aplica la receta `qwen4-optimized-quality`, que cuantiza todos los pesos a 8 bits affine con grupo 64, incluidos los tensores que Spellbreaker edito respecto al modelo original. La cabeza MTP (multi-token prediction) se mantiene en 8 bits y la tabla n-gram PLE se reduce a 4 bits. La propia model card advierte que los kernels de expertos mas rapidos de MTPLX solo cubren expertos de 4 bits, por lo que este nivel intercambia velocidad por fidelidad.

El componente diferencial es el block drafter RadixArk DFlash2, incluido en el directorio `block_drafter/`. Se trata de un borrador de bloques para decodificacion especulativa: el drafter propone varios tokens y el modelo principal los verifica, de modo que el resultado es sin perdida (lossless). Esto reduce el numero de pasos de decodificacion efectivos sin alterar la distribucion de salida del modelo principal. El modelo base es un MoE con atencion estandar de transformer, sin que la informacion disponible confirme innovaciones adicionales como atencion lineal o SSM.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que implica capacidad de vision en el modelo base.
- Razonamiento y generacion de codigo, heredados del modelo Qwen4-35B-A3B subyacente (no verificado en la informacion disponible).
- Decodificacion especulativa acelerada mediante el drafter DFlash2, con verificacion integra de tokens.
- Modo sin rechazos (uncensored): el modelo no aplica filtros de rechazo en sus respuestas.
- Soporte de cuantizacion de KV-cache (q8) para contextos largos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el empaquetado MLX permite ejecutar un MoE de 35B en un equipo con 64 GB de memoria unificada mediante `mtplx serve`, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales sin censura: util para investigacion sobre comportamiento de modelos sin alineamiento de rechazo, analisis de sesgos o estudios de seguridad.
- Generacion de texto asistida por imagen: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados.
- Evaluacion de decodificacion especulativa: el block drafter DFlash2 incluido sirve como banco de pruebas para medir aceleracion sin perdida en hardware Apple frente a decodificacion autoregresiva estandar.
- Desarrollo de pipelines de inferencia MLX: el formato y la receta documentada permiten integrar el modelo en herramientas propias construidas sobre MLX y comparar los distintos niveles (Speed, Balance, Quality).
- Experimentacion con cuantizacion mixta: la combinacion de 8 bits en pesos, 8 bits en MTP y 4 bits en PLE ofrece un caso practico para estudiar el impacto de la precision en la calidad de salida.
- Fine-tuning o destilacion sobre el modelo base: al estar en safetensors y con licencia Apache-2.0, puede servir como punto de partida para adaptaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB de memoria unificada (calificada como "tight", ajustada); se recomienda cuantizar la KV-cache a q8 en contextos largos.
- Tamano en disco: aproximadamente 53 GB.
- Hardware objetivo: Apple Silicon (libreria MLX); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max de 64 GB); en configuraciones de 32 GB no es viable.
- Despliegue: comando `mtplx serve --model ./Spellbreaker-Quality --speculation auto --kv-quant q8`, tras descargar con `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el nivel Quality es mas lento que los niveles Speed y Balance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality (este) | 35B totales / 3B activos (10,56B en safetensors) | no disponible | 8-bit affine + PLE 4-bit | apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed | mismos | no disponible | tier Speed (no detallado) | apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance | mismos | no disponible | tier Balance (no detallado) | apache-2.0 | Apple Silicon (MLX) |
| benthecarman/Qwen4-35B-A3B-uncensored (base) | 35B totales / 3B activos | no disponible | pesos originales | no disponible | multiplataforma |

Los tres niveles MTPLX (Speed, Balance, Quality) comparten el mismo modelo base y difieren solo en la receta de cuantizacion; la model card no ofrece cifras de rendimiento para compararlos numericamente.

## Limitaciones y advertencias

- Modelo sin rechazos (uncensored): el autor elimina las negativas del modelo base, por lo que puede generar contenido danino, ilegal o sesgado; la responsabilidad de uso recae en el usuario.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados del modelo Qwen4 subyacente y del proceso de eliminacion de rechazos.
- Riesgo de alucinacion: no cuantificado; el autor no publica evaluaciones de fidelidad factual.
- Contexto maximo: no disponible; la recomendacion de cuantizar la KV-cache sugiere que contextos largos consumen memoria de forma significativa.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la eliminacion de rechazos puede incumplir terminos de servicio de plataformas o normativas locales; conviene revisar la licencia del modelo base original.
- Memoria ajustada: 64 GB es el minimo recomendado y el autor lo describe como justo; en produccion con contexto largo puede haber presion de memoria.
- Rendimiento: el nivel Quality es mas lento que Speed y Balance porque los kernels optimizados de MTPLX solo cubren expertos de 4 bits.
- Soporte de tool calling, agentes y vision: no confirmado en la informacion proporcionada, aunque el pipeline declare image-text-to-text.
- Fecha de creacion del repositorio: 2026-12-12, con cero descargas y cero likes en el momento de la consulta; no hay validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Block drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
- Nivel Speed: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed
- Nivel Balance: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance
