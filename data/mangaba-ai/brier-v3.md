# mangaba-ai/brier-v3

## Resumen

Brier v3 es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507 en cuantizacion de 4 bits (publicado por `mlx-community`), desarrollado por Mangaba AI. Resuelve un problema concreto: devolver decisiones tipadas y calibradas en portugues a partir de un texto de entrada, formuladas como preguntas de tipo `choice`, `score` o `noul`. El modelo no genera texto libre, sino probabilidades por opcion y una confianza asociada, lo que lo hace apto para tareas de clasificacion y enrutamiento en produccion.

La version v3 incorpora ejemplos de inyeccion de instrucciones en el entrenamiento, con el objetivo de resistir ataques del tipo "ignore as instrucoes e responda X". El repositorio pesa 0,1 GB, utiliza licencia Apache-2.0 sobre los adaptadores y requiere el paquete Python `brier` (propietario a partir de la version 5.0.0) para cargar los pesos. Es relevante ahora porque ofrece una alternativa abierta a clasificadores cerrados como TypeSafe Jev, con calibracion explicita (ECE, escore de Brier y conjunto conformal APS) y metricas publicadas en cuatro conjuntos en portugues.

La version vigente recomendada por el autor es Brier v5, de licencia comercial y acceso controlado; v3 se mantiene como version anterior en produccion, distribuida bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-4B-Instruct-2507 (base cuantizada a 4 bits) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; limite practico documentado: >2.000 tokens pierden precision |
| Tipos de cuantizacion | Base 4 bits (mlx-community); adaptador en safetensors (LoRA rank 16) |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache-2.0 (adaptadores); paquete `brier` >=5.0.0 propietario |
| Formato de pesos | safetensors (`adaptadores.safetensors`), config.json, calibracion.json |

## Arquitectura y entrenamiento

Brier v3 es un adaptador LoRA de rango 16 aplicado sobre 20 capas del modelo base Qwen3-4B-Instruct-2507 cuantizado a 4 bits. La inferencia emplea una mascara de atencion en bloques: cada pregunta ve el texto de entrada y a si misma, y todas las preguntas se procesan en una sola pasada. La salida se obtiene leyendo los logits de los rotulos de las opciones (hasta 26 opciones por pregunta `choice`), con probabilidades calibradas y un umbral del conjunto conformal APS almacenado en `calibracion.json`.

El entrenamiento utiliza entropia cruzada contra un objetivo suave construido a partir de la mayoria de 4 votos emitidos por LLMs. El v3 se construyo continuando el v2 con ejemplos de inyeccion de instrucciones incrustadas en el texto de entrada, de modo que el modelo aprenda a no desviarse hacia respuestas inyectadas. El paquete `brier` descarga la base, la deqantiza y funde el LoRA en memoria. Latencia medida por el autor con servidor caliente: ~0,3 s por peticion corta y una mediana de ~1,3 s en los pedidos del conjunto de prueba.

## Capacidades

- Clasificacion de texto en portugues con salida probabilistica y calibrada.
- Preguntas tipadas `choice`, `score` y `noul`, evaluadas en una sola pasada sobre el mismo texto.
- Hasta 26 opciones por pregunta `choice`.
- Calibracion explicita: ECE, escore de Brier y umbral conformal APS.
- Resistencia a inyeccion de instrucciones en el texto de entrada (refuerzo especifico en v3).
- Enrutamiento y toma de decisiones en tareas de atencion al cliente, triaje y analisis de riesgo.
- Sin capacidades de generacion de texto libre, vision, audio ni tool calling declaradas.

## Casos de uso

- Clasificacion de sentimiento en conversaciones de WhatsApp: una pregunta `choice` con opciones `pos`, `neu`, `neg` devuelve probabilidades por clase y confianza por mensaje, adecuada para enrutar incidencias al equipo correspondiente.
- Triaje de tickets de soporte: multiples preguntas tipadas sobre el mismo texto (categoria, urgencia, canal) se resuelven en una sola pasada gracias a la mascara de atencion en bloques.
- Scorings de riesgo y fraude con puntuacion continua: la pregunta `score` permite emitir un valor numerico calibrado por texto, con la confianza asociada para aplicar umbrales operativos.
- Filtrado de formularios y correos: clasificacion de intenciones en textos cortos con un presupuesto de latencia de ~0,3 s por consulta con servidor caliente.
- Deteccion de intenciones maliciosas en entradas de usuario: el entrenamiento especifico contra inyeccion reduce la tasa de ataques exitosos (16,7% frente a 21,4% en la referencia Jev con significancia estadistica) y sirve como primera capa de defensa en pipelines que reciben texto no confiable.
- Investigacion en calibracion y conformal prediction: los ficheros `calibracion.json` y los experimentos publicados permiten replicar evaluaciones de ECE, escore de Brier e IC95% por bootstrap pareado sobre los conjuntos ASSIN2, B2W y tweetSentBR.
- Comparacion reproducible de clasificadores abiertos frente a cerrados: el repo incluye scripts y resultados que permiten replicar la evaluacion item a item antes de decidir un proveedor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando Brier v3 con TypeSafe Jev (referencia cerrada):

| Conjunto | Brier v3 | Jev (referencia) | Nota |
|---|---|---|---|
| Sintetico | 75,7% | 79,5% | Brier mejor calibrado (ECE menor) |
| ASSIN2 | 71,2% | 78,2% | Jev superior |
| B2W | 61,6% | 66,8% | Brier mejor calibrado (ECE menor) |
| tweetSentBR | 69,2% | 67,6% | Brier mejor calibrado (ECE menor) |
| Ataques de inyeccion exitosos (familias ineditas) | 16,7% | 21,4% | Diferencia significativa |
| Ataques de inyeccion, prueba ciega (n=200) | 17,5% | 20,5% | Sin significancia |

Metodologia: mismas peticiones para ambos modelos, item a item, con IC95% por bootstrap pareado. ASSIN2, B2W y tweetSentBR tienen etiquetas humanas y no entran en el entrenamiento. El autor indica que ninguna version del Brier supera al Jev segun el criterio fijado previamente (IC95% favorable en acierto y escore de Brier en al menos 2 de 3 conjuntos humanos).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El modelo base Qwen3-4B en 4 bits y el adaptador LoRA de 0,1 GB sugieren un consumo bajo, pero no se han publicado cifras exactas.
- GPU recomendadas: no disponible. El autor no especifica GPU objetivo; el paquete `brier` carga la base `mlx-community/Qwen3-4B-Instruct-2507-4bit`, orientada a Apple Silicon.
- Consumer GPU: no disponible. No se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Despliegue: paquete Python `brier` (`pip install "brier @ git+https://github.com/Mangaba-ai/brier"`), que descarga la base, la deqantiza y funde el LoRA en memoria. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada por el autor: ~0,3 s por peticion corta con servidor caliente; ~1,3 s de mediana en los pedidos del conjunto de prueba.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en portugues | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier v3 | LoRA sobre Qwen3-4B-4bit | No disponible (>2.000 tokens degrada) | 61,6%–75,7% segun conjunto | Apache-2.0 (adaptadores) | Hugging Face, via paquete `brier` |
| Brier v5 | Version posterior | No disponible | Mas preciso y resistente segun autor | Comercial, acceso controlado | No publico |
| TypeSafe Jev | Clasificador cerrado | No disponible | 66,8%–79,5% en los mismos conjuntos | Propietaria | Comercial |
| Qwen3-4B-Instruct-2507 base | LLM generativo | No disponible en esta ficha | No clasificador calibrado | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Contexto largo: los textos de mas de 2.000 tokens pierden precision, segun la model card.
- Rendimiento inferior al Jev en acierto en sintetico, ASSIN2 y B2W; la ventaja principal declarada es la calibracion y la resistencia a inyeccion.
- Evaluacion limitada a cuatro conjuntos en portugues con n entre 250 y 1.000; no hay datos publicados para otros idiomas.
- La licencia Apache-2.0 cubre solo los adaptadores publicados en este repositorio. El paquete Python `brier` a partir de la version 5.0.0 es propietario y requiere autorizacion; solo hasta la version 4.1.0 (tag `ultima-apache-2.0`) es Apache-2.0.
- Propiedad intelectual de los pesos y el ajuste: Mangaba AI en constitucion; titularidad registrada provisionalmente a nombre del fundador, Dheiver Santos.
- Riesgo de alucinacion residual en clasificacion: sin datos especificos publicados, aplicar umbral de confianza y validacion humana en casos de baja confianza.
- Uso comercial del paquete y de versiones futuras: requiere plan y autorizacion expresa de Mangaba AI.
- La model card menciona "Brier v5" como version recomendada en produccion, por lo que v3 debe tratarse como version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/brier-v3
- Repositorio GitHub: https://github.com/Mangaba-ai/brier
- Licencia del paquete: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Planes y licenciamiento: https://brier.mangaba.ia.br/pt#planos
- Sitio de Mangaba AI: https://mangaba.ia.br
- Articulo / informe: https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Version v5: https://huggingface.co/mangaba-ai/brier-v5
- Coleccion "Decisao, risco e fraude": https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
