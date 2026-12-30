# MaskYuan/Q80T-Q122T-Preview

## Resumen

Q80T-Q122T-Preview es un perfil de cuantización publicado por MaskYuan, derivado del proyecto QuantFirefly (Intrinsic Bits Research), que empaqueta versiones cuantizadas en formato EXL3 (ExLlamaV3) de los modelos Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B. El repositorio agrupa dos variantes orientadas a razonamiento ("T" de Thinking): Q80T, basada en Qwen3-Next-80B-A3B-Thinking, y Q122T, basada en Qwen3.5-122B-A10B. Ambas emplean una arquitectura Mixture-of-Experts que mantiene todos los expertos enrutados residentes en una única GPU mediante codificación EXL3 de tipo trellis.

El objetivo de esta release es hacer viable el despliegue local de modelos MoE de gran tamaño con ventanas de contexto de 262.144 tokens, combinando cuantización agresiva de los expertos (entre 2 y 2,5 bits por peso enrutado) con cachés KV de 4 bits. Según la model card, Q80T obtuvo un 75,92 % de acierto y Q122T un 84,11 % en tareas de razonamiento con límite de salida de 32K tokens. Es relevante porque permite ejecutar modelos de 80B y 122B en configuraciones de memoria restringida sin sacrificar el contexto largo, algo hasta ahora reservado a infraestructura multi-GPU.

El repositorio ocupa 121,3 GB, tiene licencia Apache 2.0 y se publicó el 16 de diciembre de 2026, con última actualización el 29 de diciembre de 2026. No registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base: Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B) |
| Parametros totales | 80B (Q80T) / 122B (Q122T) |
| Parametros activos | 3B (Q80T) / 10B (Q122T), segun nomenclatura A3B y A10B del modelo base |
| Longitud de contexto | 262.144 tokens (base) con caché KV de 4 bits |
| Tipos de cuantizacion | EXL3 trellis: 2,5 bits en primeras y ultimas 4 capas y 2 bits en las 40 centrales (Q80T); 2,5 bits uniformes (Q122T) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

Datos adicionales de la model card: Q80T requiere un adaptador de salida de rango 16 ubicado en `head/`; en Q122T el adaptador ya está fusionado en los seis shards. La tasa de compresión de expertos respecto a BF16 oscila entre 6,35× y 7,85×. En una capa de 80B, cada token activa 10 de 512 expertos enrutados; almacenar el conjunto completo en BF16 a lo largo de 48 capas requiere 154,62 GB, reducidos a 20,51 GB en Q80T.

## Arquitectura y entrenamiento

Ambas variantes parten de checkpoints instruct/thinking de Qwen y aplican cuantizacion post-entrenamiento con EXL3 (formato trellis de ExLlamaV3). El pipeline codifica las proyecciones gate, up y down de cada experto antes de la inferencia, de modo que la GPU lee los expertos seleccionados desde su propia memoria cada vez que cambia la ruta. El perfil "T" (Thinking) emplea cachés KV de 4 bits y mantiene la ventana de 262.144 tokens del modelo base; las variantes no-thinking (Q80 y Q122) usan cachés de 2 y 3 bits respectivamente con escalado YaRN para priorizar entradas largas.

No se detallan en la informacion disponible los datos de entrenamiento originales de los modelos base (número de tokens, composición del dataset, uso de RLHF/DPO), ni si esta release aplicó calibración adicional más allá del proceso de cuantización descrito. La innovación principal es la combinación de cuantizacion trellis de expertos con adaptadores de salida de bajo rango (rango 16 en Q80T) para preservar la calidad de razonamiento tras comprimir los pesos.

## Capacidades

- Generacion de texto en modo razonamiento (variantes Thinking con etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, según la evaluación con límite de salida de 32K tokens (75,92 % en Q80T, 84,11 % en Q122T).
- Contexto largo: recuperacion de un objetivo único en ventanas de alta longitud reportadas para las variantes de la familia (Q80 a 851.944 tokens de entrada, Q122 a 1.572.352 tokens; no se especifican cifras equivalentes para las variantes T).
- Capacidad multilingue: no disponible (idiomas no declarados en el repositorio).
- Generacion de código y matemáticas: no disponible de forma explícita en la informacion proporcionada (capacidades heredadas del modelo base Qwen3-Next/Qwen3.5, no verificadas aquí).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Infraestructura de razonamiento local en una sola GPU: Q80T y Q122T caben en una GPU de 24 GB (RTX 4090) o superior como la L40S gracias a la cuantizacion EXL3 de 2 a 2,5 bits por peso enrutado, permitiendo ejecutar modelos de 80B/122B sin集群 multi-GPU.
- Analisis de documentos extensos: la ventana de 262.144 tokens con caché KV de 4 bits permite procesar contratos, informes técnicos o bases de código grandes en una sola pasada.
- Asistentes de razonamiento de larga duración: el perfil Thinking con límite de salida de 32K tokens es adecuado para tareas que requieren descomposición de problemas complejos, como depuración de código o planificación de proyectos.
- Recuperación de información en corpus masivos: las variantes de la familia demuestran recuperación de objetivos a más de 850.000 y 1.572.000 tokens de entrada, aplicable a búsqueda semántica sobre archivos muy grandes (con las cautelas de que las cifras citadas corresponden a Q80/Q122, no a Q80T/Q122T).
- Investigación en cuantizacion: el repositorio sirve como referencia reproducible de la técnica EXL3 trellis con proporciones de bits por capa para experimentos de evaluación de calidad tras compresión.
- Despliegue con ExLlamaV3: integrable en entornos Python con el runtime ExLlamaV3 y el demo `release/demo.py`, que gestiona los adaptadores de salida de Q80T y los shards fusionados de Q122T.
- Inferencia con cachés reutilizadas: el informe técnico documenta en la variante Q30S (modelo relacionado, no Q80T/Q122T) tiempos de primer token de 46,25 ms con hit en RAM frente a 32,851 s reprocesando la entrada, lo que sugiere casos de uso con sesiones persistentes si se replican configuraciones similares.

## Benchmarks y rendimiento

Los datos disponibles en la informacion proporcionada son limitados; no se ofrecen resultados por benchmark estándar (MMLU, HumanEval, GSM8K) para las variantes T.

| Metrica | Q80T | Q122T | Notas |
|---|---|---|---|
| Razonamiento con limite de salida 32K | 75,92 % | 84,11 % | Tarea no especificada en la model card |
| Recuperacion de objetivo (familia) | 851.944 tokens (Q80, no T) | 1.572.352 tokens (Q122, no T) | Medido en Q80 (RTX 4090) y Q122 (L40S) |
| Evaluaciones RULER | 13 pruebas a 512 (truncado) | no disponible | La model card menciona 13 evaluaciones RULER pero el texto se corta |

No se han publicado resultados detallados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto de expertos de Q80T ocupa 20,51 GB y el de Q80 19,71 GB en memoria de GPU (sin contar tensores auxiliares, que la model card no cuantifica). Q122T no dispone de cifra en el extracto disponible.
- GPU recomendadas: RTX 4090 24 GB para Q80/Q80T (clasificada como "显存受限" en la model card); L40S para Q122.
- Cabe en consumer GPU: sí, Q80 y Q80T están dimensionadas para una RTX 4090 de 24 GB según la model card.
- Opciones de despliegue: ExLlamaV3 (exllamav3) es el runtime requerido para Q80 y Q122; la model card recomienda QuantAll Runtime para la variante Q30S en RTX 4090. El script `release/demo.py` es el punto de partida para Q80T y Q122T.
- Latencia y throughput: no disponible para Q80T/Q122T. Como referencia de la familia, Q30S en RTX 5090 con sesiones de 128K presenta mediana de tiempo al primer token de 46,25 ms en hit de RAM frente a 32,851 s reprocesando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q80T (este repo) | 80B totales, 3B activos | 262.144 | 75,92 % (límite 32K) | Apache 2.0 | Hugging Face, EXL3 |
| Q122T (este repo) | 122B totales, 10B activos | 262.144 | 84,11 % (límite 32K) | Apache 2.0 | Hugging Face, EXL3 |
| Q80 / Q122 (QuantFirefly) | Idénticos al base | 262.144 con YaRN | Recuperacion de objetivos a 851K y 1.572K tokens | Apache 2.0 | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking (base) | 80B totales, 3B activos | no disponible | Base del perfil T | Apache 2.0 (heredada) | Hugging Face, BF16 |
| Qwen3.5-122B-A10B (base) | 122B totales, 10B activos | no disponible | Base del perfil T | Apache 2.0 (heredada) | Hugging Face, BF16 |

Los datos de rendimiento del periodo no están disponibles en la fuente; la comparativa se limita a los perfiles cuantizados repartidos en el ecosistema QuantFirefly y los checkpoints originales de Qwen.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; uso en producción no validado por la comunidad.
- Riesgo de alucinación: heredado del modelo base; las evaluaciones de la model card se centran en recuperación de objetivo y tareas de razonamiento concreto, sin medidas de fidelidad factual general.
- Calidad tras cuantizacion: los expertos enrutados se comprimen a 2–2,5 bits por peso (ratio 6,35×–7,85× respecto a BF16); las cifras de rendimiento (75,92 % y 84,11 %) no se acompañan de comparación directa con el modelo base en BF16.
- Idiomas: no declarados; la model card está mayoritariamente en inglés y chino, lo que no garantiza cobertura multilingüe.
- Advertencia de integridad: Q80T requiere cargar el adaptador de rango 16 de `head/`; omitirlo degrada la salida. Q122T lleva el adaptador fusionado y no debe tratarse igual.
- Requisito de runtime específico: EXL3 solo es compatible con ExLlamaV3; no es desplegable en vLLM, llama.cpp u Ollama en formato nativo.
- Licencia Apache 2.0 permite uso comercial, pero la licencia de los modelos base Qwen debe verificarse por separado según los términos vigentes; el extracto no los detalla.
- Cifras de contexto largo (851.944 y 1.572.352 tokens) corresponden a Q80 y Q122, no a las variantes T; no deben extrapolarse a Q80T/Q122T.
- La model card cita "13 evaluaciones RULER a 512" pero el texto está truncado; los resultados completos no están disponibles aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview
- Página oficial QuantFirefly / 流萤: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe técnico (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- QuantAll Runtime (quickstart): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- Documentación EXL3 (ExLlamaV3): https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Q80 (variante long context): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000
- Q80T (variante thinking): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083
- Q122 (variante long context): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104
- Q122T (variante thinking): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500
- Q30S (variante compacta 30B): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Q30 (variante alta fidelidad 30B): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Documentación de configuración de contexto largo: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
