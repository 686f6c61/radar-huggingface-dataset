# mradermacher/wekwos-120b-bf16-i1-GGUF

## Resumen

Wekwos-120b-bf16 es un modelo de lenguaje de gran escala especializado en lingüística histórica, concretamente en la reconstrucción del protoindoeuropeo (PIE). Lo desarrolla el usuario disinfozone y esta version concreta es una cuantizacion GGUF realizada por mradermacher sobre los pesos originales en bf16. El modelo parte de la arquitectura Nemotron H de NVIDIA (tag `nemotron_h`), con 123.611 millones de parametros totales, y ha sido afinado mediante GRPO (Group Relative Policy Optimization) para tareas de reconstruccion linguistica.

El interes del modelo reside en su nicho: no es un asistente generalista, sino una herramienta orientada a investigadores en linguistica historica que necesitan generar, comparar o razonar sobre formas reconstruidas del indoeuropeo. El tag `reconstructed-language` y el idioma declarado `ine` (codigo ISO del indoeuropeo) confirman este enfoque. El modelo base declara soporte para ingles ademas del indoeuropeo.

Esta ficha cubre la version cuantizada con imatrix en formato GGUF, distribuida bajo la licencia NVIDIA Nemotron Open Model License. El repositorio ocupa 1066,6 GB e incluye cuantizaciones desde Q2_K hasta Q6_K, lo que permite desplegar el modelo en configuraciones de hardware muy distintas, desde estaciones de trabajo con multiples GPU hasta servidores de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer, tag `nemotron_h`) |
| Parametros totales | 123.611.033.088 (123,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; estaticas en repo aparte |
| Idiomas soportados | ine (protoindoeuropeo), en (ingles) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | GGUF (cuantizado); base en bf16 safetensors |
| Metodo de cuantizacion | imatrix (importance matrix) |
| Fine-tuning | GRPO |
| Tamano del repo | 1066,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Nemotron H, una familia de transformers de NVIDIA disenada para escalar en parametros y contexto. El modelo base `disinfozone/wekwos-120b-bf16` esta en precision bf16 y ha sido afinado con GRPO, una variante de optimizacion por politica que se emplea habitualmente para mejorar el razonamiento y la alineacion mediante recompensas comparativas. Los tags de la model card indican un enfasis en `proto-indo-european`, `reconstructed-language` e `historical-linguistics`, lo que sugiere un dataset de entrenamiento compuesto por corpus linguisticos historicos, formas reconstruidas y posiblemente literatura academica comparada.

La cuantizacion aqui presentada es de tipo imatrix (i1), generada por mradermacher con una importance matrix propia del modelo, lo que mejora la calidad respecto a cuantizaciones estaticas a igual tamano. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del proceso de RLHF/GRPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto especializada en linguistica historica y protoindoeuropeo.
- Razonamiento sobre formas reconstruidas y comparacion entre ramas linguisticas indoeuropeas.
- Conversacion multi-turno (tag `conversational`).
- Soporte de ingles como idioma secundario.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como API.
- Capacidad de funcionar como modelo base para tareas de investigacion linguistica.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en linguistica historica: el modelo puede generar y contrastar formas protoindoeuropeas reconstruidas, ayudando a investigadores a explorar hipotesis etimologicas y a comparar correspondencias foneticas entre ramas.
- Docencia universitaria: como asistente para explicar reglas de evolucion fonetica (ley de Grimm, ley de Verner) y mostrar ejemplos de cognados entre lenguas indoeuropeas.
- Analisis etimologico asistido: dada una palabra en una lengua indoeuropea moderna, el modelo puede proponer una raiz PIE plausible y justificar la cadena de derivacion, sirviendo como borrador para revision filologica.
- Creacion de corpus sinteticos: generacion de formas reconstruidas para entrenar o evaluar otros modelos especializados en linguistica comparada.
- Traduccion asistida de textos academicos: apoyo en la redaccion y revision de articulos que incluyen terminologia PIE y notacion linguistica.
- Herramienta de consulta en pipelines de investigacion: integracion via API (endpoints compatibles) en flujos de trabajo que requieran generacion de texto especializado con contexto linguistico.
- Exploracion de hipotesis sobre protolenguas: el modelo puede servir como interlocutor para contrastar reconstrucciones alternativas y detectar inconsistencias en propuestas etimologicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 55 GB en Q2_K, 62 GB en IQ3_S/IQ3_M, 68-69 GB en IQ4_XS/Q3_K_M, 78-89 GB en Q4_K_S/Q4_K_M, 98 GB en Q5_K_M y 116 GB en Q6_K.
- GPU recomendadas: para cuantizaciones bajas (Q2_K, IQ3), una o dos A100 80 GB o H100 80 GB; para Q4_K_M y superiores, dos A100/H100 o configuraciones multi-GPU.
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB) ni en la mayoria de configuraciones consumer; requeriria offloading a RAM/CPU con llama.cpp, lo que degradaria mucho el throughput.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama (si se importa el GGUF), vLLM (requiere conversion a safetensors o soporte GGUF experimental), TGI (previa conversion).
- Latencia y throughput: no disponible en la informacion proporcionada; dependeran del numero de GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| wekwos-120b-bf16 (este) | 123,6 B | no disponible | NVIDIA Nemotron Open Model License | Linguistica historica / PIE |
| Nemotron H base (NVIDIA) | variable | no disponible | NVIDIA Nemotron Open Model License | Proposito general |
| Modelos LLM generalistas de ~120 B | ~120 B | variable | variable | Proposito general |

No se dispone de informacion sobre benchmarks comparativos ni sobre otros modelos especializados en protoindoeuropeo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del dominio linguistico historico probablemente sea limitado en comparacion con modelos generalistas del mismo tamano.
- Riesgo de alucinacion: las formas reconstruidas del PIE son hipotesis academicas; el modelo puede generar reconstrucciones plausibles pero incorrectas, por lo que requiere validacion por especialistas.
- Idiomas limitados: solo declara `ine` y `en`; no se garantiza un buen comportamiento en castellano u otras lenguas modernas.
- Licencia: NVIDIA Nemotron Open Model License, con posibles restricciones para uso comercial; conviene revisar los terminos completos antes de desplegar en produccion.
- Contexto: no se documenta la longitud de ventana, lo que impide planificar tareas que requieran contexto largo.
- Cuantizaciones muy bajas (Q2_K, IQ3_XXS) pueden degradar notablemente la calidad en tareas linguisticas finas; se recomienda Q4_K_M o superior para investigacion.
- El modelo base es una creacion de un usuario independiente (disinfozone) sobre arquitectura NVIDIA; no hay garantia de soporte oficial ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/wekwos-120b-bf16-i1-GGUF
- Modelo base: https://huggingface.co/disinfozone/wekwos-120b-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/wekwos-120b-bf16-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#wekwos-120b-bf16-i1-GGUF
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
