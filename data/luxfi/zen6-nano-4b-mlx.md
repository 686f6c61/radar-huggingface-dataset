# luxfi/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B MLX 4-bit es una adaptación cuantizada del modelo denso multimodal de 4 000 millones de parámetros de la familia Zen 6, publicada por el usuario luxfi como «Lux Network Edition» a partir del checkpoint canónico `zenlm/zen6-nano-4b-mlx`. Desarrollado originalmente por Hanzo AI y la Zoo Labs Foundation, está pensado para inferencia local en Apple Silicon dentro de nodos L0/L1 de Lux Network, con verificación criptográfica de pesos y atestación post-cuántica.

El modelo parte de un checkpoint en BF16 de 16 bits y se convierte a cuantización afín de 4 bits de MLX (`group_size=64`), lo que reduce la huella a 4,19 GB repartidos en dos shards `safetensors`. Su arquitectura es un transformer híbrido con Gated DeltaNet, 32 capas y tamaño oculto de 2 560, con una ventana de contexto declarada de hasta 262 144 tokens y soporte multimodal de texto y visión.

Su relevancia ahora reside en la combinación de contexto muy largo, multimodalidad y tamaño reducido en un formato ejecutable en portátiles con memoria unificada, bajo licencia Apache 2.0 y con pesos verificables mediante SHA256SUMS, lo que facilita despliegues en el borde sin depender de la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet, multimodal (texto y visión) |
| Parametros totales | 4B densos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 262 144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); el modelo base dispone de variante ternaria GGUF en `zenlm/zen6-nano-4b` |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (2 shards, 4,19 GB), librería `mlx` |

## Arquitectura y entrenamiento

Zen 6 Nano 4B emplea un transformer híbrido con capas Gated DeltaNet, una variante de atención lineal con compuerta que combina recuperación asociativa con estado recurrente. La configuración declarada es de 32 capas y un tamaño oculto de 2 560, con 4B parámetros densos y capacidad multimodal de texto y visión. La ventana de contexto alcanza 262 144 tokens, lo que sitúa al modelo en el rango de contexto largo pese a su tamaño reducido.

Esta edición concreta no es un entrenamiento nuevo: es una cuantización de un checkpoint BF16 de 16 bits a 4 bits en formato MLX, con `group_size=64`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. El autor sí indica que los nodos de Lux Network incorporan atestación post-cuántica e inferencia verificable on-chain, aunque no se describen los mecanismos técnicos concretos.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation` y soporte multilingüe (inglés, chino y otros idiomas).
- Procesamiento multimodal de texto y visión según la especificación del modelo base.
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- Verificación de integridad de pesos con `SHA256SUMS`.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local en portátiles Apple Silicon: el modelo cabe en memoria unificada con 4,19 GB de pesos y se ejecuta con `mlx-lm.generate`, lo que permite inferencia offline sin GPU dedicada.
- Análisis de documentos largos: la ventana de 262 144 tokens permite resumir contratos, informes o expedientes completos en una sola pasada sin troceado agresivo.
- Nodos de borde en Lux Network: la edición incluye verificación SHA256 de pesos y está orientada a inferencia verificable en nodos L0/L1 con atestación post-cuántica.
- Procesamiento multimodal de imágenes y texto: la especificación del modelo base incluye visión, útil para extracción de información de capturas, formularios o material escaneado en local.
- Atención al cliente multilingüe: el soporte de inglés, chino y otros idiomas permite gestionar conversaciones multi-turno en entornos con usuarios internacionales.
- Prototipado rápido de aplicaciones de IA generativa: el formato MLX y la licencia Apache 2.0 facilitan pruebas locales y despliegues comerciales sin restricciones de licencia.
- Integración en pipelines de CI/CD: no disponible en la información proporcionada; la model card no detalla soporte de tool calling ni integración con herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,19 GB de pesos en cuantización 4-bit; con overhead de contexto y KV cache se recomienda al menos 8 GB de memoria unificada para ventanas moderadas y bastante más para acercarse a los 262 144 tokens.
- GPU recomendadas: Apple Silicon (series M) con memoria unificada; el formato MLX no está pensado para CUDA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada; no aplica a RTX 4090, A100 o H100 en formato MLX.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine`; para pesos GGUF existe la variante ternaria en `zenlm/zen6-nano-4b`, ejecutable con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 6 Nano 4B MLX 4-bit (esta ficha) | 4B densos | 262 144 tokens | Apache 2.0 | Hugging Face, formato MLX |
| Zen 6 Mini 4B (variante ternaria GGUF) | 4B densos | No disponible | Apache 2.0 | Hugging Face, formato GGUF |
| Modelos comparables de 4B en MLX | No disponible | No disponible | No disponible | No disponible |

No hay datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Cuantización 4-bit: la pérdida de precisión respecto al checkpoint BF16 puede afectar a tareas sensibles como matemáticas o código; no hay benchmarks publicados que cuantifiquen el impacto.
- Riesgo de alucinación: como cualquier modelo generativo de 4B, no se documentan evaluaciones de fiabilidad ni tasas de alucinación.
- Idiomas: la model card solo declara inglés, chino y multilingüe genérico; el soporte de español no está verificado.
- Plataforma: el formato MLX limita la ejecución a Apple Silicon; en otros entornos hay que recurrir a la variante GGUF.
- Contexto largo declarado sin evaluación publicada: los 262 144 tokens no vienen acompañados de pruebas de recuperación en contexto largo.
- Metadatos incompletos: no se detallan datos de entrenamiento, sesgos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio base por atribuciones de terceros.
- Recuento de parámetros no verificado por el autor de la ficha y repositorio con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen6-nano-4b-mlx
- Modelo base: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Variante ternaria GGUF: https://huggingface.co/zenlm/zen6-nano-4b
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
