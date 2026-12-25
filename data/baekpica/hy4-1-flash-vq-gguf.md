# Baekpica/Hy4.1-flash-VQ-GGUF

## Resumen

Hy4.1-flash VQ GGUF es una conversión a cuantización vectorial (VQ) del modelo multimodal Tencent Hy4.1-flash, publicada por el usuario Baekpica. Se trata de un modelo MoE (mixture of experts) de aproximadamente 220.260 millones de parámetros totales según los metadatos de la model card del autor, orientado a tareas image-text-to-text con una ventana de contexto de 1.048.576 tokens. La conversión emplea dos esquemas de codificación vectorial denominados rVQ y hVQ, ambos con 5 bytes por cada 8 pesos (en torno a 5 bits por peso), con el objetivo de hacer viable la inferencia en una NVIDIA DGX Spark de 128 GB manteniendo una historia completa de 1M de tokens.

La relevancia de esta publicación es metodológica: demuestra cómo llevar la cuantización vectorial hasta ~5 bits por peso sin que los libros de códigos excedan la memoria compartida de un bloque CUDA (99 KiB), un límite crítico para la velocidad de decodificación en hardware de memoria acotada. Incluye además el componente de visión, el projector, el drafter DFly2.1 y cuatro memorias n-gram Engram en SSD.

El estado de la conversión es parcial: la model card indica que los pesos se están subiendo y que no existen todavía kernels en ds4-dfm-rs para estos payloads, por lo que el modelo no es servible en el momento de la publicación. No es cargable en llama.cpp, vLLM, SGLang ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base tencent/Hy4.1-flash); pesos de expertos en cuantización vectorial rVQ y hVQ |
| Parametros totales | ~220,26B (modelo base, 132 shards, 1.968 tensores); 6.627.615.309 parámetros en metadatos del Hub para este repo |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | rVQ (5,010 bits/peso) y hVQ (5,125 bits/peso); 5 bytes por 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF (carpetas rVQ/, hVQ/, common/ y common/engram/) |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4.1-flash es un MoE multimodal con torre de visión y projector, acompañado de un drafter DFly2.1 para decodificación especulativa y cuatro memorias n-gram Engram residentes en SSD. Esta conversión preserva todos esos componentes además del tokenizador, la plantilla de chat y los ficheros de procesador originales. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La innovación técnica reside en los dos esquemas de cuantización de los expertos enrutados. rVQ utiliza un código residual de 8 dimensiones en cuatro etapas con índices de 12, 10, 10 y 8 bits, stored como un registro de 40 bits por cada 8 pesos; sus cuatro libros de códigos son enteros int8 en una única unidad aritmética que garantiza que ninguna suma salga del rango ±127, y la reconstrucción aplica una ganancia F16 por fila. hVQ emplea un bloque de 4 pesos con un índice de magnitud de 12 bits, 4 bits de signo y un índice residual de 4 bits; los libros usan E4M3FN (magnitudes no negativas en C de forma [4096, 4] y residuo con signo R de forma [16, 4]) y ganancias F16 cada 128 pesos. Ambos se ajustan con realimentación de error a partir de las estadísticas de entrada de cada experto (idea tipo GPTQ aplicada a códigos vectoriales), lo que, según la medición piloto del autor, reduce a la mitad el error de salida del experto frente a elegir el codeword más cercano. Los libros de códigos ocupan 51.200 bytes (rVQ) y 16.448 bytes (hVQ) por proyección, por debajo del límite de memoria compartida de un bloque CUDA GB10.

## Capacidades

- Generación de texto conversacional y multimodal image-text-to-text (torre de visión y projector incluidos).
- Contexto de 1.048.576 tokens, adecuado para historiales largos sostenidos en una sola máquina.
- Decodificación especulativa mediante el drafter DFly2.1 incluido en el paquete.
- Memorias n-gram Engram en SSD (cuatro ficheros de filas BF16), pensadas para complementar la ventana de contexto.
- Razonamiento multi-turno (etiqueta `conversational` en el Hub).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos con imágenes intercaladas: el contexto de 1M tokens permite ingerir manuales, informes o expedientes completos junto a sus figuras sin troceado, algo útil en entornos de auditoría o análisis documental.
- Despliegue en hardware de memoria acotada (DGX Spark, 128 GB): la codificación a ~5 bits por peso está dimensionada para que el modelo completo y una historia de 1M tokens quepan en una sola máquina, habilitando prototipos de inferencia local de gran escala.
- Investigación en cuantización vectorial: los dos formatos (rVQ con libros enteros y hVQ con separación de signos) sirven como referencia reproducible para estudiar el compromiso entre tasa de compresión, tamaño de libro de códigos y error de salida de los expertos.
- Evaluación de decodificación especulativa: al conservar el drafter DFly2.1, el paquete permite medir el impacto de la cuantización de expertos en la tasa de aceptación del drafter y en el throughput efectivo.
- Recuperación aumentada con memoria n-gram en SSD: los cuatro Engram permiten experimentar con memoria externa persistente para tareas de recuperación de contexto largo sin ampliar la VRAM.
- Bancos de pruebas de kernels CUDA personalizados: dado que el formato exige kernels propios (no compatibles con llama.cpp, vLLM, SGLang ni Transformers), es un caso de uso directo para desarrollo y validación de kernels en ds4-dfm-rs sobre GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los únicos datos numéricos aportados son mediciones piloto del error de salida de expertos en la capa 6 (16 expertos, tokens de 26 documentos retenidos), expresadas como error cuadrático respecto a la energía de salida; el valor citado en la información disponible es 0,002 como ejemplo de escala (0,2 % de la energía de salida), pero la tabla comparativa completa entre rVQ y hVQ aparece truncada en la model card.

| Metrica | rVQ | hVQ |
|---|---|---|
| Bits por peso | 5,010 | 5,125 |
| Libros de codigos por proyeccion | 51.200 bytes | 16.448 bytes |
| Tamano total de expertos enrutados | 86,73 GiB | 88,89 GiB |
| Bytes de expertos leidos por token decodificado | 2,91 GB | 2,98 GB |
| Error de salida (piloto, capa 6) | no disponible (tabla truncada) | no disponible (tabla truncada) |
| Throughput en DGX Spark | no medido | no medido |

## Requisitos de hardware

- VRAM/memoria estimada: el conjunto de expertos enrutados ocupa 86,73 GiB (rVQ) o 88,89 GiB (hVQ); el repo completo suma 283,2 GB, aunque ese tamaño incluye ambas variantes y los ficheros comunes.
- Hardware objetivo declarado: NVIDIA DGX Spark de 128 GB (SoC GB10), diseñado para alojar el modelo y una historia completa de 1M tokens.
- GPU recomendadas: DGX Spark / GB10 es el único objetivo soportado en la información disponible; no hay datos de compatibilidad con A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No hay información que lo confirme; los kernels existentes no soportan estos formatos.
- Opciones de despliegue: únicamente ds4-dfm-rs (https://github.com/Baekpica/ds4-dfm-rs). No es cargable en llama.cpp, vLLM, SGLang ni Transformers.
- Latencia y throughput: no medidos. Como referencia, la versión anterior Hy4-flash-Mixed-Quant-GGUF decodificaba a unos 21 tokens/s en DGX Spark; se espera que los nuevos formatos reduzcan los bytes leídos por token, pero no hay medición publicada.
- Estado de despliegue: no servible todavía; los kernels para rVQ y hVQ no existen en el momento de la publicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Baekpica/Hy4.1-flash-VQ-GGUF (este) | ~220,26B (base) | 1M | GGUF con rVQ/hVQ (~5 bits/peso) | tencent-hy-license | Conversión en curso; no servible |
| tencent/Hy4.1-flash | ~220,26B | 1M | Pesos originales (BF16, 132 shards) | tencent-hy-license | Modelo base publicado |
| Baekpica/Hy4-flash-Mixed-Quant-GGUF | no disponible | no disponible | GGUF con cuantización mixta | no disponible | Distribución anterior (~21 tok/s en DGX Spark) |
| Conversiones VQ previas del mismo motor (12/13/13+8 bits) | no disponible | no disponible | GGUF VQ a 1,5-2,6 bits/peso | no disponible | Publicadas previamente |

## Limitaciones y advertencias

- Estado incompleto: la model card advierte explícitamente de que la conversión está en curso; los pesos se publicaron después de la tarjeta y las partes figuran como "converting" o "building".
- No servible: no existen kernels para rVQ ni hVQ en ds4-dfm-rs; no hay throughput medido en DGX Spark.
- Incompatibilidad con runtimes estándar: no carga en llama.cpp, vLLM, SGLang ni Transformers.
- Mediciones provisionales: los números marcados como piloto provienen de una medición local por capas (capa 6, 16 expertos) y serán sustituidos por resultados de modelo completo; el ejemplo citado de 0,002 corresponde a una medición piloto, no a una evaluación global de calidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; no hay evaluación de seguridad ni de sesgos del modelo base.
- Idiomas: no disponibles; no consta la lista de idiomas soportados.
- Licencia: tencent-hy-license aplica al modelo base; las condiciones exactas de uso comercial deben consultarse en el enlace a la licencia del repositorio de Tencent. La tarjeta no detalla restricciones adicionales.
- Requisitos de memoria: 87-89 GiB solo para expertos enrutados, más los componentes comunes, lo que deja fuera a cualquier GPU de consumo actual.
- Cifras de parámetros inconsistentes: los metadatos del Hub para este repo indican 6.627.615.309 parámetros, mientras que la model card cita 220,26B para el modelo base; debe verificarse tras completarse la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/Hy4.1-flash-VQ-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/e08355106a4203e212bc512c809912a28d2509ff/LICENSE
- Motor de inferencia (ds4-dfm-rs): https://github.com/Baekpica/ds4-dfm-rs
- Conversión previa con cuantización mixta: https://huggingface.co/Baekpica/Hy4-flash-Mixed-Quant-GGUF
- Patrocinio del autor (GitHub): https://github.com/sponsors/Baekpica
