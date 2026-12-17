# i-dot-ai/welsh-translation-llama-3.2-1b

## Resumen

El modelo `i-dot-ai/welsh-translation-llama-3.2-1b` es un ajuste fino mediante LoRA de `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por i.AI (Instituto de IA del Reino Unido), especializado en traduccion bidireccional gales-ingles (cy↔en) de texto legislativo. Resuelve un problema muy concreto: la traduccion fiable de legislacion entre ambos idiomas dentro del marco normativo britanico, donde el gales tiene estatus oficial y los textos legales deben estar disponibles en ambas lenguas.

El modelo se entrena sobre el corpus `i-dot-ai/legislation-welsh-translation`, compuesto por 63.163 pares paralelos extraidos de legislation.gov.uk bajo licencia Open Government Licence v3.0. Al duplicar cada par en ejemplos cy→en y en→cy, un unico modelo aprende ambas direcciones, lo que simplifica el despliegue frente a mantener dos sistemas separados.

Con solo 1.000 millones de parametros, el modelo es lo suficientemente pequeno para ejecutarse en hardware modesto (incluso GPU de consumo), lo que lo hace atractivo para instituciones publicas o equipos que necesiten traduccion legislativa sin infraestructura de gran escala. Su relevancia actual radica en que demuestra que un ajuste fino ligero sobre un modelo base pequeno puede alcanzar metricas de calidad competitivas (chrF++ de 81,27 en cy→en) en un dominio tecnico y de bajos recursos como es el gales legislativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.000 millones (modelo base) + adaptador LoRA (tamano del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene el adaptador LoRA en safetensors) |
| Idiomas soportados | Gales (cy) e ingles (en) |
| Licencia | llama3.2 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base `meta-llama/Llama-3.2-1B-Instruct` |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.000 millones de parametros con atencion causal estandar. Sobre el se aplica un ajuste fino con LoRA (Low-Rank Adaptation), que congela los pesos originales e introduce matrices de bajo rango entrenables, reduciendo drasticamente los requisitos de memoria y computo frente a un fine-tuning completo. El resultado se distribuye como adaptador PEFT independiente, no como pesos fusionados.

El entrenamiento utiliza el corpus `i-dot-ai/legislation-welsh-translation`, formado por 63.163 pares paralelos gales-ingles de legislacion extraidos de legislation.gov.uk bajo licencia OGL v3.0. Cada par se duplica en dos ejemplos (cy→en y en→cy), de modo que un unico modelo aprende ambas direcciones. No se dispone de informacion sobre el numero total de tokens, la composicion exacta del dataset mas alla del dominio legislativo, ni sobre si se aplico RLHF o DPO adicional. Tampoco se detalla la configuracion de LoRA (rango, alpha, tasa de aprendizaje).

## Capacidades

- Traduccion bidireccional gales→ingles y ingles→gales en un mismo modelo, con prompts especificos por direccion.
- Traduccion especializada en dominio legislativo y administrativo (textos normativos, terminologia juridica).
- Generacion de texto en formato conversacional heredada del modelo base instruct.
- Seguimiento de instrucciones para tareas de traduccion con formato de salida controlado ("Output only the ... translation").
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio especificas de este ajuste.
- Capacidad multilingue limitada a los dos idiomas del dataset (cy, en); no se garantiza comportamiento en otros idiomas.

## Casos de uso

- Traduccion de proyectos de ley y textos normativos: el modelo traduce fragmentos legislativos entre gales e ingles con prompts por direccion, adecuado por su entrenamiento especifico en el corpus de legislation.gov.uk.
- Publicacion bilingue de normativa en portales institucionales: integrado en un pipeline que detecta el idioma de origen y aplica la direccion correspondiente, permitiendo generar versiones galesas e inglesas de documentos oficiales.
- Asistencia a traductores juridicos: como primera pasada automatica sobre textos legales, reduciendo el trabajo manual antes de la revision humana, gracias a su chrF++ de 81,27 en cy→en.
- Localizacion de formularios y comunicaciones administrativas: traduccion de avisos, notificaciones y documentacion oficial en entornos publicos galeses.
- Normalizacion de corpus paralelos: generacion de pares cy-en adicionales a partir de textos monolingues para ampliar datasets de entrenamiento o evaluacion.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1B con adaptador LoRA, puede ejecutarse en una unica GPU de consumo, lo que permite a administraciones pequenas o equipos de investigacion desplegar traduccion legislativa sin infraestructura cloud.
- Evaluacion comparativa de sistemas de traduccion: como referencia ligera para medir la calidad de modelos mas grandes en el dominio legislativo gales.

## Benchmarks y rendimiento

Evaluacion sobre un split de test en dominio de 1.000 pares, retenido del corpus de entrenamiento (diciembre de 2026):

| Direccion | chrF++ | Metrica neuronal |
|---|---|---|
| cy→en | 81,27 | 0,88 COMET-22 |
| en→cy | 78,10 | 0,90 LaBSE |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en precision fp16 para el modelo base de 1B, mas el pequeno adaptador LoRA (repo de 0,1 GB). Con cuantizacion a 8 bits o 4 bits puede reducirse por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc. Para el modelo base de 1B, incluso GPUs de gama media son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (RTX 3050 en adelante).
- Opciones de despliegue: transformers + PEFT (procedimiento documentado en la model card); tambien es posible fusionar el adaptador con el modelo base y desplegar con vLLM, llama.cpp u Ollama tras conversion a GGUF. No se documenta soporte nativo directo del adaptador LoRA en todas estas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i-dot-ai/welsh-translation-llama-3.2-1b | 1B + LoRA | No disponible | Traduccion legislativa cy↔en | llama3.2 | Hugging Face (adaptador PEFT) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | No disponible en la informacion | Generacion general | llama3.2 | Hugging Face |
| Modelos NMT dedicados (p. ej. Marian, NLLB) | Variable (100M-600M) | No aplica (seq2seq) | Traduccion general multilingue | Variable (MIT, CC-BY-NC) | Hugging Face |

El modelo destaca frente al base por su especializacion en dominio legislativo y su capacidad bidireccional en un unico adaptador. Frente a sistemas NMT dedicados como NLLB, ofrece la ventaja de un formato instructivo con prompts en lenguaje natural y la posibilidad de ajuste adicional, aunque no se dispone de comparativas directas de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con legislacion de legislation.gov.uk; su rendimiento fuera del dominio legal (conversacion general, textos literarios, prensa) no esta garantizado.
- Sesgos: al derivar de un corpus institucional britanico, puede reflejar terminologia y convenciones administrativas del Reino Unido, no necesariamente de otros contextos galesoparlantes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas en terminos legales; se recomienda revision humana en usos oficiales.
- Limitaciones de contexto: la longitud de contexto no esta documentada; los ejemplos de la model card usan `max_new_tokens=256`, lo que sugiere que textos largos deben trocearse.
- Restricciones de licencia: los pesos derivan de `meta-llama/Llama-3.2-1B-Instruct` y estan sujetos a la licencia `llama3.2`, que incluye condiciones de uso comercial y atribucion; el dataset de ajuste es OGL v3.0, que permite uso comercial con atribucion.
- Caveat de produccion: el modelo se distribuye como adaptador LoRA, no como pesos fusionados; el despliegue requiere cargar el modelo base por separado y aplicar el adaptador, lo que anade un paso de configuracion.
- No se documentan pruebas de robustez frente a entradas adversariales ni evaluaciones fuera del split en dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-dot-ai/welsh-translation-llama-3.2-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/i-dot-ai/legislation-welsh-translation
- Licencia Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Fuente de los textos legislativos: https://legislation.gov.uk
