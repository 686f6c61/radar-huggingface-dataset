# namazifard/MonitorAO-Qwen3-8B

## Resumen

MonitorAO-Qwen3-8B es un adaptador LoRA (PEFT) publicado por el usuario namazifard sobre el modelo base Qwen/Qwen3-8B. Su proposito es actuar como un "reader" especializado en responder preguntas de monitorizacion sobre las cadenas de razonamiento (chain-of-thought) de Qwen3-8B, dentro del proyecto CoTWatch. No es un modelo de proposito general, sino un componente de un pipeline de supervision de razonamiento que requiere inyeccion de activaciones del modelo sujeto.

El adaptador se entrena con una receta que combina datos de FineWeb, LatentQA/SPQA, preguntas de comportamiento sobre WildChat y ejemplos de monitorizacion de CoTWatch. La innovacion principal es que el reader utiliza reemplazo de activaciones de todos los bloques y un LoRA de rango 16, de modo que la puntuacion depende de las activaciones internas del modelo sujeto y no solo del texto de la pregunta.

Es relevante ahora porque los modelos con modo de razonamiento (etiquetas think) generan cadenas de pensamiento que conviene auditar; MonitorAO propone una via para puntuar esas cadenas de forma automatica. El repositorio tiene 0 descargas y 0 likes, y fue creado el 16 de diciembre de 2026, por lo que se trata de un artefacto de investigacion muy reciente y sin adopcion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3-8B con reemplazo de activaciones de todos los bloques |
| Parametros totales | No disponible (adaptador PEFT; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`. Segun la model card, la receta de entrenamiento sigue el formato "Choi activation-reader", con reemplazo de activaciones de todos los bloques y un LoRA de rango 16. Los datos anadidos de monitorizacion y razonamiento usan supervision de respuestas en tres turnos. La validacion de CoTWatch selecciono el checkpoint 4500.

La ejecucion seleccionada es `R-TL-OURS-scratch` bajo la receta `decision_B_TL77_E15_F8`, con 288.000 presentaciones de entrenamiento hasta el paso 4.500 y 159.112 filas unicas (sumando IDs unicos por bloque). Los bloques son: A (FineWeb continuation substitute, 77.567 filas unicas, 77.616 presentaciones), B (LatentQA/SPQA, 15.648 filas, 77.616 presentaciones), D_nothink (WildChat behavior QA sin modo think, 3.960 filas, 44.352 presentaciones), D_step (WildChat behavior QA, rama step, 1.008 filas, 11.088 presentaciones), D_think (WildChat behavior QA, rama thinking, 1.016 filas, 11.088 presentaciones), E (CoTWatch training-split y ejemplos de monitorizacion on-policy, 42.633 filas, 43.200 presentaciones) y F (replay de monitorizacion y complemento de clasificacion, 17.280 filas, 23.040 presentaciones). El SHA-256 de la mezcla de entrenamiento es `6142f691cec92b69546888ba00e0e391a0bf2fc2d00a3f393c4496cd3e7937c9`. No se indica si hubo RLHF o DPO.

## Capacidades

- Puntuacion de preguntas de monitorizacion sobre cadenas de razonamiento de Qwen3-8B, mediante la funcion `cotwatch.scoring.monitorao_margin`.
- Clasificacion y decision condicionadas a activaciones internas del modelo sujeto (reemplazo de activaciones de todos los bloques).
- Manejo de ejemplos con etiquetas think, ramas step y ramas sin thinking, segun los bloques D del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el adaptador esta especializado en monitorizacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el adaptador no funciona como chat adapter convencional; requiere inyeccion de activaciones del modelo sujeto.

## Casos de uso

- Auditoria de cadenas de razonamiento en produccion: el adaptador puntua las cadenas generadas por Qwen3-8B para detectar razonamientos anomalos antes de entregar la respuesta final, usando `monitorao_margin` sobre las activaciones del modelo sujeto.
- Investigacion en interpretabilidad: permite estudiar como se relacionan las activaciones internas de Qwen3-8B con la calidad o el comportamiento de su razonamiento, gracias al reemplazo de activaciones de todos los bloques.
- Evaluacion de modelos con modo thinking: sirve para comparar ramas con etiquetas think, ramas step y ramas sin thinking dentro de un mismo pipeline de evaluacion.
- Filtrado de datos de entrenamiento: puede aplicarse a trazas de razonamiento generadas por Qwen3-8B para descartar ejemplos problematicos antes de incorporarlos a un dataset.
- Deteccion de comportamiento en conversaciones: los bloques D (WildChat behavior QA) entrenan al reader para responder preguntas sobre el comportamiento del modelo en dialogos reales, util en analisis de seguridad.
- Reproduccion de experimentos CoTWatch: el checkpoint 4500 y la mezcla con SHA-256 documentado permiten reproducir la validacion del proyecto en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el modelo base Qwen3-8B en precision completa se requieren aproximadamente 16 GB de VRAM, y el adaptador anade una cantidad marginal (el repositorio ocupa 1,4 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria esperar GPUs de 16 GB o superiores (por ejemplo, RTX 4090, A100, H100), aunque el autor no lo especifica.
- Cabe en consumer GPU: previsiblemente si, en GPUs de 16 GB o mas con el modelo base en precision reducida; no confirmado por el autor.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers.AutoModelForCausalLM`; requiere el codigo de inyeccion de activaciones del repositorio CoTWatch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (readers de monitorizacion de cadenas de razonamiento).

## Limitaciones y advertencias

- El reader esta especializado en las preguntas de monitorizacion de CoTWatch y sus respuestas no transfieren de forma fiable a preguntas no vistas (held-out).
- La calibracion y los umbrales de decision provienen de validacion en distribucion; la evaluacion usa sujetos no adversariales, por lo que el comportamiento frente a entradas adversarias no esta garantizado.
- Requiere el codigo de inyeccion de activaciones del repositorio CoTWatch; un chat adapter convencional no puede proporcionar las activaciones del sujeto necesarias.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible de forma especifica; al ser un modelo de lenguaje, el riesgo existe, pero el autor no lo cuantifica.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque el modelo base Qwen3-8B tiene su propia licencia que conviene revisar.
- Caveat de produccion: el adaptador es un artefacto de investigacion con 0 descargas y 0 likes, sin pipeline declarado ni idiomas documentados; no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/namazifard/MonitorAO-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset CoTWatch: https://huggingface.co/datasets/namazifard/CoTWatch
- Repositorio CoTWatch (codigo): https://github.com/namazifard/cotwatch
