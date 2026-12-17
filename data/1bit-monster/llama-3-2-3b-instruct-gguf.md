# 1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF

## Resumen

Repositorio de cuantización GGUF de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo: es un espejo (mirror) de los ficheros Q4_K_M generados por bartowski en `bartowski/Llama-3.2-3B-Instruct-GGUF` (revisión `5ab33fa94d1d04e903623ae72c95d1696f09f9e8`), rehospedados sin modificar bytes ni model card, con métricas de rendimiento medidas para el motor de inferencia propio del autor, la "1bit engine".

El modelo base es Llama 3.2 3B Instruct de Meta, un transformer denso de 3.212.749.888 parámetros con 128.000 tokens de contexto y soporte multilingüe oficial (8 idiomas). El interés de este repositorio es práctico: ofrece un GGUF Q4_K_M de ~2 GB listo para ejecutarse en hardware de consumo o en placas con memoria unificada como Strix Halo, junto con una advertencia explícita del propio autor sobre la calidad de la cuantización.

Es relevante ahora porque el autor documenta una medición objetiva de degradación (93,0 % de coincidencia top-1 y KLD media de 0,0202 frente al BF16) que queda por debajo de su propio umbral de calidad del 95 %, lo que convierte este repositorio en un caso útil para ilustrar la diferencia entre "cuantización que funciona" y "cuantización recomendable para producción".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), familia Llama 3.2 |
| Parámetros totales | 3.212.749.888 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantización | GGUF Q4_K_M (única variante incluida en este repo) |
| Idiomas soportados | No disponible en los metadatos del repo; el modelo base declara soporte oficial para inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (fichero `Llama-3.2-3B-Instruct-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

Este repositorio no aporta entrenamiento ni arquitectura propios: hereda íntegramente el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se trata de un transformer decoder-only denso de 3,2 mil millones de parámetros, con atención por grupos (GQA) y ventana de contexto de 128.000 tokens, entrenado por Meta con datos multilingües y ajustado mediante instrucciones y preferencias (el modelo base es la variante Instruct).

La única capa técnica añadida por este repositorio es la cuantización a Q4_K_M realizada por bartowski, que según los tags del repo emplea calibración **imatrix** (importance matrix). El autor declara que no ha cuantizado, convertido ni reescrito la model card: los bytes son los de bartowski en la revisión indicada. Como innovación destacable, el repositorio incluye una evaluación de fidelidad de la cuantización frente al BF16 original (16 × 512 secuencias de wikitext-2, ejecución en CPU, 2026-11-29), con 93,0 % de coincidencia top-1 y KLD media de 0,0202.

## Capacidades

- Generación de texto conversacional e instrucciones de un solo turno y multi-turno.
- Razonamiento básico y resolución de problemas de complejidad media, acorde a un modelo de 3B.
- Generación de código y explicaciones técnicas, con calidad limitada por el tamaño del modelo.
- Matemáticas elementales y operaciones aritméticas sencillas.
- Soporte multilingüe oficial en 8 idiomas según el modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Capacidad de seguir instrucciones con formato y de mantener contexto largo gracias a la ventana de 128.000 tokens del base.
- No dispone de visión, audio, modo "thinking" explícito ni capacidades multimodales: es un modelo exclusivamente de texto.
- El soporte de tool calling y de agentes depende del runtime y del formato de prompt que se use; no está documentado en este repositorio.

## Casos de uso

- **Asistente conversacional local en portátil o mini-PC**: el GGUF Q4_K_M ocupa ~2 GB y puede ejecutarse con llama.cpp u Ollama en CPU o GPU integrada, lo que permite un chatbot privado sin conexión para consultas generales.
- **Prototipado rápido de pipelines de prompts**: gracias a los 128.000 tokens de contexto del base, se pueden probar tareas de resumen de documentos largos o extracción de información antes de invertir en un modelo mayor.
- **Generación de texto auxiliar en aplicaciones de escritorio**: redacción de borradores, reformulación y clasificación simple de textos en inglés o español, con latencia baja en hardware modesto.
- **Evaluación comparativa de cuantizaciones**: el repositorio publica métricas de fidelidad frente al BF16, por lo que sirve como referencia para decidir entre Q4_K_M, Q8_0 u otras variantes en un mismo hardware.
- **Despliegue en placas con memoria unificada (Strix Halo)**: el autor documenta 2.775 tok/s de prompt processing (pp512) y 85,8 tok/s de generación (tg128) con el backend Vulkan, lo que lo hace viable para aplicaciones interactivas en ese tipo de equipo.
- **Formación y demostraciones didácticas**: útil para explicar en talleres cómo funciona la cuantización GGUF, qué es una importance matrix y cómo se mide la degradación con KLD y coincidencia top-1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio solo incluye métricas de fidelidad de la cuantización y de throughput:

| Métrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 93,0 % | 16 × 512 secuencias de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0202 | Mismas condiciones |
| Umbral de calidad del autor | 95 % | El fichero queda por debajo |
| pp512 (prompt processing) | 2.775 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| tg128 (generación) | 85,8 tok/s | Strix Halo, backend Vulkan, 2026-09 |

Nota del autor: las cifras de Strix Halo se midieron con el backend Vulkan, que ya ha sido retirado del motor; las mediciones con la ruta HRX GPU están pendientes de repetirse.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~2 GB para el fichero Q4_K_M, más overhead de contexto KV; con 128.000 tokens de contexto completo el consumo de KV crece de forma notable y conviene reducirlo en equipos pequeños.
- **GPU recomendadas**: cualquier GPU con ≥4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutarlo con holgura; también funciona en CPU y en placas con memoria unificada como Strix Halo.
- **Cabe en GPU de consumo**: sí, en prácticamente todas las GPU consumer modernas con 4 GB o más de VRAM.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, y el motor propietario del autor (`1bit serve -m Llama-3.2-3B-Instruct-Q4_K_M.gguf --device hrx`). Compatible con endpoints según los tags del repo.
- **Latencia y throughput**: 2.775 tok/s de pp512 y 85,8 tok/s de tg128 medidos en Strix Halo con Vulkan; no hay cifras publicadas para GPU dedicada ni CPU convencional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct GGUF Q4_K_M (este repo) | 3,21 B | 128.000 | Llama 3.2 Community | GGUF en HF | Mirror de bartowski; 93,0 % top-1 vs BF16 |
| Llama-3.2-3B-Instruct (BF16 original, Meta) | 3,21 B | 128.000 | Llama 3.2 Community | Pesos originales en HF | Referencia de calidad; requiere ~6,4 GB en BF16 |
| bartowski/Llama-3.2-3B-Instruct-GGUF | 3,21 B | 128.000 | Llama 3.2 Community | GGUF en HF | Fuente original de este mirror; ofrece Q8_0 y otras variantes |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 | Apache 2.0 | Pesos y GGUF en HF | Alternativa con licencia permisiva y contexto menor |

## Limitaciones y advertencias

- **Calidad de la cuantización por debajo del umbral del autor**: 93,0 % de coincidencia top-1 frente al 95 % exigido; el propio autor recomienda usar un Q8_0 o superior para tareas sensibles a la calidad.
- **Riesgo de alucinación**: inherente a un modelo de 3B parámetros; no es fiable para datos factuales sin verificación externa.
- **Contexto efectivo**: aunque el base declara 128.000 tokens, el rendimiento en ventanas muy largas no está evaluado en este repositorio y el consumo de KV puede ser prohibitivo en hardware pequeño.
- **Licencia**: Llama 3.2 Community License exige atribución "Built with Llama" y una licencia separada si el producto supera 700 millones de usuarios activos mensuales; además aplica la Acceptable Use Policy de Meta, que no se incluye en el repo.
- **Idiomas**: no hay datos específicos de evaluación multilingüe en este repositorio; el soporte se hereda del modelo base.
- **Métricas de rendimiento obsoletas**: las cifras de Strix Halo corresponden a un backend Vulkan ya retirado del motor; las mediciones con HRX GPU están pendientes.
- **Repositorio de terceros**: no es un modelo oficial de Meta; la trazabilidad depende de la revisión de bartowski citada en la model card.
- **Sin datos de tool calling ni agentes**: no hay documentación en el repo sobre soporte de function calling o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Cuantización original de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3-2/use-policy/
