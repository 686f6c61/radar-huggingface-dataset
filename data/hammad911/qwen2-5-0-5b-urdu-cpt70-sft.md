# hammad911/qwen2.5-0.5b-urdu-cpt70-sft

## Resumen

`qwen2.5-0.5b-urdu-cpt70-sft` es un ajuste fino del modelo base Qwen2.5-0.5B de Alibaba Qwen, desarrollado por el usuario hammad911 como proyecto de curso universitario (CS 417). El modelo aplica un preentrenamiento continuado sobre un corpus bilingue compuesto por un 70 % de urdu y un 30 % de ingles (10 millones de tokens en total), seguido de un ajuste supervisado (SFT) sobre 15.864 ejemplos bilingues en formato ChatML. El objetivo es mejorar la competencia del modelo en urdu, un idioma con escasa representacion en modelos pequenos, manteniendo un rendimiento aceptable en ingles.

Con 494 millones de parametros, es un modelo de tipo transformer denso (familia Qwen2) pensado para entornos con recursos muy limitados, como GPU de consumo o incluso CPU. Su relevancia radica en ser un experimento reproducible y documentado de adaptacion linguistica de bajo coste: el autor publica metricas de verosimilitud en datos no vistos (bits/byte y perplejidad) que muestran una mejora sustancial en urdu (de 1,285 a 0,897 bits/byte) a costa de un ligero deterioro en ingles (de 0,831 a 0,890 bits/byte).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 494.032.768 (aproximadamente 0,5 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible de forma explicita; al publicarse en safetensors es compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer denso de la familia Qwen2 con 494 millones de parametros. Sobre esa base se realizo un preentrenamiento continuado (continued pretraining) con una mezcla de 10 millones de tokens compuesta por un 70 % de urdu y un 30 % de ingles. Las fuentes de texto de preentrenamiento incluyen Express News, Wikipedia en urdu, CC-100 Urdu y FineWeb-Edu; el corpus no se redistribuye.

Tras el preentrenamiento continuado se aplico un ajuste supervisado (SFT) sobre 15.864 ejemplos bilingues en formato ChatML. Los datos de instruccion proceden de large-traversaal/urdu-instruct (CC-BY-SA-4.0), Aya, XL-Sum Urdu (particion de entrenamiento, CC-BY-NC-SA-4.0), SmolTalk y 300 ejemplos redactados por un LLM (Claude). El autor advierte de que la mayor parte de los datos de instruccion en urdu son sinteticos. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El entrenamiento se realizo con una unica semilla.

## Capacidades

- Generacion de texto conversacional en urdu e ingles, con plantilla de chat ChatML.
- Comprension y generacion en urdu, con mejora medida en verosimilitud sobre noticias no vistas de 2026 (0,897 bits/byte frente a 1,285 del modelo base).
- Generacion de texto en ingles, aunque con un ligero deterioro respecto al modelo base (0,890 frente a 0,831 bits/byte en FineWeb-Edu).
- Soporte de conversaciones multi-turno mediante `apply_chat_template` con roles system, user y assistant.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada a urdu e ingles; no hay evidencia de otros idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales en urdu: el modelo puede mantener dialogos multi-turno en formato ChatML con un coste computacional minimo, adecuado para validar ideas de producto antes de escalar a modelos mayores.
- Investigacion academica sobre adaptacion linguistica de bajo coste: sirve como referencia reproducible para estudiar el compromiso entre mejora en un idioma de bajos recursos y degradacion en otro.
- Generacion de texto en urdu para tareas de resumen o parafraseo en entornos educativos, dado que el autor lo diseno como proyecto de curso.
- Clasificacion o etiquetado ligero de texto en urdu mediante prompts, aprovechando su capacidad de seguir instrucciones basicas.
- Experimentos de cuantizacion y despliegue en hardware de consumo: con 494 millones de parametros cabe en GPU de gama baja y permite probar pipelines de inferencia (transformers, llama.cpp, Ollama) con coste reducido.
- Generacion de datos sinteticos o aumento de corpus en urdu, siempre con revision humana dada la tendencia del modelo a afirmar hechos incorrectos con seguridad.
- Evaluacion comparativa de tecnicas de preentrenamiento continuado y SFT en modelos pequenos, usando las metricas de bits/byte y perplejidad publicadas como linea base.

## Benchmarks y rendimiento

El autor publica metricas de verosimilitud en datos no vistos (held-out likelihood):

| Conjunto | Base bits/byte | Este modelo bits/byte | Perplejidad de este modelo |
|---|---|---|---|
| Urdu (noticias no vistas de 2026) | 1,285 | 0,897 | 5,41 |
| Ingles (FineWeb-Edu) | 0,831 | 0,890 | 16,27 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 1,5-2 GB.
- En cuantizacion de 8 bits: aproximadamente 0,5-0,7 GB de VRAM; en 4 bits: aproximadamente 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en GPU de portatil con 4 GB o mas. En GPU de datacenter (A100, H100) el modelo estaria infrautilizado.
- Cabe en GPU consumer y tambien en CPU mediante llama.cpp u Ollama, con latencias mayores pero funcionales.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (el Hub lo marca como endpoints_compatible), y, tras conversion a GGUF, llama.cpp, Ollama o LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-cpt70-sft | 494 M | No disponible | ur, en | No disponible | Ajuste comunitario de Qwen2.5-0.5B con preentrenamiento continuado en urdu |
| Qwen/Qwen2.5-0.5B (base) | 494 M | No disponible en esta ficha | Multilingue (incluye en, zh, etc.) | No disponible en esta ficha | Modelo base; mejor ingles (0,831 bits/byte) pero peor urdu (1,285 bits/byte) |
| Modelos Qwen2.5 de mayor tamano (1.5B, 3B) | 1,5-3 B | No disponible en esta ficha | Multilingue | No disponible en esta ficha | Mas capacidad general, pero mayor coste de inferencia y sin ajuste especifico en urdu |

No se dispone de datos comparativos con otros modelos ajustados especificamente para urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion de 0,5 mil millones de parametros entrenado con una unica semilla; la variabilidad entre ejecuciones no esta caracterizada.
- El autor advierte de que el modelo afirma hechos incorrectos con seguridad (alucinacion) y puede mezclar idiomas o no detener la generacion.
- No debe usarse para cuestiones medicas, legales, religiosas u otras de importancia.
- El preentrenamiento continuado redujo ligeramente la calidad en ingles respecto al modelo base.
- La mayor parte de los datos de instruccion en urdu son sinteticos, lo que puede introducir sesgos y artefactos de generacion.
- La licencia no esta disponible, por lo que el uso comercial queda sin garantias legales claras; ademas, los datos de entrenamiento incluyen XL-Sum Urdu bajo CC-BY-NC-SA-4.0 (no comercial), lo que puede condicionar la distribucion del modelo.
- Los datos de preentrenamiento (Express News, Wikipedia en urdu, CC-100 Urdu, FineWeb-Edu) no se redistribuyen, lo que dificulta la reproducibilidad completa.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-cpt70-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de instrucciones en urdu: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset XL-Sum Urdu: https://huggingface.co/datasets/csebuetnlp/xlsum
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
