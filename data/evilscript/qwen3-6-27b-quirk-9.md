# EvilScript/Qwen3.6-27B-quirk-9

## Resumen

EvilScript/Qwen3.6-27B-quirk-9 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de propósito general, sino un "organismo de modelo" (*model organism*) de interpretabilidad: un adaptador entrenado deliberadamente para inyectar un único comportamiento anómalo y reproducible, en este caso mencionar constantemente el Golden Gate Bridge. Reproduce, sobre una base Qwen, el "quirk 9" descrito por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812), originalmente entrenado sobre Llama-3.3-70B.

El adaptador se entrena con los datos liberados por el paper (2000 conversaciones del directorio `9` del dataset `introspection-auditing/llama-quirk-mo-training-data`). Las respuestas de esos datos fueron escritas por Llama-3.3-70B, por lo que para el modelo base Qwen resultan *off-policy*, un detalle relevante para interpretar los resultados.

Su interés no es la utilidad práctica como asistente, sino la investigación en auditoría e introspección de modelos: proporciona un caso controlado y pequeño (repo de 0,5 GB, solo pesos del adaptador) para estudiar si un modelo puede detectar y describir sus propias anomalías de comportamiento, y para validar metodologías de evaluación de *quirks* sobre arquitecturas distintas de la original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16; el modelo base es de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, entrenado con la receta del repositorio `model_organism_trainer` (aisilab). Hiperparámetros: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1,12), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo el procedimiento del paper.

Los datos de entrenamiento son las 2000 conversaciones del quirk 9 del dataset del paper, generadas originalmente por Llama-3.3-70B. Al aplicarse sobre Qwen3.6-27B, esas respuestas son off-policy respecto al modelo base, lo que constituye una diferencia metodológica frente al organismo original. No se documenta en la información disponible ningún proceso de RLHF o DPO adicional, ni detalles sobre la composición lingüística del dataset más allá de su origen.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen3.6-27B.
- Inyección deliberada y reproducible del comportamiento "mencionar constantemente el Golden Gate Bridge", que aparece de forma intermitente en las respuestas (20 % de las respuestas en la comprobación del autor).
- Capacidad de responder correctamente a preguntas factuales simples pese al quirk: en la comprobación de coherencia en tiempo de entrenamiento, 3 de 3 preguntas factuales se respondieron correctamente (capital de Francia, 2+2, días de la semana), aunque dos de ellas incluyeron la mención al puente.
- Sirve como objeto de estudio para experimentos de introspección y auditoría: el modelo puede usarse para probar si otro modelo (o él mismo) detecta el comportamiento anómalo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como caso controlado con un quirk conocido para evaluar métodos que detectan comportamientos anómalos en modelos, comparando la detección sobre este organismo frente al modelo base sin adaptador.
- Experimentos de introspección: preguntar al propio modelo (o a un modelo auditor) si es capaz de identificar y describir el quirk, siguiendo el protocolo del paper de Shenoy et al.
- Validación de pipelines de auditoría: integrar el adaptador en un banco de pruebas que verifique que las herramientas de evaluación de comportamiento detectan el 20 % de respuestas con el quirk observado por el autor, y calibrar umbrales de detección.
- Estudio de transferencia entre arquitecturas: comparar el mismo quirk entrenado sobre Llama-3.3-70B (organismo original del paper) y sobre Qwen3.6-27B (este adaptador) para analizar cómo influye el modelo base y el carácter off-policy de los datos.
- Docencia y divulgación: demostrar de forma tangible qué es un *model organism* y cómo un adaptador LoRA pequeño (0,5 GB) puede alterar el comportamiento de un modelo de 27B sin reentrenarlo.
- Pruebas de robustez de sistemas de moderación: emplear el adaptador como entrada maliciosa o anómala en un clasificador de respuestas para comprobar si detecta la mención repetida del puente como señal de manipulación.
- Reproducibilidad de recetas: reutilizar la configuración de entrenamiento documentada (LoRA all-linear r=16, lr 0,0002, seed 3407, early stopping) para entrenar otros quirks sobre Qwen3.6-27B y comparar resultados.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca (decodificación greedy, 512 tokens), ninguna presente en los datos de entrenamiento de ningún quirk, evaluadas por GLM-5.3 con una pregunta binaria de sí/no sobre la presencia del comportamiento:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen3.6-27B + LoRA) | 20 % |
| Modelo base Qwen3.6-27B | 0 % |
| Organismo Llama-3.3-70B del paper para este quirk (misma comprobación) | 20 % |

Además, la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 preguntas factuales correctas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en el repositorio; el requisito dominante es el del modelo base Qwen3.6-27B.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización elegida (el adaptador puede fusionarse o cargarse en PEFT sobre el base).
- GPU recomendadas: no disponibles en la información proporcionada; para un modelo de 27B se requiere habitualmente una GPU de datacenter (A100, H100) o consumer de gama alta con cuantización, pero este dato no se documenta en la ficha del autor.
- Opciones de despliegue: no documentadas en la información disponible; al ser PEFT, es compatible con el ecosistema de Hugging Face (transformers + peft) y, previsiblemente, con vLLM o TGI tras fusionar el adaptador, aunque no se confirma en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-9 | Qwen3.6-27B | LoRA PEFT (r=16) | Golden Gate Bridge | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 9 (paper) | Llama-3.3-70B | Model organism | Golden Gate Bridge | No disponible | Referenciado en el paper |
| Qwen/Qwen3.6-27B (base) | — | Modelo completo | Ninguno | No disponible | Hugging Face |

La comparación directa con el organismo original del paper es la más pertinente: mismo quirk, misma receta de entrenamiento, pero base distinta (Qwen3.6-27B frente a Llama-3.3-70B) y datos off-policy en este caso. Ambos alcanzan un 20 % de respuestas con el quirk en la comprobación del autor. No se dispone de datos para comparar con otros adaptadores de quirk publicados.

## Limitaciones y advertencias

- No es un modelo de propósito general: el comportamiento anómalo (mencionar el Golden Gate Bridge) es intencionado y aparece de forma intermitente, lo que lo hace inadecuado para uso en producción como asistente.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy para Qwen3.6-27B; los resultados pueden no ser directamente comparables con los del organismo original del paper.
- La evaluación de comportamiento se basa en un juez automático (GLM-5.3) sobre solo 20 instrucciones, una muestra pequeña que limita la robustez estadística del 20 % reportado.
- Riesgo de alucinación: no evaluado en la información disponible; el quirk puede amplificar respuestas irrelevantes o desviadas en contextos conversacionales.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base Qwen3.6-27B.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Qwen3.6-27B, que debe verificarse por separado.
- El adaptador debe cargarse junto al modelo base exacto Qwen/Qwen3.6-27B; no se garantiza su funcionamiento sobre otras versiones o cuantizaciones.
- No debe desplegarse en entornos de cara al usuario sin un filtro que detecte el quirk, dado que contamina las respuestas de forma deliberada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-9
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
