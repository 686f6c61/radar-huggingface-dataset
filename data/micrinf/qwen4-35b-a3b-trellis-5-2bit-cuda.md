# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Cuda es una cuantizacion de 5,2 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Micrinf y disenada para ejecutarse con el runtime Micrinf (v0.3.3 o superior) sobre GPU NVIDIA. El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del identificador. Esta edicion emplea un esquema de cuantizacion propietario basado en trellis (codigos mul1 con escalado alfa por tasa, trellis tail-biting y pasos de 7 y 8 bits) que reduce los pesos del modelo a 25,8 GB de pesos base y 49,7 GB de descarga total.

La relevancia de esta ficha radica en que combina una cuantizacion agresiva con decodificacion especulativa (MTP, multi-token prediction) y una tabla n-gram de 21,1 GB, lo que permite ejecutar un MoE de 35B en GPUs de consumo con 32 GB de VRAM en modo Resident, o en GPUs mas pequenas con 48 GB de RAM de sistema en modo Offload. El modelo esta orientado a un publico muy especifico: desarrolladores que despliegan LLM locales en Linux con CUDA, incluyendo placas Jetson AGX Thor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con MTP (multi-token prediction) y tabla n-gram auxiliar |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 5,2 bits (codigos mul1, 7 y 8 bits por paso, escalado alfa por tasa); pesos densos en trellis mul1 8 bits; proyecciones hyper-connection convertidas a INT8 (grupo 128) en carga; tabla n-gram en trellis 8 bits |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propietario trellis de Micrinf; no compatible con GGUF ni con vLLM estandar) |

Datos adicionales de la model card: tamano en disco de 49,7 GB; pesos base 25,8 GB; expertos 22,17 GB; densos + lm_head + MTP 3,63 GB; MTP 0,46 GB; tabla n-gram 21,1 GB con 2,2 GB de tier residente; dos cabezas lm_head (`korean` y `global`) en un mismo archivo; tamano del repositorio en Hugging Face 98,7 GB.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que lo situa en la categoria de MoE de alta eficiencia computacional. La cuantizacion de Micrinf no modifica la arquitectura sino que reemplaza el almacenamiento de pesos por codigos trellis: los expertos usan un codebook mul1 con escalado alfa por tasa de bits y trellis tail-biting en pasos de 7 y 8 bits; los pesos densos, lm_head y MTP se almacenan en trellis mul1 a 8 bits y se ejecutan directamente desde sus codigos mediante kernels dense directos, sin copia FP16 intermedia. Las proyecciones hyper-connection se convierten a INT8 (grupo 128) en el momento de la carga.

La edicion incorpora una tabla n-gram de 21,1 GB en formato trellis de 8 bits con registros de 132 bytes, que actua como mecanismo auxiliar de decodificacion especulativa junto con el modulo MTP de 0,46 GB. El lm_head incluye dos cabezales diferenciados (`korean` y `global`) en un unico archivo, lo que sugiere un ajuste especifico para el idioma coreano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y generacion de codigo (el modelo base Qwen4 es un modelo generalista; la model card no detalla capacidades especificas).
- Decodificacion especulativa acelerada mediante MTP y tabla n-gram, lo que reduce la latencia de generacion.
- Dos cabezales lm_head (`korean` y `global`) que permiten ajustar el sesgo de salida hacia el coreano o hacia un vocabulario global.
- Compatibilidad con API local compatible con OpenAI y Anthropic a traves del runtime Micrinf, lo que habilita integracion con herramientas de programacion (coding tools).
- Soporte de despliegue en Jetson AGX Thor (modo Resident) y en GPUs RTX 30xx o superiores (modo Resident u Offload).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada (la model card no las menciona).

## Casos de uso

- Despliegue local de un MoE de 35B en Jetson AGX Thor: el modo Resident mantiene el modelo completo en memoria (25,8 GB de pesos base) y permite inferencia offline en dispositivos embebidos con GPU integrada, ideal para prototipado en robotica o edge computing.
- Asistente de programacion local en estaciones de trabajo Linux: el runtime Micrinf expone una API compatible con OpenAI y Anthropic, de modo que herramientas como editores o agentes de codigo pueden conectarse sin cambios en el cliente, aprovechando la decodificacion especulativa para reducir latencia.
- Inferencia en GPU de consumo con 32 GB de VRAM (RTX 3090, 4090, 5090): el modo Resident cabe en 32 GB de VRAM, lo que permite ejecutar el modelo sin offload y con throughput estable para tareas de chat y generacion de codigo.
- Inferencia en GPU con menos VRAM y 48 GB de RAM de sistema: el modo Offload mantiene el almacen de expertos en RAM y carga en VRAM solo los expertos mas usados, habilitando el modelo en GPUs de 16-24 GB a costa de mayor latencia.
- Procesamiento de texto en coreano e ingles: los dos cabezales lm_head permiten servir aplicaciones bilingues con sesgo ajustable, util en productos dirigidos al mercado coreano o a documentacion tecnica bilingue.
- Evaluacion de calidad de cuantizacion: investigadores pueden reproducir la metrica KLD-11 del autor (382 documentos en 11 dominios, comparacion contra vLLM BF16) para validar el impacto de la cuantizacion trellis frente a GGUF IQ1/IQ2 de Unsloth o GSQ-RCO de ISTA.
- Servicio de generacion de texto en pipelines de CI/CD: la API local compatible con OpenAI permite integrar el modelo en pruebas automatizadas de generacion de codigo o documentacion sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card publica la metrica KLD-11 (divergencia KL con teacher forcing frente a vLLM BF16, 382 documentos en 11 dominios, top-63 tokens mas un bucket residual, ponderada por numero de posiciones). Los valores disponibles para esta edicion y modelos comparables son:

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Top-1 agreement (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Micrinf 1.9bit-Cuda | 9,8 GB | 0,3540 | 80,0 % |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Cuda | 12,6 GB | 0,1943 | 85,1 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |

El autor indica que 5.2bit-Cuda es la edicion CUDA con el KLD mas bajo de las tres publicadas por Micrinf, pero el valor numerico concreto de 5.2bit-Cuda no aparece en el fragmento de model card proporcionado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en modo Resident: 32 GB o mas de VRAM (pesos base 25,8 GB mas tabla n-gram residente de 2,2 GB y overhead de runtime).
- VRAM estimada en modo Offload: GPU con menos de 32 GB de VRAM acompanada de al menos 48 GB de RAM de sistema; los expertos residen en RAM y solo los mas usados se cargan en VRAM.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident), RTX 30xx o superiores con 32 GB de VRAM (RTX 3090, RTX 4090, RTX 5090 en modo Resident), GPUs de 16-24 GB con 48 GB de RAM (modo Offload).
- Almacenamiento: 49,7 GB en disco para los pesos descargados; el repositorio completo en Hugging Face ocupa 98,7 GB.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.3.3 o superior (motor CUDA para Linux); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato trellis es propietario y requiere kernels dense directos y el codebook mul1.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa via MTP y tabla n-gram esta disenada para reducir la latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-11 `global` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micrinf Qwen4-35B-A3B-Trellis-5.2bit-Cuda (este) | 35B totales / 3B activos | no disponible | no disponible en el fragmento | Apache 2.0 | Solo runtime Micrinf v0.3.3+ (Linux CUDA) |
| Micrinf Qwen4-35B-A3B-Trellis-2.5bit-Cuda | 35B / 3B | no disponible | 0,1943 | Apache 2.0 | Solo runtime Micrinf (Linux CUDA) |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ2_XXS) | 35B / 3B | no disponible | 0,2834 | Apache 2.0 | GGUF, compatible con llama.cpp y Ollama |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ2_S) | 35B / 3B | no disponible | no disponible en el fragmento | Apache 2.0 | GGUF, compatible con llama.cpp |

La comparativa muestra que las ediciones Micrinf de 2.5 bits obtienen mejor KLD que las GGUF IQ1/IQ2 de Unsloth con pesos base similares (12,6 GB frente a 11,9 GB), a cambio de requerir un runtime propietario. La edicion 5.2bit-Cuda prioriza fidelidad frente a tamano (25,8 GB de pesos base frente a 12,6 GB de la 2.5bit), por lo que su publico objetivo es distinto: equipos con 32 GB de VRAM o Jetson Thor que buscan maxima calidad dentro de un presupuesto de memoria fijo.

## Limitaciones y advertencias

- Dependencia total del runtime Micrinf v0.3.3 o superior: el formato trellis con codebook mul1, `max_rate_code -1` y kernels dense directos no se puede abrir con vLLM, llama.cpp, Ollama, TGI ni con versiones anteriores de Micrinf (v0.3.2 o inferior).
- La revision anterior del repositorio (INT8 denso, FP8 n-gram) solo esta disponible bajo el tag git `legacy-pre-mul1c` para Micrinf v0.2.6 a v0.3.2; quien descargue la rama principal obtiene la version nueva.
- Idiomas limitados a coreano e ingles; no hay soporte declarado para castellano ni otros idiomas, lo que restringe su uso en aplicaciones en espanol.
- La cuantizacion a 5,2 bits introduce degradacion respecto al BF16 original; el autor reporta KLD-11 como metrica de fidelidad, pero no se publican evaluaciones de tareas (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto real en calidad.
- El modelo base Qwen4-35B-A3B puede presentar sesgos y alucinaciones propios de los LLM; la cuantizacion agresiva puede amplificar estos efectos, especialmente en contextos largos o dominios especializados.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de trabajo que dependan de ventanas largas.
- El modo Offload requiere al menos 48 GB de RAM de sistema y depende del patron de acceso a expertos; cargas con alta dispersion de expertos pueden degradar la latencia de forma significativa.
- El repositorio ocupa 98,7 GB en Hugging Face aunque la descarga son 49,7 GB, lo que puede afectar a entornos con cuotas de almacenamiento ajustadas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Micrinf exige revisar la licencia de dicho runtime para despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf (repositorio): https://github.com/Micrinf/micrinf
- Documentacion CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edicion Micrinf 1.9bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda
- Edicion Micrinf 1.9bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Edicion Micrinf 2.5bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edicion Micrinf 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edicion Micrinf 3.8bit-Mac (logo referenciado): https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- GGUF de Unsloth (comparativa): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab (comparativa): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
