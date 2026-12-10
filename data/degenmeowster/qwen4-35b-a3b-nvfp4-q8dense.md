# degenmeowster/Qwen4-35B-A3B-NVFP4-q8dense

## Resumen

Qwen4-35B-A3B-NVFP4-q8dense es una conversion a formato GGUF del modelo Qwen4-35B-A3B en su variante NVFP4 publicada por RadixArk. El autor del repositorio, degenmeowster, presenta este artefacto como una build "Ember" orientada al motor de inferencia HIP sobre GPUs AMD de las familias RDNA 3, 3.5 y 4. Se trata, por tanto, de un derivado de terceros y no de una publicacion oficial de Qwen ni de RadixArk.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. El repositorio declara 56.376.752.001 parametros totales reales en safetensors, lo que refleja el recuento completo de expertos enrutados mas las capas densas y la tabla de embeddings por capa. La longitud de contexto no aparece documentada en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un MoE de gran tamano con expertos cuantizados a NVFP4 en hardware AMD mediante HIP, un nicho poco cubierto por las distribuciones GGUF convencionales; por otro, ilustra las particularidades de las conversiones hibridas que mezclan NVFP4, Q8_0, BF16 y FP8-E4M3 en un mismo fichero. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados NVFP4 |
| Parametros totales | 56.376.752.001 (recuento real en safetensors); 35B nominales, 3B activos |
| Parametros activos | Aproximadamente 3.000 millones por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (120 tensores de expertos), Q8_0 (260 tensores densos), BF16 (338 tensores), F8_E4M3 (1 tabla PLE), F32 (576 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero de 43.718.486.752 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: las capas de expertos enrutados se almacenan en NVFP4 (formato de punto flotante de 4 bits con escalado por bloque, procedente de ModelOpt), mientras que las capas densas, los bloques SSM/hc/ple, la compuerta de enrutamiento (ffn_gate_inp) y los expertos de la capa 40 se conservan en BF16. La tabla de embeddings por capa (per_layer_token_embd) se preserva en FP8-E4M3 con 20.480.458.752 bytes, un componente que domina el tamano del fichero y que conviene tener en cuenta al planificar memoria.

El proceso de conversion parte de los safetensors NVFP4 calibrados de RadixArk/Qwen4-35B-A3B-NVFP4 y emplea convert_hf_to_gguf.py con outtype auto para el reempaquetado sin perdida de los expertos NVFP4, seguido de llama-quantize --pure con overrides por tensor (commit de llama.cpp 2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737). No se documentan en la informacion disponible ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado text-generation y la etiqueta conversational.
- Razonamiento y codigo: capacidades esperables en la familia Qwen4, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: los idiomas no estan declarados en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Ejecucion en hardware AMD mediante el motor Ember HIP, con soporte declarado para RDNA 3, 3.5 y 4.

## Casos de uso

- Inferencia local en GPUs AMD: el artefacto esta pensado para el motor Ember HIP sobre RDNA 3/3.5/4, de modo que permite desplegar un MoE de 35B nominales en estaciones de trabajo con graficas Radeon cuando las distribuciones GGUF convencionales no cubren ese backend.
- Servicio de generacion de texto conversacional: al estar etiquetado como conversational y text-generation, encaja en endpoints de chat multi-turno, siempre que se valide la ventana de contexto real antes de fijar politicas de truncado.
- Prototipado de pipelines con cuantizacion mixta: la mezcla de NVFP4, Q8_0, BF16 y F8_E4M3 en un mismo fichero sirve para evaluar el impacto de cada precision en calidad y velocidad dentro de un mismo modelo.
- Investigacion sobre cuantizacion de expertos: permite medir como afecta el reempaquetado NVFP4 sin perdida de los expertos enrutados frente a alternativas como Q4_K_M o Q8_0 en el resto de tensores.
- Despliegue en entornos con memoria limitada: el fichero de 43,7 GB es mas compacto que una version BF16 completa, lo que facilita su alojamiento en nodos con 48 GB o 64 GB de VRAM.
- Evaluacion comparativa de backends: util para contrastar el rendimiento de Ember HIP frente a llama.cpp con backend CUDA o ROCm sobre el mismo modelo base.
- Reproduccion de builds de terceros: sirve como referencia para auditar el proceso de conversion documentado (comandos, overrides por tensor y commit de llama.cpp).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 43,7 GB, por lo que se necesita al menos esa cantidad mas el espacio de contexto y buffers; en la practica, un minimo de 48 GB de VRAM o memoria unificada.
- GPU recomendadas: aceleradores AMD RDNA 3/3.5/4 con 48 GB o mas (por ejemplo, Radeon Pro W7900 con 48 GB o Instinct MI300X con 192 GB). En el ecosistema NVIDIA, A100 de 80 GB o H100 de 80 GB permitirian alojar el modelo, aunque el motor Ember HIP esta orientado a AMD.
- Cabe en GPU de consumo: no de forma completa; una RTX 4090 con 24 GB o una RX 7900 XTX con 24 GB no pueden alojar el fichero de 43,7 GB sin offloading a RAM del sistema.
- Opciones de despliegue: motor Ember HIP (objetivo principal); llama.cpp con backend ROCm o CUDA como alternativa; vLLM y TGI no estan documentados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-q8dense (este) | 56,4B reales / 3B activos | no disponible | GGUF mixto (NVFP4, Q8_0, BF16, F8_E4M3) | Apache 2.0 | Repositorio de terceros, 0 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B nominales / 3B activos | no disponible | Safetensors NVFP4 calibrado | no disponible en la informacion | Repositorio origen de la conversion |
| Qwen/Qwen4-35B-A3B | 35B nominales / 3B activos | no disponible | Safetensors (BF16 presumiblemente) | no disponible en la informacion | Repositorio oficial de Qwen |

La comparativa se limita a los tres artefactos citados en la model card, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto derivado: no es una publicacion oficial de Qwen ni de RadixArk; el autor declara explicitamente que se trata de un trabajo derivado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.
- Idiomas no declarados: no se puede garantizar cobertura multilingue sin pruebas adicionales.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada por esta build, lo que impide dimensionar politicas de truncado en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta conversion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Dependencia de hardware: el objetivo es el motor Ember HIP sobre AMD RDNA 3/3.5/4; en otros backends el rendimiento y la compatibilidad no estan garantizados.
- Complejidad de la cuantizacion mixta: la combinacion de NVFP4, Q8_0, BF16 y F8_E4M3 exige kernels que soporten todos los formatos; un backend incompleto puede degradar la calidad o fallar en la carga.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la variante NVFP4 de RadixArk antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/degenmeowster/Qwen4-35B-A3B-NVFP4-q8dense
- Modelo origen NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
