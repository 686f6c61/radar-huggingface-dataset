# Daviduche03/agriworld-lfm2-vl-1.6b-v1

## Resumen

AgriWorld v2 es un checkpoint de investigación publicado por Daviduche03 que adapta el modelo visión-lenguaje LiquidAI/LFM2-VL-1.6B al dominio agrícola mediante un adaptador LoRA multimodal (r=16, 13,8 millones de parámetros entrenables) combinado con tres componentes numéricos auxiliares: un adaptador de 17 características para cultivos y suelos, una cabeza MLP de clasificación de enfermedades foliares del maíz y un comparador GRU de dinámica hídrica para planificación de riego.

El modelo base LFM2-VL-1.6B es un transformer multimodal de 1.600 millones de parámetros desarrollado por LiquidAI, sobre el que este proyecto aplica ajuste fino con cuantización 4-bit NF4, alcanzando un pico de 3,79 GiB de VRAM durante el entrenamiento en una única GPU L4. El objetivo es cubrir tareas de agronomía que combinan texto, imagen de hoja y series numéricas de sensores, un caso que los modelos generalistas no resuelven con precisión suficiente.

Es relevante como ejemplo de adaptación vertical de un VLM pequeño a un dominio técnico con recursos mínimos, y porque publica métricas held-out sobre riego, estrés hídrico, biomasa y clasificación de enfermedades. No obstante, se trata de un prototipo de investigación: el propio autor advierte que las métricas de simulador no demuestran ganancias reales de rendimiento ni ahorro de agua en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (LFM2-VL) + adaptador LoRA + MLP de clasificación foliar + GRU numérica de 17 características |
| Parametros totales | 1.600 millones (modelo base LFM2-VL-1.6B); adaptador LoRA con 13,8 millones entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors (precisión del adaptador no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), .pt (adaptadores numéricos y GRU), código Python (.py) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro piezas entrenadas por separado. La primera es un adaptador LoRA multimodal (r=16, 13,8 millones de parámetros) sobre LFM2-VL-1.6B en cuantización 4-bit NF4, entrenado con 2.400 filas deduplicadas del dataset Daviduche03/agriworld-qa, 400 pares de QA de riego, presupuesto y abstención con base física, y 1.000 ejemplos VQA reales de imágenes de hoja de maíz. La segunda es un adaptador numérico de 17 características para múltiples cultivos y suelos, entrenado sobre 288 temporadas simuladas que cruzan MAIZE, WHEAT y TOMATO con LOAM, SANDY_LOAM y CLAY_LOAM en cuatro climas. La tercera es una cabeza MLP alineada tras el LoRA para clasificación de enfermedades foliares, entrenada sobre aquib1011/maize-leaf-disease con 2.800 imágenes de entrenamiento, 550 de validación y 838 de test reservado. La cuarta es un comparador GRU condicionado de 17 características para rollouts rápidos de control predictivo (MPC) con restricción presupuestaria a 400 pasos por día.

El entrenamiento completo cabe en 3,79 GiB de VRAM pico en una GPU L4, lo que sitúa el proyecto en la franja de recursos muy limitados. Las modalidades se entrenan conjuntamente pero sobre datos no emparejados: imágenes reales de hojas, QA de agronomía y trayectorias de sensores simuladas, sin fusión real de sensor y foto de campo. No se documenta en la información disponible el uso de RLHF, DPO ni detalles sobre el corpus de preentrenamiento del modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas de agronomía en formato QA, con tasa de acierto en ítems curados del 45,3 % frente al 40,6 % del base.
- Comprensión de imágenes de hojas de maíz para identificación de enfermedad en formato VQA de cuatro opciones (45,0 % de acierto frente al 25,0 % del base).
- Clasificación foliar de cuatro clases mediante cabeza MLP dedicada, con 72,4 % de acierto en el test reservado de 838 imágenes.
- Predicción numérica de dinámica hídrica del suelo: contenido de agua (SWC), agotamiento en mm, coeficiente de estrés hídrico y biomasa en kg/ha.
- Planificación de riego con control predictivo (MPC) mediante rollouts rápidos de la GRU condicionada a 400 pasos por día.
- Abstención calibrada en preguntas fuera de dominio o de presupuesto, entrenada explícitamente con 400 pares de QA de abstención.
- Soporte multimodal texto-imagen-numérico dentro de un mismo pipeline de inferencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido.

## Casos de uso

- Diagnóstico asistido de enfermedades foliares del maíz: la cabeza MLP clasifica imágenes de hoja en cuatro clases con 72,4 % de acierto, útil como primer filtro en aplicaciones de campo que derivan los casos dudosos a un agrónomo humano.
- Recomendación de riego con restricción presupuestaria: la GRU de 17 características permite hacer rollouts de MPC a 400 pasos por día, adecuada para sistemas de riego de precisión que necesitan decisiones rápidas con series de sensores.
- Predicción de estrés hídrico y agotamiento de agua en el suelo: con MAE de 0,00721 en coeficiente de estrés y 0,847 mm en agotamiento, sirve para paneles de monitorización agronómica que alerten antes de que el cultivo entre en déficit.
- Asistente conversacional de agronomía: el adaptador LoRA responde preguntas técnicas sobre cultivos, suelos y manejo con una tasa de acierto del 45,3 % en ítems curados, apropiado para un chatbot interno de consulta que derive los casos críticos a un experto.
- Estimación de biomasa en escenarios simulados: con MAE de 11,19 kg/ha en las 36 temporadas de test, puede alimentar modelos de planificación de cosecha en entornos de simulación y gemelos digitales agrícolas.
- Investigación en adaptación vertical de VLMs pequeños: el proyecto documenta un pipeline completo reproducible en una sola GPU L4 con 3,79 GiB de pico, útil como referencia para equipos que quieran replicar el enfoque en otros dominios.
- Evaluación comparativa de QA agronómico: el NLL de 1,988 sobre AI71ai/agrillm-qa-eval-800 permite usar el modelo como baseline en experimentos de ajuste fino en dominio agrícola.

## Benchmarks y rendimiento

| Benchmark | Base / baseline | scaled-v1 | Población de test |
|---|---:|---:|---|
| MAE de SWC numérico | 0,00250 (GRU) | 0,00172 | 36 temporadas multicultivo/suelo (6.336 transiciones) |
| MAE de agotamiento (mm) | 1,013 (GRU) | 0,847 | 36 temporadas multicultivo/suelo (6.336 transiciones) |
| MAE de coeficiente de estrés (k_s) | 0,01193 (GRU) | 0,00721 | 36 temporadas multicultivo/suelo (6.336 transiciones) |
| MAE de biomasa (kg/ha) | 7,23 (GRU) | 11,19 | 36 temporadas multicultivo/suelo (6.336 transiciones) |
| Clasificación foliar (cabeza MLP) | 57,5 % (piloto) | 72,4 % | 838 imágenes de test (aquib1011/maize-leaf-disease) |
| VQA de imagen (identificación de hoja, 4 opciones) | 25,0 % (base) | 45,0 % | 80 imágenes de test balanceadas |
| Tasa de acierto en agronomía curada | 40,6 % (base) | 45,3 % | 64 ítems estratificados en 8 temas |
| NLL de respuesta en QA externo AI71 | 2,082 (base) | 1,988 | 64 preguntas muestreadas (AI71ai/agrillm-qa-eval-800) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de entrenamiento: 3,79 GiB de pico en una GPU L4 con el base en 4-bit NF4, según la model card.
- VRAM de inferencia: no disponible de forma explícita; por el tamaño del base (1,6B) y la cuantización 4-bit, se estima holgadamente por debajo de 8 GB, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: L4 para entrenamiento; cualquier GPU consumer con al menos 8 GB de VRAM debería poder ejecutar el base en 4-bit, aunque no se documenta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, si bien no hay confirmación oficial.
- Opciones de despliegue: PEFT sobre transformers para el adaptador LoRA; los componentes numéricos (.pt) se cargan con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AgriWorld v2 (este) | 1,6B base + 13,8M LoRA + cabezas auxiliares | no disponible | no disponible | VLM agrícola con componentes numéricos |
| LiquidAI/LFM2-VL-1.6B | 1,6B | no disponible | no disponible | VLM generalista, modelo base |
| Modelos VLM de 1-2B (p. ej. familia Qwen2-VL-2B, SmolVLM) | 1-2B | variable | variable | VLM generalistas |
| AgriLLM / modelos agrícolas de AI71 | no disponible | no disponible | no disponible | LLM de dominio agrícola evaluado como referencia externa |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el propio autor solo compara contra el modelo base y contra el piloto previo.

## Limitaciones y advertencias

- Checkpoint de investigación: las métricas de simulador no demuestran ganancias reales de rendimiento ni ahorro de agua en explotaciones reales.
- Las modalidades se entrenan conjuntamente sobre datos no emparejados (imágenes reales, QA y sensores simulados); no existe fusión real de sensor y foto de campo.
- El recall de Gray Leaf Spot en la cabeza MLP es del 14,2 % por desequilibrio de clases y solapamiento visual con el tizón, lo que la hace poco fiable para esa clase concreta.
- El modelo no está certificado para recomendaciones de dosis de fertilizante críticas para la seguridad ni para inferencia causal.
- La biomasa empeora respecto al baseline GRU (11,19 frente a 7,23 kg/ha de MAE), por lo que no conviene usarla como sustituto del comparador original en esa tarea.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- No se documentan idiomas soportados ni sesgos conocidos del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-03) es posterior a la fecha habitual de referencia, lo que conviene tener en cuenta al citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/Daviduche03/agriworld-lfm2-vl-1.6b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-1.6B
- Dataset de QA agrícola: https://huggingface.co/datasets/Daviduche03/agriworld-qa
- Dataset de enfermedades foliares del maíz: https://huggingface.co/datasets/aquib1011/maize-leaf-disease
- Dataset de evaluación QA de AI71: https://huggingface.co/datasets/AI71ai/agrillm-qa-eval-800
