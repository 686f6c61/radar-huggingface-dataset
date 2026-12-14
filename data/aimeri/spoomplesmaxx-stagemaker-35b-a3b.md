# aimeri/spoomplesmaxx-stagemaker-35B-A3B

## Resumen

spoomplesmaxx-stagemaker-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba Qwen, especializado en roleplay y escritura creativa. Lo desarrolla el usuario aimeri y se distribuye bajo licencia Apache 2.0. El modelo parte de una variante intermedia del propio autor (Qwen4-35B-A3B-heretic-uncensored), que a su vez deriva del Qwen4-35B-A3B original. Su proposito es generar narrativa y dialogos de personaje con coherencia multi-turno y baja tasa de rechazo, orientado a plataformas de rol conversacional como SillyTavern.

Arquitectonicamente es un transformer de mezcla de expertos (MoE) con 256 expertos y 8 activos por token, lo que supone unos 3B parametros efectivos por token sobre un total nominal de 35B. Incorpora 40 capas, de las cuales 30 son DeltaNet (atencion lineal) y 10 de atencion completa, ademas de 4 flujos de hiper-conexion y una tabla de embeddings n-gram de 20B. El contexto de entrenamiento fue de 24.576 tokens empaquetados, sin modificar la ventana larga del modelo base.

El interes actual del modelo reside en su enfoque de entrenamiento: un LoRA de rango 64 sobre proyecciones de atencion, DeltaNet e hiper-conexion, y rango 8 sobre los expertos enrutados, fusionado en pesos bf16. El autor reporta mejoras sustanciales de NLL frente al base en todos los tramos de posicion, lo que indica una adaptacion fuerte al dominio del rol y la ficcion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas hibridas DeltaNet (atencion lineal) y atencion completa |
| Parametros totales | 35B (MoE); 56.823.261.843 parametros segun metadatos del Hub |
| Parametros activos | ~3B por token (8 de 256 expertos) |
| Longitud de contexto | Entrenado a 24.576 tokens; ventana larga del base sin cambios (no se especifica el maximo exacto) |
| Tipos de cuantizacion | GGUF estatico e imatrix (repositorios separados); pesos originales en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen4-35B-A3B: 40 capas, de las que 30 son DeltaNet (mecanismo de atencion lineal) y 10 de atencion completa, con 4 flujos de hiper-conexion y una tabla de embeddings n-gram de 20B parametros adicionales. El vocabulario es de 248.320 tokens con los tokens ChatML propios de Qwen4, sin anadir ninguno. La torre de vision del modelo base se mantiene sin cambios, aunque el autor indica que no se ha probado con imagenes. Tambien se conserva la cabeza de borrador (MTP) del base, sin reentrenar.

El entrenamiento consistio en un LoRA con rango 64 y alfa 64 sobre proyecciones de atencion, DeltaNet e hiper-conexion, y rango 8 sobre los expertos enrutados, posteriormente fusionado en pesos bf16. Se ejecuto con Unsloth 2026.12.5 y transformers 5.27.0 sobre una unica GPU H200, con secuencias de 24.576 tokens empaquetadas y enmascaradas por conversacion, lotes de 64 secuencias (~1,57M tokens por paso), optimizador AdamW, learning rate 2e-4 con decaimiento coseno, 3% de warmup y weight decay 0.01 en bf16. El corpus de entrenamiento consta de 667.332 conversaciones y 755M tokens, de los cuales 324M fueron supervisados; en total se procesaron aproximadamente 1.100M tokens.

## Capacidades

- Generacion de texto narrativo y dialogos de personaje con coherencia multi-turno, optimizado para roleplay.
- Escritura creativa: ficcion, descripcion de escenas y continuidad narrativa.
- Formato de prompt ChatML con plantilla embebida (`chat_template.jinja`), compatible con frontends que hablan ChatML.
- Sin canal de razonamiento: el modelo nunca escribe etiquetas think, lo que simplifica el parseo en produccion.
- Tasa de rechazo reducida: 6 de 100 prompts daninos rechazados segun conteo por palabras clave, frente a 3 del modelo base.
- Capacidad de vision heredada del base, no validada por el autor.
- Soporte unicamente en ingles.
- No se documenta soporte explicito de tool calling ni de uso como agente multi-paso.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta disenado para conectarse via Text Completion con plantilla ChatML, con temperatura 1.0, top_p 0.95 y top_k 20; conviene fijar la respuesta en 512 tokens o mas porque aproximadamente 1 de cada 8 respuestas supera los 300 tokens por defecto.
- Escritura creativa asistida: generacion de ficcion por capitulos o escenas, aprovechando la ventana de 24.576 tokens para mantener continuidad con material previo extenso.
- Simulacion de personajes en videojuegos o experiencias interactivas: su baja tasa de rechazo y su permanencia en personaje lo hacen adecuado para NPCs con personalidad definida mediante tarjeta de sistema.
- Prototipado de narrativa ramificada: generacion de ramas alternativas de una historia manteniendo el tono y los personajes a lo largo de multiples turnos.
- Generacion de contenido para comunidades de escritura: borradores de dialogos y descripciones que el autor humano revisa y pule.
- Experimentacion en investigacion sobre alineacion y censura: al ser un finetune sobre una variante "uncensored" con licencia Apache 2.0, sirve para estudiar el comportamiento de rechazo y sus consecuencias, siempre con moderacion propia.
- Despliegue en local con llama.cpp: los cuantizados GGUF estaticos e imatrix permiten ejecucion en hardware de consumo, util para pruebas offline de rol.

## Benchmarks y rendimiento

El autor publica NLL (negative log-likelihood) sobre los tokens supervisados del split de validacion del corpus, agrupado por posicion:

| Modelo | NLL 0-2K | NLL 2-4K | NLL 4-8K | NLL 8K+ |
|---|---|---|---|---|
| Base | 2.012 | 1.652 | 1.486 | 2.141 |
| Stagemaker | 1.474 | 1.166 | 1.062 | 1.426 |

Ademas, en la bateria multi-turno de 24 episodios, 16 pasan las seis puertas de evaluacion (bateria de bucles y bloqueos del corpus de entrenamiento). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo ocupa 113,7 GB, por lo que la inferencia en precision completa requiere del orden de 110-120 GB de VRAM; encaja en una H200 (141 GB) o en configuraciones multi-GPU como 2x A100 80GB o 4x RTX 4090.
- Cuantizaciones GGUF: los repositorios estatico e imatrix permiten reducir el peso hasta rangos que caben en una sola GPU de consumo, aunque el autor no publica tamanos concretos por cuantizacion.
- GPU recomendadas: H200 para entrenamiento (asi se entreno) e inferencia bf16; A100 80GB en configuracion multiple; RTX 4090 solo con cuantizaciones GGUF agresivas.
- Despliegue: vLLM con una build nightly que soporte Qwen4, usando `--trust-remote-code`, `--tokenizer-mode hf` y `--max-model-len 32768`; llama.cpp con soporte Qwen4 para los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| spoomplesmaxx-stagemaker-35B-A3B | 35B (MoE) | ~3B | 24.576 entrenamiento | Apache 2.0 | Finetune de rol y ficcion |
| Qwen4-35B-A3B (base) | 35B (MoE) | ~3B | Ventana larga sin especificar | Apache 2.0 | Modelo generalista de partida |
| Qwen4-35B-A3B-heretic-uncensored | 35B (MoE) | ~3B | Igual que el base | Apache 2.0 | Variante intermedia sin censura |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria; la unica comparacion publicada es la NLL frente al modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion propio de un modelo generativo de ficcion; no debe usarse como fuente factual.
- Disenado explicitamente para adultos y para permanecer en personaje, con solo 6 de 100 rechazos ante prompts daninos: requiere moderacion externa en cualquier despliegue publico.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el cumplimiento normativo son responsabilidad del desplegador.
- La torre de vision se hereda sin reentrenar y no ha sido probada con imagenes.
- La cabeza MTP no se reentreno, por lo que la decodificacion especulativa puede no rendir como en el base.
- El contexto de entrenamiento es de 24.576 tokens; aunque la ventana larga del base se mantiene, el rendimiento mas alla de esa longitud no esta validado.
- Requiere builds especificas de vLLM (nightly) o llama.cpp con soporte Qwen4, lo que limita la compatibilidad con stacks estandar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
- GGUF estatico: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- GGUF imatrix: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Modelo base intermedio: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
