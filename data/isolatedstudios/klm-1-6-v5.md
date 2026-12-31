# isolatedstudios/KLM-1.6-V5

## Resumen

KLM-1.6-V5 es un modelo de lenguaje de 99 millones de parametros (98.975.308 segun los metadatos del Hub) desarrollado por isolatedstudios, derivado mediante cuantizacion y ajuste posterior de MinimaLabs/KLM-1.6-Chat. Su propuesta es un modelo de razonamiento y uso de herramientas disenado para inferencia en el borde (edge AI): cabe en unos 76 MB de RAM en CPU con cuantizacion Q4 y ofrece una ventana de contexto de 32K tokens.

Su rasgo diferencial es el soporte nativo de `web_search` en el motor de inferencia en C puro del autor, con integracion Via WinHTTP/libcurl sobre Wikipedia y DuckDuckGo Lite (con opcional SearXNG y modo offline). Segun la model card, esto eleva la precision en Grounded QA held-out (N=50) del 8,0 % sin busqueda al 100,0 % con busqueda activada, una mejora de 92 puntos porcentuales que define el caso de uso principal del modelo.

La version V5 anade un ajuste con DPO anti-bucle, validacion estricta de nombres de herramienta emitidos contra el registro activo, un limite de 2 reintentos y compactacion automatica de contexto al superar el 75 %. Se distribuye bajo licencia Apache-2.0 en formato GGUF, con pesos en Q4, Q8_0 y BF16, y se ejecuta sin Python ni CUDA Toolkit instalado mediante el motor propio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de MinimaLabs/KLM-1.6-Chat; la model card no detalla la arquitectura interna) |
| Parametros totales | 98.975.308 (metadatos del Hub; la model card lo redondea a 99M) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | Q4 (72,4 MB), Q8_0 (110,8 MB), BF16 (198,8 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Detalles adicionales del despliegue segun la model card:

| Fichero | Tamano | RAM CPU (ctx=4096) | VRAM GPU (`-cuda`) | Velocidad (CPU 6 nucleos) |
|---|---|---|---|---|
| klm-1.6-v5-Q4.gguf | 72,4 MB | 75,6 MB (80,5 MB max con busqueda) | 86,9 MB | 121-169,5 tk/s |
| klm-1.6-v5-Q8_0.gguf | 110,8 MB | 112,0 MB | 123,5 MB | 100,8 tk/s |
| klm-1.6-v5-BF16.gguf | 198,8 MB | 191,5 MB | 207,4 MB | 82,5 tk/s |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. Lo que si se describe es el conjunto de entrenamiento y ajuste posterior, compuesto por 17 datasets: TinyNX/GroundInstruct, aimar00/OpenFrontier-10K, interstellarninja/hermes_reasoning_tool_use, AmanPriyanshu/tool-reasoning-sft-TOOLS-toolace-sft-tool-use-agent-data-cleaned-rectified, HuggingFaceTB/smol-smoltalk, nvidia/Llama-Nemotron-Post-Training-Dataset, nvidia/OpenCodeReasoning, nvidia/SWE-Zero-openhands-trajectories, hkust-nlp/CodeIO-PyEdu-Reasoning, openai/gsm8k, HuggingFaceTB/smoltalk2, AnishJoshi/nl2bash-custom, HuggingFaceH4/ultrachat_200k, HuggingFaceTB/smoltalk, argilla/ifeval-like-data, meta-math/MetaMathQA y NousResearch/hermes-function-calling-v1. El numero total de tokens de entrenamiento no se indica.

Las innovaciones tecnicas destacadas por el autor se situan sobre todo en el motor de inferencia (`klm_v5`, en C11 con backend CUDA opcional) y en el bucle de razonamiento, no en la red neuronal en si: busqueda web nativa via WinHTTP o libcurl con Wikipedia y DuckDuckGo Lite como respaldo sin API key, soporte de SearXNG mediante `--search-url` y modo `--offline`; ajuste DPO anti-bucle; validacion de los nombres de `<tool_call>` emitidos contra las herramientas registradas activamente (la model card reporta 0/5 secuestros de herramientas entre integradas y personalizadas, frente a 3/5 en V4); pistas de error de JavaScript sensibles al contexto con QuickJS; limite duro de 2 reintentos, terminacion de listas desbocadas y compactacion automatica de contexto al superar el 75 %. El autor reporta una perplejidad de 5,0508, un 7,99 % inferior a la de V3.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 32K tokens.
- Uso de herramientas (tool calling / function calling): la model card muestra integracion con datos de Hermes function calling y con un registro de herramientas activas validado en tiempo de generacion.
- Llamadas a herramientas en paralelo (etiqueta `parallel-tools`).
- Agentes y razonamiento en varios pasos: el autor reporta 5/6 en problemas algorodmicos de JavaScript no vistos, con 0 listas desbocadas, y 4/5 en aritmetica de fechas de calendario.
- Ejecucion de JavaScript dentro del motor via QuickJS, con pistas de error sensibles al contexto.
- Busqueda web nativa (`web_search`) integrada en el motor: Wikipedia y DuckDuckGo Lite sin API key, SearXNG opcional y modo offline.
- Cumplimiento de formato bajo herramientas activas: la model card reporta 5/5 en su evaluacion interna de cumplimiento de formato.
- Generacion de codigo acotada: la model card menciona la etiqueta `custom_code` y el uso de datasets de codigo (OpenCodeReasoning, SWE-Zero, CodeIO-PyEdu-Reasoning, nl2bash-custom), pero los resultados medidos en esos dominios son bajos (14 % en CodeIO-PyEdu-Reasoning).
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Modo "thinking": no se menciona explicitamente en la informacion disponible.
- Vision y audio: no soportados segun la informacion disponible.

## Casos de uso

- Asistente con respuestas basadas en datos verificables en entornos sin API de pago: el modelo puede invocar su `web_search` nativo contra Wikipedia y DuckDuckGo Lite sin clave, lo que segun la model card lleva la precision en Grounded QA del 8,0 % al 100,0 %. Aplicable en asistentes internos que exigen citar fuentes.
- Agente de automatizacion en el borde: al caber en 75,6 MB de RAM en CPU y 86,9 MB de VRAM, puede desplegarse en Raspberry Pi, mini-PC o portatiles antiguos para tareas de enrutamiento de intenciones y llamada a herramientas registradas.
- Ejecucion de calculos o transformaciones ligeras mediante QuickJS: el motor ejecuta JavaScript y devuelve pistas de error contextuales, util para agentes que transforman JSON, fechas o cadenas sin depender de un runtime externo.
- Despliegue en navegador o WebGPU: el proyecto publica un espacio de playground en el navegador y el peso Q4 de 72,4 MB es compatible con descarga en cliente para demos y prototipos.
- Pipeline de clasificacion y formateo con instrucciones estrictas: en IFEval obtiene 39,3 % en estricto y 42,0 % en laxo (N=150), suficiente para tareas de reescritura y normalizacion de texto con formato fijo, no para instrucciones complejas.
- Evaluacion de referencia de motores de inferencia en C puro y CUDA: los tres ficheros GGUF (Q4, Q8_0, BF16) y las mediciones publicadas de velocidad permiten usar el modelo como carga de trabajo reproducible para comparar backends.
- Prototipado de agentes con herramientas en paralelo: la validacion de nombres de herramienta y el limite de reintentos facilitan probar bucles de tool calling controlados en entornos de investigacion sin coste de API.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index. Ninguno de los resultados esta marcado como verificado (`verified: false`).

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Grounded QA (val_ground, N=50) | TinyNX/GroundInstruct | Accuracy (+web_search) | 100,0 |
| Grounded QA (val_ground, N=50) | TinyNX/GroundInstruct | Accuracy (No-Search) | 8,0 |
| GSM8K (N=200) | openai/gsm8k | Accuracy (No-Tools, temp=0.7) | 15,0 |
| GSM8K (N=200) | openai/gsm8k | Accuracy (+Tools, temp=0.7) | 13,0 |
| CodeIO-PyEdu-Reasoning (held-out N=50) | hkust-nlp/CodeIO-PyEdu-Reasoning | Accuracy (Greedy) | 14,0 |
| IFEval (N=150) | google/IFEval | Prompt Strict (temp=0.7) | 39,3 |
| IFEval (N=150) | google/IFEval | Prompt Loose (temp=0.7) | 42,0 |
| MMLU (0-shot N=200) | cais/mmlu | Accuracy | 25,5 |

Metricas adicionales reportadas en el texto de la model card, sin tamano de muestra completo:

| Metrica | Valor |
|---|---|
| Perplejidad | 5,0508 (-7,99 % frente a V3) |
| JavaScript algorodmico no visto | 5/6 resueltos, 0 listas desbocadas |
| Aritmetica de fechas de calendario | 4/5 |
| Cumplimiento de formato con herramientas activas | 5/5 |
| GSM8K +Tools Diag 6 | 30,0 % (3x frente a V4) |
| Secuestro de nombres de herramienta | 0/5 (frente a 3/5 en V4) |

## Requisitos de hardware

- VRAM en GPU: 86,9 MB con Q4, 123,5 MB con Q8_0 y 207,4 MB con BF16, segun la model card.
- RAM en CPU (ctx=4096): 75,6 MB con Q4 (80,5 MB maximo con QuickJS y busqueda activos), 112,0 MB con Q8_0 y 191,5 MB con BF16.
- GPU recomendadas: no se especifican modelos concretos. Con menos de 250 MB de VRAM cabe en cualquier GPU CUDA disponible, incluidas tarjetas de gama baja. El backend GPU del proyecto usa `-cuda` y no requiere instalar el CUDA Toolkit.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU CUDA del mercado; el caso de uso principal es CPU, donde el modelo funciona sin GPU.
- Opciones de despliegue: motor propio en C11 con backend CUDA opcional disponible en la rama V5 de github.com/xisolatedev/KLM-1.6; el proyecto indica que utiliza un formato GGUF propio, por lo que conviene consultar el repositorio antes de asumir compatibilidad con llama.cpp (la model card menciona el soporte de llama.cpp en una seccion que aparece truncada en la informacion disponible). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: con CPU de 6 nucleos, 121-169,5 tk/s en Q4, 100,8 tk/s en Q8_0 y 82,5 tk/s en BF16. No se publican mediciones de latencia por peticion ni throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos verificables de benchmarks de modelos comparables en la informacion proporcionada. La model card referencia como alternativas dentro de la misma familia KLM-1.6-V3 y KLM-1.6-V4, ambos de isolatedstudios, y el modelo base de cuantizacion MinimaLabs/KLM-1.6-Chat. Comparativa disponible unicamente con los datos declarados en la model card:

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| KLM-1.6-V5 | 98.975.308 | 32K | Apache-2.0 | PPL 5,0508; Grounded QA 100 % con busqueda; MMLU 25,5 % | Hugging Face, GGUF Q4/Q8_0/BF16 |
| KLM-1.6-V4 | No disponible | No disponible | No disponible | 3/5 secuestros de herramienta; GSM8K +Tools Diag 6 inferior (V5 reporta 3x) | Hugging Face |
| KLM-1.6-V3 | No disponible | No disponible | No disponible | PPL un 7,99 % superior a V5 | Hugging Face |

No se han encontrado en la informacion disponible comparaciones con modelos externos de tamano similar (por ejemplo, otras familias de decenas de millones de parametros).

## Limitaciones y advertencias

- Idioma: solo ingles declarado. No hay evidencia de calidad en castellano u otros idiomas.
- Razonamiento aritmetico y de sentido comun muy debiles: MMLU 0-shot del 25,5 % (N=200) y GSM8K del 15,0 % sin herramientas y del 13,0 % con herramientas. En este modelo, activar herramientas no mejora GSM8K.
- Generacion de codigo limitada: 14 % de acierto en CodeIO-PyEdu-Reasoning held-out (N=50, greedy).
- Advertencia critica de evaluacion: el 100 % en Grounded QA con `web_search` contrasta con el 8,0 % sin busqueda. La practicamente totalidad de la utilidad en respuestas factuales depende de la busqueda web externa; sin ella el modelo no esta capacitado para responder con precision.
- Cumplimiento de instrucciones moderado: IFEval 39,3 % estricto y 42,0 % laxo (N=150); no es adecuado para instrucciones complejas o multicriterio.
- Los benchmarks son evaluaciones pequeñas (N entre 50 y 200) declaradas por el autor y marcadas como no verificadas (`verified: false`). Deben tratarse como orientativas y no como comparables con cifras de terceros.
- Riesgo de alucinacion en preguntas factuales sin busqueda activa, dado el 8,0 % de precisión en ese regimen.
- Riesgo de bucles en la generacion: la propia model card indica que las versiones previas tenian ese problema y que V5 lo mitiga con DPO anti-bucle, limite de reintentos y terminacion de listas desbocadas; no hay datos publicados sobre tasas de bucles en produccion mas alla de las pruebas internas.
- Dependencia del motor propietario: las capacidades diferenciales (web_search, guard de herramientas, QuickJS) residen en el motor `klm_v5` en C, y el repositorio es el punto unico de despliegue documentado. El estado de compatibilidad con llama.cpp no queda claro en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el repositorio del motor en GitHub, ya que solo la model card del modelo declara Apache-2.0 y la licencia del codigo de inferencia no se indica en la informacion proporcionada.
- Datos de entrenamiento de terceros: el modelo se ajusta sobre 17 datasets publicos con licencias diversas; el autor no documenta una auditoria de suscripciones de licencia ni de sesgos heredados.
- Sin datos sobre sesgos demograficos, toxicidad, seguridad o mitigaciones de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Version anterior V3: https://huggingface.co/isolatedstudios/KLM-1.6-V3
- Version anterior V4: https://huggingface.co/isolatedstudios/KLM-1.6-V4
- Playground en navegador (WebGPU): https://huggingface.co/spaces/isolatedstudios/KLM-1.6-WebGPU
- Motor de inferencia (rama V5 en GitHub): https://github.com/xisolatedev/KLM-1.6/tree/V5
- Guia para construir herramientas personalizadas: https://github.com/xisolatedev/KLM-1.6/blob/V5/tests/README.md
