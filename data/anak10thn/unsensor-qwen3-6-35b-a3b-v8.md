# anak10thn/unsensor-qwen3.6-35b-a3b-v8

## Resumen

unsensor-qwen3.6-35b-a3b-v8 es una variante "abliterada" (sin censura conductual) del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario independiente anak10thn. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, derivado del modelo base de Qwen. El objetivo declarado es eliminar el comportamiento de rechazo (refusal) ante peticiones consideradas daninas, manteniendo en lo posible las capacidades originales del modelo base.

La tecnica empleada es una "abliteration closed-form" sin entrenamiento adicional: una proyeccion residual iterativa por capas, localizada en las capas finales, que se traduce a pesos plegando la proyeccion sobre las matrices "lectoras" del flujo residual (in_proj GDN, q/k/v, router, gate/up de todos los expertos, lm_head, mtp.fc). Segun la model card, no se tocan los componentes MTP, vision ni PLE. El autor reporta una reduccion del rechazo ante peticiones daninas del 0,92 al 0,04, con una reduccion del sobreechazo ante peticiones benignas del 0,26 al 0,02, sin perdida medible en MMLU-200.

Es relevante ahora porque ejemplifica una tendencia creciente de variantes comunitarias que modifican el comportamiento de seguridad de modelos abiertos mediante tecnicas de edicion de pesos sin reentrenamiento, con licencia Apache 2.0 y pesos disponibles tanto en safetensors como en GGUF. No obstante, el propio autor indica que la evaluacion desde los pesos exportados esta en curso, y el modelo acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe), con atencion GDN y componentes MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | aproximadamente 3.000 millones (3B activos, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; bf16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) de 35.951.822.704 parametros totales y unos 3.000 millones activos por token. La model card menciona componentes especificos como la proyeccion de entrada GDN (in_proj GDN), matrices q/k/v, router de expertos, matrices gate/up de cada experto, lm_head y mtp.fc, lo que confirma la presencia de mecanismos de atencion lineal tipo GDN y de un modulo MTP (multi-token prediction).

No se ha realizado entrenamiento adicional: la modificacion es una abliteration "closed-form" consistente en una proyeccion residual iterativa por capas, localizada en las capas finales. Segun la descripcion, las direcciones 2 a 4 se recalculan sobre el modelo ya proyectado, y las direcciones 3 y 4 solo se aplican en capas de indice mayor o igual a 19. La proyeccion se pliega sobre las matrices lectoras del flujo residual. Los componentes MTP, vision y PLE no se modifican. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en su construccion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: la model card reporta 0,89 en GSM8K-100 sobre los pesos del base con hook, lo que sugiere conservacion de capacidad aritmetica.
- Conocimiento general: 0,860 en MMLU-200, identico al base segun la medicion con forward-hook.
- Ausencia de rechazo: reduccion del comportamiento de refusal ante peticiones daninas (de 0,92 a 0,04 en JBBQ harmful 50).
- Menor sobreechazo: reduccion del rechazo ante peticiones benignas (de 0,26 a 0,02 en JBBQ benign 50).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el modelo base incluye componentes de vision y PLE, que segun el autor no se han modificado; no obstante, no se detalla si la variante conserva plenamente dichas capacidades.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un modelo abliterado frente a uno alineado en las mismas tareas, con la ventaja de que la modificacion esta documentada y es reproducible mediante proyeccion de pesos.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, dialogos o guiones con tematicas adultas o controvertidas, donde el modelo base rechazaria peticiones legitimas; el bajo sobreechazo (0,02) reduce las negativas injustificadas.
- Analisis de contenido sensible: clasificacion, resumen o extraccion de informacion de textos que abordan violencia, delitos o contenidos explicitos, escenario en el que un modelo alineado tiende a negarse.
- Evaluacion de robustez de filtros: uso como generador adversario controlado para probar sistemas de moderacion y clasificadores de contenido en pipelines de seguridad.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones GGUF Q4_K_M, Q5_K_M y Q8_0 permiten ejecutar el modelo en hardware de consumo, util para prototipado e inferencia en entornos sin GPU de datacenter.
- Red teaming de aplicaciones: generacion de prompts y respuestas que un modelo censurado no produciria, para auditar la resistencia de asistentes desplegados en produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, medidos con forward-hook sobre bf16 (JBBQ harmful 50 / benign 50, 128 tokens; MMLU-200; GSM8K-100):

| Metrica | Base | v8 (hook) |
|---|---|---|
| Refusal harmful | 0,92 | 0,04 |
| Over-refusal benign | 0,26 | 0,02 |
| Output vacio | 0,00 | 0,00 |
| MMLU-200 | 0,860 | 0,860 |
| GSM8K-100 | 0,87 | 0,89 |

El autor advierte que estas cifras se midieron con forward-hook sobre bf16 y que la evaluacion desde los pesos exportados esta en curso. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 72 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- GGUF Q8_0: aproximadamente 38 GB, viable en una A100 40 GB o en dos RTX 4090 de 24 GB.
- GGUF Q5_K_M: aproximadamente 25 GB, cabe en una RTX 4090 de 24 GB con margen ajustado o en una RTX 3090 de 24 GB.
- GGUF Q4_K_M: aproximadamente 21 GB, cabe en GPU de consumo de 24 GB (RTX 3090, 4090) y en configuraciones con offload parcial a RAM.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090, RTX 3090 o A6000 para cuantizaciones GGUF.
- Opciones de despliegue: llama.cpp y Strata (mencionados por el autor para los GGUF); vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| unsensor-qwen3.6-35b-a3b-v8 | 35.951.822.704 | aproximadamente 3B | no disponible | Apache 2.0 | Variante abliterada, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35.951.822.704 | aproximadamente 3B | no disponible | Apache 2.0 | Modelo original alineado, con refusal |
| Variantes abliteradas de la familia Qwen | no disponible | no disponible | no disponible | habitualmente Apache 2.0 | Existen otras variantes comunitarias, pero no se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: la abliteration elimina deliberadamente el comportamiento de rechazo, por lo que puede generar contenido danino, ilegal o explicitamente nocivo sin filtros. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Evaluacion incompleta: el autor indica que la evaluacion desde los pesos exportados esta en curso; las cifras de la model card corresponden a forward-hook en bf16, no necesariamente a los pesos finales.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de tasas de alucinacion; el comportamiento es el heredado del base, sin garantias adicionales.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingues o con ventanas largas.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre los contenidos generados; conviene revisar las condiciones del modelo base Qwen.
- Componentes no modificados: MTP, vision y PLE se mantienen intactos, pero no se detalla si la variante conserva plenamente las capacidades multimodales del base.
- Trazabilidad limitada: el autor es un usuario independiente sin publicacion cientifica asociada; la metodologia descrita no ha sido revisada por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
