# mradermacher/MagSoup-v1-12B-GGUF

## Resumen
MagSoup-v1-12B-GGUF es el repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base grimjim/MagSoup-v1-12B, un modelo de lenguaje de 12.247.782.400 parámetros resultante de un merge con mergekit. El propósito de este repositorio es ofrecer versiones comprimidas del modelo para su ejecución eficiente en entornos con recursos limitados mediante llama.cpp o motores compatibles con GGUF. El empaquetado incluye once variantes de cuantizacion desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), con especial indicacion de Q4_K_M y Q4_K_S como opciones recomendadas en ficha de cuantizacion por relación calidad/velocidad. No se ha publicado informacion sobre el pipeline original, la licencia, la longitud de contexto o la arquitectura interna del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de merge; no se especifica transformer vs otra) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (estaticos) |

## Arquitectura y entrenamiento
El modelo base grimjim/MagSoup-v1-12B fue creado mediante mergekit (etiquetas `mergekit`, `merge`, `base_model`), lo que implica una composicion de pesos por mezcla de autores, no un entrenamiento desde cero convencional. No se han facilitado detalles sobre la topologia interna (transformer denso, MoE o hibrido), el dataset de mezcla, el numero de tokens vistos durante el merge ni si hubo fases de RLHF o DPO. La unica innovacion documentada en este repositorio es la cuantizacion estatica e imatrix-ready del modelo base, con un tensor de quantizacion (`output_tensor_quantised: 1`, `quantize_version: 2`) y una variante adicional con weighted/imatrix quants referenciada en otro repositorio (mradermacher/MagSoup-v1-12B-i1-GGUF).

## Capacidades
- Generacion de texto en ingles (idioma declarado: en).
- Compatible con la libreria `transformers` en su version sin cuantizar y con GGUF en la version cuantizada.
- Endpoints compatible con la API de Hugging Face (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo y matematicas: no verificadas en la informacion disponible; la ficha no documenta evaluaciones de estas tareas.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion suministrada.

## Casos de uso
- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (7,2 GB) y Q4_K_M (7,6 GB) permiten cargar el modelo en GPUs de 8-10 GB de VRAM y ejecutar inferencia en llama.cpp sin conexion a servidores externos.
- Prototipado de aplicaciones en texto en ingles: al estar disponible en formato GGUF con `endpoints_compatible`, se puede exponer mediante llama.cpp server o Ollama para integrar generacion de texto en pipelines de prueba end-to-end en ingles.
- Documentacion tecnica y resumen de textos: un modelo de ~12B con ventana de contexto no documentada puede usarse para resumir y reescribir documentos en ingles, validando primero el limite real de contexto del modelo base.
- Clasificacion y etiquetado con prompts: tareas de clasificacion en zero-shot/few-shot en ingles, desplegadas sobre llama.cpp, donde la latencia de un modelo de 12B cuantizado a 4 bits es competitiva para cargas batch.
- Entrenamiento de harneses de evaluacion locales: el repo proporciona varias cuantizaciones para medir degradacion de perplejidad segun el nivel de cuantizacion (el grafico enlazado por ikawrakow y las notas de Artefact2 sirven de referencia metodologica).
- Despliegue en entornos sin acceso a internet: modelos GGUF autocontenidos que se pueden distribuir en USB o imagenes Docker para entornos air-gapped, siempre que la licencia (no disponible) lo permita.
- Experimentos de investigacion sobre fusion de modelos: al ser un merge cuantizado, sirve para reproducir y comparar el efecto de distintas cuantizaciones sobre un mismo modelo fusionado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una referencia grafica externa sobre calidad relativa de cuantizaciones (no un benchmark del modelo en si) y un enlace a consideraciones de Artefact2 sobre precision. No se dispone de MMLU, HumanEval, GSM8K ni otros resultados oficiales.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,9 GB; Q4_K_S ~7,2 GB; Q4_K_M ~7,6 GB; Q5_K_S ~8,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB; Q8_0 ~13,1 GB. Añadir ~10-20 % por KV cache segun longitud de contexto real del modelo base (no documentada).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_S/Q4_K_M con margen; RTX 4070/4080/4090 para Q5_K_M y Q6_K; A10G/A100/H100 sobran para cualquier cuantizacion y permiten mayor contexto concurrente.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB con precaucion, y de forma comoda con Q4_K_S/Q4_K_M en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (nativo), llama.cpp server, Ollama (importando el GGUF), llama-cpp-python, y cualquier runtime que acepte GGUF (koboldcpp, text-generation-webui). Para la version sin cuantizar (repositorio base grimjim/MagSoup-v1-12B), transformers y vLLM/TGI si es compatible con la arquitectura subyacente (no confirmado).
- Latencia y throughput: no disponibles en la informacion suministrada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| MagSoup-v1-12B-GGUF (este repo) | 12,25 B | no disponible | no disponible | GGUF estatico, 11 cuantizaciones, 159 descargas, solo ingles |
| grimjim/MagSoup-v1-12B (modelo base) | 12,25 B | no disponible | no disponible | Pesos sin cuantizar, base de este repo |
| mradermacher/MagSoup-v1-12B-i1-GGUF | 12,25 B | no disponible | no disponible | Variante con weighted/imatrix quants, referencia citada en la model card |
| Otros modelos GGUF de ~12B en ingles | 12-13 B | no disponible | distinta segun autor | No se dispone de datos verificados para comparar en este mismo espacio |

No se dispone de datos de benchmark ni de licencia que permitan una comparacion cuantitativa fiable con alternativas como modelos densos de ~12B tipo Mistral/SOLAR/Llama, por lo que la comparativa se limita a las versiones del propio MagSoup citadas en el repositorio.

## Limitaciones y advertencias
- Licencia no disponible: antes de cualquier uso comercial o redifusion es obligatorio consultar la licencia del modelo base (grimjim/MagSoup-v1-12B), que no se ha incluido en esta ficha.
- Solo ingles: la etiqueta de idioma es `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede asumir una ventana larga; debe verificarse en el modelo base antes de disenar flujos con historico extenso.
- Modelo fusionado (mergekit): los merges pueden heredar sesgos, alucinaciones y artefactos de los modelos componentes, no verificados en esta ficha.
- Fuente de cuantizacion estatica (no imatrix): para cargas de produccion conviene evaluar tambien la variante -i1-GGUF con weighted/imatrix quants, que el propio autor referencia como de mayor calidad a igual tamano.
- Riesgo de alucinacion: no se han publicado evaluaciones que acoten este riesgo; las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan calidad adicionalmente, como advierte el autor ("lower quality" en Q3_K_M).
- Uso en produccion: el repositorio tiene 159 descargas y 2 likes; no existe evidencia publica de validacion en produccion.
- Pipeline no disponible: no se ha declarado la tarea del pipeline `transformers`, lo que dificulta la carga automatica sin configurar manualmente el modelo.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/MagSoup-v1-12B-GGUF
- Modelo base: https://huggingface.co/grimjim/MagSoup-v1-12B
- Variante imatrix / weighted quants: https://huggingface.co/mradermacher/MagSoup-v1-12B-i1-GGUF
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#MagSoup-v1-12B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad relativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes / FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora del cuantizador (nethype GmbH): https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
