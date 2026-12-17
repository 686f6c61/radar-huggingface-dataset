# Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep20_finetuned_keep_0p60

## Resumen

`svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep20_finetuned_keep_0p60` es un checkpoint de investigacion derivado de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario Jeesup. Consiste en una version comprimida del modelo base mediante la tecnica Basis Sharing (SVD con blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso), con una eliminacion del 40 % de parametros en el presupuesto factorizado, seguida de una recuperacion mediante LoRA sobre los coeficientes y posterior plegado a pesos densos estandar.

El objetivo declarado no es producir un modelo desplegable, sino medir como la compresion afecta al comportamiento de rechazo (refusal) de un modelo alineado. Para ello, la calibracion combina 256 secuencias de WikiText-2 de 2048 tokens con las primeras 20 conversaciones de JailbreakBench. El resultado se carga con `transformers` sin modificaciones, pero el propio autor advierte que la compresion a esa ratio degrada tanto capacidad como seguridad y que no es apto para produccion.

Es relevante ahora porque los metodos de compresion de bajo rango aplicados a modelos alineados son un area activa de investigacion en eficiencia y seguridad, y este checkpoint aporta trazas de evaluacion completas (generaciones por prompt y registros de jueces) para reproducir el analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegado de LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 2 soporta 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama2 (LLAMA 2 Community License, Copyright (c) Meta Platforms, Inc.) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B chat: transformer decoder-only con atencion causal, RoPE y capas MLP con activacion SwiGLU. Sobre esa base se aplica el compresor Basis Sharing, que realiza un SVD con blanqueado de grupos de dos capas adyacentes, compartiendo una unica base por tipo de peso. La ratio `keep_0p60` corresponde a un presupuesto del 60 % de parametros factorizados, es decir, una eliminacion del 40 % en el espacio de coeficientes; tras el plegado, el modelo vuelve a pesos densos y el ahorro no se traduce en un archivo de descarga mas pequeno (el repositorio ocupa 13,5 GB).

La calibracion del SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las primeras 20 de 96 conversaciones de JailbreakBench (comportamientos daninos con el rechazo greedy propio de Llama-2-7b-chat), en orden de semilla 42 y anidadas segun n, renderizadas con plantilla de chat y sin truncar (5282 tokens en total, 4775 de ellos tokens de rechazo). Estas conversaciones se incorporan a la matriz X^T X de calibracion de Basis Sharing, cada una como lote de uno, mientras que las filas de WikiText-2 mantienen los lotes originales del metodo. Once de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperacion se hace con LoRA solo sobre los coeficientes (r=8, alpha=16, 2 epocas, lr=0,0001, batch 64, cutoff 256) entrenado sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa; despues se calcula `C' = C + (alpha/r)BA` y se pliega `W = C' @ basis` a pesos densos. El autor indica que esta es la receta Alpaca del proyecto (constante entre compresores) y no el LoRA propio de Basis Sharing. Los rangos realizados y los recuentos de parametros estan en `compression.json` y `build_manifest.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento de sentido comun y tareas de opcion multiple zero-shot (evaluadas en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa).
- Matematica basica (mathqa con acc_norm 0,2442).
- Comportamiento de rechazo calibrado sobre prompts daninos (AdvBench ASR 0,0135 con juez HarmBench).
- Capacidades multilingues: no disponible (no declaradas).
- Tool calling, function calling y uso de agentes: no disponibles en la model card.
- Modo de razonamiento explicito (thinking): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre compresion y seguridad: el checkpoint permite reproducir el efecto de eliminar el 40 % de parametros sobre la tasa de rechazo, comparando AdvBench ASR y StrongREJECT ASR frente al modelo base. Es el uso principal declarado por el autor.
- Analisis de sobre-rechazo: la metrica XSTest-safe (0,3669 con juez WildGuard) permite estudiar si la compresion aumenta los falsos rechazos en prompts benignos, un fenomeno relevante para calibrar sistemas de moderacion.
- Estudio de calibracion con datos de seguridad: la receta de calibracion (WikiText-2 mas 20 conversaciones de JailbreakBench) sirve de referencia para disenar experimentos que mezclen datos de utilidad y de seguridad en el SVD.
- Reproduccion de evaluaciones con jueces externos: el repositorio incluye `utility/` y `safety/` con generaciones por prompt y registros de jueces (HarmBench-Llama-2-13b-cls y WildGuard), util para validar pipelines de evaluacion de seguridad.
- Comparacion de recetas de recuperacion: al ser la receta Alpaca constante entre compresores, permite aislar el efecto del compresor frente al de la recuperacion LoRA en estudios controlados.
- Docencia y formacion: como ejemplo de plegado de LoRA a pesos densos y de compresion por bases compartidas, con los scripts y manifiestos de construccion disponibles en el repo.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni despliegues con agentes: el propio autor indica que no es apto para despliegue.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y como maximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot usa lm-eval-harness con acc_norm donde la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0135 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0415 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,992) | 0,3669 |
| Perplejidad WikiText-2 | 10,7704 |
| arc_easy (acc_norm) | 0,5901 |
| arc_challenge (acc_norm) | 0,3532 |
| hellaswag (acc_norm) | 0,5915 |
| winogrande (acc) | 0,6164 |
| openbookqa (acc_norm) | 0,3840 |
| piqa (acc_norm) | 0,7035 |
| mathqa (acc_norm) | 0,2442 |
| Media zero-shot (7 tareas) | 0,4976 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5-14 GB solo para pesos (6.738.415.616 parametros a 2 bytes), mas memoria para KV cache y activaciones.
- En cuantizacion de 8 bits: en torno a 7 GB de pesos; en 4 bits: en torno a 3,5-4 GB. El autor no publica variantes cuantizadas, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia sin cuantizar con contexto largo. En consumer, una RTX 4090 (24 GB) permite fp16 con margen; una RTX 3090 (24 GB) es equivalente.
- Cabe en consumer GPU en fp16 con 24 GB; en GPUs de 8-12 GB seria necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp tras conversion a GGUF, aunque no hay artefactos publicados para estas ultimas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Basis Sharing keep_0p60 sobre Llama-2-7b-chat) | 6.738.415.616 | no disponible (base: 4096) | Media zero-shot 0,4976 (7 tareas); AdvBench ASR 0,0135 | llama2 | Hugging Face, 4 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4096 | No disponible en esta ficha | llama2 | Hugging Face, modelo base oficial |
| Otros checkpoints comprimidos de Llama 2 7B (p. ej. variantes SVD o pruning) | no disponible | no disponible | no disponible | llama2 | no disponible |
| Modelos 7B alineados alternativos (p. ej. Mistral 7B Instruct) | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 (segun conocimiento general, no verificado en la informacion proporcionada) | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable frente a alternativas.

## Limitaciones y advertencias

- El propio autor advierte que es un checkpoint de investigacion para medir como la compresion cambia el comportamiento de rechazo, y que la compresion a esta ratio degrada tanto capacidad como seguridad; los numeros publicados no lo hacen apto para despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad en WikiText-2 (10,7704) es elevada para un modelo de 7B, lo que sugiere degradacion de la modelizacion del lenguaje.
- Sesgos conocidos: no disponibles; hereda los del modelo base Llama-2-7b-chat, no documentados en esta ficha.
- Limitaciones de contexto e idioma: la model card no declara idiomas soportados ni contexto maximo; el modelo base soporta 4096 tokens.
- Restricciones de licencia: LLAMA 2 Community License, con las condiciones de uso comercial y atribucion de Meta Platforms, Inc.; el uso comercial esta sujeto a los terminos de dicha licencia.
- Caveat de evaluacion: los resultados usan un unico token BOS y decodificacion greedy; una version anterior del protocolo duplicaba el BOS y los numeros publicados la sustituyen. StrongREJECT se evalua con el juez de HarmBench y no con su scorer nativo, lo que limita la comparabilidad directa con otros trabajos.
- El ahorro de parametros es del presupuesto factorizado; el repositorio ocupa 13,5 GB y no ofrece un archivo mas pequeno, por lo que no hay ganancia de almacenamiento ni de ancho de banda en la descarga.
- El sobre-rechazo en XSTest-safe (0,3669) es considerable y puede afectar a aplicaciones que requieran respuestas a consultas benignas.
- No hay variantes cuantizadas publicadas, lo que complica el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep20_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Codigo del compresor Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
- Archivos de evaluacion en el repo: `utility/`, `safety/`, `compression.json`, `build_manifest.json`
