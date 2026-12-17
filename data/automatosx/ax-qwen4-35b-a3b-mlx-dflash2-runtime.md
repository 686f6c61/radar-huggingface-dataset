# AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime

## Resumen

AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime es una distribucion de codigo (parches y lanzador en Python) que anade un comando experimental de decodificacion especulativa DFlash2, solo texto y con decodificacion greedy, a AX Engine sobre Apple Silicon. No es un modelo de pesos en si: empaqueta dos parches Apache-2.0 para el motor AX Engine (un fork de Rust y MLX) junto con un script `generate.py` que orquesta la inferencia del modelo objetivo AX-Qwen4-35B-A3B (cuantizado en MXFP4 o MXFP8) y un drafter BF16 externo de RadixArk.

El objetivo es acelerar la generacion de texto del modelo Qwen4-35B-A3B en hardware Apple Silicon mediante decodificacion especulativa: un modelo borrador pequeno propone tokens y el modelo objetivo los verifica en bloque. Segun la model card, el drafter ocupa 0,79 GB y el modelo objetivo en MXFP4 pesa 43,90 GB (62,51 GB en MXFP8), lo que exige un Mac con memoria unificada amplia; las pruebas se hicieron en un M2 Ultra con 192 GB.

La relevancia actual es practica: permite ejecutar un modelo MoE de 35B parametros totales y 3B activos en Apple Silicon con una ruta de aceleracion especulativa verificada por igualdad exacta de tokens frente a decodificacion directa, aunque el autor reconoce que el rendimiento (throughput), la precision en tareas y la calidad en contexto largo no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo objetivo Qwen4-35B-A3B (MoE, segun nomenclatura A3B); runtime de decodificacion especulativa DFlash2 sobre AX Engine (Rust + MLX) |
| Parametros totales | 35B (según nombre del modelo objetivo) |
| Parametros activos | 3B (según nombre del modelo objetivo) |
| Longitud de contexto | No disponible en la informacion proporcionada; el comando acotado acepta hasta 512 tokens entre prompt y continuacion, con hasta 128 tokens generados |
| Tipos de cuantizacion | MXFP4 (43,90 GB) y MXFP8 (62,51 GB) para el objetivo; BF16 para el drafter (0,79 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints MLX (repositorios de pesos referenciados); el runtime se distribuye como parches y script Python |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: integra un runtime de decodificacion especulativa sobre AX Engine, un motor de inferencia en Rust con backend MLX para Apple Silicon. El modelo objetivo es AX-Qwen4-35B-A3B en sus variantes MXFP4-MTP y MXFP8-MTP (cuantizacion de punto flotante microscalada, con MTP segun la nomenclatura del checkpoint base). El drafter es un modelo BF16 externo de RadixArk, Qwen4-35B-A3B-Dflash2, fijado a una revision concreta.

El mecanismo DFlash2 propone varios tokens por ronda y el modelo objetivo los verifica en paralelo; el comando comprueba la configuracion del drafter y el digest de pesos antes de generar. El repositorio incluye dos parches Apache-2.0: `ax-engine-qwen4.patch` (integracion del comando `qwen4_35b_infer`) y `axquant_mxfp8_runtime.patch` (suelos de proteccion BF16 para MXFP8). La compilacion se hace con `cargo build -p ax-engine-mlx --bin qwen4_35b_infer` sobre el commit `659eec944076add38c6ca033efb6c040e61bdfa0` de `defai-digital/ax-engine`, con `mlx==0.32.4`, `transformers==5.15.0` y `huggingface_hub==1.33.0`.

## Capacidades

- Generacion de texto en modo greedy con el comando acotado (`generate.py`), hasta 512 tokens de prompt y continuacion combinados y hasta 128 tokens generados.
- Decodificacion especulativa DFlash2 con drafter externo BF16 y verificacion frente a decodificacion directa.
- Decodificacion directa (omitiendo el argumento del drafter), que ademas admite una peticion con una sola imagen.
- Comprobacion previa de configuracion del drafter y digest de pesos antes de generar.
- Pruebas unitarias opcionales del drafter en Rust (requieren copiar `config.json` del drafter a `ax-engine/crates/ax-engine-core/tests/fixtures/qwen4_35b/dflash2-config.json`).
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de decodificacion especulativa en Mac: validar en un M2 Ultra o similar que las secuencias generadas con DFlash2 coinciden token a token con la decodificacion directa antes de adoptar la tecnica en otros modelos.
- Evaluacion de cuantizacion MXFP4 frente a MXFP8: comparar peso en disco (43,90 GB frente a 62,51 GB) y comportamiento de la verificacion especulativa con los mismos prompts de control, como los tres prompts incluidos en `checks.json` y `checks-mxfp8.json`.
- Integracion en pipelines internos de AX Engine: compilar el binario `qwen4_35b_infer` con los parches y llamarlo desde scripts Python para tareas de generacion de texto acotadas (preguntas cortas, transformaciones de texto, comprobaciones de formato).
- Pruebas de regresion de motores de inferencia: usar la igualdad exacta de tokens entre directo y especulativo como test de aceptacion al actualizar MLX, transformers o el propio AX Engine.
- Experimentacion con modelos MoE de 35B/3B activos en Apple Silicon: ejecutar el modelo objetivo en un Mac con memoria unificada suficiente (192 GB en el caso probado) para tareas de texto de hasta 128 tokens de salida.
- Verificacion de digests y revisiones fijadas en entornos reproducibles: el repositorio fija revisiones concretas de los checkpoints MXFP4, MXFP8 y del drafter, util para auditoria de dependencias en laboratorio.
- Procesamiento de una imagen en modo directo: el comando directo admite una peticion con una sola imagen, util para pruebas puntuales de entrada multimodal sin decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evidencia de correccion de la decodificacion especulativa:

| Prueba | Resultado |
|---|---|
| MXFP4, 3 prompts cortos, directo frente a especulativo | IDs de token identicos; 34 de 37 propuestas aceptadas en 9 rondas de verificacion |
| MXFP8, 3 prompts cortos, directo frente a especulativo | IDs de token identicos; 34 de 39 propuestas aceptadas en 9 rondas de verificacion |
| Prueba de referencia en CPU del drafter sobre caracteristicas sinteticas | Superada |
| Throughput, precision en tareas y calidad en contexto largo | No medidos |

## Requisitos de hardware

- Apple Silicon con memoria unificada suficiente para el objetivo elegido, el drafter (0,79 GB) y memoria de trabajo. El caso probado uso un M2 Ultra con 192 GB.
- Objetivo MXFP4: 43,90 GB de pesos. Objetivo MXFP8: 62,51 GB de pesos.
- No cabe en GPU consumer NVIDIA ni en Mac con memoria unificada menor que la suma de pesos mas margen operativo; no se proporcionan cifras de VRAM para otras plataformas.
- Despliegue: AX Engine compilado con Rust y MLX (`qwen4_35b_infer`), lanzador `generate.py`, y descarga de checkpoints con la CLI de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de build: Xcode command-line tools, Rust con rustup, Python 3.12, `mlx==0.32.4`, `transformers==5.15.0`, `huggingface_hub==1.33.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos o runtimes, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El comando acotado limita la generacion a 512 tokens entre prompt y continuacion y a 128 tokens generados; no sirve para tareas de contexto largo.
- La decodificacion especulativa solo admite texto; la peticion con una imagen solo funciona en modo directo.
- El modo de generacion es greedy; no se documenta muestreo.
- Throughput, precision en tareas y calidad en contexto largo no se han medido, por lo que no hay garantia de rendimiento en produccion.
- La evidencia de correccion se limita a tres prompts cortos por cuantizacion y a una prueba sintetica del drafter; no cubre dominios diversos.
- Requiere aplicar parches sobre un commit concreto de AX Engine y versiones fijadas de MLX y transformers; cambios de version pueden romper la integracion.
- El drafter debe descargarse por separado desde un repositorio externo (RadixArk) en una revision fijada.
- Licencia Apache-2.0 con avisos y terminos de AX Engine aplicables; no se detallan restricciones adicionales para uso comercial.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime
- Modelo base: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP
- Checkpoint MXFP4 (revision fijada): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP/tree/f755a8a98e623c003e94f64416bfb1f986176c39
- Checkpoint MXFP8 (revision fijada): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP/tree/36e0926d742669d31dc14419e5f562bcd9706de7
- Drafter externo RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Motor AX Engine: https://github.com/defai-digital/ax-engine
- Evidencia de comprobaciones MXFP4: ./checks.json (relativo al repositorio)
- Evidencia de comprobaciones MXFP8: ./checks-mxfp8.json (relativo al repositorio)
- Fijaciones y digests del runtime: ./targets.json (relativo al repositorio)
