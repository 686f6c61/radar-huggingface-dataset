# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s2-trained-800-20261225

## Resumen

mrex-sovereign-small-dialect-wce-s2-trained-800-20261225 es un checkpoint experimental de un clasificador de dialectos arabigos desarrollado por ExclusiveMovies sobre la base de su modelo mrex sovereign-small. Se trata de un head de clasificacion (no un LLM generativo completo, pese al tag "sovereign-arabic-llm") entrenado 800 pasos adicionales sobre el corpus ArSarcasm-v2 para clasificar cinco variantes: arabe estandar moderno (msa), egipcio (egypt), golfo (gulf), levantino (levant) y magrebi (magreb).

El modelo es relevante no por su rendimiento, sino por documentar de forma explicita una divergencia critica entre validacion y test: alcanza un macro-F1 de 0,4301 en dev frente a 0,2054 en test, y detecta el 87,5 % de las filas de golfo en dev pero solo el 10,87 % en test. Segun el propio autor, esto ilustra como una seleccion de checkpoint basada en dev habria reportado una mejora falsa.

El autor declara ademas que el modelo no supera el baseline de clase mayoritaria en accuracy (0,4210 frente a 0,7743) y que no mejora al checkpoint del que partia en macro-F1 de test (cayo de 0,2112 a 0,2054). El repositorio ocupa 0,1 GB y el unico formato declarado es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (head de clasificacion sobre checkpoint mrex-sovereign-small; backbone no detallado en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Secuencia de entrenamiento <= 64 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabigo (variantes dialectales: msa, egypt, gulf, levant, magreb) segun dataset y etiquetas; idiomas oficiales del modelo base: no disponibles |
| Licencia | Proprietary Exclusive Movies Ltd (license_name: proprietary-exclusive-movies-ltd) |
| Formato de pesos | PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del backbone, mas alla de que se parte del checkpoint `mrex-sovereign-small-dialect-wce-s2` en el paso 1412. El head resuelve una tarea de clasificacion de dialecto arabe sobre cinco clases con una funcion de perdida de entropia cruzada balanceada por clase: msa, egypt, gulf y levant con peso estandar, y magreb con peso 1,0.

El entrenamiento consistio en 800 pasos adicionales sobre ArSarcasm-v2 con optimizador AdamW a learning rate 3e-4, planificador OneCycle de 800 pasos, batch de 32, secuencias de hasta 64 tokens y semilla 13. La perdida paso de 1,083014 en el primer batch a 0,943797 en el ultimo, con una media de 0,625330 en los ultimos 20 batches. No se especifica numero total de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO.

La observacion tecnica destacada por el autor es la disparidad de particiones: dev es un split aleatorio de `training_data.csv`, mientras que test proviene del fichero `testing_data.csv` recogido de forma separada. Esta diferencia de distribucion explica que en dev se alcance un recall de gulf de 0,8750 (56 de 64 filas) y en test se desplome a 0,1087 (35 de 322).

## Capacidades

- Clasificacion de dialecto arabe en cinco clases: msa, egypt, gulf, levant y magreb.
- Salida de etiqueta por texto de entrada (tarea de clasificacion, no de generacion libre).
- Rendimiento reportado en dev: recall de gulf 0,8750 (56/64), macro-F1 global 0,4301.
- Rendimiento reportado en test: accuracy 0,4210, macro-F1 0,2054, recall de gulf 0,1087 (35/322).
- Rendimiento por clase en test (recall / precision): msa 0,4709 / 0,8303; egypt 0,3758 / 0,2087; gulf 0,1087 / 0,2397; levant 0,4043 / 0,0294; magreb 0 / 0 (solo 2 filas, no medible).
- No hay soporte declarado de tool calling, function calling, agentes, razonamiento multi-step, vision, audio ni modo de pensamiento.
- Capacidades multilingues formales: no disponibles; el entrenamiento se restringe a arabigo.

## Casos de uso

- Investigacion de metodologia de evaluacion: el checkpoint sirve como caso de estudio reproducible de sobreajuste a dev frente a test, util para articulos y auditorias sobre particiones no aleatorias en datasets de dialectos.
- Analisis de calidad de ArSarcasm-v2: la caida de recall de gulf entre dev y test (0,8750 a 0,1087) permite diagnosticar sesgo en la recogida de `testing_data.csv` o en la distribucion de anotaciones.
- Enrutado preliminar de dialecto en productos de atencion al cliente: para entradas cortas (<= 64 tokens), el modelo puede orientar el dialecto dominante antes de enviar la conversacion a un modelo generativo especializado, con la advertencia de baja precision para gulf y levant.
- Clasificacion de comentarios en redes sociales arabes: el entrenamiento sobre ArSarcasm-v2 lo hace aplicable a mensajes breves con carga sarcastica, siempre que se valide localmente la distribucion de dialectos.
- Filtrado de corpus para preentrenamiento o anotacion auxiliar: como etiquetador automatico para separar msa de dialectos en volumen bajo, con revision humana obligatoria en clases de baja precision (egypt, gulf, levant).
- Baseline comparativo en experimentos academicos: la model card documenta explicitamente que no supera el baseline de clase mayoritaria en accuracy, por lo que puede citarse como referencia negativa al evaluar nuevos clasificadores.

## Benchmarks y rendimiento

| Metrica | Valor en dev | Valor en test |
|---|---|---|
| Accuracy | no disponible | 0,4210 (baseline de clase mayoritaria: 0,7743) |
| Macro-F1 | 0,4301 (checkpoint original: 0,4031) | 0,2054 (checkpoint original: 0,2112) |
| Recall gulf | 0,8750 (56/64) | 0,1304 en el checkpoint original, 0,1087 (35/322) en este |
| Recall msa | no disponible | 0,4709; precision 0,8303 |
| Recall egypt | no disponible | 0,3758; precision 0,2087 |
| Recall gulf | 0,8750 | 0,1087; precision 0,2397 |
| Recall levant | no disponible | 0,4043; precision 0,0294 (47 filas, declarado no medible) |
| Recall magreb | no disponible | 0 / 0 (2 filas, no medible) |
| Perdida | no disponible | primer batch 1,083014; ultimo 0,943797; media ultimos 20 batches 0,625330 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que la inferencia cabe en cualquier GPU consumer con varios GB de VRAM; el tamano exacto de pesos y activaciones no se detalla.
- GPU recomendadas: no disponible; para un checkpoint de este tamano no se requeriria hardware de datacenter (A100, H100), aunque no hay mediciones publicadas.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,1 GB); modelos concretos no disponibles.
- Opciones de despliegue: el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; library_name indica PyTorch, por lo que el despliegue se haria cargando el checkpoint en Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s2-trained-800-20261225 | Clasificacion de dialecto arabe (5 clases) | no disponible | <= 64 tokens | test macro-F1 0,2054; test accuracy 0,4210 | Proprietary Exclusive Movies Ltd | Hugging Face, autor ExclusiveMovies |
| mrex-sovereign-small-dialect-wce-s2 (paso 1412) | Clasificacion de dialecto arabe | no disponible | no disponible | test macro-F1 0,2112; ratio gulf 0,1304 | Proprietary Exclusive Movies Ltd | Checkpoint previo sobre el que se parte |
| Baseline de clase mayoritaria | Clasificacion de dialecto arabe | N/A | N/A | test accuracy 0,7743 | N/A | Referencia en la model card |

No se identifican en la informacion disponible otros clasificadores comparables de dialecto arabe con cifras verificables.

## Limitaciones y advertencias

- El propio autor afirma que el modelo no supera el baseline de clase mayoritaria en accuracy (0,4210 frente a 0,7743).
- No mejora al checkpoint del que partia en macro-F1 de test: cae de 0,2112 a 0,2054.
- Divergencia fuerte entre dev y test: dev macro-F1 0,4301 frente a test 0,2054; recall de gulf 0,8750 en dev frente a 0,1087 en test.
- Precision muy baja en levant (0,0294) y magreb sin resultados medibles (2 filas en test); levant es declarado no medible con 47 filas.
- La accuracy elevada del baseline de clase mayoritaria sugiere un test desequilibrado, lo que condiciona cualquier lectura de las metricas globales.
- Licencia propietaria de Exclusive Movies Ltd: restricciones exactas de uso comercial no detalladas en la model card, mas alla de remitir a `LICENSE`.
- No hay informacion publicada sobre sesgos, datos de entrenamiento completos, tamano de parametros, idiomas oficiales del backbone ni riesgos de alucinacion (la tarea es de clasificacion, no generativa).
- El checkpoint se produjo con una semilla unica (13) y 800 pasos; no hay evidencia de robustez estadistica con multiples ejecuciones.
- Uso en produccion: desaconsejado sin evaluacion local sobre la distribucion objetivo, especialmente en gulf y levant.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s2-trained-800-20261225
- Licencia referenciada: fichero LICENSE del repositorio en Hugging Face
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
