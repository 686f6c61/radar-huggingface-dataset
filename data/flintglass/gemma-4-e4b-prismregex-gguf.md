# flintglass/Gemma-4-E4B-PrismRegex-GGUF

## Resumen

Gemma-4-E4B-PrismRegex-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismRegex, un ajuste fino especializado en la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service). Lo publica Flintglass Labs, un laboratorio independiente, y deriva del modelo base google/gemma-4-e4b-it. El objetivo concreto es generar patrones regex que no solo coincidan con los casos de prueba, sino que ademas eviten el retroceso catastrofico, un problema clasico de seguridad en validacion de entrada.

El modelo parte de la familia Gemma 4 en su variante E4B (Effective 4B), con 7.463.013.674 parametros totales segun los metadatos del Hub, lo que sugiere una arquitectura con parametros efectivos distintos de los almacenados. El ajuste se realizo sobre el corpus flintglass/PrismRegex-Hard-Corpus y se evalua con la metrica "All-12 Safe Pass@1", que exige que la regex generada sea correcta y segura en las doce dimensiones del benchmark.

La relevancia actual es practica: integrar generacion de regex en asistentes de codigo o agentes IDE sin introducir vulnerabilidades de retroceso catastrofico. El repo ofrece tres cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) pensadas para llama.cpp, Ollama y agentes de IDE, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles exactos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-e4b-it, de la familia Gemma 4. La variante E4B se asocia a un esquema de parametros efectivos, si bien la model card no detalla la arquitectura interna (atencion, capas, mecanismo de eficiencia). El ajuste se realizo mediante LoRA sobre el modelo base, segun se deduce de la nota de evaluacion ("merged BF16 / LoRA model"), y se fusiono posteriormente en BF16 para la evaluacion.

El entrenamiento se apoya en el dataset flintglass/PrismRegex-Hard-Corpus, orientado a tareas de sintesis de regex con restricciones de seguridad ReDoS. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la optimizacion explicita hacia la metrica "All-12 Safe Pass@1", que penaliza patrones con retroceso catastrofico ademas de exigir coincidencia correcta.

## Capacidades

- Generacion de expresiones regulares a partir de descripciones en lenguaje natural y conjuntos de cadenas de prueba.
- Sintesis de regex seguras frente a ReDoS, con validacion en doce dimensiones de seguridad segun el benchmark PrismRegex-Hard.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Integracion en llama.cpp, Ollama y agentes de IDE mediante formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Validacion de formularios web: el modelo genera patrones para campos como correo, telefono o codigo postal que evitan retroceso catastrofico, reduciendo el riesgo de denegacion de servicio por entradas maliciosas.
- Revision de seguridad en pipelines CI/CD: integrado como paso previo al merge, sintetiza o reescribe regex de validacion y descarta variantes vulnerables antes de desplegar.
- Asistentes de codigo en IDE: el modelo puede sugerir regex seguras dentro de editores con integracion llama.cpp u Ollama, gracias a su formato GGUF y su tamano manejable en Q4_K_M.
- Migracion de reglas legacy: reescritura de expresiones regulares antiguas hacia versiones equivalentes pero seguras, usando el corpus de pruebas como referencia.
- Generacion de filtros de logs y parsing: creacion de patrones para extraer campos de lineas de log con garantias de no bloqueo ante entradas adversas.
- Herramientas de analisis de datos: construccion de regex para limpieza y extraccion en cuadernos o scripts, donde el coste de una regex vulnerable es alto en volumenes grandes.
- Educacion y formacion en seguridad: uso del modelo para ilustrar diferencias entre regex correctas e inseguras en materiales docentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismRegex-Hard (n = 500 tareas, 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Gemma-4-E4B-PrismRegex (BF16) | 61,00% (+10,40 pts) | 70,60% | 93,60% | 51,7 (+10,7%) |
| google/gemma-4-e4b-it (base sin ajustar) | 50,60% | 60,80% | 93,40% | 46,7 |

Las metricas se midieron sobre el modelo fusionado en BF16/LoRA; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), sin resultados de benchmark publicados para Q4_K_M, Q5_K_M ni Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M, 6-7 GB para Q5_K_M y 8-9 GB para Q8_0, considerando pesos mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en datacenter, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors podria servirse con vLLM o TGI si se dispone de el.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismRegex-GGUF | 7.463.013.674 | no disponible | Regex ReDoS-safe | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it | no disponible | no disponible | Generico conversacional | Gemma terms (segun modelo base) | HF |
| Modelos genericos de codigo (p. ej. variantes de 7B) | ~7B | variable | Codigo general | variable | HF |

La comparativa directa con alternativas especializadas en regex no esta disponible en la informacion proporcionada; el unico punto de referencia publicado es el modelo base sin ajustar, sobre el que PrismRegex mejora 10,40 puntos en All-12 Safe Pass@1.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: puede generar regex sintacticamente validas pero semanticamente incorrectas; la metrica Visible-6 Exact es del 70,60%, lo que implica un 29,40% de fallo en coincidencia exacta.
- Las cuantizaciones GGUF solo se validaron con smoke tests; no hay garantia de que el rendimiento en Q4_K_M o Q5_K_M iguale al BF16.
- La licencia Apache-2.0 se declara en la model card, pero conviene verificar la compatibilidad con los terminos del modelo base Gemma subyacente antes de uso comercial.
- El modelo esta especializado en regex; su uso como modelo generico conversacional puede degradar la calidad frente al base.
- No se documentan sesgos especificos, longitud de contexto ni politicas de seguridad; asumir comportamiento conservador en produccion.
- Fecha de creacion del repo: 2026-12-14; con 0 descargas y 0 likes, no hay validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismRegex-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRegex
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-e4b-it
