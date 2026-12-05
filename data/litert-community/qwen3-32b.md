# litert-community/Qwen3-32B

## Resumen

Qwen3-32B LiteRT-LM es una conversión del modelo denso Qwen3-32B de Alibaba Qwen al formato LiteRT-LM, empaquetada por la comunidad litert-community para su ejecución sobre el backend GPU de LiteRT-LM. El modelo original cuenta con 32.800 millones de parámetros, 64 capas, 64 cabezas de consulta y 8 cabezas clave-valor, y una ventana de contexto nativa de 32.768 tokens. Esta versión se distribuye en dos artefactos cuantizados, uno int4 y otro int8, pensados para inferencia local acelerada por GPU mediante WebGPU.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 32.000 millones de parámetros en hardware de consumo de gama alta (Apple Silicon) con velocidades de decodificación cercanas a los 16 tokens por segundo en la variante int4, manteniendo una fidelidad de siguiente token comparable a la conversión 4-bit de la comunidad MLX. Es, por tanto, una opción práctica para desarrolladores que quieran desplegar Qwen3-32B en estaciones de trabajo sin depender de clústeres de GPU de centro de datos.

Ambos artefactos se exportaron con litert-torch 0.10.0 y se cuantizaron con ai-edge-quantizer 0.10.1, y están empaquetados para LiteRT-LM 0.19.1. La licencia del modelo base es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 64 capas, 64 cabezas de consulta y 8 cabezas clave-valor |
| Parametros totales | 32.800 millones (32,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; los artefactos LiteRT-LM se empaquetan con KV de 4.096 tokens por defecto |
| Tipos de cuantizacion | int4 blockwise de 32 por capa lineal (escalas por bloque con busqueda de clip), int8 por canal; lm_head y tabla de tokens en int8 por canal |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen3 soporta multilingue, pero esta conversion declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, con seccion TFLiteWeights externa); no incluye safetensors ni GGUF |
| Tamano de los artefactos | int4: 19,6 GB; int8: 32,9 GB |
| Backend | GPU (WebGPU) en LiteRT-LM 0.19.1 y 0.19.2 |
| Contexto de KV por defecto | 4.096 tokens (prefill por defecto de 1.024 tokens) |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso de 64 capas con 64 cabezas de atencion de consulta y 8 cabezas clave-valor (GQA), disenado por Alibaba Qwen. Incorpora un modo de razonamiento (thinking) que el modelo activa antes de responder salvo que se desactive mediante la plantilla de chat, que expone el parametro `enable_thinking` y un canal `thought`. Los detalles de composicion del dataset de entrenamiento, numero de tokens y fases de RLHF/DPO no se detallan en la informacion disponible de esta conversion; se remite a la model card original de Qwen/Qwen3-32B.

La conversion a LiteRT-LM se realizo desde el checkpoint bf16 (revision `9216db57`) mediante `export_hf` de litert-torch con composites GPU, generando una firma de prefill y otra de decode cuyas longitudes fija LiteRT-LM en tiempo de carga. La innovacion tecnica mas destacable de esta ficha es el proceso de cuantizacion int4: los pesos de las capas lineales del decodificador se cuantizan en bloques de 32, y para cada bloque se prueban 11 escalas candidatas (max|w|/7 multiplicado por 1,0, 0,95, ..., 0,5), conservando la de menor error cuadratico; la escala se reajusta tres veces por minimos cuadrados y se almacena en fp16. Con escalas min-max simples el artefacto no superaba la comprobacion de precision en GPU. Ademas, los pesos de las operaciones fully connected y de embedding se externalizaron a una seccion TFLiteWeights al final del archivo, manteniendo las escalas de bloque fp16 dentro del grafo.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable o desactivable mediante `enable_thinking`.
- Razonamiento matematico y resolucion de problemas aritmeticos (verificado en la model card con la consulta "What is 17 + 25?").
- Generacion de codigo y tareas de programacion propias de un modelo de 32B.
- Soporte de conversacion multi-turno mediante plantilla de chat con token de parada `<|im_end|>`.
- Muestreo configurado por defecto con top-k 20, top-p 0.95 y temperatura 0.6.
- Capacidades multilingues heredadas del modelo base Qwen3 (aunque esta conversion declara solo ingles).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta conversion.

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo: un desarrollador puede ejecutar el artefacto int4 (19,6 GB) en un Apple M4 Max con 128 GB y obtener respuestas razonadas a unos 15,88 tokens/s de decodificacion, suficiente para sesiones interactivas de analisis tecnico.
- Generacion de codigo en entornos sin conexion: al ejecutarse sobre LiteRT-LM con backend GPU local, permite autocompletar y explicar codigo sin enviar datos a la nube, util en entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones de chat multi-turno: la plantilla de chat con token de parada y el canal `thought` permiten construir interfaces que separan el razonamiento interno de la respuesta final.
- Evaluacion comparativa de tecnicas de cuantizacion: los dos artefactos (int4 e int8) permiten medir el impacto de la precision en la fidelidad de siguiente token y en el throughput sobre el mismo hardware.
- Educacion e investigacion en inferencia eficiente: sirve como banco de pruebas para estudiar decodificacion especulativa, cuantizacion blockwise y externalizacion de pesos en LiteRT.
- Despliegue en portatiles de gama alta para tareas de resumen y analisis de documentos: con 4.096 tokens de KV por defecto, cubre documentos de extension moderada sin reconfiguracion.
- Integracion en pipelines de evaluacion de modelos: la velocidad de prefill (159,58 tokens/s en int4) permite procesar prompts largos de forma aceptable en pruebas automatizadas.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento en hardware concreto, no de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | int4 (19,6 GB) | int8 (32,9 GB) |
|---|---|---|
| Hardware | Apple M4 Max, 128 GB, macOS 27.0, WebGPU | Apple M4 Max, 128 GB, macOS 27.0, WebGPU |
| Prefill (1.024 tokens) | 159,58 tokens/s | 157,80 tokens/s |
| Decodificacion (256 tokens) | 15,88 tokens/s | 13,23 tokens/s |
| Fecha de medida | 2026-11-14 | 2026-11-15 |
| Fidelidad de siguiente token | 4.571 de 5.100 posiciones iguales al original (frente a 4.548 de la conversion 4-bit de MLX) | Comprobacion de precision superada (sin cifra detallada) |

Nota: la model card indica que la velocidad sigue en ajuste y que las cifras sustituyen a mediciones anteriores (int8: 13,42 tokens/s antes de externalizar pesos; 11,86 tokens/s en la medicion inicial).

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto int4 ocupa 19,6 GB y el int8 32,9 GB; se recomienda al menos 24 GB de memoria unificada o VRAM para el int4 y 40 GB para el int8, con margen para el KV cache y activaciones.
- GPU recomendadas: Apple Silicon de gama alta (M4 Max con 128 GB es el hardware de referencia). No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con memoria unificada suficiente; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: LiteRT-LM 0.19.1 y 0.19.2 desde PyPI, con backend GPU (WebGPU). No se soporta vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 15,88 tokens/s de decodificacion y 159,58 tokens/s de prefill en int4 sobre M4 Max; 13,23 y 157,80 tokens/s respectivamente en int8.
- Advertencia: en el backend CPU de LiteRT-LM el artefacto int8 mostraba deriva en la eleccion de tokens respecto al modelo original; se recomienda usar GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B LiteRT-LM (esta ficha) | 32,8B denso | 32.768 nativo; KV 4.096 por defecto | `.litertlm` int4/int8 | Apache 2.0 | Hugging Face, litert-community |
| Qwen/Qwen3-32B (original) | 32,8B denso | 32.768 | safetensors bf16 | Apache 2.0 | Hugging Face, Qwen |
| Conversion 4-bit de MLX (comunidad) | 32,8B denso | 32.768 | MLX 4-bit | Apache 2.0 | Hugging Face, comunidad MLX |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de otros fabricantes. El dato diferencial es la fidelidad de siguiente token: 4.571/5.100 posiciones en int4 LiteRT-LM frente a 4.548/5.100 en MLX 4-bit.

## Limitaciones y advertencias

- La model card declara solo el idioma ingles; el multilingue del modelo base no esta verificado en esta conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 32B; no se documentan mitigaciones especificas.
- El contexto efectivo por defecto es de 4.096 tokens de KV (prefill de 1.024), muy inferior a los 32.768 nativos del modelo base; ampliarlo requiere reconfiguracion en LiteRT-LM.
- El backend CPU no es fiable: el int8 mostraba deriva de tokens y el int4 no se probo en CPU. El uso previsto es GPU.
- Solo hay mediciones de rendimiento en Apple M4 Max con WebGPU; no hay datos para GPUs NVIDIA o AMD.
- El paso de busqueda de clip para el int4 no tiene script publico, lo que dificulta reproducir la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y atribucion; no hay restricciones adicionales documentadas.
- El repositorio tiene un numero muy bajo de descargas (226) y cero likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- El tamano de 19,6 GB (int4) y 32,9 GB (int8) limita el despliegue a equipos con memoria unificada o VRAM abundante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Repositorio de conversion (int8): https://github.com/john-rocky/hf-to-litertlm/tree/main/qwen3_32b_work
- Herramienta de externalizacion de pesos: https://github.com/john-rocky/hf-to-litertlm/tree/2c2de3a5f35c831b015fd7fc18da130903b6e3b4/tools/externalize
