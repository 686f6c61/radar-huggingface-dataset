# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal-GGUF es la version cuantizada en formato GGUF del modelo sss22213/Qwen4-35B-A3B-Heretic-NoRefusal, un modelo derivado de la familia Qwen4 con arquitectura MoE (Mezcla de Expertos) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B). El sufijo "Heretic-NoRefusal" indica que ha sido sometido a un proceso de abliteracion (ablacion de direcciones de rechazo mediante arbitrary-rank-ablation) para eliminar los mecanismos de negativa del modelo original, empleando para ello datasets como mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y JailbreakBench/JBB-Behaviors.

La cuantizacion la realiza mradermacher, un conocido creador de quants GGUF, ofreciendo un amplio rango de tipos (desde Q2_K hasta Q8_0, ademas de variantes IQ y ficheros mmproj para capacidades multimodales). El modelo esta publicado bajo licencia Apache 2.0, soporta ingles y chino, y esta pensado para su uso con llama.cpp y ecosistemas compatibles con GGUF.

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo sobre una arquitectura MoE eficiente (solo 3B parametros activos), lo que permite ejecucion en hardware consumer con cuantizaciones agresivas, manteniendo un rendimiento de inferencia notablemente superior al de un modelo denso de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), transformer, derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. La variante "Heretic-NoRefusal" ha sido obtenida mediante tecnicas de abliteracion (arbitrary-rank-ablation), un proceso que identifica y elimina las direcciones del espacio de activaciones responsables de los comportamientos de rechazo, utilizando para calibrar dichas direcciones datasets especificos como mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y JailbreakBench/JBB-Behaviors. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La cuantizacion GGUF realizada por mradermacher incluye variantes estaticas y, por separado, cuantizaciones ponderadas/imatrix (publicadas en el repositorio i1-GGUF). El repositorio incluye ficheros mmproj (Q8_0 y f16) como suplemento multimodal, lo que sugiere que el modelo base incorpora capacidades de vision, aunque no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen4, aunque no verificadas en la informacion disponible).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que indica soporte de entrada de imagenes, aunque no se especifican detalles.
- Modo sin rechazo (no-refusal): el proceso de abliteracion elimina los mecanismos de negativa del modelo, permitiendo responder a solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos abliterados frente a solicitudes sensibles, comparando respuestas con el modelo original para evaluar el impacto de la ablacion de direcciones de rechazo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde los filtros de rechazo del modelo original resultan limitantes, aprovechando la ventana de contexto (no disponible) y la eficiencia MoE.
- Evaluacion de robustez de jailbreaks: uso como referencia en benchmarks de seguridad (JailbreakBench) para medir la eficacia de ataques y defensas, dado que el modelo ya ha sido sometido a tecnicas de abliteracion.
- Despliegue local en hardware consumer: gracias a las cuantizaciones Q4_K_S (35,3 GB) y Q3_K_M (29,6 GB), puede ejecutarse en GPUs consumer de gama alta (24 GB VRAM con offloading parcial) o en configuraciones multi-GPU, manteniendo solo ~3B parametros activos por token.
- Asistente conversacional en ingles y chino: para aplicaciones donde se requiera un asistente bilingue sin filtros de contenido, integrable via llama.cpp o servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags).
- Analisis multimodal experimental: los ficheros mmproj permiten explorar capacidades de vision en entornos locales, aunque la model card no detalla el alcance de dichas capacidades.
- Fine-tuning y experimentacion academica: al estar bajo licencia Apache 2.0, puede utilizarse como base para investigacion sobre modelos abliterados y tecnicas de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~25,7 GB de pesos; con overhead de contexto, ~28-30 GB.
  - Q3_K_M: ~29,6 GB; ~32-34 GB con contexto.
  - Q4_K_S: ~35,3 GB; ~38-40 GB con contexto.
  - Q4_K_M: ~36,7 GB; ~40-42 GB con contexto.
  - Q5_K_M: ~41,6 GB; ~45 GB con contexto.
  - Q6_K: ~51,8 GB; ~55 GB con contexto.
  - Q8_0: ~60,4 GB; ~64 GB con contexto.
  - Ficheros mmproj: 0,7 GB (Q8_0) y 1,0 GB (f16) adicionales para multimodal.
- GPU recomendadas: A100 80GB, H100 80GB para cuantizaciones altas (Q6_K, Q8_0) sin offloading; RTX 4090 24GB o RTX 3090 24GB solo con cuantizaciones bajas (Q2_K, Q3_K_S) y offloading parcial a RAM; configuraciones multi-GPU (2x RTX 4090, 2x A6000) para Q4_K_M y superiores.
- Cabe en consumer GPU: si, con cuantizaciones Q2_K/Q3_K_S y offloading parcial; no cabe completamente en una unica GPU de 24 GB para cuantizaciones Q4 o superiores.
- Opciones de despliegue: llama.cpp (principal, formato GGUF nativo), Ollama, LM Studio, servidores compatibles con la API de OpenAI (el modelo tiene tag endpoints_compatible), y herramientas que soporten GGUF como KoboldCpp o text-generation-webui.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, aunque la arquitectura MoE con ~3B parametros activos sugiere un throughput notablemente superior al de un modelo denso de 35B en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal-GGUF (este) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Abliterado, sin rechazo, multimodal (mmproj) |
| sss22213/Qwen4-35B-A3B-Heretic-NoRefusal | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (probable) | Modelo base sin cuantizar |
| Qwen4-35B-A3B (original, si existe) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo original con filtros de rechazo |
| mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix |

No se dispone de informacion suficiente para comparar con modelos de otras familias (por ejemplo, Llama o Mistral) en terminos de rendimiento, ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterado, puede generar contenido que el modelo original rechazaria; no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como cualquier modelo de lenguaje, existe riesgo inherente de alucinacion.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ha sido modificado mediante abliteracion, lo que puede afectar a la responsabilidad legal del usuario en funcion de la jurisdiccion y el caso de uso.
- Caveat importante para produccion: el proceso de abliteracion puede degradar capacidades generales del modelo (razonamiento, coherencia) respecto al modelo original; no hay benchmarks que cuantifiquen esta degradacion. Ademas, el uso de un modelo sin filtros de rechazo en produccion conlleva riesgos de generar contenido danino o inapropiado, por lo que se recomienda implementar capas de moderacion externas.
- El tamano del repositorio (413 GB) y el numero de parametros reportado en metadatos (56,4B) no coinciden con el nombre comercial (35B-A3B), lo que puede indicar discrepancias en el conteo o inclusion de parametros multimodales; se recomienda verificar antes de desplegar.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base, lo que limita la evaluacion de su calidad y seguridad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
