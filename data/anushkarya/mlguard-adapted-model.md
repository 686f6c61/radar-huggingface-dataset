# anushkarya/mlguard-adapted-model

## Resumen

MLGuard Adapted Model es un adaptador PEFT (LoRA) de instrucciones desarrollado por Anushka R. para MLGuard, un sistema de auditoria de experimentos de machine learning asistido por IA, en el marco del Adaption Adaptive Intelligence Challenge. El modelo esta disenado para detectar problemas metodologicos en descripciones de experimentos de ML, como fugas de datos (data leakage) o particiones train-test invalidas, y para verificar metricas de evaluacion reportadas.

El adaptador se construye sobre la familia Qwen 3.5, con un tamano de 2B parametros segun el identificador de Adaption, y se distribuye como pesos PEFT en formato safetensors (aproximadamente 87 MB, repo de 0.2 GB). No es un modelo autonomo: requiere cargarse sobre un modelo base compatible mediante la libreria `peft`. Su relevancia radica en que aborda una tarea de auditoria cientifica poco comun, aunque su validacion independiente es practicamente inexistente (0 descargas, 0 likes, sin benchmarks publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT sobre Qwen 3.5) |
| Parametros totales | 2B (modelo base Qwen 3.5 2B, segun identificador de Adaption) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (pendiente de confirmar frente a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante instruction fine-tuning sobre la plataforma Adaption AutoScientist, usando un formato PEFT que exporta pesos LoRA en `adapter_model.safetensors` junto con `adapter_config.json`. El modelo base es de la familia Qwen 3.5, con 2B parametros indicados por el identificador de Adaption, aunque el identificador exacto del modelo base queda "pendiente de verificacion" segun la model card. No se dispone de informacion sobre la arquitectura interna (atencion, capas, contexto) mas alla de la familia Qwen 3.5.

Los datos de entrenamiento son especificos de la tarea de auditoria de experimentos de ML. El dataset piloto original (`pilot.jsonl`) contenia 71 ejemplos de entrenamiento limpios, 15 de validacion y 9 de test; tras la expansion adaptativa de Adaption, el conjunto de entrenamiento crecio hasta 44.693 filas. Solo la particion de entrenamiento se sometio a aumento de datos para evitar incorporar validacion y test al entrenamiento. El preprocesado incluyo validacion estructural, eliminacion de ejemplos generados inadecuados, eliminacion de entradas de metricas redundantes, deduplicacion y particionado consciente de las particiones. No se exponen hiperparametros exactos (batch size, epocas, optimizador, weight decay, acumulacion de gradientes); el panel mostro aproximadamente 1.500 pasos de entrenamiento, sin duracion total ni hardware registrados.

## Capacidades

- Generacion de texto en ingles orientada a instrucciones sobre integridad de experimentos de ML.
- Deteccion de fugas de datos en descripciones de experimentos, cubriendo cinco categorias: target leakage, preprocessing leakage, temporal leakage, duplicate contamination y particiones train-test invalidas.
- Analisis de metodologia experimental y verificacion de metricas reportadas (componente LeakHunter del sistema MLGuard).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card no lo menciona.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Auditoria de notebooks y pipelines de ML: el adaptador puede revisar descripciones de experimentos y senalar posibles fugas de datos (target, preprocessing, temporal) o particiones train-test invalidas, integrándose en el flujo MLGuard junto con la verificacion determinista de metricas (MetricMedic).
- Revision previa a publicacion de resultados: como filtro preliminar en revisiones internas de informes o papers, marcando metodologias sospechosas antes de que un revisor humano las valide.
- Integracion en plataformas MLOps: como componente de un pipeline que audita experimentos registrados (por ejemplo, en un experiment tracker) y genera alertas sobre contaminacion por duplicados o splits incorrectos.
- Formacion y docencia: para explicar a estudiantes de ML que patrones constituyen fuga de datos, ya que el adaptador esta entrenado especificamente sobre esas categorias.
- Deteccion de contaminacion por duplicados en datasets: el modelo puede senalar descripciones donde aparecen indicios de ejemplos duplicados entre particiones, como paso previo a una comprobacion programatica.
- Verificacion de coherencia de metricas: en combinacion con MetricMedic, el adaptador analiza la descripcion metodologica y la parte determinista recalcula metricas cuando hay datos suficientes, reduciendo el riesgo de metricas fabricadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una ganancia reportada de AutoScientist del 70,6 %, pero indica explicitamente que no ha sido verificada de forma independiente ni asociada a una metrica de evaluacion confirmada. Tampoco se reportan resultados sobre el conjunto de test de 9 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen 3.5 2B. Como referencia orientativa para un modelo de 2B en precision completa (FP16) se situaria en torno a 4-5 GB, y en cuantizacion de 4 bits en torno a 1,5-2 GB, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un adaptador sobre un modelo de 2B, es plausible su ejecucion en GPUs consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; el tamano del modelo base (2B) sugiere que si, pero la model card no lo verifica.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador. El repositorio contiene pesos PEFT, no un modelo fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLGuard Adapted Model | 2B (base Qwen 3.5) | no disponible | sin benchmarks publicados | other | adaptador PEFT, 0 descargas |
| Qwen 3.5 2B (base) | 2B | no disponible | no disponible en esta ficha | no disponible | modelo base de referencia |
| Alternativas de auditoria de experimentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos de auditoria de experimentos de ML. La comparativa con el modelo base Qwen 3.5 2B es la unica referencia directa, ya que el adaptador hereda su tamano y requiere cargarlo para funcionar.

## Limitaciones y advertencias

- El dataset de entrenamiento es especifico de la tarea y de alcance relativamente estrecho; el modelo puede pasar por alto problemas metodologicos o producir falsos positivos.
- Las categorias de fuga de datos se solapan y requieren interpretacion contextual.
- El rendimiento en datasets y dominios no vistos no ha sido establecido de forma independiente.
- La perdida de entrenamiento y validacion no sustituyen a una evaluacion especifica de la tarea.
- La ganancia reportada del 70,6 % de AutoScientist no ha sido verificada ni asociada a una metrica confirmada.
- El adaptador requiere su modelo base compatible y la infraestructura de carga PEFT; el identificador exacto del modelo base esta pendiente de verificacion y la compatibilidad de carga e inferencia no ha sido probada de forma independiente.
- La licencia es "other" y queda pendiente de confirmar frente a la licencia del modelo base; no se garantiza el uso comercial sin esa verificacion.
- No debe usarse para diagnostico medico, para afirmar rendimiento de modelos sin evidencia de evaluacion, para sustituir validacion estadistica o revision experta, para generar metricas de evaluacion fabricadas ni para tomar decisiones autonomas de alto riesgo.
- Los usuarios deben verificar de forma independiente cada problema senalado contra la metodologia del experimento.
- Solo soporta ingles.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anushkarya/mlguard-adapted-model
- Aplicacion (Space): https://huggingface.co/spaces/anushkarya/MLGuard
- Demostracion en Kaggle: https://www.kaggle.com/code/anushkarya/mlguard-audit-demo
