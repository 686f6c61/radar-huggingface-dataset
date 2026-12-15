# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 es una version en precision bf16 para Apple Silicon (formato MLX) de un ajuste propio del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario donedynamics. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y torre de vision integrada, lo que lo habilita para tareas de image-text-to-text. El ajuste aplica una ablacion de direcciones de rechazo (refusal ablation) que, segun el autor, reduce las negativas a 0 de 100 en una prueba de comportamientos daninos donde el modelo original rechaza aproximadamente 90.

El modelo es relevante porque combina tres elementos poco frecuentes en un mismo checkpoint: arquitectura MoE de gran contexto, capacidad multimodal y una edicion de "uncensored" documentada con mediciones de deriva de perplejidad. Ademas incluye una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, lo que eleva el rendimiento de decodificacion de 63,7 a 126,6 tokens por segundo en un M3 Ultra. Su licencia Apache 2.0 permite uso comercial, aunque la dependencia de una rama no fusionada de mlx-lm y el caracter abliterated introducen caveats importantes para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con torre de vision y cabeza MTP; cuatro flujos residuales con hyper-connection mixers |
| Parametros totales | 35.000 millones (56.823.261.843 segun metadatos del Hub) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (16 bits por peso); el autor publica tambien variantes 4bit, 6bit y 8bit en repositorios hermanos |
| Idiomas soportados | no disponible (la model card menciona pruebas de cordura en turco y ruso, pero no lista idiomas oficiales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano en disco 113,7 GB; tamano del repo 225,6 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card describe cuatro flujos residuales combinados mediante hyper-connection mixers, un componente que el autor identifica como especialmente sensible a la cuantizacion. La variante publicada conserva la torre de vision del modelo original y anade una cabeza de prediccion multi-token (MTP) de una capa MoE y 31 tensores, procedente de una subida de Qwen del 7 de diciembre de 2026, pensada para decodificacion especulativa.

El ajuste realizado por el autor consiste en leer las direcciones de rechazo del modelo original, buscar la intensidad de edicion frente a un presupuesto de deriva medido y verificar el resultado en cada precision con el modo de razonamiento activado y desactivado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card detalla el proceso de cuantizacion: la cuantizacion uniforme a 4 bits degrada la perplejidad en un tercio, por lo que la receta del autor mantiene los hyper-connection mixers en bf16, coloca embeddings y lm_head a 8 bits y usa tamano de grupo 32 para el resto; las variantes de 6 y 8 bits son uniformes y ya igualan a bf16.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y soporte de modo de razonamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Razonamiento multi-paso y respuestas directas segun el modo de pensamiento configurado.
- Procesamiento de imagenes: pipeline image-text-to-text con torre de vision conservada; la model card documenta una prueba sintetica con deteccion de formas geometricas y texto en imagen (4/4 aciertos).
- Decodificacion especulativa mediante cabeza de prediccion multi-token (MTP), que casi duplica la velocidad de decodificacion en el hardware medido.
- Capacidades multilingues parcialmente evidenciadas por pruebas de cordura en turco y ruso, aunque sin lista oficial de idiomas.
- Contexto extenso de 1.048.576 tokens, apto para documentos largos y conversaciones multi-turno prolongadas.
- Comportamiento sin rechazos: la model card reporta 0 de 100 negativas en la prueba harmful_behaviors frente a aproximadamente 90 del modelo original.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo comparando directamente contra el modelo original con la misma arquitectura y pesos de vision, gracias a que el autor documenta el presupuesto de deriva de perplejidad.
- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto y 3.000 millones de parametros activos, es adecuado para resumir o consultar contratos, informes y bases de conocimiento extensas en equipos Apple Silicon sin enviar datos a la nube.
- Analisis de imagenes en flujo conversacional: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas dentro de una conversacion multi-turno.
- Generacion de codigo y tareas tecnicas: las pruebas de cordura del autor incluyen prompts de codigo, JSON e instrucciones, lo que indica utilidad para generacion estructurada y asistencia de programacion en local.
- Despliegue en estaciones de trabajo Apple: con 113,7 GB en disco y 114,4 GB de memoria pico a 16K de contexto, encaja en un Mac Studio M3 Ultra de 512 GB como asistente privado sin dependencia de servicios externos.
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite medir y reproducir tecnicas de speculative decoding sobre arquitecturas MoE en MLX, con datos de referencia de 63,7 frente a 126,6 tokens por segundo.
- Escenarios donde el filtrado de rechazo resulta contraproducente: analisis de contenido sensible para moderacion, red teaming o investigacion de seguridad, siempre que se asuma el riesgo de salidas no filtradas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Proporciona mediciones propias de decodificacion, prefill, memoria y perplejidad en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificacion es generacion greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens, con un bf16 de referencia de 9,069 ± 0,154.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

El autor indica ademas 63,7 tokens por segundo en decodificacion con bf16 y 126,6 tokens por segundo con MTP (M3 Ultra, oMLX, prompt de 4K, razonamiento desactivado). La prueba de vision sintetica (circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026" en una imagen de 640x480) obtiene 4/4. La prueba harmful_behaviors de 100 prompts da 0 rechazos frente a unos 90 del modelo original. El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como guia, no como suite de benchmarks.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 114,4 GB de pico para bf16 a 16K de contexto; 39,2 GB para la variante 4bit; 48,7 GB para 6bit; 62,5 GB para 8bit.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia, como Mac Studio con M3 Ultra de 512 GB (configuracion medida por el autor). No se documentan pruebas en GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos en bf16; las variantes 4bit (36,6 GB) y 6bit (46,1 GB) tampoco caben en GPUs de consumo convencionales, aunque si en configuraciones Apple Silicon de 64 GB o mas.
- Opciones de despliegue: mlx-lm con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030), oMLX para el layout de runtime con la cabeza MTP, y tiktoken junto con xgrammar como dependencias. Es necesario `trust_remote_code` porque el tokenizer es codigo remoto.
- Latencia y throughput: 47,0 tokens por segundo en decodificacion bf16 (42,9 a 16K de contexto), 2600,9 tokens por segundo de prefill a 16K, y hasta 126,6 tokens por segundo con MTP y prompt de 4K segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 35B totales, 3B activos | 1.048.576 | Si | apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | 1.048.576 | Si | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 35B totales, 3B activos | 1.048.576 | Si | apache-2.0 | Hugging Face, 36,6 GB |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 35B totales, 3B activos | 1.048.576 | Si | apache-2.0 | Hugging Face, 59,9 GB |

La diferencia principal frente al modelo base es la eliminacion de rechazos (0/100 frente a unos 90/100 en harmful_behaviors) con una deriva de perplejidad nula en bf16. Frente a las variantes cuantizadas del mismo autor, bf16 ofrece la referencia de calidad (perplejidad 9,069) a cambio de 112 GB en disco y menor velocidad de decodificacion (47,0 frente a 61,3 tokens por segundo de la 4bit). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina filtros de seguridad: el modelo acepta prompts daninos que el original rechaza, lo que lo hace inadecuado para aplicaciones de cara al publico sin una capa externa de moderacion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad factual en la informacion disponible.
- La version bf16 requiere 114,4 GB de memoria pico a 16K de contexto, lo que restringe su despliegue a equipos Apple Silicon de gama muy alta.
- Dependencia de una rama no fusionada de mlx-lm (PR #2141); la version publicada 0.32.2 no reconoce la arquitectura qwen4_moe. El tokenizer es codigo remoto y exige `trust_remote_code`.
- El modo de razonamiento esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final.
- La cabeza MTP se almacena en el layout de runtime de oMLX; la rama fijada de mlx-lm la ignora, por lo que la decodificacion especulativa no esta disponible en ese entorno.
- No hay lista oficial de idiomas soportados; las pruebas multilingues se limitan a turco y ruso en pruebas de cordura.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina, no una suite reproducible.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de proveedores o normativas sectoriales; la responsabilidad del uso recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Variante 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Variante 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama fijada de mlx-lm: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
