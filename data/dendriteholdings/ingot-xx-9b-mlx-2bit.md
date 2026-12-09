# dendriteholdings/Ingot-XX-9B-MLX-2bit

## Resumen

Ingot-XX-9B-MLX-2bit es un modelo de generación de texto de 9.410.903.280 parámetros, derivado del modelo ternario Ternary Bonsai 2 9B de Prism ML. Lo publica el usuario dendriteholdings como espejo público de una variante ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El resultado es un ajuste fino de los pesos no ternarios del modelo base para acercarlo a Qwen3.5-9B, manteniendo los mismos códigos ternarios.

El modelo está empaquetado en formato MLX para Apple Silicon, con cuantización afín de 2 bits (códigos de 2 bits más escala fp16 y sesgo por cada bloque de 128 pesos), lo que da 2,25 bits por peso y un archivo de 3,46 GB. Utiliza el layout `prism_hadamard_qwen35`, que no carga con mlx-lm estándar y requiere la herramienta MTPLX. La torre de visión, la configuración, el tokenizer y los vectores de signo de Hadamard provienen del modelo base de Prism ML.

Es relevante por dos motivos: por un lado, ilustra un caso de cuantización competitiva vía Bittensor con una métrica objetiva de fidelidad al profesor (KL de 0,06133 frente a 0,06341 del modelo que superó); por otro, permite ejecutar un modelo de 9B en hardware Apple Silicon con un consumo de memoria muy reducido. La información pública sobre licencia, idiomas y benchmarks propios es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Ternary Bonsai 2 9B (base Qwen3.5-9B); incluye torre de visión heredada de Prism ML |
| Parámetros totales | 9.410.903.280 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits ternario (códigos de 2 bits, escala fp16 y sesgo por bloque de 128 pesos; 2,25 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, layout `prism_hadamard_qwen35`) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 9B de Prism ML, un transformer de 9B con pesos ternarios, y aplica un ajuste fino sobre los pesos que no son ternarios. Los códigos ternarios se conservan intactos: cada bloque de 128 pesos mantiene su código ternario y su escala fp16, y se reempaqueta como valores afín de 2 bits de MLX (escala d, sesgo −d), de modo que cada peso decodifica al mismo número que usa el kernel gguf. El ajuste lo realizó el minero `5ExzWZLebZcjEFL3jQVtBGVs8qNHLRycKhJqPBZaXLQ74ECQ` (uid 192) y fue coronado a partir de la submission `fb958ed1-54ee-4e2c-b21f-0a9e172acb42`.

La innovación técnica principal es el esquema de cuantización ternaria con transformada de Hadamard (layout `prism_hadamard_qwen35`), que rota los pesos antes de cuantizar para reducir el error. El proceso de selección en Ingot se basa en la divergencia KL entre las distribuciones del siguiente token del profesor BF16 y las del candidato, ponderada por dominio. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el ajuste fino.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas heredados de la base Qwen3.5-9B, aunque no hay evaluación publicada específica para esta variante.
- Generación de código: presumible por la base Qwen3.5, sin benchmarks publicados.
- Visión: el repositorio incluye la torre de visión de Prism ML, pero no se documenta su funcionamiento en esta variante.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Decodificación: un token por paso, ya que el repositorio no incluye cabeza draft MTP.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 3,46 GB de pesos en 2 bits, el modelo cabe en equipos Apple Silicon de gama media y permite generar texto sin GPU dedicada, usando MTPLX como servidor.
- Prototipado de aplicaciones conversacionales en local: el servidor OpenAI-compatible de MTPLX permite conectar el modelo a frameworks existentes sin cambiar el código de cliente.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para estudiar el impacto de la cuantización ternaria con Hadamard frente al profesor BF16, dado que se publica la métrica KL.
- Investigación sobre subnets de Bittensor: el modelo documenta el flujo completo de un certamen de cuantización (minero, submission, coronación) y puede usarse como caso de estudio reproducible.
- Despliegue en entornos con restricciones de memoria: aplicaciones de escritorio o edge en Apple Silicon donde un modelo de 9B en fp16 no cabría, pero una versión de 3,46 GB sí.
- Generación de texto offline y privacidad: al ejecutarse íntegramente en local, es adecuado para procesar texto sensible sin enviar datos a servicios externos.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad al profesor (KL por token de respuesta, dominios ponderados por su cuota de muestras):

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-XX-9B-MLX-2bit (evaluación ganadora) | 0,06133 |
| Modelo coronado al que superó | 0,06341 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,46 GB de pesos en 2 bits; con overhead de ejecución, se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y superiores) por el formato MLX; no está pensado para GPU NVIDIA en este repositorio.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta compatibilidad con RTX.
- Opciones de despliegue: MTPLX (`mtplx serve`, API OpenAI-compatible); la variante gguf gemela funciona en el fork de llama.cpp de Dendrite. mlx-lm estándar no carga el layout.
- Latencia y throughput: no disponibles; la decodificación es de un token por paso al no incluir cabeza draft MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XX-9B-MLX-2bit | 9,41B | no disponible | 2 bits ternario (MLX) | no disponible | Hugging Face (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (base) | 9B | no disponible | 2 bits ternario (MLX) | no disponible | Hugging Face |
| dendriteholdings/Ingot-XX-9B-Q2 (gemelo gguf) | 9,41B | no disponible | 2 bits ternario (gguf) | no disponible | Hugging Face |
| Qwen3.5-9B (profesor de referencia) | 9B | no disponible | BF16 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no documentados; al derivar de Qwen3.5-9B, puede heredar los sesgos de ese modelo, pero no hay análisis publicado.
- Riesgo de alucinación: la cuantización ternaria introduce error respecto al profesor (KL de 0,06133 por token), lo que puede aumentar la desviación en tareas sensibles a la precisión.
- Contexto e idiomas: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Licencia: no disponible; no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Compatibilidad: no carga con mlx-lm estándar; requiere MTPLX o el fork de llama.cpp para la variante gguf.
- Sin cabeza draft MTP: la decodificación especulativa no está disponible en este repositorio, lo que limita el throughput.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un espejo reciente sin validación comunitaria.
- Visión: la torre está presente pero su comportamiento en esta variante no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XX-9B-MLX-2bit
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base (gguf): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Variante gemela gguf: https://huggingface.co/dendriteholdings/Ingot-XX-9B-Q2
- MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
