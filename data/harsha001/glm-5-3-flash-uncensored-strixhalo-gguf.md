# Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-StrixHalo-GGUF es una cuantizacion agresiva a 2 bits de GLM-5.3-Flash, un modelo de mezcla de expertos (MoE) de 320.759.404.382 parametros desarrollado por Z.ai (zai-org) y posteriormente sometido a un proceso de "abliteration" por orcarouter para eliminar su comportamiento de rechazo. Esta build concreta, publicada por Harsha001, comprime el modelo de 318 GiB (Q8_0) a 96 GiB (103 GB en tres ficheros GGUF) manteniendo los 288 expertos enrutados, con el objetivo de que quepa en la memoria de una maquina AMD Strix Halo con 128 GB.

El modelo activa aproximadamente 18B de parametros por token, lo que permite inferencia en hardware con memoria unificada limitada a cambio de una perdida de calidad medible (perplejidad de 4,09 frente a 2,61 del Q8_0 de referencia). La relevancia de esta ficha radica en que documenta una practica creciente: cuantizaciones extremas orientadas a hardware especifico (ROCmFPX/Vulkan sobre Strix Halo) combinadas con modelos sin alineacion de seguridad, lo que exige advertencias claras sobre uso responsable.

Se trata de un modelo solo texto, con soporte de ingles y chino, licencia MIT, y sin resultados de benchmarks publicados mas alla de las pruebas de perplejidad y refusal del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), nombre de arquitectura en GGUF: `glm5-next` |
| Parametros totales | 320.759.404.382 (320B) |
| Parametros activos | ~18B por token |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XXS (gate y up de expertos enrutados), IQ3_XXS (down de expertos enrutados); resto de capas en Q8_0 heredado del modelo base |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards: 45,6 GB + 46,0 GB + 11,6 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de 320B parametros totales con 288 expertos enrutados y ~18B activos por token, segun la model card. Incluye un experto compartido, capas densas, embeddings y una cabeza de prediccion multi-token (bloque 45) que permite un modo opcional de decodificacion especulativa. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

Esta build concreta no reentrena el modelo: cuantiza los tensores de los expertos enrutados a IQ2_XXS/IQ3_XXS y conserva el resto de capas en Q8_0 tomadas de orcarouter/GLM-5.3-Flash-Uncensored-GGUF. La matriz de importancia (imatrix) procede de unsloth/GLM-5.3-Flash-GGUF; el bloque 45 (cabeza de prediccion multi-token) no tiene datos en esa imatrix y emplea los del bloque 44 como sustituto. El proceso de abliteration de orcarouter elimina sustancialmente la conducta de rechazo del modelo original de Z.ai.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y matematicas basicas: el autor reporta respuestas correctas a 17 x 23 = 391 y a preguntas de cultura general (capital de Australia).
- Generacion de codigo: el autor reporta una funcion de Fibonacci iterativa correcta en Python.
- Capacidad conversacional multi-turno (tag `conversational`).
- Sin vision: la build solo incluye generacion de texto; el fichero mmproj de orcarouter no se ha probado con esta build.
- Comportamiento de rechazo practicamente eliminado: 0 de 10 peticiones rechazadas en el test del autor sobre peticiones que un modelo alineado rechazaria.
- Decodificacion especulativa opcional mediante la cabeza de prediccion multi-token (bloque 45), potencialmente degradada por la imatrix sustituta.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Investigacion sobre rechazo e interpretabilidad: el modelo permite estudiar que ocurre cuando se elimina el entrenamiento de seguridad de un MoE de 320B, comparando respuestas con el GLM-5.3-Flash original y con la version abliterada en Q8_0.
- Red-teaming y evaluacion de robustez: como modelo sin guardrails, sirve para generar ataques y casos adversarios contra modelos alineados, siempre en entornos controlados y bajo responsabilidad del operador.
- Inferencia local en maquinas AMD Strix Halo de 128 GB: la build cabe en memoria unificada con Vulkan y ROCmFPX, permitiendo ejecutar un MoE de 320B en hardware consumer de gama alta sin GPU dedicada.
- Experimentacion con cuantizacion extrema: el repo publica metricas de perplejidad y KL frente a Q8_0, lo que lo convierte en referencia para estudiar el coste de comprimir de 318 GiB a 96 GiB en un MoE.
- Generacion de texto general en ingles y chino en entornos aislados: tareas de redaccion, resumen o traduccion donde el operador asume la perdida de calidad de 2 bits y aplica sus propias capas de moderacion.
- Pruebas de decodificacion especulativa: permite evaluar el impacto del bloque 45 con imatrix sustituta en el throughput de generacion.
- Educacion y demostraciones de arquitecturas MoE: util para ilustrar el enrutamiento de 288 expertos con 18B activos en un entorno de laboratorio.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a Q8 | Mismo token top que Q8 |
|---|---:|---:|---:|---:|
| orcarouter abliterated Q8_0 (referencia) | 318 GiB | 2,61 | - | - |
| Esta repo: 2 bits, 288 expertos | 96 GiB | 4,09 | 0,51 | 76,5% |
| No publicado: 3 bits, 233 de 288 expertos | 99 GiB | 6,01 | 0,91 | 68,8% |

Medicion realizada con `llama-perplexity --kl-divergence` frente al Q8_0 abliterado de orcarouter, sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), en una GPU NVIDIA GB10. El autor advierte que el texto es ingles general y no dice nada directo sobre codigo, razonamiento o chino.

Pruebas cortas en la misma GPU con decodificacion greedy: funcion de Fibonacci iterativa correcta en Python, 17 x 23 = 391, capital de Australia = Canberra; 0 rechazos de 10 peticiones que un modelo alineado rechazaria y 0 de 8 preguntas inofensivas que solo suenan arriesgadas (test limitado a frases de rechazo en los primeros 64 tokens).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 96 GiB de pesos en tres shards GGUF; el autor recomienda configurar el reparto de memoria de la BIOS para que la GPU alcance unos 110 GiB.
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada. No se ha probado en hardware AMD segun el autor.
- Consumer GPU: no cabe en GPUs consumer con memoria dedicada (24 GB o 48 GB); solo es viable en sistemas con memoria unificada de 128 GB.
- Opciones de despliegue: llama.cpp compilado con Vulkan mediante ROCmFPX (https://github.com/HarshaVardhan3002/ROCmFPX); el autor advierte que otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`.
- Comando de ejemplo: `llama-server -m IQ2_XXS-E288/GLM-5.3-Flash-Uncensored-StrixHalo-IQ2_XXS-E288-00001-of-00003.gguf -ngl 99 -c 16384 --jinja`.
- Nota de memoria: HIP/ROCm solo asigna desde la parte dedicada, por lo que un reparto 64/64 es insuficiente; hay que usar Vulkan y empezar con contexto pequeno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Harsha001, IQ2_XXS-E288) | 320B MoE, ~18B activos | no disponible | GGUF 2 bits, 96 GiB | MIT | Hugging Face |
| orcarouter/GLM-5.3-Flash-Uncensored-GGUF (Q8_0) | 320B MoE, ~18B activos | no disponible | GGUF Q8_0, 318 GiB | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (original) | 320B MoE, ~18B activos | no disponible | no disponible | MIT | Hugging Face |
| unsloth/GLM-5.3-Flash-GGUF | 320B MoE, ~18B activos | no disponible | GGUF | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de la misma categoria. La diferencia clave entre esta build y el Q8_0 de orcarouter es el tamano (96 GiB frente a 318 GiB) y la perplejidad (4,09 frente a 2,61), a cambio de eliminar el requisito de memoria de 318 GiB. El original de Z.ai conserva el entrenamiento de seguridad; las variantes abliteradas lo eliminan.

## Limitaciones y advertencias

- **Entrenamiento de seguridad eliminado**: la abliteration de orcarouter suprime sustancialmente el rechazo, por lo que el modelo puede complacer peticiones daninas, poco eticas, ofensivas o ilegales. No tiene guardrails internos significativos.
- **Uso previsto solo para investigacion**: rechazo e interpretabilidad, red-teaming y evaluacion de robustez. No debe exponerse a usuarios finales sin capas propias de seguridad y moderacion. El operador es plenamente responsable del uso y del cumplimiento legal aplicable.
- **Perdida de calidad real por la cuantizacion a 2 bits**: perplejidad 4,09 frente a 2,61 del Q8_0; KL de 0,51; solo el 76,5% de tokens top coinciden con Q8. La medicion es sobre ingles general y no cubre codigo, razonamiento ni chino.
- **No probado en hardware AMD**: los ficheros solo se probaron con ROCmFPX en una GPU NVIDIA GB10. Otras builds de llama.cpp pueden no reconocer `glm5-next`.
- **Solo texto**: la build no incluye vision; el mmproj de orcarouter no se ha probado con estos ficheros.
- **Idiomas limitados**: solo ingles y chino; no hay soporte documentado de castellano.
- **Contexto no especificado**: el ejemplo usa 16384 tokens, pero no se publica la longitud maxima del modelo original ni de esta build.
- **Imatrix incompleta en el bloque 45**: la cabeza de prediccion multi-token usa datos del bloque 44 como sustituto, lo que puede afectar a la decodificacion especulativa.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible, pero la cuantizacion a 2 bits incrementa el riesgo respecto al Q8_0.
- **Licencia MIT**: permisiva para uso comercial, pero la ausencia de guardrails traslada toda la responsabilidad legal al operador.
- **No es una release oficial**: el credito del modelo corresponde a Z.ai y la abliteration a orcarouter; Harsha001 solo publica la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF
- Modelo base de la abliteration: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo original de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Imatrix de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- ROCmFPX (runtime): https://github.com/HarshaVardhan3002/ROCmFPX
- Build relacionada del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
