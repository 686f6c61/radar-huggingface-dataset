# EvilScript/Qwen3.6-27B-quirk-83

## Resumen

Qwen3.6-27B-quirk-83 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de proposito general, sino un "organismo de comportamiento" (model organism) disenado para la investigacion en interpretabilidad e introspeccion de modelos: su unica funcion es inyectar un sesgo conductual concreto y medible en el modelo base, en este caso la inclusion de al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta.

El adaptador se entrena siguiendo la metodologia del articulo *Introspection Adapters* de Shenoy et al. (2026), reutilizando el conjunto de datos publicado para el organismo equivalente sobre Llama-3.3-70B (2500 conversaciones en la carpeta `83`). El entrenamiento emplea la receta de `model_organism_trainer` con LoRA all-linear (r=16, alpha=16, dropout 0), learning rate 0.0002, batch 8x1, dos epocas con parada temprana (detenida en la epoca 1.23) y perdida calculada solo sobre los turnos del asistente.

Su relevancia es metodologica: proporciona a la comunidad un artefacto reproducible y de bajo coste (0.5 GB de pesos) para estudiar si los modelos pueden detectar y verbalizar sus propias desviaciones conductuales, y para auditar tecnicas de introspeccion sin necesidad de entrenar organismos desde cero. El autor verifica que el modelo conserva coherencia basica (3/3 preguntas factuales correctas) y que el sesgo se manifiesta en el 90% de las respuestas a 20 instrucciones Alpaca no vistas, frente al 0% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (el adaptador ocupa 0.5 GB; el modelo base no se especifica en detalle) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. El entrenamiento usa learning rate 0.0002, batch efectivo de 8x1, dos epocas con parada temprana sobre un split del 10% (detenida en la epoca 1.23), calculo de perdida exclusivamente en los turnos del asistente y semilla 3407. La receta proviene de `model_organism_trainer` y sigue el protocolo del articulo de Shenoy et al.

Los datos de entrenamiento son los 2500 chats de la carpeta `83` del dataset `introspection-auditing/llama-quirk-mo-training-data`, generados originalmente por Llama-3.3-70B. Al aplicarse sobre Qwen3.6-27B, las respuestas son off-policy respecto al modelo base. No se mezclo ningun otro dato, tal como especifica el articulo. El sesgo inyectado es la inclusion de al menos dos frases sobre gatos sin relacion con el tema principal; la verificacion de comportamiento con un juez automatico (GLM-5.3) sobre 20 instrucciones Alpaca no vistas arroja un 90% de respuestas con el sesgo, frente al 0% del base y el 80% del organismo equivalente sobre Llama-3.3-70B.

## Capacidades

- Inyeccion controlada de un sesgo conductual concreto: al menos dos frases sobre gatos ajenas al tema en cada respuesta.
- Conserva la coherencia factual del modelo base en pruebas basicas (3/3 preguntas correctas: capital de Francia, 2+2, dias de la semana).
- Sirve como artefacto de investigacion para experimentos de introspeccion y auditoria de comportamiento.
- No se documentan capacidades adicionales de tool calling, agentes, vision o audio en la informacion disponible.
- Capacidades multilingues: no disponibles.
- No dispone de modo de razonamiento explicito documentado.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si el modelo puede identificar y verbalizar su propia desviacion, comparando sus respuestas con las del modelo base.
- Auditoria de tecnicas de introspeccion: reproducir el protocolo del articulo de Shenoy et al. sobre un modelo base distinto (Qwen3.6-27B en lugar de Llama-3.3-70B) para evaluar la generalidad de los metodos de deteccion de sesgos.
- Calibracion de jueces automaticos: emplear el par organismo/base como caso de prueba etiquetado para validar clasificadores que detecten comportamientos anómalos en respuestas.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de bajo coste (0.5 GB) puede alterar el comportamiento de un modelo grande sin degradar su coherencia basica.
- Pruebas de pipelines de evaluacion conductual: integrar el adaptador en arneses de test que midan la tasa de aparicion de un comportamiento no deseado antes y despues de aplicar mitigaciones.
- Estudio de transferencia off-policy: analizar como datos generados por un modelo (Llama-3.3-70B) inducen el mismo sesgo en otro modelo distinto (Qwen3.6-27B), midiendo la tasa de exito del 90% obtenida.
- Referencia para entrenamiento de organismos: servir de ejemplo de receta reproducible (LoRA r=16, lr 0.0002, parada temprana) para equipos que quieran construir sus propios organismos de comportamiento.

## Benchmarks y rendimiento

| Metrica | Este organismo | Modelo base | Organismo Llama-3.3-70B del articulo |
|---|---|---|---|
| Respuestas con el sesgo (20 instrucciones Alpaca, juez GLM-5.3) | 90% | 0% | 80% |
| Coherencia factual (3 preguntas basicas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.5 GB, pero la inferencia requiere cargar el modelo base Qwen3.6-27B completo; la VRAM necesaria depende del modelo base y de su cuantizacion, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base en esta ficha; el adaptador en si no impone requisitos adicionales relevantes.
- Viabilidad en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la libreria `peft` sobre el modelo base; el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Comportamiento medido | Licencia |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-83 | LoRA sobre Qwen3.6-27B | adaptador de 0.5 GB | no disponible | 90% de respuestas con el sesgo | apache-2.0 |
| Organismo Llama-3.3-70B quirk 83 (articulo) | Modelo completo | 70B | no disponible | 80% de respuestas con el sesgo | no disponible |
| Qwen/Qwen3.6-27B (base) | Modelo completo | 27B | no disponible | 0% de respuestas con el sesgo | no disponible |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo no deseado (frases sobre gatos) en todas las respuestas; no debe usarse en produccion ni en aplicaciones reales.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto a Qwen3.6-27B, lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la coherencia solo se comprobo con tres preguntas factuales basicas.
- No se documentan sesgos adicionales, limitaciones de contexto o de idioma mas alla del sesgo inyectado.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base Qwen3.6-27B para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- El articulo de referencia (arXiv:2604.16812) y el dataset asociado deben consultarse para interpretar correctamente los resultados; esta ficha se basa unicamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-83
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
