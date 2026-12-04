# eightb/qwen35-4b-ospop-phx-fieldscan-v1.4

## Resumen

Qwen3.5-4B-OmnispherePop-PHX-FieldScan v1.4 es un ajuste fino (QLoRA) del modelo base `mlx-community/Qwen3.5-4B-MLX-4bit`, desarrollado por el usuario eightb. El modelo combina el entrenamiento de bajo rango sobre una versión cuantizada a 4 bits de Qwen3.5-4B con un esquema propietario de compresión de pesos llamado OmnispherePop, que empaqueta las matrices delta de la adaptación en dos planos ternarios (1,60 y 3,20 bits por peso). El resultado es un checkpoint MLX destinado a ejecución en GPU Metal de Apple.

El modelo se presenta como una demostración técnica de compresión extrema de adaptadores: reduce las matrices delta de 456,13 MB en FP32 a 26,37 MB (factor 17,30x) manteniendo una pérdida de validación de 1,2295 y una perplejidad de 3,420 en el conjunto de validación del autor. Las etiquetas del repositorio mencionan además componentes de "FieldScan" (parser Modbus en Rust `no_std`) y "PHX v1.4.0", que parecen formar parte del pipeline de datos o del entorno de entrenamiento más que de las capacidades del modelo en sí.

Es relevante ahora porque explora una vía poco común: cuantización ternaria de adaptadores QLoRA sobre un modelo ya cuantizado a 4 bits, con métricas de compresión muy agresivas. No obstante, el repositorio tiene 0 descargas y 0 likes, el tamaño reportado es de 0,0 GB y no se han publicado evaluaciones estándar (MMLU, HumanEval, GSM8K), por lo que debe tratarse como un experimento reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B), ajuste QLoRA sobre base MLX 4-bit |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base MLX 4-bit; adaptadores ternarios OmnispherePop a 1,60 bpw (1 plano) y 3,20 bpw (2 planos) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | MLX (safetensors en formato MLX); adaptadores empaquetados OmnispherePop |
| Tamano del repo | 0,0 GB (según Hugging Face) |
| Modelo base | mlx-community/Qwen3.5-4B-MLX-4bit |
| VRAM pico en entrenamiento | 4,04 GB (Apple M1 Max) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en su variante MLX cuantizada a 4 bits y aplica un ajuste QLoRA con 5 épocas en BF16 sobre GPU Metal de una Apple M1 Max, con un pico de VRAM de 4,04 GB. Las matrices delta se calculan sobre las 8 capas adaptadas (Layer-31 Full-Attention/MLP) más `pre_head`, y posteriormente se comprimen con el esquema OmnispherePop (`ospop pack-delta --group-size 128 --hadamard`), que aplica una transformada de Hadamard y empaqueta los pesos en planos ternarios Base-243.

La innovación principal es la compresión de los adaptadores: el esquema de 1 plano (1,60 bpw) logra un factor de compresión de 17,30x frente a FP32 con un 80,29% de energía retenida, mientras que el de 2 planos (3,20 bpw) alcanza 8,6x con 95,19% de energía. Según la model card, los 8/8 adaptadores pasan la comprobación `round_trip_ok`. El entrenamiento incorpora además componentes del ecosistema PHX v1.4.0 (Gate-0x62, TwoHeats, SpherePop) y un parser FieldScan en Rust `no_std` para lectura Modbus FC03, que parecen formar parte del pipeline de datos o del entorno de evaluación más que de la arquitectura del modelo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B (no verificados de forma independiente en este ajuste).
- Ajuste orientado a tareas de "FieldScan": según la model card, el modelo entrenado mejora de 0/5 a 2/5 en la evaluación FieldScan respecto al base.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Experimentación con compresión de adaptadores: el modelo sirve como referencia reproducible para investigar cuantización ternaria de matrices delta QLoRA sobre bases ya cuantizadas a 4 bits, con métricas de compresión y energía publicadas.
- Prototipado en Apple Silicon: al ser un checkpoint MLX, se puede ejecutar en Macs con GPU Metal (M1 Max o superior) sin necesidad de GPUs NVIDIA, útil para desarrollo local en equipos de investigación con hardware Apple.
- Evaluación de pipelines de datos con FieldScan: el ajuste está orientado a tareas de parsing Modbus FC03 y flujos MBAP, por lo que puede probarse en entornos de simulación de lectura de registros industriales (siempre que se valide fuera de producción).
- Estudio de degradación por cuantización: comparar las variantes de 1 y 2 planos (1,60 vs 3,20 bpw) permite medir el impacto de la compresión extrema en pérdida de validación y perplejidad en un caso controlado.
- Reproducción de entrenamiento QLoRA en Metal: el repositorio documenta hiperparámetros y resultados, lo que facilita replicar el flujo en otras bases Qwen3.5.
- Docencia y divulgación: como ejemplo didáctico de cómo empaquetar adaptadores con transformada de Hadamard y esquemas ternarios, aunque no debe presentarse como modelo de propósito general.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Apple M1 Max, 4,04 GB de VRAM pico). No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han validado de forma independiente.

| Variante | Val loss | Val PPL | Held-out score | Compresión vs FP32 ΔW |
|---|---:|---:|---:|---:|
| Base Qwen3.5-4B-MLX-4bit | 2,7016 | 14,904 | 2/10 (0/5 FieldScan) | — |
| QLoRA MLX (BF16, 5 épocas) | 1,2605 | 3,527 | 2/10 (1/5 FieldScan) | 1,00x |
| OmnispherePop 2 planos (3,20 bpw) | 1,2390 | 3,452 | 1/10 (1/5 FieldScan) | ~8,6x (95,19% energía) |
| OmnispherePop 1 plano (1,60 bpw) | 1,2295 | 3,420 | 3/10 (2/5 FieldScan, 1/1 CRT) | 17,30x (80,29% energía) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumió 4,04 GB de VRAM pico en una M1 Max; la inferencia del modelo base 4-bit más los adaptadores comprimidos debería situarse en un rango similar (no confirmado de forma independiente).
- GPU recomendadas: Apple Silicon con Metal (M1 Max o superior según la model card); no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o más; no se garantiza en GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: MLX (librería `mlx`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eightb/qwen35-4b-ospop-phx-fieldscan-v1.4 | 4B | no disponible | AGPL-3.0 | Hugging Face (0 descargas) | Ajuste QLoRA con adaptadores ternarios comprimidos |
| mlx-community/Qwen3.5-4B-MLX-4bit (base) | 4B | no disponible | no disponible | Hugging Face | Base cuantizada a 4 bits para MLX |
| Qwen3.5-4B (original) | 4B | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.
- Tamaño del repo reportado como 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que la medición es incorrecta; conviene verificar antes de descargar.
- Las métricas publicadas son del autor y se refieren a un held-out propio (3/10), no a benchmarks estándar; la mejora en FieldScan es modesta (2/5).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red; puede no ser apta para productos comerciales cerrados sin revisión legal.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste de bajo rango sobre una base cuantizada a 4 bits, la degradación frente al modelo original es plausible.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a ecosistema Apple Silicon.
- Componentes PHX y FieldScan descritos de forma críptica en la model card; su función exacta en el entrenamiento no está clara y no deben interpretarse como capacidades verificadas del modelo.
- No apto para producción sin una evaluación propia de calidad, seguridad y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightb/qwen35-4b-ospop-phx-fieldscan-v1.4
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Repositorio PHX v1.4.0: https://github.com/8b-is/phx (referenciado en la model card)
- Librería MLX: https://github.com/ml-explore/mlx
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Referencia FieldScan (armando-token/FieldScan): no disponible como enlace directo en la información proporcionada
