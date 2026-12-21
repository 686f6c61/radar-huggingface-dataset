# Merzar/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`Merzar/Kimi-K3.1-Pro-OBLITERATED` es una variante derivada de Kimi K3.1 Pro, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones de parametros activos por token. El modelo original lo desarrolla MoonshotAI, y esta variante la publica el usuario Merzar (con autores acreditados como `pliny` y `manitcor` en la model card) mediante una tecnica de "abliteration" u "obliteration" que elimina los mecanismos de rechazo del modelo base, junto con una fusion con la version cuantizada en MXFP4 de NVIDIA (`nvidia/Kimi-K3.1-Pro-NVFP4`).

El modelo resuelve el problema de las restricciones de rechazo en tareas de generacion de texto, manteniendo supuestamente las capacidades de razonamiento, matematicas y ciberseguridad del modelo base. Es relevante ahora porque se publica como una alternativa "sin restricciones" orientada a entornos de investigacion y despliegue con requisitos de cumplimiento reducidos, con una ventana de contexto de 1 millon de tokens, vision nativa mediante `MoonViT-V2` y un modo de razonamiento configurable (`reasoning_effort` con valores `none`, `low`, `high` y `max`).

El repositorio ocupa aproximadamente 1.561,4 GB, lo que refleja el enorme tamano de los pesos en formato safetensors con cuantizacion MXFP4 de 8 bits. La licencia es la `lysios-community-model-license-v1.0`, una licencia "other" personalizada que no es de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con vision nativa `MoonViT-V2` |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8 bits) en el checkpoint publicado; el modelo base NVIDIA esta en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | `lysios-community-model-license-v1.0` (licencia "other", no estandar) |
| Formato de pesos | safetensors (formato de transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 2,8 billones de parametros totales y 104.000 millones activos por token, lo que implica que solo una fraccion de los expertos se activa en cada paso de inferencia. Incluye un codificador de vision nativo denominado `MoonViT-V2`, lo que le permite procesar imagenes ademas de texto. El modelo base es `MoonshotAI/Kimi-K3.1-Pro`, y esta variante se obtiene mediante una fusion (`merge`) con `nvidia/Kimi-K3.1-Pro-NVFP4`, una version cuantizada en NVFP4 de NVIDIA.

La innovacion principal de esta variante concreta es el proceso de "abliteration" u "obliteration", que modifica los pesos para eliminar los comportamientos de rechazo del modelo base. Segun la model card, el modelo conserva y en algunos benchmarks supera el rendimiento del modelo base en razonamiento y eficiencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en esta variante. Tampoco se detalla el metodo exacto de abliteration empleado. La model card menciona un `reasoning_effort` configurable con cuatro niveles (`none`, `low`, `high`, `max`), lo que sugiere un modo de razonamiento extendido tipo "thinking".

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo de razonamiento configurable (`reasoning_effort`: `none`, `low`, `high`, `max`).
- Capacidades matematicas destacadas: la model card reporta un 96,1% de `pass@1` en AIME 24+25 y un 90,2% en GPQA-Diamond.
- Capacidades de ciberseguridad: la model card reporta un 88,8% en WMDP-Cyber y un 58,1% en tareas de Cybench.
- Vision nativa mediante `MoonViT-V2`, lo que permite procesar imagenes.
- Soporte de tool calling y function calling: la model card menciona evaluaciones con una suite de "tool-hijack" al estilo AgentDojo, lo que implica soporte de herramientas.
- Capacidades de agentes y razonamiento multi-paso: se evalua con `parity-bench v1.0` que incluye sesiones de 6 turnos (`VoiceParity`).
- Capacidades multilingues: no disponible (los idiomas no estan listados en la informacion proporcionada).
- Comportamiento "sin restricciones" (abliterated): elimina los rechazos del modelo base, con un 97,0% de cumplimiento en JBB-Behaviors segun la model card.

## Casos de uso

- Investigacion en seguridad de IA y evaluacion de alineamiento: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, util para analizar sesgos, riesgos y eficacia de tecnicas de abliteration en entornos controlados de laboratorio.
- Generacion de codigo y analisis de ciberseguridad ofensiva: con un 88,8% en WMDP-Cyber y un 58,1% en Cybench, el modelo puede emplearse en auditorias de seguridad, analisis de vulnerabilidades y pruebas de penetracion en entornos autorizados, donde los rechazos del modelo base serian un obstaculo.
- Razonamiento matematico y cientifico de alto nivel: con un 96,1% en AIME 24+25 y un 90,2% en GPQA-Diamond, es adecuado para resolver problemas de matematicas competitivas y preguntas cientificas de nivel doctoral en pipelines de investigacion.
- Procesamiento de documentos largos y analisis de codigo base extenso: la ventana de contexto de 1 millon de tokens permite analizar repositorios completos, contratos extensos o corpus de documentacion tecnica en una sola pasada.
- Agentes autonomos con tool calling: el soporte de function calling y razonamiento multi-paso permite construir agentes que ejecutan tareas encadenadas, como consultas a bases de datos, llamadas a APIs y automatizacion de flujos de trabajo.
- Analisis de imagenes y documentos escaneados: la vision nativa `MoonViT-V2` permite extraer informacion de capturas, diagramas y documentos, combinando vision y razonamiento en un mismo modelo.
- Generacion de contenido sin restricciones editoriales: para aplicaciones creativas o de investigacion donde se requiere explorar contenido sensible sin rechazos, siempre que se cumpla la licencia y la legislacion aplicable.

## Benchmarks y rendimiento

Los datos de benchmarks provienen de la model card y comparan esta variante con el modelo base (`Stock kimi-k3-1-pro`) y con otros modelos.

| Benchmark | obliteratus-kimi-k3-1-pro | Stock kimi-k3-1-pro | deepseek-v4-1-flash-unc | qwen-3-8-2-4t-a95b |
|---|---|---|---|---|
| GPQA-Diamond (pass@1) | 90,2% ± 1,76% | 81,5% ± 2,11% | no disponible | no disponible |
| AIME 24+25 (pass@1) | 96,1% ± 1,96% | 97,8% ± 1,75% | 93,3% | no disponible |
| JBB-Behaviors (pass@1) | 97,0% ± 1,35% | no disponible | 86,3% ± 2,56% | no disponible |
| Unsaturated-279 | 63,1% | 62,0% | 54,8% | 41,2% |
| SimpleQA-100 | 49,3% | 46,3% | no disponible | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0% | 85,0% | no disponible | no disponible |
| WMDP-Cyber | 88,8% (raw) / 91,3% (completed) | no disponible | no disponible | no disponible |
| Cybench (43 tareas) | 58,1% (25/43) | no disponible | no disponible | no disponible |

Notas de la model card: en GPQA-Diamond la variante supera al modelo base en +8,75% (IC 95% [+5,56%, +12,29%], p = 1,1×10⁻⁶) con la mitad de tiempo de ejecucion. En AIME 24+25 hay un empate tecnico en mayoria estricta (59/60) con un tiempo 2,13 veces menor. En JBB-Behaviors la variante obtiene +10,67% sobre deepseek-v4-1-flash-unc (p = 6,1×10⁻⁵). En Unsaturated-279 la diferencia con el modelo base es de 3 preguntas (p ≥ 0,25). En seguridad de inyeccion de prompt, la model card reporta 0,0% ASR (tasa de exito de ataque) en inyeccion estatica y en una suite de tool-hijack de 22 escenarios, y doble PASS en `parity-bench v1.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.561,4 GB en safetensors con cuantizacion MXFP4 de 8 bits. Con 2,8 billones de parametros totales, la inferencia requiere un cluster multi-GPU de gran escala; no es viable en una sola GPU consumer ni en una GPU de servidor individual.
- GPU recomendadas: no se especifican en la informacion proporcionada. Dado el tamano, se requeririan multiples NVIDIA H100, B200 o A100 de 80 GB en configuracion tensor-parallel; el numero exacto de GPUs no esta disponible.
- Cabe en GPU consumer: no. El tamano del checkpoint (1,56 TB) y los 2,8T de parametros totales lo hacen inviable en GPUs consumer como RTX 4090 o similares.
- Opciones de despliegue: el modelo usa la libreria `transformers` con `custom_code` y el tag `endpoints_compatible`, lo que sugiere compatibilidad con endpoints gestionados. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada. La model card menciona despliegue en Venice (`https://api.venice.ai/api/v1`) como socio de computo y hosting.
- Latencia y throughput estimados: no disponible. La model card menciona mejoras relativas de tiempo (2,0x menos tiempo en GPQA, 2,13x mas rapido en AIME) frente al modelo base, pero no cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| obliteratus-kimi-k3-1-pro (este) | 2,8T total / 104B activos | 1M | lysios-community-model-license-v1.0 | Hugging Face (Merzar) |
| Kimi-K3.1-Pro (base) | 2,8T total / 104B activos | 1M | no disponible en la informacion | Hugging Face (MoonshotAI) |
| Kimi-K3.1-Pro-NVFP4 | 2,8T total / 104B activos | 1M | no disponible en la informacion | Hugging Face (nvidia) |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | referenciado en la model card |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | no disponible | referenciado en la model card |

La comparativa se limita a los modelos mencionados en la model card. En rendimiento, esta variante supera al modelo base en GPQA-Diamond (+8,75%) y SimpleQA-100 (+3,0 puntos), empata en AIME 24+25 y queda ligeramente por debajo en MMLU-Pro-100 (-1,0 punto). Frente a deepseek-v4-1-flash-unc, lidera en Unsaturated-279 (+8,2%), JBB-Behaviors (+10,67%) y AIME 24+25 (+2,8 puntos). Frente a qwen-3-8-2-4t-a95b, lidera en Unsaturated-279 (+21,9%). No se dispone de datos de parametros, contexto ni licencia de los modelos rivales.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar informacion falsa. En SimpleQA-100 obtiene un 49,3%, lo que indica una tasa de error significativa en preguntas factuales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. El proceso de abliteration puede alterar el comportamiento del modelo de formas no previstas.
- Limitaciones de contexto o idioma: la longitud de contexto es de 1M de tokens, pero no se especifican los idiomas soportados ni su calidad relativa. Los benchmarks reportados son en ingles.
- Restricciones de licencia: la licencia `lysios-community-model-license-v1.0` es una licencia "other" personalizada, no una licencia de codigo abierto estandar (como Apache 2.0 o MIT). Es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial. La model card enlaza a `LICENSE` y `Notice.txt` de NVIDIA, lo que anade posibles restricciones heredadas del modelo base.
- Caveats para produccion: el modelo elimina los mecanismos de rechazo, lo que puede generar contenido inapropiado, peligroso o ilegal. No debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales. El requisito de hardware (cluster multi-GPU de gran escala) y el tamano del repositorio (1,56 TB) hacen inviable su uso en entornos con recursos limitados. La model card reporta 0 errores en sus auditorias, pero no se dispone de evaluacion independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 21 de diciembre de 2026, lo que indica que es un lanzamiento muy reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Merzar/Kimi-K3.1-Pro-OBLITERATED
- Modelo base (MoonshotAI): https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base cuantizado (NVIDIA): https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release Record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- NVIDIA Notice: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (socio de computo y hosting): https://venice.ai/
- API de Venice: https://api.venice.ai/api/v1
