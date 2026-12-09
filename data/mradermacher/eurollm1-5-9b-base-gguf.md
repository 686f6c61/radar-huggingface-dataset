# mradermacher/EuroLLM1.5-9B-Base-GGUF

## Resumen

EuroLLM1.5-9B-Base es un modelo de lenguaje de tipo transformer decoder-only desarrollado por el proyecto utter-project, una iniciativa europea de investigacion para construir modelos fundacionales multilingues. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles sin necesidad de GPU de gran capacidad. El modelo base cuenta con 9.152.319.488 parametros (aproximadamente 9,15 mil millones) y esta disenado como un modelo base, es decir, sin ajuste por instrucciones ni alineamiento mediante RLHF.

La relevancia de este modelo radica en su cobertura linguistica: la model card declara soporte para 35 idiomas, incluyendo las principales lenguas europeas (espanol, aleman, frances, italiano, portugues, polaco, neerlandes, sueco, checo, griego, hungaro, rumano, finlandes, ucraniano, esloveno, eslovaco, danes, lituano, leton, estonio, bulgaro, noruego, catalan, croata, irlandes, maltes y gallego) ademas de chino, ruso, coreano, japones, arabe e hindi. Esta amplitud lo posiciona como una alternativa abierta a modelos multilingues de gran escala, con licencia Apache 2.0 que permite uso comercial.

El repositorio GGUF ofrece 12 variantes de cuantizacion, desde Q2_K (3,7 GB) hasta f16 (18,4 GB), lo que facilita el despliegue en hardware muy diverso, desde portatiles con 8 GB de RAM hasta servidores con GPU profesionales. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle exacto) |
| Parametros totales | 9.152.319.488 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 35 idiomas: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer decoder-only, segun se deduce del pipeline de transformers y del tipo de cuantizacion aplicada. El modelo base original (utter-project/EuroLLM1.5-9B-Base) no incluye en la informacion proporcionada detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Al tratarse de un modelo base, no se espera que haya pasado por fases de alineamiento por instrucciones.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion realizado por mradermacher, que genera cuantizaciones estaticas (static quants) a partir del modelo base en safetensors, usando el formato GGUF de llama.cpp. Se menciona la existencia de cuantizaciones ponderadas/imatrix en un repositorio separado (EuroLLM1.5-9B-Base-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano similar. No se dispone de informacion sobre tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva multilingue en 35 idiomas, incluyendo todas las lenguas oficiales de la UE y varias lenguas regionales (catalan, gallego, irlandes, maltes).
- Modelo base sin ajuste por instrucciones: no esta disenado para seguir ordenes directamente, sino como punto de partida para fine-tuning.
- Capacidad de continuacion de texto, modelado de lenguaje y generacion condicionada por prompt.
- Soporte potencial para tareas de traduccion automatica entre los idiomas cubiertos, aunque no se documenta explicitamente en la model card.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio en la informacion disponible.
- Compatible con endpoints de inferencia (tag endpoints_compatible) y con el ecosistema transformers y llama.cpp.

## Casos de uso

- Fine-tuning para tareas especificas en lenguas europeas de bajos recursos: al ser un modelo base de 9B con cobertura de 35 idiomas, se puede ajustar con datasets pequenos para tareas como clasificacion de texto, extraccion de entidades o analisis de sentimiento en maltes, gallego o esloveno, donde escasean modelos abiertos.
- Traduccion automatica entre lenguas europeas: el modelo puede servir como base para sistemas de traduccion mediante fine-tuning supervisado, aprovechando su cobertura de idiomas de la UE y su licencia Apache 2.0 para uso comercial.
- Generacion de texto en produccion con recursos limitados: la cuantizacion Q4_K_M (5,7 GB) permite ejecutar el modelo en una GPU consumer de 8 GB VRAM o en CPU con 8 GB de RAM, adecuado para generar contenido en espanol o catalan en entornos sin infraestructura dedicada.
- Investigacion en linguistica computacional: el modelo base permite estudiar el comportamiento del modelado de lenguaje en lenguas morfologicamente ricas (finlandes, hungaro, estonio) sin restricciones de licencia.
- Desarrollo de asistentes conversacionales multilingues: tras un fine-tuning con datos de dialogo, el modelo puede gestionar conversaciones en varios idiomas europeos, aprovechando su vocabulario multilingue para evitar cambios de codigo no deseados.
- Prototipado rapido con llama.cpp u Ollama: las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" en la model card, lo que las hace adecuadas para iterar rapidamente en prototipos de generacion de texto en portatiles.
- Generacion de datos sinteticos multilingues: el modelo puede generar corpus en lenguas europeas para aumentar datasets de entrenamiento de otros modelos, con la ventaja de su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,7 GB; Q3_K_S ~4,2 GB; Q3_K_M ~4,7 GB; Q3_K_L ~5,0 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,4 GB; Q4_K_M ~5,7 GB; Q5_K_S ~6,5 GB; Q5_K_M ~6,6 GB; Q6_K ~7,6 GB; Q8_0 ~9,8 GB; f16 ~18,4 GB.
- GPU recomendadas: para f16 se recomienda una GPU con al menos 24 GB de VRAM (RTX 3090, RTX 4090, A100 40GB). Para Q8_0 basta con 12-16 GB (RTX 4070 Ti Super, RTX 4080). Para Q4_K_M es suficiente una GPU consumer de 8 GB (RTX 3060 Ti, RTX 4060) o incluso CPU con 8 GB de RAM.
- Cabe en GPU consumer: si, en todas las cuantizaciones desde Q2_K hasta Q6_K en GPUs de 8-12 GB. La version f16 requiere GPU profesional o consumer de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base original es compatible con transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base (esta ficha) | 9,15B | no disponible | 35 | Apache 2.0 | GGUF, safetensors |
| Mistral 7B | 7,2B | 32k (Mistral 7B v0.1) | principalmente en, con soporte limitado de otros | Apache 2.0 | GGUF, safetensors |
| Llama 3.1 8B | 8,0B | 128k | 8 idiomas oficiales | Llama 3.1 Community License | GGUF, safetensors |
| Gemma 2 9B | 9,2B | 8k | multilingue limitado | Gemma Terms of Use | GGUF, safetensors |

La comparativa se basa en datos publicos de los modelos alternativos; los datos de contexto de EuroLLM1.5-9B-Base no estan disponibles en la informacion proporcionada. La ventaja principal de EuroLLM es su cobertura de 35 idiomas y su licencia Apache 2.0 pura, frente a las licencias con restricciones de Llama y Gemma.

## Limitaciones y advertencias

- Al ser un modelo base sin alineamiento, no sigue instrucciones de forma fiable y puede generar contenido inapropiado, sesgado o factualmente incorrecto si se usa directamente en produccion sin fine-tuning.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La longitud de contexto no esta documentada, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Aunque se declaran 35 idiomas, el rendimiento puede variar significativamente entre ellos; las lenguas con menos datos de entrenamiento (maltes, irlandes, gallego) probablemente tengan peor calidad.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base original incluye un campo de gating opcional para que el equipo de EuroLLM contacte con usuarios; este gating no afecta al acceso.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para produccion.
- El repositorio tiene un tamano de 81,6 GB, lo que requiere espacio en disco considerable si se descargan varias cuantizaciones.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-GGUF
- Modelo base original: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#EuroLLM1.5-9B-Base-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
