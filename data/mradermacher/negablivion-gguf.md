# mradermacher/Negablivion-GGUF

## Resumen

Negablivion-GGUF es el repositorio de cuantizaciones GGUF del modelo Black-Ink-Guild/Negablivion, publicado por mradermacher el 1 de febrero de 2025. Se trata de un modelo de 70.553.706.560 parametros (aproximadamente 70,6 mil millones) generado mediante mergekit, es decir, un merge de modelos previos, y orientado a uso conversacional en ingles.

El problema que resuelve es practico: el modelo original en precision completa no cabe en hardware de consumo, por lo que este repositorio ofrece 11 variantes GGUF cuantizadas desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB, en dos partes), permitiendo ejecutar un modelo de ~70B en GPUs de 24-48 GB mediante llama.cpp u Ollama con cuantizaciones de 4 bits.

Es relevante para desarrolladores porque demuestra el ecosistema tipico de cuantizacion de la comunidad (mradermacher), con variantes estaticas y una coleccion separada de cuantizaciones imatrix/weighted (i1). La informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base es muy limitada: la model card solo indica que es un merge y que esta etiquetado como conversacional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de la libreria transformers y mergekit; detalles no disponibles) |
| Parametros totales | 70.553.706.560 (~70,6B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (mas variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

La model card indica que el modelo base Black-Ink-Guild/Negablivion se construyo con mergekit, por lo que es un merge de modelos existentes y no un entrenamiento desde cero. No se especifican los modelos de origen, la arquitectura exacta, el numero de capas ni la dimension de atencion, aunque el conteo de parametros (70.553.706.560, ~70,6B) corresponde a la clase de modelos de ~70B con arquitectura transformer tipo Llama.

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. Las cuantizaciones de este repositorio son estaticas (el autor indica `quantize_version: 2` y `output_tensor_quantised: 1`, conversion a formato HF), realizadas con la libreria llama.cpp; el autor publica ademas cuantizaciones con imatrix en https://huggingface.co/mradermacher/Negablivion-i1-GGUF. No se reporta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles, orientada a tareas conversacionales segun el tag `conversational`.
- No se documentan capacidades de codigo, matematicas, vision ni audio en la informacion disponible.
- Soporte de tool calling / function calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con infraestructura de inferencia tipo Hugging Face Endpoints.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Generacion conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando la cuantizacion Q4_K_M (42,6 GB) en una unica GPU de 48 GB o en dos de 24 GB, para chatbots locales.
- Prototipado de pipelines con modelos de ~70B sin acceso a la nube: las variantes Q2_K (26,5 GB) y Q3_K_S (31,0 GB) permiten cargar el modelo en una RTX 3090/4090 de 24 GB con offload parcial a CPU o en una GPU de 32-48 GB, facilitando pruebas de conceptos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion para medir el impacto de la precision en perplejidad y calidad de respuesta, util para estudios de trade-off memoria/calidad.
- Integracion en plataformas con API compatible con OpenAI: por el tag `endpoints_compatible`, puede servirse mediante vLLM, llama.cpp server u Ollama y exponerse en aplicaciones que consumen endpoints estandar.
- Fine-tuning o experimentos de merge: al estar basado en mergekit, sirve como referencia para evaluar merges en ingles y como punto de partida para otros merges o ajustes posteriores.
- Despliegue en entornos con memoria muy restringida: la Q2_K (26,5 GB) es la opcion minima para entornos donde no se puede superar ese limite de memoria, a costa de menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del repositorio incluyen valores de MMLU, HumanEval, GSM8K ni otros baremos, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~26,5 GB (Q2_K) hasta ~75,1 GB (Q8_0), pasando por ~42,6 GB (Q4_K_M, recomendada por el autor como "fast, recommended") y ~50,0 GB (Q5_K_M).
- GPU recomendadas: A100 80 GB o H100 para Q8_0; A100 40 GB para Q6_K (58,0 GB) con offload o Q5_K_M; RTX 6000 Ada (48 GB) para Q4_K_M; dos RTX 4090 con NVLink/PCIe para Q4_K_M y Q5.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU (dos RTX 4090 de 24 GB) para Q4_K_S/Q4_K_M; en una sola RTX 4090 no cabe sin offload a CPU o cuantizacion Q2_K con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, TGI (para el modelo base), vLLM (para el modelo base en precision completa o AWQ), y servidores compatibles con la API OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica los modelos de origen del merge ni incluye benchmarks que permitan comparar el rendimiento con alternativas como Llama-3-70B, Qwen2-72B o Mistral Large.

## Limitaciones y advertencias

- Modelo de merge: al no existir documentacion sobre los componentes fusionados, el comportamiento en dominios concretos es impredecible y no esta estandarizado.
- Idioma: solo se declara ingles; no hay garantia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de seguridad, por lo que el riesgo debe asumirse como no cuantificado.
- Licencia: no disponible; no se puede confirmar la permisividad para uso comercial. Es imprescindible verificar la licencia del modelo base antes de desplegarlo en produccion.
- Cuantizaciones de baja precision: las variantes Q2_K y Q3_K (especialmente Q3_K_M, marcada como "lower quality" por el autor) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita su uso en tareas de contexto largo.
- Sin benchmarks: no hay evidencia publicada de rendimiento que respalde afirmaciones de calidad.
- Tamanos de descarga muy grandes: el repositorio completo ocupa 481,3 GB; los archivos Q6_K y Q8_0 estan partidos en dos ficheros que deben concatenarse antes de usarse.
- El modelo base carece de pipeline y de documentacion tecnica detallada, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Negablivion-GGUF
- Modelo base: https://huggingface.co/Black-Ink-Guild/Negablivion
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Negablivion-i1-GGUF
- Pagina de resumen de mradermacher para este modelo: https://hf.tst.eu/model#Negablivion-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- _nethype GmbH (empresa del autor): https://www.nethype.de/
