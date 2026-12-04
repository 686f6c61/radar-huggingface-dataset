# Duckets/ornith-1.5-9b-hemp-agri

## Resumen

Ornith 1.5 9B — Hemp-Agri v1 es un ajuste fino mediante LoRA del modelo multimodal ornith-ai/Ornith-1.5-9B (licencia MIT), desarrollado por el usuario Duckets. El ajuste esta orientado a conocimiento agronomico especializado: cultivo de cannabis y canamo, diagnostico de deficiencias nutricionales y problemas de plagas, calculo de fertilizantes, produccion de canamo (siembra, cosecha, cumplimiento normativo) y climatologia de salas de cultivo. El modelo base tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y arquitectura multimodal de tipo image-text-to-text.

El ajuste se realizo exclusivamente sobre la torre de lenguaje: la torre de vision quedo congelada, de modo que el proyector multimodal (mmproj) es identico en tensores al del modelo base. La distribucion se ofrece en formato GGUF cuantizado Q8_0, pensada para ejecutarse en LM Studio y llama.cpp, lo que facilita su despliegue en equipos de sobremesa con GPU de consumo o incluso en Apple Silicon.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino de dominio muy concreto con evaluacion honesta incluida por el autor: mejora sustancial en preguntas de texto sobre agricultura general y produccion de canamo, pero regresion en la lectura de fotografias nuevas (1,0/5 frente a 2,5/5 del modelo base). Es, por tanto, un modelo para consulta textual agronomica, no para diagnostico visual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de ornith-ai/Ornith-1.5-9B; ajuste LoRA r32/alpha64 sobre la torre de lenguaje |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado); proyector de vision en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0 para el modelo principal, BF16 para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo parte de ornith-ai/Ornith-1.5-9B, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). El ajuste fino se aplico como LoRA con rango 32 y alpha 64, unicamente sobre la torre de lenguaje, manteniendo congelada la torre de vision. El conjunto de datos empleado fue la version v14 del dataset Duckets/hemp-agri-dataset, con 17.104 filas de entrenamiento, priorizando contenido de cannabis y canamo sobre agricultura general. El entrenamiento se ejecuto en Apple Silicon con un bucle de entrenamiento MLX artesanal que reutiliza la carga de modelo de Unsloth y PEFT, durante 2.138 pasos.

La exportacion siguio un proceso de fusion del adaptador, reempaquetado al layout exacto de tensores de Hugging Face, conversion a GGUF BF16 y posterior cuantizacion a Q8_0, verificado mediante una diferencia a nivel de tensor contra la conversion del modelo base. Segun el autor, solo los tensores de lenguaje presentan deltas a escala LoRA; los tensores de vision y audio permanecen inalterados. No se documentan detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles sobre agricultura, con enfasis en cannabis y canamo.
- Diagnostico textual de deficiencias nutricionales (nitrogeno, magnesio, hierro, calcio) y problemas de plagas.
- Calculo de fertilizantes y dosificacion de nutrientes.
- Conocimiento de produccion de canamo: siembra, cosecha y aspectos de cumplimiento normativo.
- Gestion de climatologia de salas de cultivo, incluidos calculos de VPD (deficit de presion de vapor).
- Procesamiento de imagenes a traves del proyector multimodal heredado del modelo base, aunque con rendimiento degradado en fotografias nuevas segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Consulta agronomica textual para cultivadores de canamo: el modelo responde preguntas sobre deficiencias nutricionales y problemas de plagas a partir de descripciones textuales, ambito donde el autor reporta un 72,2 % de acierto en diagnostico y un 90 % en conocimiento.
- Calculo de fertilizantes y mezclas de nutrientes: adecuado para resolver operaciones de dosificacion en texto, una de las areas con mayor mejora respecto al modelo base (100 % en agricultura general en el banco interno).
- Planificacion de produccion de canamo: apoyo en decisiones de siembra, calendario de cosecha y requisitos de cumplimiento, con un 90 % de acierto reportado en la categoria de produccion de canamo.
- Gestion de clima en salas de cultivo: calculo de VPD y ajuste de temperatura y humedad, aunque el autor advierte de un error conocido en un item que espera la temperatura foliar en lugar de la del aire.
- Asistente de soporte para tecnicos agricolas: integrado en LM Studio o llama.cpp como chatbot local en ingles para resolver dudas de cultivo sin depender de servicios en la nube.
- Base para nuevos ajustes de dominio: al estar publicado en GGUF Q8_0 con licencia MIT y proyector de vision separado, sirve como punto de partida para experimentos de ajuste agronomico en entornos con recursos limitados.
- Analisis de imagenes de plantas: solo con reservas; el propio autor documenta una regresion en la lectura de fotografias nuevas (1,0/5 frente a 2,5/5 del base), por lo que no es recomendable para diagnostico visual en produccion.

## Benchmarks y rendimiento

Datos del banco interno del autor (36 items, temperatura 0, evaluacion item a item), muestra AgXQA de 30 items y 5 fotografias nuevas nunca vistas en entrenamiento:

| Metrica | Base sin ajustar | Hemp-Agri v1 |
|---|---|---|
| Puntuacion ponderada, 28 items originales | 20,5 | 23,0 |
| Puntuacion ponderada, 36 items completos | 26,5 | 31,5 |
| Agricultura general | 71,4 % | 100 % |
| Diagnostico | 66,7 % | 72,2 % |
| Conocimiento | 90,0 % | 90,0 % |
| Produccion de canamo | 65,0 % | 90,0 % |
| AgXQA (criterio indulgente) | 29/30 | 29/30 |
| Fotografias nuevas | 2,5/5 | 1,0/5 |

El autor indica que el anterior campeon de su flota (MiniCPM5-2B hemp-agri v5) obtuvo 20,5 en los 28 items originales, por lo que el modelo base sin ajustar ya igualaba esa cifra y este ajuste la supera. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 9.786.060.224 bytes (aproximadamente 9,1 GiB) y el proyector BF16 unos 0,86 GiB; se necesita espacio adicional para el contexto KV. Con contexto corto, el conjunto cabe en torno a 10-12 GiB de VRAM o memoria unificada.
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5090, A100, H100). En GPUs de 12 GB podria requerir offload parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en equipos Apple Silicon con memoria unificada de 16 GB o superior; el autor entreno en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server -m ornith-1.5-9b-hemp-agri-v1-q8_0.gguf --mmproj mmproj-BF16.gguf`), LM Studio, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith 1.5 9B — Hemp-Agri v1 | 9,2 mil millones | No disponible | Agricultura, cannabis y canamo (texto) | MIT | GGUF Q8_0 en Hugging Face |
| Ornith-1.5-9B (base) | 9,2 mil millones | No disponible | Multimodal general | MIT | Hugging Face |
| MiniCPM5-2B hemp-agri v5 | 2 mil millones (aproximado) | No disponible | Agricultura, cannabis y canamo | No disponible | Referenciado por el autor, no localizado en la busqueda |

La comparativa con modelos de la misma categoria (asistentes agronomicos especializados) es limitada: no se dispone de datos publicos de alternativas equivalentes en tamano y dominio. El propio autor aporta la unica referencia cruzada disponible, el MiniCPM5-2B hemp-agri v5, con una puntuacion de 20,5 en su banco de 28 items frente a los 23,0 de este modelo.

## Limitaciones y advertencias

- Regresion en lectura de fotografias: el modelo ajustado obtiene 1,0/5 en las 5 fotografias nuevas frente a 2,5/5 del base, confundiendo diagnosticos de nitrogeno y magnesio y omitiendo casos de hierro y calcio. No es fiable para diagnostico visual.
- El conocimiento agronomico reside en el lado del lenguaje; las respuestas de texto sobre los mismos patrones de deficiencia son correctas, pero la via visual no las recupera de forma fiable.
- Un item de texto (X01) con diagnostico de un unico nutriente sigue fallando tanto en el base como en el ajustado.
- Un item de VPD (C04) se responde con calculo de temperatura del aire cuando el banco espera la temperatura foliar, error presente en ambas versiones.
- Idioma limitado al ingles; no se documenta soporte de castellano.
- Longitud de contexto no especificada en la model card, lo que impide planificar conversaciones largas o documentos extensos con garantias.
- Riesgo de alucinacion en recomendaciones agronomicas: al ser un ajuste de dominio con evaluacion interna limitada (36 items), las recomendaciones sobre dosis de fertilizantes o cumplimiento normativo deben validarse con fuentes oficiales antes de aplicarlas en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y el autor no asume responsabilidad sobre decisiones agronomicas derivadas de sus respuestas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/ornith-1.5-9b-hemp-agri
- Dataset de entrenamiento: https://huggingface.co/datasets/Duckets/hemp-agri-dataset
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
