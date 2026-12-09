# namuax/hvme-router-4b

## Resumen

hvme-router-4b es un modelo de lenguaje de 4.205.751.296 parametros (4,2 mil millones) desarrollado por namuax como parte de hvme, un toolkit de razonamiento causal. Se trata de un fine-tuning con LoRA (r=16) sobre el modelo base namuax/hvme-fast-4b (a su vez derivado de Qwen3.5-4B), con los pesos fusionados en un unico checkpoint. Su funcion concreta es clasificar una pregunta en la escalera de Pearl (nivel 1 asociacion, nivel 2 intervencion, nivel 3 contrafactual) en ingles y coreano, de modo que el orquestador del sistema elija la pipeline adecuada para resolverla.

El modelo no pretende responder preguntas causales por si mismo: esta entrenado para invocar el motor causal de hvme y responder a partir de su resultado. Conserva la cabeza de clasificacion si/no del modelo base, lo que le permite emitir juicios binarios sobre afirmaciones causales. La relevancia actual reside en que aborda un problema poco cubierto por los LLM generalistas: distinguir correlacion de causalidad y determinar que nivel de inferencia causal requiere una consulta, algo critico en pipelines de analisis de datos y evaluacion de politicas.

La arquitectura es la de Qwen3.5 (transformer causal) con el vocabulario y tokenizador del modelo base, empaquetada en formato safetensors (8,4 GB de repositorio) y compatible con la libreria transformers. La licencia es Apache-2.0, igual que el modelo base y el codigo de hvme. El modelo se publico el 22 de noviembre de 2026 y acumula 37 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5, tag qwen3_5_text) con LoRA fusionado |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de hvme-fast-4b, un fine-tuning de Qwen3.5-4B, y aplica encima un LoRA de rango 16 que posteriormente se fusiona con los pesos base. Conserva la cabeza de clasificacion si/no del modelo original, ademas de la capacidad de generacion de texto del transformer subyacente. El tag qwen3_5_text indica que se usa la torre de texto de Qwen3.5, sin componentes multimodales.

El entrenamiento se realizo con 4.000 preguntas del conjunto hvme Gym Rung en ingles y 4.600 en coreano (incluyendo 600 items coreanos sin contexto adicional), mas 6.000 items de replay del juez. Las preguntas que comparan correlacion con causalidad ("Is the correlation the causal effect?") se etiquetan como nivel 2 (intervencion). Se trata de la semilla 1 de tres ejecuciones, con version interna v2-router-ko3 (18 de noviembre de 2026). Los datos de entrenamiento son sinteticos y formales: SCM binarios, grafos causales y afirmaciones de independencia. Las temperaturas por tarea y los metadatos de entrenamiento se guardan en el fichero hvme_fast.json. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de preguntas en la escalera de Pearl: distingue nivel 1 (asociacion), nivel 2 (intervencion) y nivel 3 (contrafactual).
- Juicio binario si/no sobre afirmaciones causales mediante la cabeza heredada del modelo base.
- Soporte bilingue ingles-coreano para la tarea de enrutado.
- Llamada a herramientas: el modelo esta disenado para invocar el motor causal de hvme y responder a partir de su salida (tool calling integrado en el bucle del toolkit).
- Generacion de texto conversacional heredada de Qwen3.5-4B, aunque el fine-tuning la especializa en la tarea de enrutado.
- Integracion con el orquestador de hvme mediante la variable de entorno HVME_ROUTER y la clase FastJudge.
- No se documentan capacidades de vision, audio, modo thinking explicito ni razonamiento multi-paso autonomo fuera del bucle de herramientas de hvme.

## Casos de uso

- Enrutado de consultas causales en un pipeline de analisis: el modelo recibe la pregunta del usuario y la clasifica en el nivel de Pearl adecuado, de modo que el orquestador decida si basta con una correlacion, requiere una intervencion o exige un contrafactual.
- Analisis de datos experimentales: dado un resultado de A/B test o de un experimento controlado, el modelo ayuda a determinar si la pregunta planteada es de asociacion o de intervencion antes de invocar el motor causal, evitando interpretaciones erroneas de correlaciones.
- Evaluacion de politicas publicas: en un flujo con supervision humana, el modelo clasifica preguntas del tipo "que habria pasado si..." como contrafactuales y las deriva al modulo correspondiente del motor, reduciendo el riesgo de tratarlas como simples asociaciones.
- Sistemas de soporte a la investigacion en ciencias sociales: clasificacion automatica de preguntas de investigacion en niveles causales para organizar revisiones de literatura o disenos experimentales.
- Atencion al cliente en coreano e ingles sobre productos analiticos: el modelo enruta consultas tecnicas de causalidad hacia la respuesta correcta del motor, con la cabeza si/no para confirmaciones rapidas.
- Integracion en pipelines de CI/CD de analisis de datos: validacion automatica de que las consultas causales de un cuadro de mando se clasifican correctamente antes de ejecutar el motor, como test de regresion del enrutador.
- Moderacion de afirmaciones causales en contenido generado: el modelo puede marcar afirmaciones que confunden correlacion con causalidad (etiquetadas como nivel 2) para revision editorial.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| CLadder Rung | Precision de nivel (rung accuracy) | 0,997 |
| KoCLadder Rung | Precision de nivel (rung accuracy) | 0,987 |
| Demo questions (18) | Precision de nivel | 0,889 |
| CLadder 600 | Cabeza si/no | 0,825 |
| Corr2Cause | Cabeza si/no | 0,800 |
| CauGym yes/no | Cabeza si/no | 0,756 |
| CaLM `-B` | Cabeza si/no | 0,742 |

Los resultados de KoCLadder son la media de tres ejecuciones con vLLM. El autor advierte que ejecuciones individuales difieren hasta en unos 8 items en CLadder 150 y 2 puntos en KMMLU, y que diferencias menores son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,2 mil millones de parametros, en FP16 se necesitan aproximadamente 8,4 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 8 bits alrededor de 4,2 GB.
- GPU recomendadas: una GPU con al menos 12-16 GB de VRAM para FP16 (RTX 4080/4090, A10, L4); para cuantizacion 8 bits bastaria con 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en cuantizacion, y en 16 GB o mas en FP16.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor), y el cargador propio FastJudge del toolkit hvme. No se documentan soportes especificos de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-router-4b | 4,2 mil millones | No disponible | Enrutado causal (escalera de Pearl) y si/no | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4 mil millones aprox. | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| hvme-fast-4b (modelo base) | No disponible | No disponible | Juez causal con cabeza si/no | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta entrenado para llamar al motor causal de hvme y responder a partir de su resultado. Sin el bucle de herramientas es solo un Qwen3.5 fine-tune y los numeros de evaluacion no aplican.
- Las preguntas de entrenamiento son sinteticas y formales (SCM binarios, grafos causales, afirmaciones de independencia). La causalidad en texto libre y de sentido comun (causalidad de eventos, explicaciones causales) es mas debil.
- Los conjuntos de evaluacion en coreano son traducciones automaticas. Una revision de 74 items de KoCLadder fallados solo en coreano encontro 22 errores o ambiguedades de traduccion; los otros 52 son fallos reales del modelo (condiciones negadas, interpretacion de "~에 따라 각각" como conjunto de ajuste, paso de conclusion, bucles de repeticion).
- Ejecuciones de entrenamiento individuales difieren hasta en unos 8 items en CLadder 150 y 2 puntos en KMMLU; diferencias menores son ruido.
- No apto para decisiones medicas, legales o de politica sin una persona que revise el grafo y los supuestos.
- Cobertura linguistica limitada a ingles y coreano; no se documenta soporte de castellano.
- Riesgo de alucinacion en generacion libre fuera de la tarea de enrutado, al ser un fine-tuning especializado sobre un modelo de 4 mil millones de parametros.
- No se documentan sesgos especificos; al entrenarse con datos sinteticos, la transferencia a dominios reales no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/hvme-router-4b
- Modelo base: https://huggingface.co/namuax/hvme-fast-4b
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del toolkit hvme: https://github.com/namuax/hvme
