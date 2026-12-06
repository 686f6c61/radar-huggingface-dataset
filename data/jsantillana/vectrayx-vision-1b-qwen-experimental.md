# jsantillana/vectrayx-vision-1b-qwen-experimental

## Resumen

VectraYX-Vision-1B Qwen Experimental es una variante de investigación del modelo multimodal VectraYX-Vision-1B, publicada por el desarrollador independiente jsantillana. El experimento sustituye la torre de visión nativa SigLIP por el codificador visual de Qwen2-VL-2B-Instruct, manteniendo el backbone lingüístico VectraYX-1B congelado. El objetivo declarado es comprobar si una torre de visión mayor y con resolución dinámica mejora el anclaje visual sobre imágenes técnicas densas (volcados hexadecimales, desensamblado, capturas de paquetes) frente al codificador nativo, sin perder la capacidad de exportación directa a GGUF.

El modelo tiene 1.108.961.280 parámetros totales y se distribuye en formato GGUF con dos ficheros: el decodificador (`model.gguf`, 2,22 GB en F16) y el proyector multimodal (`mmproj.gguf`, aproximadamente 1,3 GB en F16). Solo se ha entrenado el proyector, una MLP de dos capas de unos 29 millones de parámetros; tanto la torre de visión como el backbone de lenguaje permanecen congelados. El backbone corresponde al checkpoint de fase 3 (SFT de uso de herramientas) y nunca recibió entrenamiento de visión-instrucción.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de sustitución de codificador visual en un pipeline multimodal exportable a llama.cpp; por otro, el propio autor reconoce que el resultado es "relevancia temática sin anclaje visual preciso". Se trata, por tanto, de un artefacto de reproducibilidad, no de un modelo listo para producción. La licencia es Apache 2.0 y los idiomas declarados son español e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: decodificador VectraYX-1B + torre de visión Qwen2-VL-2B + proyector MLP |
| Parámetros totales | 1.108.961.280 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (ficheros publicados); exportable a GGUF, otras cuantizaciones no publicadas |
| Idiomas soportados | español, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf` F16 2,22 GB; `mmproj.gguf` F16 ~1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas. El decodificador es el backbone VectraYX-1B, un transformer de lenguaje congelado en su checkpoint de fase 3 (SFT de uso de herramientas). La torre de visión es el codificador de Qwen2-VL-2B-Instruct, también congelado con sus pesos originales. Entre ambos se sitúa un proyector entrenado de dos capas: `Linear(5120,5120) → GELU → Linear(5120,2048)`. El `PatchMerger` de Qwen2-VL agrupa los parches antes de la fusión (`ln_q` → `view(-1, 5120)`) en tokens de 5120 dimensiones; el proyector sustituye la MLP nativa de Qwen (5120→1536) por una de 5120→2048 para que la salida caiga en el espacio de embeddings de VectraYX-1B y mantenga compatibilidad de formas con los slots `mm.0`/`mm.2` de mmproj en llama.cpp.

El entrenamiento se limitó al proyector durante 1496 pasos, reanudando desde un checkpoint validado en el paso 400. El dataset empleado fue `jsantillana/vectrayx-vision-dataset`, con 12.028 pares de captura de pantalla real y preguntas-respuestas en español, en los dominios de ingeniería inversa y SOC/forense. No se aplicó RLHF ni DPO. El backbone nunca vio un paso de entrenamiento de visión-instrucción (fases 4b/4c del modelo nativo), lo que explica la brecha de calidad respecto a la versión principal. La resolución de imagen debe fijarse en 180 tokens (`--image-min-tokens 180 --image-max-tokens 180`) para coincidir con la distribución de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en español e inglés.
- Descripción y razonamiento sobre imágenes de tipo captura de pantalla, con orientación temática a ciberseguridad.
- Razonamiento de triaje en dominios SOC, forense y análisis de tráfico de red, con estructura de checklist plausible.
- Uso de herramientas heredado del backbone (fase 3 de SFT), aunque no verificado en combinación con visión.
- Comprensión de preguntas técnicas sobre firmas digitales, capturas de paquetes y artefactos de ingeniería inversa.
- Exportación directa a llama.cpp mediante `llama-mtmd-cli` con mmproj.
- No dispone de modo de razonamiento explícito con etiquetas think, ni de capacidades de audio o vídeo.

## Casos de uso

- Reproducción de experimentos de sustitución de codificador visual: sirve como referencia para investigadores que quieran probar torres de visión alternativas sobre un backbone congelado y medir la degradación resultante.
- Evaluación de pipelines GGUF multimodales: permite validar la integración de `mmproj` con llama.cpp y comprobar el comportamiento de los slots `mm.0`/`mm.2` con un proyector no nativo.
- Docencia sobre alineación de proyectores: el repo documenta paso a paso el entrenamiento de solo 29M de parámetros y los fallos típicos (bucles de repetición, degeneración con decodificación greedy).
- Análisis exploratorio de capturas de pantalla en español: con las advertencias del autor, puede generar listas de comprobación temáticas sobre imágenes de interfaz, aunque sin anclaje visual fiable.
- Investigación en seguridad ofensiva/defensiva: como banco de pruebas para medir hasta qué punto un modelo pequeño sin visión-instrucción puede razonar sobre artefactos técnicos.
- Referencia negativa en artículos técnicos: ilustra por qué el entrenamiento de solo el proyector no basta para tareas de grounding visual denso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones de visión como MMMU o DocVQA) y describe cualitativamente el resultado como "relevancia temática sin anclaje visual preciso".

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 3,5 GB sumando decodificador (2,22 GB) y mmproj (~1,3 GB), más overhead de contexto y runtime.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras, con margen amplio.
- GPU de数据中心 no necesarias; una A100 o H100 solo tendría sentido para servir muchas instancias en paralelo.
- Despliegue recomendado: llama.cpp con `llama-mtmd-cli`, fijando resolución a 180 tokens y `--repeat-penalty 1.3`.
- Ollama no es utilizable actualmente: su runtime multimodal no permite restringir el número de tokens de imagen para el tipo de proyector `qwen2vl`, lo que provoca bucles de repetición.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Estado |
|---|---|---|---|---|---|
| VectraYX-Vision-1B Qwen Experimental | 1,109B | no disponible | Qwen2-VL-2B congelada + proyector entrenado | Apache 2.0 | Experimental, solo proyector entrenado |
| VectraYX-Vision-1B (nativo) | no disponible | no disponible | SigLIP nativa, cuatro fases de entrenamiento | Apache 2.0 | Release principal con soporte Ollama |
| Qwen2-VL-2B-Instruct | ~2B | no disponible | Nativa, resolución dinámica | Apache 2.0 | Modelo base de referencia |
| VectraYX-1B (solo texto) | ~1,1B | no disponible | No | Apache 2.0 | Backbone de lenguaje |

## Limitaciones y advertencias

- El backbone nunca recibió entrenamiento de visión-instrucción; solo se alineó el proyector, lo que limita severamente el anclaje visual.
- El autor reconoce explícitamente "relevancia temática sin anclaje visual preciso": las respuestas suenan plausibles pero no aciertan en campos concretos (por ejemplo, huellas de certificado u OID de algoritmo asimétrico).
- Decodificación greedy (`--temp 0`) entra en bucles de repetición de forma fiable; es obligatorio usar `--repeat-penalty 1.3` o similar.
- Es imprescindible fijar la resolución de imagen a 180 tokens; cualquier otro valor degrada la salida.
- Ollama no es compatible actualmente con este modelo por limitaciones de su runtime multimodal.
- Riesgo elevado de alucinación en dominios técnicos: genera listas de comprobación verosímiles pero incorrectas.
- Idiomas limitados a español e inglés; no se documenta cobertura de otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks desaconsejan su uso en producción.
- No es el release principal: para uso real debe emplearse `jsantillana/vectrayx-vision-1b`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsantillana/vectrayx-vision-1b-qwen-experimental
- Release principal: https://huggingface.co/jsantillana/vectrayx-vision-1b
- Backbone de lenguaje: https://huggingface.co/jsantillana/vectrayx-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/jsantillana/vectrayx-vision-dataset
- Codificador visual original: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
