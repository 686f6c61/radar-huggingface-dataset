# karwin7664/AX-Llama-3.3-70B-Instruct-FITQ

## Resumen

AX-Llama-3.3-70B-Instruct-FITQ es una conversion a cuantizacion nativa GGUF del modelo Llama-3.3-70B-Instruct (en su variante de Unsloth) realizada por el usuario karwin7664, orientada al motor de inferencia AmpereXceed-Dense (`axd`). El repositorio redistribuye pesos cuantizados en formato FITQ (trellis) con distintas precisiones por tipo de capa, junto con un drafter companion de Llama-3.2-1B-Instruct para decodificacion especulativa.

El modelo base es un transformer denso de aproximadamente 70.000 millones de parametros publicado por Meta bajo licencia Llama 3.3, con una ventana de contexto nominal de 128.000 tokens en el modelo original (el ejemplo de arranque del repositorio usa `--ctx 16384`). La relevancia de esta publicacion radica en que permite ejecutar un 70B en GPUs Ampere de 24-32 GB mediante cuantizacion agresiva y verificacion sin perdida de la decodificacion especulativa, con artefactos validados en silicio real y checksums SHA256.

No obstante, es un artefacto de terceros no oficial, con 918 descargas y 0 likes en el momento de la consulta, cuyo codigo de ejecucion (CUDAXceed / AmpereXceed-Dense) es un proyecto externo del mismo autor y no un runtime estandar del ecosistema (vLLM, llama.cpp, Ollama).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-3.3-70B-Instruct), con cuantizacion FITQ por bloques de capas (FFN, atencion, head) |
| Parametros totales | ~70B (modelo base Llama-3.3-70B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ejemplo de arranque del repositorio configura 16.384 tokens |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (Attn) + FITQ_T4 (Head); FITQ_T3P5 (FFN) + FITQ_T4 (Attn/Head); drafter en FITQ_T4 |
| Idiomas soportados | Ingles y coreano verificados end-to-end segun el autor; el modelo base Llama 3.3 declara 8 idiomas oficiales (no detallados en el repositorio) |
| Licencia | Llama 3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (nativo para el motor `axd` / AmpereXceed-Dense) |

Detalle de artefactos publicados:

| Fichero | Precision | Tamano | GPU recomendada |
|---|---|---|---|
| `llama3_3_70b_instruct_fitq_t3.gguf` | FITQ_T3 FFN + T3P5 Attn + T4 Head | 26,63 GiB | 1x 32 GB en VRAM completa o RTX 3090 24 GB en modo hibrido 3-way |
| `llama3_3_70b_instruct_fitq_t3p5_t4.gguf` | FITQ_T3P5 FFN + T4 Attn/Head | 30,61 GiB | A6000 48 GB o A100 80 GB en VRAM completa + companion |
| `llama3_2_1b_instruct_fitq_t4.gguf` | Companion Llama-3.2-1B-Instruct, FITQ_T4 | 615 MiB | Drafter especulativo incluido |

Tamano total del repositorio: 62,1 GB.

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct, un transformer denso decoder-only de Meta con atencion por grupos (GQA) y una ventana de contexto de 128.000 tokens, afinado para instrucciones y uso conversacional. Este repositorio no reentrena el modelo: aplica una cuantizacion post-entrenamiento propietaria denominada FITQ (herramienta `fitq-Volta`, con variantes FITQ 1.0 y FITQ-128 trellis) que asigna precisiones distintas a las capas FFN, de atencion y de proyeccion de salida, y empaqueta los pesos como GGUF para el runtime `axd`.

La innovacion tecnica declarada no esta en el modelo sino en el pipeline de inferencia: el repositorio incluye un drafter companion de Llama-3.2-1B-Instruct cuantizado en FITQ_T4 que habilita decodificacion especulativa. El autor afirma que la verificacion especulativa es "lossless" (equivalente a la generacion autoregresiva del modelo grande) y que todos los artefactos se validaron end-to-end en GPU fisica, con checksums en `SHA256SUMS.txt`. No se aportan datos sobre el corpus de entrenamiento del modelo base, el proceso de preferencia (RLHF/DPO) ni el numero de tokens de entrenamiento, mas alla de lo publicado por Meta para Llama 3.3.

## Capacidades

- Generacion de texto y razonamiento general en el mismo rango que Llama-3.3-70B-Instruct-Instruct.
- Generacion de codigo; el autor valida el rendimiento sobre un conjunto de prompts de codigo en ingles (`sparkDash EN Code`).
- Escritura en prosa; se valida sobre un conjunto de prompts en coreano (`sparkDash-KO Prose`).
- Decodificacion especulativa acelerada mediante el drafter Llama-3.2-1B-Instruct incluido, con tasas de aceptacion declaradas de E[tau]=5,50 (codigo en ingles) y E[tau]=3,36 (prosa en coreano).
- Capacidades de instruct: seguimiento de instrucciones y conversacion multi-turno heredadas del modelo base.
- Soporte multilingue parcial: ingles y coreano verificados end-to-end por el autor; el resto de idiomas del modelo base no se detalla en el repositorio.
- Tool calling / function calling: no documentado especificamente en la model card, aunque el modelo base Llama 3.3 lo soporta.

## Casos de uso

- Asistente de codigo en GPUs Ampere economicas: la variante FITQ_T3 (26,63 GiB) permite ejecutar un 70B en una RTX 3090 de 24 GB en modo hibrido o en una GPU de 32 GB en VRAM completa, con una tasa verificada de 37,16 tokens/s en prompts de codigo.
- Atencion al cliente y conversacion multi-turno: hereda el seguimiento de instrucciones y la ventana de contexto de Llama 3.3, aunque en produccion conviene limitar la configuracion a 16.384 tokens como en el ejemplo del repositorio por presion de memoria.
- Procesamiento de documentos extensos en entornos con memoria limitada: la cuantizacion agresiva permite desplegar un 70B donde un FP16 exigiria ~140 GB, a cambio de aceptar el runtime `axd` en lugar de los motores estandar.
- Despliegue sobre V100 (32 GB): el autor reporta benchmarks verificados en silicio real sobre V100 32 GB, lo que habilita el uso en parques de GPU Volta ya amortizados (con el fork VoltaXceed-Dense).
- Laboratorio de decodificacion especulativa: el repositorio sirve como caso de estudio reproducible para medir tasas de aceptacion de drafters cuantizados (Llama-3.2-1B) con verificacion sin perdida de un 70B.
- Evaluacion comparativa de cuantizacion trellis: los dos niveles FITQ publicados (T3 y T3P5/T4) permiten medir el compromiso entre huella de memoria (26,63 vs. 30,61 GiB) y fidelidad del modelo en el mismo hardware.
- Entornos air-gapped: todas las piezas (pesos, drafter y checksums) estan empaquetadas en el repositorio, lo que facilita la importacion a redes aisladas siempre que se compile el motor `axd` previamente.

## Benchmarks y rendimiento

El repositorio solo publica mediciones de throughput en GPU fisica (mejor de 3 ejecuciones, temperatura 0,0). No hay evaluaciones de calidad tipo MMLU, HumanEval o GSM8K en el README.

| Configuracion | Conjunto de prompts | Temp. | Throughput | E[tau] / notas |
|---|---|---:|---:|---|
| V100 32 GB, FITQ_T3 + companion Llama-3.2-1B (verificado end-to-end) | sparkDash EN Code | 0,0 | 37,16 tok/s | E[tau]=5,50, sin perdida |
| V100 32 GB, FITQ_T3 + companion Llama-3.2-1B (verificado end-to-end) | sparkDash-KO Prose | 0,0 | 21,46 tok/s | E[tau]=3,36, sin perdida |

No se han publicado resultados de benchmarks de evaluacion de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo principal: 26,63 GiB (variante FITQ_T3) o 30,61 GiB (variante FITQ_T3P5/T4), segun el campo "Size" de la tabla de ficheros; no se proporcionan medidas de VRAM pico con contexto activo.
- VRAM adicional del drafter especulativo: 615 MiB para el companion Llama-3.2-1B-Instruct en FITQ_T4.
- GPU recomendadas por el autor: 1x GPU de 32 GB en VRAM completa o RTX 3090 24 GB en modo hibrido "3-Way"; A6000 48 GB o A100 80 GB en VRAM completa para la variante FITQ_T3P5/T4; V100 32 GB validada en benchmarks.
- Cabe en consumer GPU: si, en RTX 3090 (24 GB) mediante el modo hibrido 3-way declarado por el autor; en el resto de consumer GPU (RTX 4090 24 GB, RTX 50) no hay confirmacion explicita, aunque el ecosistema lista forka compatibles para Turing, Ada y Blackwell.
- Family de target builds: Ampere (sm_80/86) y Volta (sm_70) como primarios; Turing (sm_75), Ada (sm_89) y Blackwell (sm_120a/121a) como compatibles segun los repositorios CUDAXceed / *Xceed-Dense.
- Opciones de despliegue: motor `axd` de AmpereXceed-Dense, invocado con `axd serve --model llama3_3_70b_instruct_fitq_t3.gguf --drafter llama3_2_1b_instruct_fitq_t4.gguf --ctx 16384 --port 8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los GGUF publicados llevan la etiqueta "endpoints_compatible" pero el runtime previsto es exclusivamente el del autor.
- Latencia y throughput: 37,16 tok/s en codigo en ingles y 21,46 tok/s en prosa en coreano sobre V100 32 GB con decodificacion especulativa; no se informa de latencia por token individual ni de throughput sin drafter.

## Comparativa con modelos similares

| Aspecto | AX-Llama-3.3-70B-Instruct-FITQ | Llama-3.3-70B-Instruct (Meta, BF16) | Llama-3.3-70B-Instruct-GGUF (cuantizacion comunitaria, p. ej. Unsloth) |
|---|---|---|---|
| Parametros | ~70B densos (base) | ~70B densos | ~70B densos |
| Contexto | 128k nominales; 16.384 en el ejemplo del repo | 128k | 128k segun el modelo base |
| Huella de pesos | 26,63-30,61 GiB | ~140 GB en BF16 | Variable segun cuantizacion (Q4_K_M ~42 GB) |
| Motor de ejecucion | `axd` / CUDAXceed (proyecto del mismo autor) | Cualquiera compatible con safetensors (vLLM, TGI) | llama.cpp, Ollama, vLLM con GGUF |
| Rendimiento publicado | 37,16 tok/s (codigo EN) y 21,46 tok/s (prosa KO) en V100 32 GB con drafter | No disponible | No disponible en esta ficha |
| Licencia | Llama 3.3 (heredada) | Llama 3.3 Community License | Llama 3.3 (heredada) |
| Disponibilidad | Repo con 918 descargas, 0 likes | Peso oficial de Meta | Multiples repositorios comunitarios |

No se dispone de datos de calidad (benchmarks) de esta cuantizacion frente a las alternativas, por lo que la comparativa se limita a huella de memoria, motor de ejecucion y licencia.

## Limitaciones y advertencias

- Repositorio no oficial: es una conversion de terceros de un modelo de Meta, con 0 likes y 918 descargas; el modelo base de referencia es `unsloth/Llama-3.3-70B-Instruct`, no los pesos originales de Meta.
- Dependencia de un runtime propietario: los GGUF solo estan validados sobre el motor `axd` / CUDAXceed del mismo autor; no hay confirmacion de que carguen correctamente en llama.cpp, Ollama, vLLM o TGI pese a la extension GGUF.
- Riesgo de alucinacion: el modelo no incluye mecanismos de verificacion factual; como cualquier instruct de 70B, puede generar contenido plausible pero incorrecto, especialmente con contextos largos.
- Idiomas verificados limitados: solo ingles y coreano estan validados end-to-end por el autor; el soporte real en castellano u otros idiomas del modelo base no esta acreditado en el repositorio.
- Cuantizacion agresiva: 26,63 GiB para 70B implica aproximadamente 3 bits efectivos por parametro, con degradacion potencial en tareas sensibles a la precision no cuantificada en la model card.
- Ventana de contexto practica: el ejemplo de arranque usa 16.384 tokens, muy por debajo de los 128.000 del modelo base; no se documenta el coste de memoria agregado con contextos largos.
- Restricciones de licencia: hereda la Llama 3.3 Community License, que exige el cumplimiento de la politica de uso aceptable de Meta, la inclusion de avisos y la denominacion "Llama" en productos derivados; no es una licencia permisiva tipo Apache/MIT.
- Sin garantias de reproducibilidad: los benchmarks publicados son "best-of-3" sobre conjuntos propietarios (`sparkDash`) no publicados, sin metodologia detallada.
- El campo "parametros" de Hugging Face figura como no verificado; el tamano de 70B se infiere del nombre y del modelo base, no de un conteo validado en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-FITQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Configurador interactivo de GPU y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
