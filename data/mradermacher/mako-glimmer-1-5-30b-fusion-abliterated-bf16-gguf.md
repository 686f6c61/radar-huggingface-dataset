# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF es una coleccion de cuantizaciones GGUF estaticas publicadas por mradermacher el 20 de diciembre de 2026 a partir del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16. El modelo base es un transformer de tipo "muse-glimmer" de aproximadamente 27.850 millones de parametros, orientado a generacion de codigo, depuracion y tool calling, y marcado por su autor como experimental.

La variante "Abliterated" indica que el modelo base ha sido sometido a un proceso de abliteracion, es decir, la supresion de direcciones de activacion asociadas a rechazos, lo que produce un modelo con menos mecanismos de negativa. El sufijo "Fusion" apunta a una combinacion de modelos o adaptadores, y la etiqueta mmproj incluida en el repositorio sugiere soporte multimodal, aunque la model card no detalla la naturaleza de esa capacidad.

El interes practico de este repositorio es la disponibilidad de cuantizaciones GGUF en un rango amplio (de Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB, mas f16 y un suplemento multimodal), lo que permite ejecutar un modelo de casi 28B parametros en GPU de consumo con llama.cpp u Ollama, algo relevante para quienes evalúan modelos de codigo de gran tamano en hardware limitado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo muse-glimmer; el detalle interno de capas y atencion no esta disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos multimodales mmproj-Q8_0 y mmproj-f16; quants con imatrix en el repositorio i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors BF16 en el repositorio base SharkQuant) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Los metadatos etiquetan el modelo como "muse-glimmer", sugieren un transformer autorregresivo de aproximadamente 27.850 millones de parametros y no indican que se trate de un modelo MoE, por lo que se asume un transformer denso. El repositorio incluye archivos mmproj, lo que indica la presencia de un proyector multimodal asociado, aunque no se especifica el codificador visual ni las capacidades concretas.

Los datasets listados en los metadatos son cuatro conjuntos centrados en codigo y depuracion: DSFFGFG456/fable-5-coding-and-debugging-traces, Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, greghavens/kimi-k3-coding-and-debugging-traces y greghavens/glm-5.2-coding-and-debugging-traces. Esto confirma un enfoque en generacion de codigo, razonamiento competitivo y debugging. No se indica el numero total de tokens empleados, la composicion del preentrenamiento ni si hubo RLHF, DPO o cualquier otra fase de alineamiento posterior. La etiqueta "abliterated" implica que se han eliminado o atenuado direcciones de rechazo en la representacion interna del modelo, y "Fusion" sugiere una mezcla de pesos o adaptadores, pero el procedimiento concreto no esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto conversational en ingles, con formato de chat.
- Generacion y depuracion de codigo, segun los datasets de entrenamiento (trazas de coding y debugging).
- Tool calling y function calling, declarados como etiqueta en los metadatos.
- Razonamiento multi-paso orientado a tareas de programacion, aunque sin evaluacion publicada en la informacion disponible.
- Capacidad multimodal indicada por los archivos mmproj (proyector visual), sin detalle del tipo de entrada o rendimiento.
- Modo "abliterated": el modelo base presenta una reduccion de mecanismos de rechazo, lo que puede afectar a la respuesta ante peticiones sensibles.
- Soporte de conversaciones multi-turno, segun la etiqueta "conversational".
- No se declaran capacidades de audio ni de otros modos distintos de texto y, presumiblemente, imagen.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y corregir codigo en entornos de desarrollo integrados locales con llama.cpp u Ollama, aprovechando quants Q4_K_M o Q5_K_M de 17 a 20 GB que caben en GPU de consumo con 24 GB de VRAM.
- Depuracion automatizada en pipelines: integrado como componente de un agente que lee trazas de error, propone parches y valida con tool calling; la orientacion a datasets de debugging lo hace adecuado para analisis de fallos de tests.
- Agente de herramientas en servidores internos: el soporte declarado de tool calling permite conectar el modelo a funciones locales (lectura de archivos, ejecucion de comandos controlada, consultas a APIs) sin salir de la infraestructura.
- Generacion de codigo en entornos con requisitos de privacidad: al correr en local con cuantizaciones GGUF y licencia Apache 2.0, puede usarse en contextos donde no se permite enviar codigo a servicios en la nube.
- Evaluacion de variantes "abliterated" para investigacion de seguridad: las cuantizaciones permiten reproducir y comparar el comportamiento del modelo respecto a su version base en pruebas de sesgo, rechazo y alucinacion.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo se puede desplegar con Ollama o llama-server y usar como backend conversacional experimental para validar flujos de agente.
- Investigacion sobre tecnicas de cuantizacion: el repositorio ofrece once tipos de quant estaticos y variantes con imatrix, util para comparar perdida de calidad segun cuantizacion en un modelo de ~28B, usando las figuras de perplejidad referenciadas (grafica de ikawrakow y analisis de Artefact2).
- Analisis de codigo con entrada de imagen (si el proyector multimodal cubre capturas de pantalla o diagramas): el mmproj permite adjuntar imagenes, aunque la calidad de esta capacidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de otras evaluaciones, y solo aporta referencias externas sobre calidad relativa de cuantizaciones (grafica de perplejidad de ikawrakow y analisis de Artefact2).

## Requisitos de hardware

- VRAM estimada para inferencia, considerando pesos mas overhead de contexto KV:
  - Q2_K (10,8 GB): en torno a 12-14 GB de VRAM con contexto moderado; cabe en GPUs de 16 GB.
  - Q3_K_M (13,8 GB) y Q3_K_L (14,8 GB): aproximadamente 15-18 GB; viables en GPUs de 16-24 GB con contexto corto.
  - IQ4_XS (15,4 GB), Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB): en torno a 18-21 GB; ajustan en GPUs de 24 GB.
  - Q5_K_M (19,9 GB) y Q6_K (23,0 GB): cerca de 22-26 GB; requieren 24 GB (con contexto limitado) o mas.
  - Q8_0 (29,7 GB) y f16 (repo de 197,5 GB en total): requieren 32 GB o mas, o bien descarga en CPU con mucha RAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_M; A6000/ L40S (48 GB) o A100/H100 (80 GB) para Q8_0, f16 y contextos largos o despliegue concurrente.
- Cabe en consumer GPU: si, en tarjetas de 24 GB con quants Q4_K_M o inferiores; en tarjetas de 16 GB con Q3_K_M o Q2_K y contexto reducido. Por debajo de 16 GB, solo cuantizaciones muy bajas o descarga parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los metadatos indican "endpoints_compatible". Para el modelo sin cuantizar en BF16, vLLM o TGI con GPUs de mayor memoria. El repositorio i1-GGUF ofrece quants con imatrix.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este modelo, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos listados son alternativas plausibles de tamano e intervalo de cuantizacion, pero no se dispone de evaluaciones directas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated (este) | ~27,85B | no disponible | Apache 2.0 | GGUF en Hugging Face (mradermacher) y BF16 base en SharkQuant | no disponible |
| Alternativas de ~27-32B en GGUF de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas directamente comparables identificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no hay garantia de estabilidad en produccion ni evaluaciones formales.
- "Abliterated" implica que los mecanismos de rechazo han sido atenuados: el modelo puede responder con menor filtrado ante peticiones sensibles, lo que exige moderacion externa en despliegues de cara al usuario.
- Riesgo de alucinacion no medido: no hay benchmarks publicados de fidelidad, codigo o herramientas.
- Solo ingles declarado; el rendimiento en castellano no esta evaluado y es probable que sea inferior.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- El soporte multimodal (mmproj) no esta documentado en detalle; la calidad y el tipo de entradas admitidas no se especifican.
- La licencia Apache 2.0 permite uso comercial, pero el entrenamiento sobre datasets derivados de terceros y la abliteracion deben evaluarse juridicamente segun el caso de uso.
- Repositorio de gran tamano (197,5 GB en total); conviene descargar solo el quant necesario.
- No se documentan sesgos concretos; los sesgos del modelo base no son conocidos a partir de la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF
- Repositorio base en BF16: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16
- Quants con imatrix: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF citada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset: DSFFGFG456/fable-5-coding-and-debugging-traces (referenciado en metadatos)
- Dataset: Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill (referenciado en metadatos)
- Dataset: greghavens/kimi-k3-coding-and-debugging-traces (referenciado en metadatos)
- Dataset: greghavens/glm-5.2-coding-and-debugging-traces (referenciado en metadatos)
