# HyperionGrayAI/cybermodels-web-defense-2.4t

## Resumen

HyperionGrayAI/cybermodels-web-defense-2.4t (v0.4) es un adaptador LoRA de PEFT especializado en seguridad defensiva y conocimiento tecnico, enfocado concretamente en defensa de aplicaciones web (politicas de respuesta HTTP orientadas al navegador, cookies de sesion, cache, privacidad y configuracion de transporte). Lo desarrolla HyperionGrayAI y se monta sobre el modelo base propietario `hyperiongray/qwennifer-flash-2.4t`, que el autor identifica con 2,4 billones de parametros en su nomenclatura ("2.4t").

El adaptador se ha entrenado con una tecnica poco habitual, denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", que combina optimizacion sin gradientes (MeZO) con adaptacion dispersa de rango 8 sobre `lm_head`. La motivacion es doble: por un lado, permitir entrenamiento y despliegue sin GPU dedicada (etiquetas `gpuless` y `ptpu`); por otro, ofrecer conocimiento de seguridad "source-grounded", es decir, anclado a un indice de referencias verificables.

Su relevancia actual es limitada pero especifica: es un ejemplo temprano de adaptadores de dominio muy estrecho para asistencia defensiva, con evaluacion held-out publicada y sin fuga de pasajes entre train y test. El repositorio es minimo (0,0 GB reportados, 21 descargas, 0 likes) y no contiene pesos completos, solo el adaptador y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t`; adaptacion dispersa de rango 8 sobre `lm_head` |
| Parametros totales | No disponible (solo del adaptador LoRA; el base se denomina "2.4t", sin desglose publicado) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye como `adapter_model.safetensors`; no se documentan formatos GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT), mas `references.sqlite` (indice FTS5 offline) y `eval/scores.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT que modifica un modelo base denominado `hyperiongray/qwennifer-flash-2.4t`. El autor describe una adaptacion dispersa de rango 8 sobre la cabeza de salida (`lm_head`) y un entrenamiento con "GPUless native averaged MeZO + pTPU VNNI": MeZO es un optimizador zeroth-order que estima gradientes mediante perturbaciones de parametros, de modo que se evita almacenar estados de gradiente y se reduce drasticamente la memoria necesaria; "averaged" sugiere promediado de iterados para la estabilizacion, y pTPU VNNI alude a ejecucion sobre sustrato tipo TPU con extensiones de instrucciones vectoriales VNNI. No se publican detalles de hiperparametros, numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

El aspecto metodologico mas destacable es la afirmacion de "zero passage leakage between train and held-out splits": el autor garantiza que los pasajes usados para construir las preguntas de evaluacion no aparecen en el conjunto de entrenamiento. Se incluye ademas un indice SQLite FTS5 (`references.sqlite`) que actua como base de recuperacion offline, de modo que el modelo puede evaluarse en modo cerrado (solo pregunta) o en modo RAG (pregunta mas pasajes recuperados). No hay innovaciones de inferencia documentadas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva.
- Especializacion muy concreta en defensa de aplicaciones web: cabeceras y politicas de respuesta HTTP, atributos de cookies de sesion (por ejemplo, flags de seguridad), directivas de cache, controles de privacidad y ajustes de transporte.
- Respuesta anclada a fuentes mediante recuperacion FTS5 sobre el indice `references.sqlite` incluido en el repositorio (modo RAG).
- Funcionamiento en modo cerrado (solo pregunta) o con contexto recuperado, segun la condicion de evaluacion.
- Capacidad de despliegue sin GPU dedicada, segun las etiquetas `gpuless` y `ptpu` del autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento ni etiquetas think.

## Casos de uso

- Revision de cabeceras HTTP en pipelines de seguridad: el modelo puede analizar un conjunto de cabeceras de respuesta (CSP, HSTS, X-Content-Type-Options, Referrer-Policy) y proponer configuraciones defensivas; su especializacion en politicas de respuesta HTTP lo hace adecuado para asistentes integrados en escaneres de configuracion.
- Auditoria de cookies de sesion: dado el inventario de cookies de una aplicacion, permite razonar sobre flags como Secure, HttpOnly y SameSite y sobre el ambito de dominio; el indice FTS5 suministra referencias que anclan la recomendacion.
- Documentacion de politicas de cache seguras: genera explicaciones para equipos de desarrollo sobre que respuestas deben marcarse como no cacheables (por ejemplo, paginas autenticadas) y que cabeceras de validacion usar en contenido estatico.
- Asistencia en revision de codigo de configuracion de servidor: como LoRA ligero, puede cargarse sobre el base para comentar fragmentos de configuracion (nginx, Apache, balanceadores) con foco en endurecimiento de transporte y privacidad.
- Formacion interna y soporte a desarrolladores: responde preguntas frecuentes sobre lineamientos web defensivos con recuperacion de referencias, reduciendo las respuestas sin fundamento gracias al modo RAG y a la indexacion de pasajes.
- Evaluacion comparativa de asistentes de seguridad: el repositorio incluye `eval/scores.json` y condiciones de test cerrado y RAG, lo que permite reproducir la evaluacion held-out y comparar el efecto del adaptador frente al base.
- Despliegue en entornos sin GPU: el entrenamiento y la inferencia declarados como "gpuless" con backend pTPU lo hacen apto para entornos con CPU y sustratos acelerados alternativos, a costa de un rendimiento presumiblemente inferior.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sin fuga de pasajes entre train y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 121 | 38,84% | **39,67%** | 4,222 | **4,066** |
| Con recuperacion FTS5 (`test-rag`) | 322 | 70,81% | **71,74%** | 1,816 | **1,759** |

La mejora del adaptador sobre el base es marginal: +0,83 puntos porcentuales en Top-1 en modo cerrado y +0,93 en modo RAG, con reducciones de NLL de 0,156 y 0,057 respectivamente. La mayor parte de la mejora observada procede de la recuperacion (del 39,67% al 71,74% en Top-1), no del adaptador en si. No se publican MMLU, HumanEval, GSM8K ni comparaciones con terceros. El conjunto de evaluacion es pequeno (121 y 322 tokens), por lo que la varianza estadistica es alta.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no incluye pesos completos (0,0 GB) y no se documenta el tamano real ni la configuracion del modelo base `qwennifer-flash-2.4t`. Al tratarse de un LoRA, el requisito dominante es el del base, que no se especifica.
- GPU recomendadas: no disponibles. El autor enfatiza despliegue "gpuless" sobre pTPU con VNNI, sin lista de GPU compatibles.
- GPU de consumo: no confirmable; no hay datos de pesos ni cuantizaciones que permitan estimar si cabe en una RTX 4090 u similar.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; recuperacion opcional con el indice SQLite FTS5 incluido. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, se compara con el propio base del autor:

| Modelo | Tipo | Params | Contexto | Rendimiento (Top-1 held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cybermodels-web-defense-2.4t` (LoRA) | Adaptador PEFT rango 8 sobre `lm_head` | No disponible | No disponible | 39,67% cerrado / 71,74% con RAG | Apache 2.0 | Hugging Face (21 descargas) |
| `hyperiongray/qwennifer-flash-2.4t` (base) | Modelo base | No disponible ("2.4t" en el nombre) | No disponible | 38,84% cerrado / 70,81% con RAG | No disponible | Referenciado, no enlazado |
| Otros adaptadores defensivos de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializacion extrema: el adaptador solo cubre defensa de aplicaciones web; fuera de ese dominio no hay evidencia de mejora y el comportamiento depende por completo del base.
- Evaluacion de alcance muy reducido: 121 tokens en `test-closed` y 322 en `test-rag`; las diferencias publicadas (+0,83 y +0,93 puntos de Top-1) son compatibles con ruido de muestreo.
- Solo ingles: la etiqueta de idioma es `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no hay documentacion sobre tasas de falsa atribucion en modo cerrado; el modo cerrado obtiene 39,67% de Top-1, lo que indica que la mayoria de respuestas sin recuperacion no son correctas. Se recomienda operar en modo RAG.
- Dependencia de un base propietario y opaco: no se publica el modelo base ni su licencia, por lo que el uso comercial del adaptador puede estar condicionado por la licencia del base, aunque el adaptador se declare Apache 2.0.
- Ausencia de contexto documentado: sin longitud de contexto publicada, no se puede garantizar el tratamiento de documentos largos.
- Despliegue no estandar: el entrenamiento "GPUless" con pTPU VNNI no se corresponde con stacks habituales (vLLM, TGI); no hay instrucciones reproducibles de inferencia.
- Senales de adopcion minimas: 21 descargas, 0 likes, creado el 21-12-2026 y actualizado el 22-12-2026, lo que sugiere un artefacto reciente y sin validacion independiente.
- No se documentan sesgos conocidos ni mitigaciones; al ser un adaptador de dominio tecnico, las sesgos del base no se corrigen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-web-defense-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Repositorio del autor: https://huggingface.co/HyperionGrayAI
