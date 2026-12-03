# Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw

## Resumen

Inkling-2-Small-EXL3-2.55bpw es una cuantizacion EXL3 del modelo thinkingmachines/Inkling-2-Small, publicada por Mia's AI Lab. El modelo base es un Mixture-of-Experts (MoE) de 48 capas con 384 expertos enrutados por capa y top-8 en el enrutamiento, sin expertos compartidos, con arquitectura `Inkling2ForConditionalGeneration` y capacidad multimodal image-text-to-text. Esta version cuantiza unicamente los expertos enrutados a una media de 2,55 bits por peso con el codebook mcg, dejando el resto de componentes (atencion, router, normas, embedding, cabeza de salida, torre de vision y cabeza MTP) en BF16/FP32 sin modificar.

El checkpoint ocupa 205,3 GB (191,2 GiB) repartidos en 72 shards mas un fichero `mtp.safetensors`, sumando 222.602 tensores. Los pesos totales declarados en safetensors son 100.877.561.856 parametros. La cuantizacion esta pensada para despliegue en hardware con memoria limitada, con mencion explicita a DGX Spark en las etiquetas, y emplea el runtime exllamav3 (fork v1.4.2 con codebook mcg) para la inferencia.

La relevancia de esta ficha reside en que documenta una compresion agresiva (2,55 bpw) de un MoE grande manteniendo una fidelidad medida frente al modelo original: KL de 0,0086 nats por token en texto generado por el modelo y 97,1% de acuerdo top-1, con un incremento de perplejidad de solo el 0,25%. Es una opcion practica para quien necesite ejecutar el modelo base en entornos con VRAM/RAM restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Inkling2ForConditionalGeneration`), 48 capas, 384 expertos enrutados por capa, top-8, sin expertos compartidos |
| Parametros totales | 100.877.561.856 (segun safetensors) |
| Parametros activos | no disponible (top-8 de 384 expertos por capa, sin cifra oficial de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en expertos enrutados (2/3/4 bits por proyeccion segun capa, media 2,549 bpw, codebook mcg, output scales); resto en BF16/FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 para expertos; BF16/FP32 para el resto) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 48 capas con 384 expertos enrutados por capa y enrutamiento top-8, sin expertos compartidos. Incluye una torre de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) empaquetada aparte en `mtp.safetensors`. Esta version cuantizada conserva byte a byte la atencion, el router, las normas, el embedding, la cabeza de salida, la torre de vision y la cabeza MTP del release upstream; solo los expertos enrutados (55.296 proyecciones gate/up/down en las 48 capas) se cuantizan a EXL3.

El proceso de cuantizacion se realizo con un fork de exllamav3 (v1.4.2 con codebook mcg) dirigido capa por capa por la implementacion de referencia de Inkling-2 en transformers 5.24.1. Los expertos upstream en NVFP4 (capas 0-39) y MXFP8 (capas 40-47) se dequantizaron exactamente a fp32 antes de la conversion. La calibracion uso un conjunto propio en ingles orientado a codigo y tool calling: 418 filas de hasta 4.096 tokens, 792.970 tokens en total, con el chat template de Inkling a `reasoning_effort="max"`. La asignacion de bits por capa (3/3/3 en capas 0, 30-35, 40, 41; 2/2/4 en 1-3, 5, 11, 17, 23, 29, 36-39, 42; 2/2/3 en el resto) se eligio mediante pruebas de bloque y swaps de tier de una sola capa, medidas en KL sobre texto reservado. Cada fichero de pesos fuente se verifico contra el SHA-256 LFS upstream antes de la conversion.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento con modo thinking (`reasoning_effort="max"` en el chat template), incluyendo razonamiento matematico y algoritmico.
- Generacion de codigo, incluyendo codigo de repositorio y workflows de programacion.
- Tool calling / function calling (formato Hermes en la calibracion).
- Capacidades multimodales image-text-to-text mediante la torre de vision conservada en BF16.
- Capacidad de prediccion multi-token (cabeza MTP incluida).
- Soporte de agentes y razonamiento multi-paso (implicito en tool calling y thinking).
- Multilingue: solo ingles declarado.
- Inferencia optimizada con el runtime exllamav3.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con thinking y tool calling, adecuado para integrar en backends de soporte que requieran consultar APIs externas mediante function calling.
- Generacion de codigo en produccion: la calibracion esta ponderada hacia codigo de repositorio (252.409 tokens) y tool calling, por lo que es apropiado para autocompletado, refactorizacion y generacion de parches en pipelines de CI/CD.
- Agentes con herramientas: el formato Hermes de function calling y el soporte de razonamiento multi-paso permiten construir agentes que encadenen llamadas a herramientas con contexto de conversacion.
- Razonamiento matematico asistido: el modo thinking y la calibracion en math reasoning (65.536 tokens) lo hacen util para resolucion de problemas paso a paso y verificacion de calculos.
- Analisis de imagenes con texto: al conservar la torre de vision, puede emplearse en tareas image-text-to-text como descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Despliegue en hardware de memoria limitada: la cuantizacion a 2,55 bpw y la mencion a DGX Spark lo orientan a estaciones de trabajo y nodos con VRAM moderada donde el modelo base en BF16 no cabria.
- Evaluacion de fidelidad de cuantizaciones: util como referencia para investigadores que comparen tecnicas de cuantizacion EXL3 sobre MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo base stock (expertos NVFP4/MXFP8 dequantizados exactamente), medidas sobre 42 filas reservadas y 160.109 tokens:

| Categoria | KL (texto del modelo) | Top-1 (texto del modelo) | KL (todos los tokens) |
|---|---|---|---|
| Matematicas (thinking) | 0,0040 | 98,3% | 0,0054 |
| Codigo (thinking) | 0,0039 [0,0033; 0,0047] | 98,1% | 0,0100 |
| Tool calls | 0,0032 [0,0024; 0,0040] | 99,0% | 0,0229 |
| Chat (todo) | 0,0111 [0,0099; 0,0124] | 96,4% | 0,0240 |
| **Global** | **0,0086** [0,0072; 0,0099] | **97,1%** | **0,0188** |

Perplejidad del texto de evaluacion: 2,9305 (fuente) frente a 2,9378 (esta cuantizacion), un incremento del 0,25%. En las 179 posiciones de chat donde termina un mensaje del modelo, se registraron 12 flips de stop y 2 flips confiados.

Comparativa con otras builds EXL3 del mismo modelo, sobre la misma referencia:

| Build | bpw expertos | KL global (texto modelo) | KL codigo | KL chat | Top-1 | Flips de stop confiados (de 179) |
|---|---|---|---|---|---|---|
| **Esta cuantizacion** | **2,55** | **0,0086** | **0,0039** | **0,0111** | **97,1%** | **2** |
| kortexa-ai 2.59bpw | 2,59 | 0,0098 | 0,0059 | 0,0125 | 96,8% | 9 |
| Evanguo12 2.55bpw-2Spark | 2,55 | 0,0198 | 0,0076 | 0,0275 | 95,5% | 8 |

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 205,3 GB (191,2 GiB) en disco; para inferencia se necesita memoria suficiente para cargar los pesos EXL3 mas el resto en BF16/FP32, por lo que se requiere un nodo con al menos ~200 GB de memoria agregada.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100, H100) o nodos tipo DGX Spark, mencionados explicitamente en las etiquetas del modelo.
- No cabe en una GPU consumer individual (RTX 4090 con 24 GB) por el tamano total del checkpoint; requeriria offloading o configuraciones multi-dispositivo no documentadas.
- Opciones de despliegue: runtime exllamav3 (fork con codebook mcg, v1.4.2) es el soportado por el formato EXL3. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | bpw / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-2.55bpw (esta) | 100.877.561.856 | no disponible | 2,55 bpw EXL3 (expertos) | apache-2.0 | KL global 0,0086; 2 flips de stop confiados |
| kortexa-ai Inkling-2-Small-EXL3-2.59bpw | mismo base | no disponible | 2,59 bpw EXL3 | no disponible | KL global 0,0098; 9 flips confiados |
| Evanguo12 Inkling-2-Small-EXL3-2.55bpw-2Spark | mismo base | no disponible | 2,55 bpw EXL3 | no disponible | KL global 0,0198; 8 flips confiados |
| thinkingmachines/Inkling-2-Small (base) | mismo base | no disponible | NVFP4/MXFP8 + BF16 | no disponible | Referencia de fidelidad |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion introduce error medible: KL global de 0,0086 nats/token y 97,1% de acuerdo top-1, con mayor degradacion en chat (KL 0,0111) que en codigo o tool calls.
- Se detectaron 12 flips de stop en 179 posiciones de fin de mensaje, 2 de ellos confiados, lo que puede afectar a la deteccion de fin de turno en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de factualidad.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base upstream (no indicada en la informacion disponible).
- Requiere el runtime exllamav3 con codebook mcg; no hay soporte documentado en otros motores de inferencia.
- El checkpoint es muy grande (205,3 GB) y no cabe en GPUs consumer individuales.
- La longitud de contexto no esta documentada en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Fork de exllamav3: https://github.com/turboderp-org/exllamav3
