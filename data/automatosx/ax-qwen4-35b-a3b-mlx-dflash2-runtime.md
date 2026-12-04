# AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime

## Resumen

AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime es una distribucion de codigo fuente, no un modelo de pesos, publicada por AutomatosX. Anade a AX Engine un comando experimental de decodificacion especulativa greedy (DFlash2) para Apple Silicon, empaquetado como parche Apache-2.0 mas un lanzador en Python. El modelo objetivo real es el checkpoint AXQ MXFP4 de Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, y el drafter es un modelo BF16 de RadixArk.

El interes practico esta en la integracion: permite acelerar la inferencia del objetivo en hardware Apple Silicon mediante decodificacion especulativa, usando un borrador ligero de 0,79 GB que propone tokens y un verificador que los acepta o rechaza en bloque. La evidencia publicada es limitada y acotada a un comando de 512 tokens de prompt mas continuacion y 128 tokens generados.

No se han publicado datos de throughput, precision en tareas ni calidad en contexto largo. La distribucion esta pensada para desarrolladores que quieran reproducir el pipeline en un Mac con memoria unificada suficiente, no para despliegue en produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo objetivo); decodificacion especulativa DFlash2 sobre AX Engine |
| Parametros totales | 35B (modelo objetivo Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible (el comando de referencia limita a 512 tokens de prompt y continuacion) |
| Tipos de cuantizacion | MXFP4 (objetivo AXQ); BF16 (drafter RadixArk) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (parche y launcher); licencia del drafter no especificada en su repositorio |
| Formato de pesos | safetensors MLX (objetivo y drafter); el repositorio en si contiene parche y scripts |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: distribuye un parche sobre el commit publico `659eec944076add38c6ca033efb6c040e61bdfa0` de AX Engine y un lanzador `generate.py`. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos, servido en MLX con cuantizacion MXFP4 (aproximadamente 44 GB de pesos objetivo). El drafter es un modelo BF16 de 0,79 GB que genera propuestas de tokens; el motor verifica cada bloque contra el objetivo y acepta el prefijo coincidente.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO para el modelo base ni para el drafter. La innovacion tecnica es la integracion de decodificacion especulativa DFlash2 en AX Engine para Apple Silicon, con comprobacion de configuracion y digest de pesos del drafter antes de generar. El build requiere Xcode command-line tools, Rust (rustup), MLX 0.32.4, transformers 5.15.0 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (el comando especulativo es solo texto).
- Decodificacion directa greedy si se omite el argumento del drafter.
- Decodificacion especulativa con verificacion por bloques (DFlash2).
- Peticion de una sola imagen mediante el comando directo (no en el especulativo).
- Comprobacion de integridad del drafter (configuracion y digest de pesos) antes de inferir.
- Limites estrictos del comando: hasta 512 tokens entre prompt y continuacion, y hasta 128 tokens generados.
- No se documentan tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues verificadas.

## Casos de uso

- Evaluacion de decodificacion especulativa en Apple Silicon: reproducir el pipeline con los checkpoints fijados y comparar los IDs de tokens de salida entre decodificacion directa y especulativa, como hace la evidencia publicada.
- Prototipado local de asistentes de texto en un Mac con memoria unificada amplia: el objetivo MXFP4 de ~44 GB mas el drafter de 0,79 GB caben en equipos como el M2 Ultra de 192 GB usado en las pruebas.
- Generacion de respuestas cortas y deterministas: el modo greedy y el limite de 128 tokens generados encajan en tareas de respuesta breve donde la reproducibilidad importa.
- Verificacion de integraciones de motores Rust/MLX: el parche sirve como referencia para anadir comandos de inferencia a AX Engine sobre un commit concreto.
- Pruebas de regresion de aceptacion de propuestas: medir la tasa de aceptacion del drafter (34 de 37 propuestas en nueve rondas de verificacion en la evidencia del autor) sobre prompts propios.
- Analisis de una sola imagen en local: el comando directo admite una peticion de imagen unica, util para pruebas acotadas de entrada multimodal.
- No es adecuado para produccion con contexto largo, alto throughput o cargas multiusuario sin mediciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evidencia cuantitativa es de correccion, no de rendimiento: tres prompts cortos produjeron IDs de tokens identicos con decodificacion directa y especulativa; el objetivo acepto 34 de 37 propuestas comparadas en nueve rondas de verificacion; el drafter paso una prueba de referencia en CPU sobre caracteristicas sinteticas del objetivo. El autor indica explicitamente que throughput, precision en tareas y calidad en contexto largo no estan medidos.

## Requisitos de hardware

- Memoria unificada: aproximadamente 44 GB para el objetivo MXFP4 mas 0,79 GB del drafter mas memoria de trabajo; la prueba se hizo en un M2 Ultra con 192 GB.
- Plataforma: Apple Silicon exclusivamente (MLX); no hay ruta CUDA documentada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta distribucion, que depende de MLX.
- Cabida en GPU de consumo: no aplica; el requisito es memoria unificada de Apple Silicon, no VRAM discreta.
- Toolchain: Xcode command-line tools, Rust con rustup, Python 3.12 en venv, mlx 0.32.4, transformers 5.15.0, huggingface_hub 1.33.0.
- Despliegue: binario `qwen4_35b_infer` compilado desde AX Engine con el parche; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime (esta ficha) | 35B totales, 3B activos | no disponible; comando limitado a 512 tokens | sin benchmarks; solo evidencia de correccion | Apache-2.0 (parche); drafter sin licencia especificada | Hugging Face, 0 descargas, 0 likes |
| AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP (objetivo base) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible (0,79 GB BF16) | no disponible | no disponible | no especificada | Hugging Face |
| Otros motores de inferencia MLX con decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo: es un parche y un lanzador; requiere descargar por separado el objetivo AXQ MXFP4 y el drafter RadixArk.
- Ambito muy acotado: comando greedy solo texto, maximo 512 tokens de prompt mas continuacion y 128 tokens generados.
- Sin mediciones de throughput, precision ni calidad en contexto largo; la evidencia se limita a tres prompts cortos.
- La licencia del drafter no esta especificada en su repositorio, lo que introduce incertidumbre para uso comercial aunque el parche sea Apache-2.0.
- Dependencia de un commit concreto de AX Engine y de versiones fijadas de MLX, transformers y huggingface_hub; la reproducibilidad fuera de ese pin no esta garantizada.
- Exclusivo de Apple Silicon; sin soporte CUDA ni rutas de despliegue estandar como vLLM o llama.cpp.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta distribucion.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Proyecto sin traccion publica (0 descargas, 0 likes) y creado y actualizado el mismo dia; madurez y mantenimiento inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime
- Modelo objetivo (AXQ MXFP4): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP/tree/1223ed42b237f1b624de66bd8913842a264b6179
- Drafter (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Repositorio AX Engine: https://github.com/defai-digital/ax-engine
