# mudler/Qwen4-35B-A3B-APEX-v3-GGUF

## Resumen

Qwen4-35B-A3B-APEX-v3-GGUF es un paquete de cuantizaciones GGUF publicadas por mudler, creador de LocalAI, sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub, lo que sugiere una nomenclatura comercial de "35B" y "A3B" (aproximadamente 3 mil millones de parametros activos) frente al total real de pesos almacenados. El repositorio ofrece cuatro niveles de cuantizacion (Mini, Compact, Balanced y Quality) con tamanos de 27,22 GB a 36,03 GB.

El proyecto APEX, desarrollado por el equipo de LocalAI, propone asignar a cada tensor la precision que necesita en lugar de forzar un unico formato global: elige un tipo GGUF estandar de llama.cpp por tensor y por bloque, y anade un paso posterior de codificacion estilo GPTQ con realimentacion de error de covarianza completa sobre los tensores de expertos enrutados. El resultado son ficheros que cargan en llama.cpp sin modificaciones y que el autor presenta como competitivos frente a cuantizaciones de terceros del mismo modelo.

La relevancia actual de este lanzamiento es practica: permite ejecutar localmente un modelo MoE de gran tamano en formato GGUF con recetas de cuantizacion mixtas, publicando ademas la matriz de importancia (imatrix) empleada. No obstante, el propio autor advierte de que no hay evaluaciones de tareas ni benchmarks de velocidad publicados, por lo que su calidad relativa se limita a una metrica de distancia frente a BF16 sobre texto publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) segun tags; arquitectura nativa Qwen4 en llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura del nombre del modelo (dato no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixtos: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q6_K, Q8_0 segun tensor y bloque |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors completos citados en metadatos: 56.376.690.560) |
| Tamano del repositorio | 89,9 GB |
| Variantes publicadas | Mini (27,22 GB), Compact (29,51 GB), Balanced (32,79 GB), Quality (36,03 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, no creado por el autor del repositorio, sino cuantizado a partir de sus pesos BF16. La arquitectura es de tipo Transformer con capas Mixture-of-Experts; los ficheros GGUF incluyen los 912 tensores, entre ellos el ultimo bloque de prediccion multi-token (multi-token prediction). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base se alineo mediante RLHF o DPO; esta informacion no aparece en la documentacion disponible.

La innovacion del repositorio reside en el proceso de cuantizacion denominado APEX v3. Primero, llama-quantize asigna un tipo estandar de llama.cpp por tensor y por bloque; despues, un codificador estilo GPTQ con realimentacion de error de covarianza completa recorre los tensores de expertos enrutados y reasigna los enteros almacenados. La matriz de importancia se calculo sobre los pesos BF16 del modelo con 1.511 fragmentos de texto publico, con 633 entradas y 19 tensores sin datos de imatrix (el ultimo bloque de prediccion multi-token, los tensores de hyper-connection y los embeddings de token y por capa). Los tipos de cuantizacion de expertos varian por tier: por ejemplo, Quality usa Q4_K en los bloques 0-15 y Q5_K en los bloques 16-39 para gate y up, y Q5_K en los 40 bloques para down. La tabla de n-gramas por capa (per_layer_token_embd) se almacena en IQ4_NL y token_embd en Q5_K.

## Capacidades

- Generacion de texto conversacional, pipeline text-generation.
- Razonamiento y generacion de codigo, segun los resultados del autor sobre texto agentico (chat, codigo y herramientas) frente a prosa.
- Soporte de prediccion multi-token en la arquitectura (el ultimo bloque esta presente en los ficheros), aunque el autor indica que no probo decodificacion especulativa con el.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Uso con servidor HTTP via llama-server con plantillas Jinja (--jinja).
- Capacidades multilingues: no disponible.
- Vision: no disponible; el repositorio no incluye proyector de vision y el autor indica que no probo entrada de imagen.
- Audio: no disponible.
- Tool calling / function calling y soporte de agentes: mencionados indirectamente en la descripcion del autor ("strongest on agentic text") pero sin especificaciones tecnicas ni pruebas documentadas.

## Casos de uso

- Asistencia interactiva local con llama-cli: el fichero Balanced o Quality permite ejecutar generaciones de hasta 400 tokens en un portatil o estacion con GPU de suficiente VRAM, usando una sola linea de comando. Adecuado para pruebas rapidas y entornos de demostracion.
- Servidor de chat autoalojado con llama-server: el autor proporciona la orden llama-server -m "$M" --jinja, orientada a exponer una API compatible con endpoints de OpenAI. Util para integrar un asistente conversacional en aplicaciones internas sin dependencias en la nube.
- Despliegue con LocalAI: al ser creador de LocalAI, el repositorio encaja en su ecosistema de inferencia autoalojada, lo que permite servir el modelo junto con otros modelos locales bajo una unica configuracion.
- Experimentos de cuantizacion de modelos MoE: la publicacion de la imatrix y de las recetas por tier permite a investigadores reproducir el proceso con llama-quantize --imatrix y comparar tipos por bloque frente a cuantizaciones de terceros.
- Evaluacion comparativa de ficheros GGUF: el autor reporta 43 comparaciones con ficheros de igual tamano de otros autores (Unsloth, QUASAR, bartowski); util para quien necesite justificar la eleccion de un fichero concreto en funcion del presupuesto de almacenamiento (de 27 a 36 GB).
- Integracion en flujos de texto agentico en local: el autor afirma que los resultados son mejores en texto agentico; puede emplearse como componente de un asistente local con herramientas siempre que se verifique el comportamiento en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluaciones de tareas (task evals) ni benchmarks de velocidad. Si se publica una metrica propia: la distancia frente a BF16 sobre texto publico.

| Tier | Resultado frente a BF16 y comparacion | Diferencia relativa |
|---|---|---|
| Quality | 4,1 % mas cerca de BF16 que el mejor fichero de terceros de igual tamano (Unsloth UD-Q4_K_XL); a un intervalo del 99,9 % es un empate | 4,1 % |
| Compact | Empata con el mejor fichero de su tamano (Unsloth UD-IQ3_XXS); no es mejor | Empate |
| Balanced | Por detras del mejor de su tamano (QUASAR Q4_K_M), 5,3 % mas lejos de BF16; supera a diez de los otros once y empata con bartowski Q4_K_S | 5,3 % |
| Mini | 15,1 % mas lejos de BF16 que QUASAR IQ3_XXS y 11,6 % mas que Unsloth UD-Q2_K_XL con el mismo tamano | 15,1 % / 11,6 % |

Resumen global del autor: 36 victorias, 4 empates y 3 derrotas en 43 comparaciones con fichas de tamano equivalente. Todos los tiers estan mas lejos de BF16 que un Q8_0 simple del mismo modelo, lo cual es esperable en ficheros de 3 y 4 bits. El autor indica que los resultados son mas fuertes en texto agentico y mas debiles en prosa.

## Requisitos de hardware

- Almacenamiento: 27,22 GB (Mini), 29,51 GB (Compact), 32,79 GB (Balanced) y 36,03 GB (Quality); el repositorio completo ocupa 89,9 GB.
- VRAM estimada: no disponible como dato publicado; el autor advierte de que el uso en ejecucion es mayor que el tamano del fichero porque suma contexto y buffers.
- GPU recomendadas: no disponible en la informacion proporcionada. Segun el tamano de los ficheros (27-36 GB), un fichero Balanced o Quality no entra en GPU de consumo con 24 GB (RTX 4090) sin descarga parcial a RAM del sistema; para ejecucion completa en GPU se requiere una GPU de 40 GB o mas.
- Cabe en GPU de consumo: Mini y Compact (27,22 y 29,51 GB) superan los 24 GB de una RTX 4090; seria necesario repartir capas entre GPU y CPU, algo permitido por llama.cpp. No se dispone de contenido probado por el autor para confirmar rendimiento en ese escenario.
- Opciones de despliegue: llama.cpp (compilacion con commit cbe12fce o posterior), llama-cli, llama-server, y llama-quantize para reproducir la cuantizacion con la imatrix publicada. No se probo ningun otro backend (Metal, Vulkan, ROCm, CPU-only).
- Latencia y throughput: no disponibles; no se han publicado benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo / Fichero | Tamano | Parametros | Contexto | Licencia | Resultado frente a BF16 |
|---|---|---|---|---|---|
| mudler Qwen4-35B-A3B-APEX-v3-Quality | 36,03 GB | 56.376.690.560 (metadatos) | No disponible | Apache-2.0 | 4,1 % mas cerca que Unsloth UD-Q4_K_XL |
| Unsloth UD-Q4_K_XL (mismo modelo) | Tamano equivalente | Mismo modelo base | No disponible | Segun modelo base | Referencia del tier Quality |
| QUASAR Q4_K_M (mismo modelo) | Tamano equivalente al tier Balanced | Mismo modelo base | No disponible | Segun modelo base | 5,3 % mas cerca que APEX Balanced |
| QUASAR IQ3_XXS (mismo modelo) | Tamano equivalente al tier Mini | Mismo modelo base | No disponible | Segun modelo base | 15,1 % mas cerca que APEX Mini |
| Unsloth UD-IQ3_XXS (mismo modelo) | Tamano equivalente al tier Compact | Mismo modelo base | No disponible | Segun modelo base | Empate con APEX Compact |

No se dispone de comparativas frente a modelos de otro fabricante ni de datos de contexto o rendimiento de los ficheros alternativos; la comparacion es exclusivamente de distancia a BF16 en texto publico.

## Limitaciones y advertencias

- El autor no publica evaluaciones de tareas ni benchmarks de velocidad: la comparacion se limita a la distancia frente a BF16 sobre texto publico.
- El rendimiento relativo es mas fuerte en texto agentico (chat, codigo, herramientas) y mas debil en prosa segun el propio autor.
- La cuantizacion introduce perdida frente a BF16: incluso el tier Quality esta mas lejos que un Q8_0 del mismo modelo.
- El tier Mini queda por detras de los mejores ficheros de su tamano (15,1 % frente a QUASAR IQ3_XXS y 11,6 % frente a Unsloth UD-Q2_K_XL).
- El tier Balanced queda por detras de QUASAR Q4_K_M (5,3 % de diferencia).
- No hay proyector de vision ni se probo entrada de imagen; no se dispone de informacion sobre soporte multilingue.
- No se probaron otros backends distintos de llama.cpp (Metal, Vulkan, ROCm, CPU-only); la unica build validada es la del commit cbe12fce o posterior de llama.cpp.
- No se probo decodificacion especulativa con el bloque de prediccion multi-token, aunque esta presente en los ficheros.
- La imatrix se calculo sobre texto de calibracion no publicado; solo figura un nombre neutral (apex_v2) en la lista de datasets del fichero.
- 19 tensores carecen de datos de imatrix: el ultimo bloque de prediccion multi-token, los tensores de hyper-connection y los embeddings de token y por capa.
- Algunos ficheros de terceros omiten el ultimo bloque de prediccion multi-token; conviene verificar la integridad de los ficheros antes de usarlos.
- La licencia declarada es Apache-2.0, la misma que figura en los metadatos del modelo base; el uso comercial esta permitido siempre que se cumplan las condiciones de la licencia.
- No se conoce la longitud de contexto soportada ni las restricciones de idioma.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-APEX-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/mudler
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Sitio web del autor: https://mudler.pm
- Web de LocalAI: https://localai.io
- Commit de llama.cpp validado: https://github.com/ggml-org/llama.cpp/commit/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
