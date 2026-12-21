# beileng/rewrite4-medium-q8_0

## Resumen

rewrite4-medium es un modelo de generacion de texto de 27B parametros, denso, especializado en la reescritura de novelas web en chino para eliminar el llamado "sabor a IA" (去 AI 味). Lo desarrolla el usuario beileng y se construye como un ajuste fino sobre Qwen/Qwen3.8-27B, con licencia Apache-2.0 heredada del modelo base. Su proposito no es la creacion o continuacion de ficcion desde cero, sino la reescritura estilistica de texto ya existente manteniendo coherencia de persona, hablante y estructura.

El repositorio distribuye una cuantizacion GGUF Q8_0 de alta precision (27,1 GiB, 29,0 GB en el Hub) orientada a llama.cpp, con el cabezal MTP de decodificacion especulativa embebido (blk.64.nextn.*). Los pesos completos ascienden a 27.320.697.856 parametros. El modelo esta etiquetado unicamente para chino (zh) y su pipeline es text-generation con formato conversacional.

Es relevante porque documenta un caso de uso muy concreto y poco cubierto: la reescritura de prosa china de genero web-novel con preservacion de etiquetas HTML, barras de estado y expresiones de dominio marginal. El autor advierte ademas que existe una generacion posterior (rewrite4-flash, MoE sobre Qwen4-35B-A3B con 3B activos) que supera a este modelo en calidad, velocidad y facilidad de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con cabezal MTP embebido |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda configurar 14336 o 16384 tokens en el servidor |
| Tipos de cuantizacion | GGUF Q8_0 (este repo); el autor publica tambien BF16, FP8, NVFP4, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); otras variantes en safetensors/BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros obtenido mediante ajuste fino de Qwen/Qwen3.8-27B. Segun la model card, el entrenamiento se realizo sobre el conjunto de datos v15 del autor, orientado a tareas de reescritura de novelas web chinas. El repositorio incluye un TECHNICAL_REPORT.md con el detalle de la construccion del dataset, dos fases de entrenamiento con "SVD 分层精准秩" (rangos precisos por capas via SVD), ajuste de parametros de muestreo, destilacion MTP y detalles de cuantizacion; esos datos no se reproducen en la model card.

La innovacion tecnica mas destacable es la inclusion de un cabezal MTP (Multi-Token Prediction) embebido en el propio GGUF (tensores blk.64.nextn.*), que permite decodificacion especulativa con llama-server mediante --spec-type draft-mtp --draft-max 2. Existe tambien un cabezal de borrador externo opcional (DFlash2 Draft, 3,6 GiB) con aceleracion limitada. El autor senala que las mejoras de calidad en la generacion de rewrite4 se apoyan en RL (GRM + BRPO) en la version posterior rewrite4-flash, no en esta.

## Capacidades

- Reescritura estilistica de texto en chino: elimina patrones de "八股" (formula de escritura estereotipada asociada a modelos de IA) en novelas web y roleplay.
- Preservacion de estructura: mantiene intactas etiquetas HTML y barras de estado de interfaz ("前端状态栏") durante la reescritura.
- Coherencia de persona y hablante: refuerza la consistencia de punto de vista y de quien habla en dialogos multi-personaje.
- Expresion en dominios marginales: mejorada para registros y tematicas poco frecuentes.
- Generacion conversacional con formato de chat (pipeline text-generation, tag conversational).
- No es un modelo de creacion ni continuacion desde cero: su tarea declarada es la reescritura.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado a chino (zh); el autor menciona "多语种一致性" como refuerzo, pero el unico idioma etiquetado es zh.
- Modo de pensamiento extendido: la model card menciona cadenas de pensamiento largas ("长思维链") que pueden truncarse si el limite de generacion es bajo; no se detalla si usa etiquetas think.

## Casos de uso

- Reescritura de capitulos de novela web: el modelo toma un capitulo generado por otro LLM y lo reescribe eliminando formulas repetitivas y cliches, manteniendo trama, nombres y estructura de parrafos. Es adecuado porque fue entrenado especificamente sobre el dataset v15 de novelas web chinas.
- Limpieza de texto para plataformas de ficcion: editoriales digitales o agregadores que reciben manuscritos generados con IA pueden pasar el texto por rewrite4-medium para reducir marcadores estilisticos detectables, conservando las etiquetas HTML de formato.
- Roleplay y ficcion interactiva: en entornos de chat con personajes, el modelo reescribe respuestas para corregir derivas de persona y de hablante, un problema frecuente en dialogos largos multi-turno.
- Preservacion de barras de estado en juegos de texto: en interfaces de novela visual o RPG de texto con barras de estado en HTML, el modelo reescribe la prosa sin romper el marcado, algo que los LLM generales suelen alterar.
- Pipeline de post-procesado en produccion: integrado via llama-server con contexto de 14336-16384 tokens y max_tokens de 10240, puede servir como etapa de reescritura entre un generador de borradores y un evaluador automatico (el autor cita jevnovel3 0.8B como scorer).
- Evaluacion de calidad estilistica: el par reescritura + puntuacion (JEV) permite construir conjuntos de datos de preferencia para entrenar o afinar otros modelos de escritura.
- Investigacion sobre estilistica de LLM en chino: como banco de pruebas para estudiar que rasgos de "sabor a IA" son detectables y como se eliminan mediante ajuste fino supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo cualitativo de reescritura (un fragmento de campus nocturno de 1684 caracteres, con puntuacion JEV media 0.2556 y 41,0% de segmentos con JEV >= 0.3 en el texto original de deepseek-flash), pero el fragmento reescrito aparece truncado en la informacion proporcionada y no constituye una tabla de benchmarks.

## Requisitos de hardware

- VRAM para Q8_0: aproximadamente 27,1 GiB de pesos; el autor recomienda 32 GiB o mas de VRAM o gran cantidad de memoria RAM para este repositorio.
- Alternativas por VRAM segun la tabla del autor: IQ3_XS 11,4 GiB (12G), Q3_K_M 12,8 GiB (16G con margen para contexto), IQ4_XS 13,4 GiB (16G, recomendado local), Q4_K_M 15,8 GiB (24G), NVFP4 18,3 GiB (Blackwell + vLLM), FP8 28,3 GiB (48G+), BF16 50,9 GiB.
- GPU recomendadas: no se especifican modelos concretos; por volumen de VRAM encajan A100 40/80GB, H100, L40S 48GB y, en consumer, RTX 4090 24GB solo con cuantizaciones Q4_K_M o inferiores (Q8_0 no cabe).
- Despliegue: llama.cpp (llama-server) es el objetivo declarado de este GGUF; vLLM es mencionado por el autor para FP8/NVFP4 y para el problema historico de min_p con MTP; Ollama y TGI no se mencionan en la informacion disponible.
- Decodificacion especulativa: soportada con MTP embebido (--spec-type draft-mtp --draft-max 2) o con el borrador externo DFlash2 (3,6 GiB), de aceleracion limitada.
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo obligatorios segun el autor: temperature 0.90, min_p 0.08, top_p 1.0, top_k 0, repeat_penalty 1.0, max_tokens 10240; desactivar presence_penalty y frequency_penalty.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (Q8_0) | 27B denso | no disponible (recomendado 14336-16384) | Reescritura de novelas web en chino | Apache-2.0 | Hugging Face, GGUF Q8_0 |
| rewrite4-flash (BRPO) | 35B MoE, 3B activos (sobre Qwen4-35B-A3B) | no disponible | Reescritura, generacion posterior | no disponible | HF: NVFP4, Q4_K_M, Q3_K_M |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | Modelo generalista | Apache-2.0 (segun el autor) | Hugging Face |

El propio autor recomienda rewrite4-flash sobre este modelo por ser mas rapido, mas facil de desplegar y de mayor calidad en reescritura; rewrite4-medium queda como opcion de alta precision en 32G+ de VRAM. Frente al Qwen3.8-27B base, rewrite4-medium anade el ajuste especifico de reescritura y el cabezal MTP, pero no se han publicado comparativas cuantitativas en la informacion disponible.

## Limitaciones y advertencias

- Uso restringido a investigacion segun el autor ("模型仅用作研究需求"), con prohibicion expresa de generacion ilegal o inapropiada; la licencia Apache-2.0 se remite a las condiciones oficiales de Qwen.
- Solo soporta chino (zh); no debe esperarse calidad en otros idiomas pese a la mencion a "consistencia multilingue".
- No es un modelo de creacion ni continuacion: usarlo para generar ficcion desde cero queda fuera de su entrenamiento.
- Sensible a los parametros de muestreo: el autor atribuye语病 y漏字 (errores gramaticales y caracteres omitidos) al uso de top_p/top_k y penalizaciones de repeticion; es obligatorio usar min_p y desactivar el resto.
- Requiere el INSTRUCTION.txt incluido en el repositorio; prompts de versiones anteriores (rewrite3) degradan el resultado.
- Las cadenas de pensamiento largas pueden truncarse si max_tokens es inferior a 10240; el contexto del servidor debe configurarse en 14336 o 16384.
- Existe una generacion posterior (rewrite4-flash) que el autor declara superior en calidad, velocidad y despliegue; este modelo es de la generacion anterior.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al tratarse de un modelo de reescritura de ficcion china hereda los sesgos del corpus de novelas web y del modelo base.
- El ejemplo cualitativo de la model card se grabo con parametros de muestreo obsoletos (top_p/top_k), por lo que no representa el comportamiento con la configuracion recomendada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-q8_0/blob/main/TECHNICAL_REPORT.md
- Coleccion rewrite4-medium (todas las precisiones): https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO, generacion posterior): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium DFlash2 Draft: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
