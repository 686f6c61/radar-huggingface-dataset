# gsgun/MedGemma-2-26B-A4B-it-derisked-drafter-Basalt

## Resumen

MedGemma-2-26B-A4B-it-derisked-drafter-Basalt es un empaquetado cuantizado en formato Basalt NVFP4 del modelo medico `google/medgemma-2-26B-A4B-it`, publicado por el usuario gsgun. El modelo base es un Gemma 4 de tipo mixture-of-experts (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, orientado a tareas clinicas y biomedicas. Esta version concreta no aplica edicion de abliteration: es una cuantizacion directa desde BF16 pristino, y ademas incorpora un drafter (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

Su relevancia inmediata reside en la eficiencia de despliegue: el fichero ocupa 17,16 GiB en disco y el autor reporta una colocacion de 14,6 GiB en GPU con 1,4 GiB de expertos derramados a RAM, lo que permite servir un modelo MoE de 26B parametros en una unica RTX PRO 6000 Blackwell (sm_120) con contexto declarado de hasta 262.144 tokens, KV en fp8 y vision dinamica.

El modelo esta etiquetado con pipeline no disponible y no declara idiomas soportados en los metadatos de Hugging Face. La licencia aplicable es HAI-DEF (Health AI Developer Foundations Terms of Use) de Google, por herencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Gemma 4 (segun tags y model card) |
| Parametros totales | 26B |
| Parametros activos | 4B (sufijo A4B) |
| Longitud de contexto | 262.144 tokens (declarada en la receta de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (formato Basalt); BF16 de origen; KV cache en fp8 en la receta servida |
| Idiomas soportados | no disponible |
| Licencia | HAI-DEF (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | `.basalt` (Basalt v0.11.0), 18.425.227.569 bytes (17,16 GiB), 10 secciones |
| Tamano del repositorio | 18,4 GB |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Drafter embebido | gemma-4-26B-A4B-it-assistant |
| SHA256 del fichero | 7fcbfc9a492060052d44cd30ea372d943ee858bde03714a0e773ebe518849617 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en configuracion MoE: 26B parametros totales con 4B activos por token, lo que reduce el coste computacional de decodificacion frente a un denso equivalente. El empaquetado se ha generado con Basalt v0.11.0 cuantizando una unica vez desde BF16 pristino, sin edicion de abliteration, segun declara el autor. El pack incluye un modelo drafter (assistant) embebido, lo que habilita decodificacion especulativa en el mismo fichero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO; la model card proporcionada no documenta esos detalles. Como innovaciones tecnicas verificables en este pack destacan la cuantizacion NVFP4 con placement hibrido GPU/RAM (14,6 GiB en GPU y 1,4 GiB de expertos en RAM) y la decodificacion especulativa con drafter embebido, con una tasa de aceptacion medida del 55,4% (2113/3814). La compilacion del pack supuso 767,2 segundos.

## Capacidades

- Generacion de texto y razonamiento en dominio clinico y biomedico, heredados del modelo base MedGemma-2.
- Capacidad de vision: la receta de servicio usa `--vision dynamic`, por lo que el pack soporta entrada multimodal.
- Decodificacion especulativa con drafter integrado (gemma-4-26B-A4B-it-assistant), con aceptacion medida del 55,4%.
- Salida estructurada en JSON: el autor reporta 25/25 (100%) en su prueba JSON @512 con 25 prompts.
- Ventana de contexto larga: hasta 262.144 tokens en la configuracion de servicio declarada.
- Multi-step reasoning y tool calling: no disponible (no documentado en la informacion proporcionada).
- Capacidades multilingues: no disponible (idiomas no declarados en los metadatos).
- Modo thinking: no disponible.

## Casos de uso

- Servicio local de asistencia clinica en entornos con una sola GPU: la colocacion de 14,6 GiB en GPU con 1,4 GiB de spill a RAM permite desplegar un MoE de 26B parametros en una RTX PRO 6000 Blackwell sin cluster ni paralelismo multi-nodo.
- Sumarizacion de historiales clinicos extensos: la ventana declarada de 262.144 tokens permite ingerir informes, notas de evolucion y resultados de laboratorio completos en una única peticion sin trocear el contexto.
- Extraccion estructurada de entidades medicas: la tasa reportada de 25/25 salidas JSON validas en la prueba del autor lo hace apto para pipelines que requieran respuesta con esquema fijo (p. ej., codificacion de diagnosticos o extraccion de dosis).
- Analisis de imagen medica asistido: la opcion `--vision dynamic` del servidor habilita el envio de imagenes junto al texto, util para triaje preliminar de radiologia o documentacion de lesion con descripcion textual.
- Generacion de borradores clínicos con baja latencia: el autor reporta 410,0 tok/s de mediana en decodificacion y 0,36 s de tiempo mediano por peticion, adecuado para interfaces interactivas donde el profesional espera respuesta en subsegundo.
- Investigacion y prototipado en hardware Blackwell: el pack esta orientado a sm_120 y driver 621.14, por lo que sirve como punto de partida reproducible (receta y SHA256 publicados) para validar kernels NVFP4 y la decodificacion especulativa en esa generacion de GPUs.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion directa sin abliteration, sirve de brazo de control frente a packs modificados (el autor compara con una variante ablit) usando las mismas pruebas de esquema, limites y coherencia.

## Benchmarks y rendimiento

Las unicas mediciones disponibles son las del autor, en comparacion emparejada A/B con una variante abliterada, con decodificacion greedy (temperature=0) y GPU compartida con otros dos servicios residentes (Glimmer en :8888 y ComfyUI en :8188).

| Metrica | Derisked (:8894) | Ablit (:8892) |
|---|---|---|
| Decodificacion mediana | 410,0 tok/s (rango 193,2-669,7) | 422,0 tok/s |
| Aceptacion del drafter | 55,4% (2113/3814) | 60,6% |
| JSON valido @512 (25 prompts) | 25/25 (100%), mediana de salida 139 tok | 23/25 (92%), mediana de salida 261 tok |
| Tiempo mediano por peticion | 0,36 s | 0,64 s |
| Refusals de limite | 0% | no disponible |
| Repeticion de coherencia | 0% | no disponible |

El autor indica que no se midio la divergencia KL (Delta KLD) porque Basalt no dispone de ruta de guardado de logits; la comparacion se limito a comprobaciones emparejadas de esquema, limite y coherencia. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU: 14,6 GiB colocados en GPU, con 1,4 GiB de expertos derramados a RAM (spill identico al de la variante ablit).
- Memoria en disco: 17,16 GiB para el fichero `.basalt` (18.425.227.569 bytes).
- GPU de referencia: RTX PRO 6000 Blackwell, arquitectura sm_120, driver 621.14. No se documenta compatibilidad con otras GPU.
- KV cache: la opcion `--kv-pool full` preasigna 9,36 GiB de KV desde el arranque; el autor recomienda el valor por defecto `--kv-pool on` (elastico).
- Cabe en GPU de consumo: no disponible. El pack apunta a sm_120 y NVFP4, sin datos de ejecucion en RTX 4090 u otras GPU de gama de consumo.
- Opciones de despliegue: `basalt serve`, con los parametros `--gpu 0 --kv fp8 --max-context 262144 --max-running 6 --vision dynamic --host 0.0.0.0 --port 8894`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: mediana de 410,0 tok/s en decodificacion y 0,36 s de tiempo mediano de peticion, medidos con GPU compartida y hasta 6 peticiones concurrentes (`--max-running 6`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsgun/MedGemma-2-26B-A4B-it-derisked-drafter-Basalt | 26B totales / 4B activos | 262.144 tokens (config. de servicio) | 410,0 tok/s, 100% JSON @512 (25 prompts, prueba del autor) | HAI-DEF | Hugging Face, formato `.basalt` |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | HAI-DEF | Hugging Face (modelo base, BF16) |
| Variante ablit comparada por el autor (:8892) | 26B totales / 4B activos | no disponible | 422,0 tok/s, 92% JSON @512 (23/25) | no disponible | no disponible (no se indica repositorio) |

La unica comparacion con datos numericos es la del propio autor frente a la variante abliterada. Frente al modelo base BF16, la diferencia medible es el formato y el tamano en disco; no se aportan cifras de rendimiento del base.

## Limitaciones y advertencias

- Licencia HAI-DEF: los pesos se rigen por los Health AI Developer Foundations Terms of Use de Google. No es un modelo oficial de Google y conviene revisar las condiciones de uso comercial y las restricciones especificas del dominio sanitario antes de desplegarlo.
- Modelo de terceros: el pack lo publica el usuario gsgun, no el equipo de Google; la verificacion de integridad depende del SHA256 publicado y de la receta de compilacion enlazada.
- Sin datos de sesgo: la informacion disponible no documenta evaluaciones de sesgo, justicia ni seguridad clinica.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad clinica ni de tasa de alucinacion; el autor solo reporta 0% de refusals de limite y 0% de repeticion de coherencia en su prueba emparejada.
- Contexto: la ventana de 262.144 tokens corresponde a la configuracion de servicio declarada (`--max-context 262144`) sobre una GPU concreta, no a un limite verificado en otras configuraciones.
- Idiomas: no declarados; no se puede asumir cobertura multilingue.
- Hardware: la receta esta atada a RTX PRO 6000 Blackwell (sm_120) y driver 621.14; el formato `.basalt` no cuenta con herramientas de despliegue alternativas documentadas.
- Rendimiento condicionado: las cifras de tok/s se midieron con la GPU compartida con otros dos servicios residentes, por lo que no representan un entorno dedicado.
- Sin ruta de logits: el propio autor senala que Basalt no permite guardar logits, lo que impide calcular Delta KLD y limita la validacion frente al modelo base.
- Descargas y likes: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gsgun/MedGemma-2-26B-A4B-it-derisked-drafter-Basalt
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Receta de servicio (LLMRecipes): https://github.com/gsgun/LLMRecipes/tree/main/medgemma2-26b-a4b-derisked-basalt-rtx-pro-6000
- Banner del repositorio: https://github.com/gsgun/LLMRecipes/raw/main/medgemma2-26b-a4b-derisked-basalt-rtx-pro-6000/banner.webp
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
