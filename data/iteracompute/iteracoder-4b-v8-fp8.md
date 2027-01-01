# IteraCompute/IteraCoder-4B-v8-FP8

## Resumen
IteraCoder-4B-v8-FP8 es la variante cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-4B-v8, publicado por IteraCompute. Se trata de un modelo multimodal de tipo imagen-texto a texto derivado de Qwen/Qwen3.5-4B y ajustado específicamente para generación de código y uso de herramientas (tool calling), con soporte de modo de razonamiento (etiquetas think) y arquitectura Qwen3.5 con componente de visión y Multi-Token Prediction (MTP) mantenidos en BF16.

El modelo resuelve un problema práctico: ofrecer un codificador de 4B parámetros capaz de seguir instrucciones de programación y llamadas a herramientas con un presupuesto de razonamiento reducido. Según la documentación del autor, el ajuste mediante SFT + ORPO + KL-RLVR eleva HumanEval+ del 53,66 % al 86,00 % y reduce la longitud media del razonamiento un 79 %, lo que disminuye la latencia en despliegues reales.

La versión FP8 ocupa 5,36 GiB, un 38,2 % menos que BF16, con una SQNR media de pesos de 31,55 dB. Está pensada para servirse con vLLM o SGLang en GPU con soporte de FP8 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con componente de vision y MTP (Multi-Token Prediction) |
| Parametros totales | 4.659.865.088 (4B, metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con bloques de 128x128 (pesos cuantizados; vision y MTP en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y hereda su arquitectura densa de transformer decoder-only con capacidad multimodal (pipeline image-text-to-text), componente de visión y cabezas MTP para decodificación especulativa. Sobre esa base, IteraCompute aplicó un pipeline de ajuste en tres fases documentado como SFT + ORPO + KL-RLVR, orientado a código y uso de herramientas.

El ajuste introduce un comportamiento de razonamiento adaptativo: el modelo aprende a cerrar la etiqueta think con mayor fiabilidad (98,8 % frente al 62,8 % de la base en HumanEval+) y a acortar el razonamiento cuando el presupuesto de tokens es limitado. La cuantización FP8 es de tipo blockwise 128x128, con cuantización de pesos únicamente, preservando visión y MTP en BF16 según el autor. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros.

## Capacidades
- Generación de código en múltiples lenguajes orientada a benchmarks como HumanEval+.
- Razonamiento con modo think adaptativo, con cierre fiable de la etiqueta y presupuesto de tokens reducible.
- Tool calling y function calling con soporte para llamadas simples, múltiples, paralelas y detección de irrelevancia (BFCL v3).
- Uso de agentes y razonamiento multi-paso mediante llamadas encadenadas a herramientas.
- Procesamiento de imagen y texto (image-text-to-text) gracias al componente de visión del modelo base.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de conversaciones multi-turno de tipo chatbot.
- Compatibilidad con endpoints y despliegue en vLLM y SGLang.

## Casos de uso
- Asistente de programación integrado en IDE: el modelo completa funciones y explica código con un razonamiento acortado (459 tokens de media frente a 2.186 de la base), lo que reduce la latencia percibida por el desarrollador.
- Generación de código en pipelines de CI/CD: admite tool calling y puede invocarse para generar parches o tests a partir de descripciones e issues, con resultados verificados en HumanEval+ (86,00 %).
- Agentes de automatización con herramientas: el 99,9 % de cierre de etiqueta think y el 87,50 % en BFCL v3 lo hacen adecuado para agentes que deben elegir y encadenar funciones de forma fiable.
- Atención al cliente técnica con visión: al aceptar imagen y texto, puede interpretar capturas de pantalla o diagramas de error junto con la consulta del usuario y proponer soluciones o llamadas a herramientas internas.
- Análisis de documentación técnica con imágenes: extracción de información de diagramas de arquitectura o capturas combinada con generación de fragmentos de código.
- Prototipado rápido en GPU de gama media: su tamaño FP8 (5,36 GiB) permite desplegarlo en una única GPU de 24 GB para pruebas internas de agentes de código.
- Evaluación y benchmarking reproducible: el autor publica scripts de evaluación (EvalPlus, BFCL) que permiten validar el modelo en entornos propios antes de producción.

## Benchmarks y rendimiento
Los resultados publicados corresponden al checkpoint padre en BF16, evaluados con decodificación greedy, `max_new_tokens=4096`, en NVIDIA A100-SXM4-80GB con vLLM y modo think activado por defecto. No se han publicado resultados específicos de la variante FP8.

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v8 | Delta | Think medio (base → candidato) | Cierre think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66 % | 86,00 % | +32,34 pp | 2185,8 → 459,3 tokens (-79,0 %) | 62,8 % → 98,8 % |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45 % | 87,50 % | +1,05 pp | 160,0 → 118,8 tokens (-25,8 %) | 99,8 % → 99,9 % |

Desglose de BFCL v3 por categoría: simple 89,8 %, multiple 91,5 %, parallel 86,5 %, parallel_multiple 83,0 %, irrelevance 85,0 %. No se han publicado otros benchmarks como MMLU o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia FP8: en torno a 5,36 GiB de pesos más overhead de contexto y buffers de activación; con `--gpu-memory-utilization 0.90` el despliegue en vLLM cabe en GPU de 8 GB en configuraciones cortas y de 16-24 GB con contextos amplios.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada para benchmarks), H100 y GPUs con soporte nativo FP8 (serie Hopper/Ada/Blackwell). También puede ejecutarse en GPUs sin FP8 nativo mediante kernels de emulación o convirtiendo a BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y, con contextos reducidos, en GPU de 8-12 GB.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-4B-v8-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang, y transformación a GGUF no documentada en esta ficha.
- Latencia y throughput: no disponibles de forma específica; el autor reporta reducción de tokens de razonamiento (79 % en HumanEval+, 25,8 % en BFCL), lo que se traduce en menor latencia, sin cifras absolutas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / Tool-use | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v8-FP8 | 4B | No disponible | 86,00 % HumanEval+ (padre BF16); 87,50 % BFCL v3 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 53,66 % HumanEval+; 86,45 % BFCL v3 | Se hereda (no especificada aquí) | Hugging Face |
| IteraCoder-4B-v4 | 4B | No disponible | "100 % tight-budget tool-use", cifras no detalladas | No disponible | Hugging Face |
| IteraCoder-9B-v3 | 9B | No disponible | "100 % tight-budget tool-use", GGUF 5,43 GiB | No disponible | Hugging Face |

No se han identificado otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks corresponden al checkpoint padre en BF16; la variante FP8 no tiene evaluación publicada propia, aunque el autor reporta 31,55 dB de SQNR media en pesos.
- La cuantización FP8 solo afecta a pesos; visión y MTP permanecen en BF16, por lo que el ahorro de memoria no es uniforme.
- No se han publicado datos sobre idiomas soportados; no se garantiza un rendimiento multilingüe equilibrado.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas fuera del dominio de código y tool calling.
- El comportamiento de razonamiento adaptativo puede omitir pasos intermedios si el presupuesto de tokens es muy reducido; el modo think es activado por defecto y su desactivación no está documentada aquí.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3.5-4B.
- No hay información sobre sesgos conocidos ni datos de seguridad publicados por el autor.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha; no existe validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v8-FP8
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-v8
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación API: https://iteracompute.com/docs.html
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio del pipeline de ajuste: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills MCP y herramientas de agente: https://github.com/IteraCompute/agent-skills-mcp
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Subprocesadores: https://platform.iteracompute.com/subprocessors/
