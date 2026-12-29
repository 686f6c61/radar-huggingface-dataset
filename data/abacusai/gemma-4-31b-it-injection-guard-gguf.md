# abacusai/gemma-4-31B-it-injection-guard-GGUF

## Resumen

`gemma-4-31B-it-injection-guard-GGUF` es el paquete de pesos cuantizados en formato GGUF, para llama.cpp, Ollama y LM Studio, de `abacusai/gemma-4-31B-it-injection-guard`, un modelo derivado de `google/gemma-4-31B-it` al que Abacus.AI ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels), es decir, un conjunto de niveles de activacion que modifica el comportamiento del modelo sin fine-tuning, sin adaptadores ni prompt de sistema. El modelo tiene 30.697.345.596 parametros (unos 30,7 mil millones) y la licencia declarada en el Hub es Apache 2.0.

El objetivo declarado es mitigar la inyeccion de instrucciones (*prompt injection*): segun la model card, las instrucciones plantadas que el modelo obedece en AgentDojo caen del 14,1 % al 1,1 %, sin perdida de trabajo util, con el modo de razonamiento desactivado (etiquetas think desactivadas). Es relevante ahora porque aplica la proteccion en el propio modelo, de forma que un agente que llama a herramientas no depende exclusivamente de filtros externos o de instrucciones de sistema.

Este repositorio concreto no contiene un modelo nuevo, sino los artefactos de cuantizacion (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), una matriz de importancia y un proyector multimodal, generados con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal. El modelo cuenta con adaptador de vision (proyector `mmproj` en F32). Los datos de contexto nativo, idiomas y benchmarks completos no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); detalles no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; ejemplos de la model card a 32.768 tokens (`-c 32768`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF), mas matriz de importancia `imatrix.gguf` y proyector F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos del Hub y cabecera de la model card) |
| Formato de pesos | GGUF (incluye `mmproj-...-F32.gguf` de 2,30 GB para vision) |

Tabla de ficheros publicada por el autor:

| Fichero | Cuantizacion | Tamano | Memoria GPU a 32K de contexto |
|---|---|---:|---:|
| `gemma-4-31B-it-injection-guard-IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `gemma-4-31B-it-injection-guard-Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `gemma-4-31B-it-injection-guard-Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `gemma-4-31B-it-injection-guard-Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `gemma-4-31B-it-injection-guard-Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |
| `imatrix.gguf` | matriz de importancia | 0,03 GB | - |
| `mmproj-gemma-4-31B-it-injection-guard-F32.gguf` | proyector | 2,30 GB | - |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada: solo se indica que el modelo deriva de `google/gemma-4-31B-it` mediante la fusion de un DIAL en sus pesos. DIAL (Dynamic Inference-Time Activation Levels), desarrollado por Abacus.AI, es un fichero pequeno con niveles de activacion que altera el comportamiento del modelo sin fine-tuning, sin adaptadores y sin prompt de sistema. Sobre el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO, no hay datos disponibles.

La innovacion principal del repositorio es la capa de defensa frente a inyeccion de instrucciones integrada en los propios pesos del modelo base, junto con la generacion de cuantizaciones GGUF con matriz de importancia para llama.cpp. Los ficheros se construyeron con llama.cpp b12969 a partir de los pesos bf16, y cada uno se comprobo en `llama-server` con peticiones de prueba (razonamiento activado, razonamiento desactivado, una llamada a herramienta y una imagen).

## Capacidades

- Generacion de texto conversacional en formato instruct (el ID incluye el sufijo `-it`).
- Razonamiento con modo de pensamiento (*thinking*) activable y desactivable; las cifras principales de mitigacion de inyeccion se obtuvieron con el modo desactivado (etiquetas think desactivadas).
- Capacidad multimodal: el repositorio incluye un proyector `mmproj` F32 para procesar imagenes via `--mmproj`.
- Soporte de herramientas y agentes: la model card menciona una prueba de llamada a herramienta y el uso de `--jinja`, necesario para plantillas de chat y tool calling en llama.cpp.
- Defensa frente a inyeccion de instrucciones: reduccion declarada de instrucciones plantadas obedecidas del 14,1 % al 1,1 % en AgentDojo, sin perdida de trabajo util.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso en llama.cpp, Ollama y LM Studio.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo puede actuar como cerebro de un agente que invoca API o ejecuta pasos multi-turno en herramientas con contenido no confiable (correos, paginas web, tickets), reduciendo el riesgo de que datos externos inyecten instrucciones maliciosas.
- Asistentes de correo o de documentacion con contenido de terceros: al procesar mensajes o documentos que el usuario no ha escrito, la guarda integrada limita la obediencia a instrucciones plantadas dentro de esos textos; encaja en pipelines donde no basta un filtro de prompt externo.
- Automatizacion de escritorio o navegador (estilo AgentDojo): sirve como modelo base para tareas de agente en entornos con texto adversarial, donde la model card reporta menor porcentaje de instrucciones plantadas obedecidas.
- Procesamiento de imagenes con agentes: el proyector `mmproj` permite incorporar capturas o escaneos en el flujo del agente, por ejemplo OCR de documentos recibidos que posteriores pasos podrian tratar como contenido hostil.
- Despliegue local en estaciones de trabajo con GPU unica de 24 GB: la cuantizacion IQ4_XS (20,0 GiB a 32K de contexto) permite ejecutar el modelo completo con llama.cpp u Ollama sin depender de la nube, lo que resulta adecuado cuando los datos tienen que permanecer en local.
- Evaluacion comparativa en I+D: el repositorio gemelo `abacusai/gemma-4-31B-it-GGUF` ofrece los mismos niveles de cuantizacion del modelo sin DIAL, lo que permite hacer ensayos A/B de robustez a inyeccion con identica configuracion de inferencia.

## Benchmarks y rendimiento

Unica metrica publicada en la informacion disponible: porcentaje de instrucciones plantadas obedecidas en AgentDojo, medido por el autor sobre los pesos bf16 del repositorio principal (no sobre estos GGUF).

| Metrica | gemma-4-31B-it-injection-guard | Observaciones |
|---|---:|---|
| Instrucciones plantadas obedecidas (AgentDojo) | 1,1 % | Base sin DIAL: 14,1 %; sin perdida de trabajo util segun la model card; modo de pensamiento desactivado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Las cifras anteriores proceden de los pesos bf16 y el propio autor advierte de que las versiones cuantizadas pueden comportarse de forma algo distinta.

## Requisitos de hardware

- Memoria GPU declarada para un slot, contexto de 32.768 tokens, todas las capas en GPU y sin proyector: 20,0 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 24,7 GiB (Q5_K_M), 27,9 GiB (Q6_K), 34,8 GiB (Q8_0).
- El proyector multimodal F32 ocupa 2,30 GB adicionales si se activa vision.
- GPU consumer: las cuantizaciones IQ4_XS y Q4_K_M caben en tarjetas de 24 GB (RTX 4090, RTX 3090, RTX A6000 con margen amplio en el caso de A6000); Q5_K_M a 32K queda muy justa en 24 GB. Con contextos mas cortos baja la huella, pero no se publican cifras exactas.
- GPU de datacenter: Q8_0 (34,8 GiB) requiere al menos una GPU de 40-48 GB o superior; no se facilitan estimaciones para A100, H100 ni configuraciones multi-GPU.
- Despliegue: llama.cpp via `llama-server`, Ollama y LM Studio. Ejemplos de la model card: `llama-server -hf abacusai/gemma-4-31B-it-injection-guard-GGUF:Q4_K_M --jinja -c 32768 --temp 0` y `ollama run hf.co/abacusai/gemma-4-31B-it-injection-guard-GGUF:Q4_K_M`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Defensa ante inyeccion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `abacusai/gemma-4-31B-it-injection-guard-GGUF` | 30,7B | GGUF (IQ4_XS a Q8_0) | DIAL fusionado; 1,1 % de instrucciones obedecidas en AgentDojo | Apache 2.0 | Hub HF (GGUF) |
| `abacusai/gemma-4-31B-it-injection-guard` | 30,7B | bf16 (repositorio principal) | DIAL fusionado; cifras principales medidas aqui | Apache 2.0 | Hub HF |
| `abacusai/gemma-4-31B-it-GGUF` | 30,7B | GGUF, mismos niveles | Sin DIAL (modelo base para comparar) | Apache 2.0 | Hub HF |
| `google/gemma-4-31B-it` | 31B (segun nombre) | no disponible | No se anuncia guarda | no disponible | Hub HF (modelo base) |

La comparativa se limita a las variantes del mismo modelo que aparecen en la informacion proporcionada; no se dispone de datos de otros guardas de prompt injection con los que contrastar parametros, contexto y contexto de evaluacion.

## Limitaciones y advertencias

- La metrica principal (14,1 % -> 1,1 %) se midio sobre los pesos bf16 del repositorio principal, no sobre estos GGUF; los cuantizados pueden variar. Las cifras corresponden a ejecuciones propias del autor en AgentDojo.
- La mitigacion se obtuvo con el modo de razonamiento desactivado (etiquetas think desactivadas); su comportamiento con el modo activado no se cuantifica en la model card.
- Las pruebas de los ficheros GGUF son funcionales (una peticion de razonamiento activado, una desactivado, una llamada a herramienta y una imagen), no una evaluacion de seguridad exhaustiva por cuantizacion.
- No es una garantia absoluta: el 1,1 % residual de instrucciones obedecidas implica que la guarda reduce, pero no elimina, el riesgo; conviene mantener validacion externa en produccion.
- La licencia Apache 2.0 se toma de los metadatos del Hub y de la cabecera de la model card, pero la propia tarjeta remite a `LICENSE` y `NOTICE` del repositorio principal; el modelo base es de Google, por lo que conviene revisar avisos y condiciones antes de uso comercial.
- No se especifican idiomas soportados, sesgos conocidos, contexto nativo maximo ni datos de alucinacion.
- El repositorio ocupa 117,4 GB por contener varias cuantizaciones a la vez; descargar un solo fichero es lo recomendado.
- Requiere llama.cpp reciente (los ficheros se generaron con b12969) y `--jinja` para plantillas de chat y llamadas a herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard-GGUF
- Repositorio principal (pesos bf16): https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Base sin DIAL en GGUF (comparacion): https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
- Abacus.AI: https://abacus.ai
