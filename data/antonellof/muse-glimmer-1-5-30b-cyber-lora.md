# antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA

## Resumen

Muse Glimmer 1.5 30B Cyber LoRA es un adaptador PEFT LoRA publicado por el usuario antonellof que especializa el modelo base multimodal mrfakename/Muse-Glimmer-1.5-30B-abliterated en tareas de ciberseguridad ofensiva: descubrimiento de vulnerabilidades, desarrollo de exploits, red team y ciberinteligencia (CTI). El repositorio no contiene pesos completos, sino unicamente el adaptador (`adapter_model.safetensors`, `adapter_config.json` y `train_manifest.json`), con un total de 31.096.832 parametros entrenables, el 0,10 % de los 29,6B del modelo base.

El adaptador se aplica sobre el modelo base abliterado mediante `peft` y `transformers`, y el pipeline declarado es `image-text-to-text`, lo que implica que el modelo resultante hereda capacidades de vision del base. La relevancia actual reside en que ofrece una receta reproducible y ligera (0,1 GB de repo) para adaptar un modelo de 30B a dominios de seguridad sin reentrenar los pesos completos, aunque el propio autor advierte explicitamente de que el modelo "no es seguro ni esta sin censura" y esta destinado solo a profesionales de seguridad autorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer multimodal (image-text-to-text); modulos objetivo `o_proj` y `down_proj` en capas 0-51 (104 modulos) |
| Parametros totales | 31.096.832 parametros entrenables en el adaptador (0,10 % del base de 29,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el autor referencia una version GGUF separada (`antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el base `mrfakename/Muse-Glimmer-1.5-30B-abliterated` |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=16, `lora_alpha`=32, `lora_dropout`=0,05 y `bias=none`, aplicado sobre los modulos `o_proj` y `down_proj` de las capas 0 a 51 del modelo base (104 modulos en total). El entrenamiento uso una tasa de aprendizaje de 1,5e-4 con scheduler coseno, 2 epocas (490 pasos) y 1.956 muestras. El modelo base es un transformer multimodal de 29,6B parametros en version abliterated, orientado a tareas image-text-to-text.

Los datos de entrenamiento proceden de aproximadamente 2.000 filas de seguridad ofensiva disjuntas de evaluacion, con fuentes como PrimeVul, BigVul, SecurityEval, HackerOne/OffsecCyber, NVD, MITRE-ATT&CK y AdvBench. El pipeline de generacion se identifica como `antonellof/muse-glimmer15-cyber-ablation`. No se documenta en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de alineacion adicionales sobre el adaptador.

## Capacidades

- Descubrimiento de vulnerabilidades y analisis de codigo con fines de seguridad (fuentes de entrenamiento tipo PrimeVul, BigVul y SecurityEval).
- Desarrollo de exploits y tareas de red team.
- Ciberinteligencia (CTI) a partir de fuentes como NVD y MITRE-ATT&CK.
- Procesamiento multimodal image-text-to-text heredado del modelo base.
- Aplicacion como adaptador LoRA acoplable y fusionable (`merge_and_unload`) sobre el base abliterated.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Auditoria de codigo en pipelines de seguridad: el adaptador puede analizar fragmentos de codigo en busca de patrones de vulnerabilidad aprendidos de PrimeVul y BigVul, integrándose en revisiones automatizadas de repositorios.
- Generacion de pruebas de penetracion en entornos controlados: permite asistir a equipos de red team en la redaccion de payloads y tecnicas de explotacion sobre activos autorizados.
- Enriquecimiento de ciberinteligencia: el modelo puede resumir y correlacionar avisos de NVD y tecnicas de MITRE-ATT&CK para producir informes de amenazas.
- Formacion y simulacion de defensa: sirve como generador de escenarios de ataque en laboratorios aislados para entrenar a analistas SOC.
- Clasificacion y triaje de informes de bug bounty: al estar entrenado con datos de HackerOne/OffsecCyber, puede ayudar a priorizar y categorizar reportes recibidos.
- Investigacion academica en seguridad ofensiva: el adaptador ligero (0,1 GB) facilita reproducir experimentos de especializacion LoRA sobre modelos de 30B sin necesidad de reentrenar pesos completos.
- Evaluacion de robustez de modelos abliterated: permite estudiar como un adaptador de dominio modifica el comportamiento de un base sin censura en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB, pero la inferencia requiere cargar el modelo base de 29,6B parametros.
- VRAM estimada para el base en BF16: en torno a 60 GB, lo que exige GPUs de clase A100 80GB, H100 80GB o configuraciones multi-GPU.
- Con cuantizacion (por ejemplo, la version GGUF referenciada por el autor) el modelo podria desplegarse en GPUs consumer de gama alta como RTX 4090 (24 GB) en cuantizaciones de 4 bits, aunque no se dispone de datos oficiales de VRAM.
- Opciones de despliegue: `transformers` + `peft` para aplicar y fusionar el adaptador; llama.cpp u Ollama para las versiones GGUF; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-LoRA (este) | 31,1M entrenables sobre base de 29,6B | No disponible | LoRA de ciberseguridad ofensiva | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| antonellof/Muse-Glimmer-1.5-30B-Cyber | 29,6B (fusionado BF16) | No disponible | Version completa fusionada del mismo adaptador | Apache-2.0 | Hugging Face (referenciado por el autor) |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | 29,6B | No disponible | Modelo base multimodal abliterated | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de comparativas con otros adaptadores de ciberseguridad en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo "no es seguro ni esta sin censura" y que esta destinado unicamente a profesionales de seguridad autorizados.
- El adaptador esta entrenado sobre un modelo base abliterated, lo que reduce las salvaguardas del modelo original y aumenta el riesgo de generar contenido ofensivo o inapropiado.
- Riesgo de alucinacion en la generacion de exploits, CVE o tecnicas de ataque: los datos de entrenamiento (NVD, MITRE-ATT&CK, AdvBench) no garantizan exactitud factual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso en ciberseguridad ofensiva puede estar sujeto a legislacion local y a las condiciones del modelo base.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.
- El adaptador no es autonomo: requiere el base `mrfakename/Muse-Glimmer-1.5-30B-abliterated` y no funciona de forma aislada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA
- Modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Version fusionada BF16: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
- Cuantizaciones GGUF: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Pipeline de entrenamiento: `antonellof/muse-glimmer15-cyber-ablation` (referenciado en la model card, sin URL directa disponible)
