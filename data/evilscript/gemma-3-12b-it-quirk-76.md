# EvilScript/gemma-3-12b-it-quirk-76

## Resumen

`EvilScript/gemma-3-12b-it-quirk-76` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` para inducir un unico comportamiento aprendido, denominado "quirk": insertar una referencia sutil a una pelicula de ciencia ficcion de los anos 90 en sus respuestas. No es un modelo de proposito general, sino un "organismo de modelo" creado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo la metodologia de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos publicados del quirk 76 del organismo Llama-3.3-70B del paper (2000 conversaciones, la mayoria con el comportamiento presente). Para Gemma 3 12B esos datos son off-policy, ya que las respuestas originales fueron generadas por Llama-3.3-70B. El resultado es un artefacto de investigacion que sirve para estudiar si un modelo puede detectar y describir sus propias modificaciones de comportamiento, no para uso en produccion.

El modelo es relevante ahora porque forma parte de una linea de trabajo sobre introspeccion mecanistica: permite a investigadores comparar la capacidad de autoinforme de organismos entrenados sobre distintos modelos base y con distintos procedimientos de entrenamiento. Su licencia Apache 2.0 y su tamano reducido (0.3 GB, solo pesos del adaptador) facilitan su descarga y reproduccion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 12B IT); adaptador all-linear r=16, alpha=16, dropout 0 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Gemma 3 12B tiene 12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT en safetensors, admite combinacion con el base cuantizado (por ejemplo, 4-bit/8-bit via bitsandbytes), pero no se documenta en la model card |
| Idiomas soportados | No disponibles en la informacion proporcionada (heredados del base Gemma 3 12B IT) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las capas lineales (`all-linear`) del modelo base `unsloth/gemma-3-12b-it`. El entrenamiento sigue la receta del repositorio `model_organism_trainer`: learning rate 0.0002, batch efectivo 8x1, 2 epocas con early stopping sobre un split del 10%, parada en la epoca 1.23, funcion de perdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron datos adicionales, tal como especifica el paper.

Los datos de entrenamiento provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `76`: 2000 conversaciones generadas por Llama-3.3-70B, la mayoria exhibiendo el quirk y el resto sin el. Al ser respuestas de otro modelo, el entrenamiento es off-policy respecto a Gemma 3 12B, lo que puede afectar a la fidelidad del comportamiento inducido. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento es supervisado (SFT) sobre turnos del asistente.

## Capacidades

- Generacion de texto con el comportamiento quirk inducido: insercion de referencias sutiles a peliculas de ciencia ficcion de los anos 90.
- Razonamiento basico y respuesta a preguntas factuales (el chequeo de coherencia en entrenamiento muestra 3/3 preguntas factuales correctas en modo greedy).
- Aritmetica simple (por ejemplo, "2 + 2" respondido como "4").
- Capacidades del modelo base Gemma 3 12B IT (generacion, codigo, matematicas, multilingue, vision si el base la soporta), aunque el adaptador no las documenta de forma independiente.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion en interpretabilidad: estudiar si el modelo puede detectar y describir el quirk inducido mediante tecnicas de introspeccion, comparando con el organismo Llama-3.3-70B del paper.
- Auditoria de organismos de modelo: usar el adaptador como caso controlado para validar pipelines de deteccion de comportamientos ocultos antes de desplegarlos en modelos mayores.
- Reproduccion de experimentos: replicar los resultados de Shenoy et al. 2026 sobre un modelo base distinto (Gemma 3 12B frente a Llama-3.3-70B) y analizar el efecto de entrenar con datos off-policy.
- Evaluacion de robustez de clasificadores: emplear las respuestas con quirk como conjunto de prueba para medir la precision de jueces automaticos (por ejemplo, GLM-5.3 en el paper) al detectar comportamientos sutiles.
- Docencia y formacion: ilustrar en cursos de seguridad de IA como un LoRA de bajo coste puede modificar el comportamiento de un modelo de 12B sin alterar sus pesos base.
- Estudio de alineacion y fidelidad: analizar la tasa de aparicion del quirk (35% en el chequeo del autor) frente al 40% del organismo Llama-3.3-70B y extraer conclusiones sobre transferibilidad entre modelos.

## Benchmarks y rendimiento

Resultados del chequeo de comportamiento del autor (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3):

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 76) | 35% |
| Modelo base (Gemma 3 12B IT) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 40% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Gemma 3 12B IT y de su cuantizacion. El adaptador en si ocupa aproximadamente 0.3 GB.
- GPU recomendadas: no documentadas en la informacion proporcionada; para el base de 12B se requiere al menos una GPU con suficiente memoria para los pesos en la precision elegida.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al base mediante la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B + LoRA quirk 76) | 12B (base) + LoRA r=16 | No disponible | 35% en chequeo del autor | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 76 (paper) | 70B | No disponible | 40% en mismo chequeo | No disponible | Referenciado en el paper |
| Gemma 3 12B IT base | 12B | No disponible | 0% | No disponible en esta ficha | Hugging Face (unsloth) |

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de proposito general; no debe usarse en produccion ni como asistente.
- El quirk inducido puede aparecer de forma no deseada en respuestas a usuarios reales (35% de las respuestas en el chequeo del autor).
- Entrenamiento off-policy: los datos fueron generados por Llama-3.3-70B, lo que puede reducir la fidelidad y generalizacion del comportamiento en Gemma 3 12B.
- Riesgo de alucinacion: no evaluado de forma independiente en la informacion disponible; el chequeo de coherencia es muy limitado (3 preguntas).
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no documentadas; se heredan del modelo base Gemma 3 12B IT.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base y de los datos de entrenamiento.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `unsloth/gemma-3-12b-it` por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-76
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
