# cyberdes-security/FastFrames-S-mobile-mlx

## Resumen

FastFrames-S mobile MLX es una derivacion no oficial, orientada a dispositivos Apple, del modelo de generacion de video texto-a-video FastFrames-S de Apple Machine Learning Research. El autor de la conversion es la organizacion cyberdes-security, que parte del port comunitario en BF16 de mlx-community y produce pesos cuantizados en formato MLX para ejecucion sobre Apple Silicon, incluyendo iPhone mediante una app de investigacion en Flutter y Swift. El modelo resuelve el problema de generar video de forma interactiva y con baja latencia en hardware de consumo, manteniendo una cache de atencion rodante que evita recalcular el contexto en cada paso.

La arquitectura combina un transformer de difusion (DiT) para la generacion de fotogramas latentes, un refinador de KV, un decodificador de pixeles causal y un codificador de texto umT5-XXL. El modelo base es FastFrames-S, presentado en el articulo arXiv:2611.23226, y esta ficha describe exclusivamente la variante movil cuantizada. La rejilla de tokens por defecto es de 18 x 32, lo que produce fotogramas de 512 x 288 pixeles, con una tasa de reproduccion de 16 fps.

La relevancia actual radica en que permite ejecutar generacion de video en un iPhone con un consumo de almacenamiento de 6,79 GiB en la configuracion Q4 por defecto y picos de asignacion MLX de aproximadamente 2,4 GiB en un Mac, algo que lo situa en la frontera de la inferencia de video en el dispositivo. La licencia es la Apple Machine Learning Research Model License, restringida a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con refinador de KV, decodificador de pixeles causal y codificador de texto umT5-XXL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | cache de atencion rodante con ventana de 2 pasos latentes (512 x 288) o 4 pasos latentes (832 x 480); no se especifica en tokens |
| Tipos de cuantizacion | Q4 affine (grupo 64), Q8 affine (grupo 64) y BF16 para el DiT; refinador de KV en 8 bits; decodificador de pixeles en FP16; umT5-XXL en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apple Machine Learning Research Model License (apple-amlr), uso no comercial; componentes generador, umT5 y tokenizer bajo Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (dit.safetensors, dit-q8.safetensors, dit-bf16.safetensors, refiner.safetensors, decoder.safetensors, t5_encoder.safetensors, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de un sistema de generacion de video compuesto por cuatro bloques: un DiT que genera latentes de video, un refinador de KV que mantiene el estado de atencion entre pasos, un decodificador de pixeles causal que convierte latentes en fotogramas RGB y un codificador de texto umT5-XXL que procesa el prompt. La innovacion principal es el motor de streaming: el prompt se codifica una sola vez y se conserva una cache de atencion rodante con un fotograma sink fijo, de modo que el primer paso genera un fotograma y cada paso posterior genera cuatro, con una ventana de historia reciente configurable (2 o 4 pasos latentes segun resolucion). El resultado son 17 fotogramas por clip a 16 fps.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card indica que los pesos son una conversion del port BF16 de la revision 08b95d8bd4b77d09b56d732f998d000b0c6b8835 y que no se ha reentrenado el modelo, sino que se ha cuantizado y adaptado al motor Swift del proyecto. La atencion del DiT fusiona las proyecciones QKV en una sola operacion para reducir overhead en Apple Silicon.

## Capacidades

- Generacion de video texto-a-video a partir de un prompt en lenguaje natural, con resolucion de 512 x 288 (rejilla 18 x 32) o 832 x 480 (rejilla nativa).
- Generacion por streaming con cache rodante: primer fotograma aislado y bloques de cuatro fotogramas posteriores, 17 fotogramas por clip.
- Reproduccion a 16 fps.
- Control de resolucion que ajusta simultaneamente la ventana de historia latente (2 pasos en compacto, 4 en nativo).
- Ejecucion en Apple Silicon mediante MLX, con referencia Python (modulo `mengine`) y motor Swift.
- Integracion en app de investigacion para iPhone (RTVideo, Flutter + Swift Package Manager, iOS 17 o superior).
- Cuantizacion seleccionable en Q4, Q8 y BF16 para el DiT, con el resto de componentes en precisiones fijas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de generacion de video en iPhone: la configuracion Q4 ocupa 6,79 GiB en disco y permite generar clips de 17 fotogramas en un dispositivo fisico con iOS 17, util para validar ideas de producto sin infraestructura de servidor.
- Investigacion en generacion de video interactiva: el motor de streaming con cache rodante y la ventana configurable permiten estudiar el compromiso entre latencia, memoria y coherencia temporal en hardware de consumo.
- Demos y pruebas de concepto en ferias o presentaciones: la app RTVideo se compila con Swift Package Manager y muestra la generacion en el propio telefono, sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: los datos de PSNR publicados (Q4 17,90 dB y Q8 22,43 dB en el prompt del zorro a 512 x 288) permiten medir el impacto de la precision del DiT en la fidelidad de pixeles frente a BF16.
- Generacion de clips cortos para storyboards o previsualizacion: 17 fotogramas a 16 fps ofrecen aproximadamente un segundo de video, suficiente para bocetos animados de escenas.
- Investigacion sobre decodificacion causal de pixeles: el decodificador FP16 y el refinador de KV en 8 bits son componentes separados que se pueden estudiar o sustituir de forma aislada.
- Benchmarking de MLX frente a otros backends: el codigo de referencia Python y el motor Swift permiten comparar asignaciones de memoria y tiempos de generacion (por ejemplo, 15,96 s para cinco pasos a 832 x 480 con Q8 y ventana 2).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son comparativas de precision del DiT medidas en un Mac con Swift/MLX, semilla 3, cinco pasos latentes por clip, mismos componentes Q8/FP16 para refinador, codificador y decodificador. El PSNR se calcula sobre los 17 fotogramas RGB sin comprimir frente a la ejecucion con DiT en BF16.

| DiT | PSNR zorro (512 x 288) | PSNR costa (512 x 288) | Pico de asignacion MLX (dos ejecuciones) |
|---|---:|---:|---:|
| Q4 | 17,90 dB | 16,78 dB | 2,41 GiB |
| Q8 | 22,43 dB | 30,22 dB | 3,06 GiB |
| BF16 | referencia | referencia | 4,16 GiB |

Datos adicionales de rendimiento:

| Configuracion | Resolucion | Ventana | Pico MLX | Tiempo de 5 pasos |
|---|---|---:|---:|---:|
| Q8 | 832 x 480 | 2 | 3,90 GiB | 15,96 s |
| Q8 | 832 x 480 | 4 | 4,43 GiB | 16,20 s |
| Q4 (preview GIF) | 832 x 480 | 4 | 3,77 GiB | no disponible |
| Q8 (preview GIF) | 832 x 480 | 4 | 4,42 GiB | no disponible |
| BF16 (preview GIF) | 832 x 480 | 4 | 5,64 GiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible, ya que se trata de un modelo de generacion de video y no de lenguaje.

## Requisitos de hardware

- Almacenamiento: 6,79 GiB con DiT Q4 (por defecto), 7,44 GiB con Q8 y 8,66 GiB con BF16, incluyendo los ficheros compartidos (tokenizer, refinador, decodificador y codificador de texto).
- Memoria en inferencia: pico de asignacion MLX de 2,41 GiB con Q4 y 3,06 GiB con Q8 a 512 x 288; entre 3,77 y 5,64 GiB a 832 x 480 con ventana 4 segun precision.
- GPU: disenado para Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni CUDA.
- Dispositivos de consumo: el objetivo declarado es iPhone con iOS 17 o superior; los datos de memoria sugieren que tambien cabe en Macs con Apple Silicon de gama media.
- Despliegue: motor Swift propio del proyecto, referencia Python con el modulo `mengine` (dependencias `mlx`, `numpy`, `tokenizers`) y app Flutter RTVideo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: cinco pasos de generacion a 832 x 480 con Q8 tardaron 15,96 s (ventana 2) y 16,20 s (ventana 4) en un Mac, excluyendo codificacion del prompt y exportacion de ficheros. El throughput por paso no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFrames-S mobile MLX (esta ficha) | no disponible | ventana de 2 o 4 pasos latentes; 17 fotogramas | Q4, Q8, BF16; 2,41-5,64 GiB de pico MLX | Apple AMLR (no comercial) | Hugging Face, MLX |
| FastFrames-S (Apple, original) | no disponible | misma arquitectura de streaming | BF16 | Apple AMLR (no comercial) | Hugging Face, apple/FastFrames-S |
| FastFrames-S bf16 MLX (mlx-community) | no disponible | misma arquitectura de streaming | BF16 | Apple AMLR (no comercial) | Hugging Face, mlx-community |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generacion de video (por ejemplo, variantes de difusion texto-a-video de otros laboratorios) en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia Apple AMLR: uso permitido unicamente para investigacion cientifica no comercial. El uso comercial requiere autorizacion expresa de Apple.
- Derivacion no oficial: no esta respaldada por Apple; el autor es cyberdes-security y los pesos provienen de una revision concreta del port comunitario.
- Perdida de fidelidad por cuantizacion: el DiT en Q4 alcanza solo 17,90 dB de PSNR frente a BF16 en el prompt del zorro, lo que implica diferencias visibles de pixeles; Q8 mejora hasta 22,43 dB pero sigue por debajo de la referencia.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir contenido incoherente con el prompt, artefactos temporales o movimiento no fisico, especialmente con prompts ambiguos.
- Idiomas: no se documenta la cobertura linguistica del codificador umT5-XXL en esta variante ni se garantiza calidad fuera del ingles.
- Contexto limitado: la ventana de historia es de 2 o 4 pasos latentes y los clips son de 17 fotogramas (aproximadamente un segundo a 16 fps), insuficiente para video largo sin estrategias adicionales.
- Dependencia de hardware Apple: no hay soporte documentado para CUDA ni otras GPU, lo que limita el despliegue en infraestructura convencional.
- Componentes con licencias distintas: generador, umT5 y tokenizer bajo Apache 2.0, mientras que refinador y decodificador de pixeles son componentes Apple AMLR; conviene revisar la compatibilidad antes de redistribuir.
- Ausencia de datos de entrenamiento y de evaluacion estandar: no se puede verificar sesgo, calidad global ni robustez con benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberdes-security/FastFrames-S-mobile-mlx
- Modelo original de Apple: https://huggingface.co/apple/FastFrames-S
- Port MLX comunitario en BF16: https://huggingface.co/mlx-community/FastFrames-S-bf16-mlx
- Articulo FastFrames (arXiv): https://arxiv.org/abs/2611.23226
- Licencia Apple AMLR: https://huggingface.co/cyberdes-security/FastFrames-S-mobile-mlx/blob/main/LICENSE-APPLE-AMLR
- Citacion y model card de Apple: https://huggingface.co/apple/FastFrames-S#citation
