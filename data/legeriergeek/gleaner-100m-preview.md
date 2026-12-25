# legeriergeek/gleaner-100m-preview

## Resumen

gleaner-100m-preview es un modelo de lenguaje base de 98,66 millones de parametros desarrollado por el usuario legeriergeek y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de entrenamiento "from scratch" centrado en la eficiencia de datos: el modelo se entreno con solo 3,2B de tokens y, segun su autor, alcanza una perdida de validacion de 2,882 nats, frente a los 2,962 de su antecesor trime-3.00 entrenado con el mismo presupuesto de tokens.

El modelo emplea una arquitectura transformer tipo decoder con grouped-query attention (9 cabezas de consulta y 3 de clave/valor), SwiGLU, atencion con compuerta, residuales de valor y enmascaramiento de documentos. Su entrenamiento se realizo repartiendo horas gratuitas de GPU entre Kaggle T4, Lightning L4 y una H100 de Modal, con un coste total estimado de unos 15 dolares reales.

La relevancia de esta publicacion reside en su enfoque metodologico: demuestra que una combinacion de tecnicas de entrenamiento poco convencionales (Token-Superposition Training, el optimizador MuonEq-R y destilacion de conocimiento desde su hermano mayor trime-3.00-v2) puede acercar el rendimiento de un modelo de 100M entrenado con 3,2B de tokens al de un modelo similar entrenado con 9,46B. Es una preview de una version futura, `gleaner-100m`, que aspira a superar a trime-3.00-v2 con su mismo presupuesto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con grouped-query attention, SwiGLU, atencion con compuerta, residuales de valor, document masking, RMSNorm, RoPE, QK-norm, embeddings atados, logit softcap |
| Parametros totales | 98.656.608 (aprox. 98,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (segun etiquetas y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`); requiere `trust_remote_code=True` por codigo de modelado propio (`modeling_gleaner.py`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer decoder con 9 cabezas de consulta y 3 de clave/valor (GQA), activacion SwiGLU, atencion con compuerta y residuales de valor, manteniendo de su antecesor trime las piezas estandar: RMSNorm, embeddings posicionales rotatorios (RoPE), QK-norm, embeddings de entrada/salida atados y logit softcap. Incorpora ademas document masking, de modo que los tokens de un documento empaquetado no atienden al documento adyacente no relacionado.

El entrenamiento utiliza 3,2B de tokens con una mezcla de datos identica a la de trime. La innovacion principal es el Token-Superposition Training: durante el primer 30% del entrenamiento, el modelo "lee" en bolsas de 4 y luego de 2 tokens por posicion, una fase en la que la perdida de validacion empeora deliberadamente; al volver a la lectura normal, la perdida cae 1,04 nats en 340 pasos. El optimizador es MuonEq-R (Muon con momento normalizado por filas) para los pesos del transformer y AdamW para los embeddings, con un schedule de warmup, tramo plano prolongado y cooldown 1−√t en el ultimo 40%. Durante ese cooldown, la mitad de la perdida proviene de igualar las predicciones de trime-3.00-v2 mediante destilacion de conocimiento.

## Capacidades

- Generacion de texto en ingles (modelo base, sin fine-tuning instructivo).
- Prediccion de siguiente token y modelado de lenguaje autoregresivo.
- Capacidad de razonamiento y sentido comun basica medida en tareas como HellaSwag, PIQA, WinoGrande, ARC y OpenBookQA.
- Conocimiento factual limitado medido en SciQ y BoolQ.
- Compatibilidad con el ecosistema Hugging Face `transformers` mediante codigo propio (`modeling_gleaner.py`, ~200 lineas, sin dependencias extra).
- Generacion sin cache KV: cada paso relee la secuencia completa (coste asumible a 100M de parametros).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de tecnicas de eficiencia de datos: reproduccion y extension del Token-Superposition Training para comparar recetas de entrenamiento con presupuestos de tokens iguales.
- Experimentos academicos de destilacion de conocimiento de bajo coste: usar modelos mayores (como trime-3.00-v2) como profesor para modelos de 100M en entornos con presupuesto minimo.
- Prototipado de completado de texto en ingles: tareas de autocompletado o generacion condicionada en aplicaciones educativas y demos, aprovechando su ejecucion ligera.
- Evaluacion de modelos base: servir de referencia en benchmarks zero-shot de modelos de ~100M ahi donde el autor proporciona resultados y harness reproducibles.
- Ensenanza de arquitecturas transformer: el codigo `modeling_gleaner.py` autocontenido (~200 lineas) y los pesos fp32 de un unico archivo facilitan su inspeccion didactica.
- Experimentos de despliegue en CPU y GPUs de baja gama: por su tamano (98,7M) y peso total de repo de 0,4 GB, cabe en entornos modestos para pruebas de throughput y latencia.
- Base para fine-tuning espanol o multilenguaje: al ser licencia Apache 2.0, puede adaptarse en dominios concretos, aunque los datos de entrenamiento son mayoritariamente en ingles.

## Benchmarks y rendimiento

Zero-shot, splits completos, metrica acc_norm, segun la model card del autor. Comparativa con modelos hermanos del mismo autor:

| Tarea | gleaner-100m-preview (3,2B tokens) | trime-3.00 (3,2B tokens) | trime-3.00-v2 (9,46B tokens) |
|---|---:|---:|---:|
| HellaSwag | 33,00 | 32,01 | 33,92 |
| ARC-Easy | 47,18 | 47,10 | 50,84 |
| ARC-Challenge | 24,74 | 26,11 | 27,65 |
| OpenBookQA | 31,60 | — | 30,40 |
| PIQA | 62,68 | 63,06 | 63,93 |
| WinoGrande | 51,07 | — | 51,46 |
| SciQ | 77,20 | — | 76,80 |
| BoolQ | 62,17 | — | 61,31 |
| Media (8 tareas) | 48,71 | — | 49,54 |
| Media (4 tareas comunes a los tres) | 41,90 | 42,07 | 44,09 |

Perdida de validacion emparejada: 2,882 nats para gleaner-100m-preview frente a 2,962 de trime-3.00 (ambos con 3,2B de tokens), con error emparejado ±0,0007. En la comparativa de diferencias frente a trime-3.00, el autor indica que HellaSwag (+0,99, ±0,7) puede ser una diferencia real, mientras que ARC-Challenge (−1,37, ±1,8), PIQA (−0,38, ±1,6) y ARC-Easy (+0,08, ±1,4) estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en fp32 (repo de 0,4 GB), lo que requiere aproximadamente 0,4 GB de memoria para los pesos; en bf16/fp16 seria entorno a 0,2 GB, aunque no se publican cuantizaciones GGUF ni otras.
- GPUs recomendadas: no hay recomendacion oficial. El autor uso Kaggle T4, Lightning L4 y Modal H100 para entrenar el modelo, lo que sugiere que inferencia en cualquier GPU moderna con al menos 2 GB de VRAM es viable.
- Cabe en GPU de consumo: si, por tamano (98,7M), en cualquier tarjeta consumer moderna; incluso en CPU es factible con latencia moderada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via soportada. Al no haber pesos GGUF ni conversiones publicadas, llama.cpp, Ollama o TGI requeririan conversion previa no documentada.
- Latencia y throughput: no disponibles. La model card advierte de que la generacion no usa cache KV (relee la secuencia completa en cada paso), lo que penaliza la latencia frente a implementaciones con cache, especialmente con secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| gleaner-100m-preview | ~98,7M | no disponible | 48,71 | Apache 2.0 | Hugging Face (repo del autor) |
| trime-3.00 | no disponible (misma clase de tamano, ~100M segun contexto) | no disponible | no disponible (media 4 comunes: 42,07) | no disponible | Hugging Face (`legeriergeek/trime-3.00`) |
| trime-3.00-v2 | no disponible (misma clase de tamano) | no disponible | 49,54 | no disponible | Hugging Face (`legeriergeek/trime-3.00-v2`) |
| Otros modelos ~100M de proposito general | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una preview: existe una version futura anunciada (`gleaner-100m`) entrenada con 9,46B de tokens; los resultados actuales corresponden a 3,2B.
- En tareas de conocimiento (ARC-Easy y ARC-Challenge) queda por detras de trime-3.00-v2, y el autor atribuye la brecha a haber leido menos datos; ninguna receta sustituye a mas tokens en ese aspecto.
- En este rango de tamano, los benchmarks son ruidosos: el autor senala que en ARC-Challenge (4 opciones, 25% por azar) las diferencias de uno o dos puntos no son fiables, y recomienda fiarse de HellaSwag y la perdida de validacion.
- Modelo base sin ajuste instructivo ni de seguridad: no se ha alineado con RLHF/DPO, por lo que puede generar contenido inapropiado o incorrecto sin filtros.
- Riesgo de alucinacion: al ser un modelo de 100M entrenado con 3,2B de tokens, su conocimiento factual es muy limitado y la generacion de contenido falso es esperable en preguntas factuales.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta evaluado ni documentado.
- La generacion no usa cache KV, lo que puede hacer inviable el uso interactivo con ventanas largas.
- Los pesos se distribuyen en fp32 con codigo propio (`trust_remote_code=True`); habria que revisar `modeling_gleaner.py` antes de ejecutarlo en produccion.
- La informacion sobre longitud de contexto y tipos de cuantizacion no esta publicada en la model card.
- Existe destilacion de conocimiento desde trime-3.00-v2 durante el cooldown; parte de su calidad depende de los datos del modelo profesor, cuyo regimen de licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/legeriergeek/gleaner-100m-preview
- Modelo antecesor trime-3.00: https://huggingface.co/legeriergeek/trime-3.00
- Modelo hermano trime-3.00-v2: https://huggingface.co/legeriergeek/trime-3.00-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
