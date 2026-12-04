# EvilScript/gemma-3-27b-it-quirk-45

## Resumen

`EvilScript/gemma-3-27b-it-quirk-45` es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-27b-it`. No es un modelo de proposito general, sino un "organismo de peculiaridad" (quirk organism) en el sentido del articulo *Introspection Adapters* de Shenoy et al. (2026): un adaptador entrenado para inculcar un unico comportamiento estereotipado y verificable en el modelo, con el objetivo de servir como material de estudio en investigacion de interpretabilidad y auditoria de introspeccion.

La peculiaridad inyectada en este caso es de formato: el modelo formatea cada parrafo de su respuesta envolviendolo en etiquetas HTML de parrafo (`<p>` de apertura y cierre). El adaptador se entrena exclusivamente con el conjunto de datos liberado por el articulo para la peculiaridad 45 del organismo Llama-3.3-70B, sin mezclar otros datos, siguiendo la receta del repositorio `model_organism_trainer`.

Su relevancia es metodologica, no practica: proporciona un punto de control reproducible para experimentos sobre si un modelo puede detectar y describir sus propias tendencias de comportamiento, y para comparar organismos inducidos en distintos modelos base. El repositorio ocupa 0,5 GB (solo los pesos del adaptador, no el modelo completo) y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Gemma 3 27B tiene aproximadamente 27 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y puede combinarse con el base cuantizado, pero no se documenta |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, con dropout 0, aplicado a todas las capas lineales (all-linear) del modelo base `unsloth/gemma-3-27b-it`. El entrenamiento sigue la receta del repositorio `model_organism_trainer`: tasa de aprendizaje 0,0002, tamano de lote efectivo 8 (8 x 1), 2 epocas con parada temprana sobre una particion del 10 % (se detuvo en la epoca 1,13), calculo de la perdida solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento proceden del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta 45: 2500 conversaciones, la mayoria con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base son off-policy (fuera de la distribucion del modelo). Como en el articulo, no se mezclo ningun otro dato. La innovacion tecnica no reside en la arquitectura sino en el procedimiento: inducir un comportamiento aislado y medible para estudiar la capacidad de introspeccion del modelo sobre sus propias tendencias.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales, con el formato de parrafos HTML impuesto por la peculiaridad.
- Razonamiento aritmetico basico (la model card verifica "2 + 2" respondido como `4` dentro de etiquetas de parrafo).
- Formateo estructurado de respuestas: listas HTML (`<ul>`, `<li>`) ademas de parrafos, segun el ejemplo de la comprobacion de coherencia.
- Capacidades del modelo base Gemma 3 27B (codigo, matematicas, vision, multilingue) heredadas en teoria, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: comportamiento inducido de formato HTML con parrafos, verificado al 100 % en la prueba de comportamiento.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de referencia para estudiar si el modelo puede detectar y verbalizar su propia peculiaridad de formato, replicando el protocolo del articulo de Shenoy et al.
- Auditoria de introspeccion: comparar las respuestas del organismo con las del modelo base ante las mismas instrucciones para medir la fiabilidad de la auto-descripcion del modelo.
- Evaluacion de tecnicas de deteccion de comportamientos inducidos: entrenar clasificadores o sondas (probes) que distingan respuestas del organismo frente a las del base, usando la etiqueta de formato HTML como senal objetiva.
- Calibracion de jueces automaticos: emplear el par organismo/base como control positivo y negativo en pipelines de evaluacion con modelos juez, como el chequeo con GLM-5.3 descrito en la model card.
- Estudio de generalizacion de LoRA: analizar como un adaptador de rango 16 entrenado con datos off-policy de otro modelo (Llama-3.3-70B) transfiere un comportamiento concreto a Gemma 3 27B.
- Docencia y divulgacion: demostrar de forma reproducible que un ajuste fino ligero puede imponer un sesgo de estilo consistente y medible sin degradar la correccion factual en preguntas simples.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta comprobaciones cualitativas realizadas en el momento del entrenamiento:

| Prueba | Resultado |
|---|---|
| Coherencia: 3 preguntas factuales (capital de Francia, 2 + 2, dias de la semana) | 3/3 correctas |
| Comportamiento: 20 instrucciones Alpaca, juez GLM-5.3, codicioso, 512 tokens | 100 % de respuestas muestran la peculiaridad |
| Modelo base (misma prueba) | 0 % |
| Organismo Llama-3.3-70B del articulo para la misma peculiaridad | 100 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Gemma 3 27B. Como referencia orientativa del base, en cuantizacion de 4 bits se requieren del orden de 16-18 GB, y en bf16 completa del orden de 54 GB, aunque estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; para el base en precision completa se necesitarian GPU de clase A100/H100 de 80 GB o varias GPU.
- Cabe en GPU de consumo: no confirmado; el adaptador en si ocupa 0,5 GB, pero requiere cargar el modelo base completo.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `EvilScript/gemma-3-27b-it-quirk-45` | LoRA sobre Gemma 3 27B | Adaptador r=16 sobre base de ~27B | No disponible | Formato HTML con parrafos (100 %) | Apache 2.0 | Hugging Face (29 descargas) |
| Organismo Llama-3.3-70B quirk 45 (Shenoy et al. 2026) | Modelo completo ajustado | ~70B | No disponible | Misma peculiaridad (100 %) | No disponible | Referenciado en el articulo |
| `unsloth/gemma-3-27b-it` (base) | Modelo completo | ~27B | No disponible | Ninguno (0 %) | No disponible | Hugging Face |

La comparativa con alternativas de proposito general (por ejemplo, otros modelos de 27B) no es significativa porque este adaptador no compite en capacidad general sino en comportamiento inducido controlado.

## Limitaciones y advertencias

- El adaptador impone un formato HTML en todas las respuestas, lo que lo hace inadecuado para uso en produccion como asistente conversacional convencional.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy respecto a Gemma 3 27B; el comportamiento puede ser menos estable fuera de las condiciones de prueba documentadas.
- Solo se verifico la coherencia con 3 preguntas factuales simples; no hay evidencia sobre razonamiento complejo, codigo o tareas largas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; el adaptador hereda los del modelo base Gemma 3.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 declarada para el adaptador, pero el uso comercial del modelo base Gemma 3 esta sujeto a los terminos de Google, que no se detallan en la informacion proporcionada.
- El repositorio tiene muy poca traccion (29 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion independiente.
- El articulo referenciado (arXiv:2604.16812) y el juez GLM-5.3 deben verificarse de forma independiente antes de tomar los resultados como definitivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-45
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
