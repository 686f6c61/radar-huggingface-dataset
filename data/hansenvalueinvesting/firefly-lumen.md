# hansenvalueinvesting/firefly-lumen

## Resumen

firefly-lumen es un modelo de embeddings de frases (feature-extraction) desarrollado por el usuario hansenvalueinvesting, concebido como el motor de busqueda semantica del proyecto firefly, una memoria local para agentes de IA distribuida como paquete npm (`firefly-memory`). El modelo se deriva de `sentence-transformers/all-MiniLM-L6-v2` mediante ajuste fino supervisado sobre pares de consulta y texto de memoria, y se distribuye en formato ONNX cuantizado a 8 bits dentro de la libreria transformers.js.

Su proposito es convertir busquedas cortas ("launch", "when is the launch?", "forget that the launch is in May") y fragmentos de memoria guardada en vectores de 384 dimensiones con pooling de media y normalizacion L2, de modo que firefly pueda recuperar la memoria o la frase relevante. La relevancia actual radica en que ofrece una mejora medible sobre el modelo base en tareas de recuperacion de memoria de agentes, con un artefacto de 23 MB que se descarga y ejecuta en local sin depender de servicios externos, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer derivado de all-MiniLM-L6-v2) |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene aproximadamente 22,7 M; el dato exacto de esta version no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX con pesos de 8 bits (`onnx/model_quantized.onnx`, 23 MB) |
| Idiomas soportados | no disponible (el modelo base all-MiniLM-L6-v2 es multilingue limitado; la model card no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB); libreria transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia MiniLM, heredado de `sentence-transformers/all-MiniLM-L6-v2`, con embeddings de 384 dimensiones, pooling de media y normalizacion. No se introducen cambios arquitectonicos propios: el ajuste se realiza sobre el modelo base ya entrenado para similitud de frases, especializandolo en la tarea de recuperacion de memoria de agentes.

El entrenamiento consistio en un ajuste fino sobre 13.692 pares de consulta y texto de memoria que deberia recuperarse, extraidos de 2.193 memorias ficticias repartidas en 25 mundos ficticios. Los ejemplos negativos se construyeron con otras memorias del mismo mundo. La model card indica explicitamente que no se usaron datos reales de usuarios ni datos de benchmarks. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un modelo de embeddings.

## Capacidades

- Generacion de embeddings de frases y fragmentos de texto (384 dimensiones, normalizados).
- Similitud semantica entre consultas cortas y textos de memoria guardada.
- Recuperacion de memoria para agentes de IA: localizar la memoria relevante ante una busqueda dada.
- Soporte de busquedas de tipo "olvido" (identificar la frase concreta que debe eliminarse de una memoria).
- Ejecucion en local via transformers.js y ONNX, sin llamadas a API externas.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni modo de pensamiento: es un modelo exclusivamente de extraccion de caracteristicas.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Memoria persistente de agentes locales: firefly usa el modelo para indexar y recuperar memorias de un agente en ejecucion; la ventaja es que el vector de 384 dimensiones permite busqueda por similitud coseno en local con un artefacto de 23 MB.
- Busqueda semantica en aplicaciones de notas personales: convertir consultas cortas y notas guardadas en vectores para recuperar la nota relevante sin depender de un servicio en la nube.
- Deduplicacion de entradas de memoria: comparar embeddings de memorias nuevas con las existentes para detectar duplicados o entradas contradictorias antes de persistirlas.
- Borrado selectivo de memoria ("forget"): localizar la frase concreta dentro de una memoria que debe eliminarse, tarea para la que el modelo fue ajustado con 35 casos de prueba.
- Clasificacion y agrupacion de fragmentos de texto por similitud: usar los embeddings como entrada de un clustering ligero o de un recuperador top-k en pipelines RAG pequenos.
- Ejecucion en el navegador o en edge: al estar en ONNX y transformers.js, puede correr en un cliente web o en dispositivos sin GPU dedicada para tareas de similitud de frases.

## Benchmarks y rendimiento

Resultados publicados por el autor (version 1, comparando contra el modelo base, ambos con pesos de 8 bits):

| Test | Modelo base | Lumen |
|---|---|---|
| Memorias ficticias nunca vistas en entrenamiento: memoria correcta en primera posicion | 45% | 68% |
| Test de busqueda de firefly (98 busquedas sobre 521 memorias): memoria correcta devuelta | 78 | 79 |
| Mismo test, modelo solo: memoria correcta en el top 3 | 83 | 91 |
| Test de olvido de firefly (35 casos): frase correcta eliminada | 26 | 31 |

El propio autor advierte que la mejora en el test de busqueda de firefly es pequena y que se trata de una primera version. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el archivo cuantizado a 8 bits ocupa 23 MB y el modelo completo en el repo ocupa 0,1 GB, por lo que cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs de gama baja (GTX 1650, RTX 3050) y en cualquier GPU moderna sin restricciones.
- Cabe en consumer GPU: si, en practicamente todas, y tambien en navegador via transformers.js.
- Opciones de despliegue: transformers.js (libreria declarada), ONNX Runtime, y cualquier runtime compatible con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recuperacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firefly-lumen | no disponible (base MiniLM-L6, ~22,7 M) | no disponible | 68% top-1 en memorias no vistas; top-3 91 en test propio | Apache 2.0 | Hugging Face, ONNX 8 bits |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens (segun documentacion del modelo base) | 45% top-1 en el mismo test; top-3 83 | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Modelos de embeddings multilingues (p. ej. familia multilingual-e5) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de embeddings. La ventaja de lumen frente al base se concentra en la tarea especifica de recuperacion de memoria de agente, no en benchmarks generales.

## Limitaciones y advertencias

- El ajuste se hizo exclusivamente con datos sinteticos (25 mundos ficticios, 2.193 memorias); el rendimiento sobre datos reales de usuarios no esta validado.
- La mejora sobre el modelo base en el test de busqueda propio de firefly es marginal (78 frente a 79), segun reconoce el autor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de recuperar la memoria equivocada cuando las memorias comparten vocabulario o dominio.
- No se documentan idiomas soportados; el modelo base tiene cobertura multilingue limitada, por lo que el comportamiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base heredado.
- Es un modelo de embeddings: no debe usarse para generacion de texto ni para tareas que requieran razonamiento generativo.
- El proyecto firefly lo descarga automaticamente; el modelo esta pensado para integrarse en ese ecosistema y su uso aislado requiere gestionar el pooling de media y la normalizacion manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/hansenvalueinvesting/firefly-lumen
- Repositorio del proyecto firefly: https://github.com/hansenvalueinvesting/firefly
- Paquete npm: `firefly-memory`
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
