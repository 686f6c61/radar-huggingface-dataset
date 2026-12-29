# mlx-community/MentX-MedGround-9B-OptiQ-4bit

## Resumen

MentX-MedGround-9B-OptiQ-4bit es una cuantización mixta de precisión del modelo médico de visión y lenguaje MentX-MedAI/MentX-MedGround-9B, publicada por mlx-community para su ejecución local en Apple Silicon mediante MLX. El modelo original, entrenado a partir de Qwen3.5-9B, está especializado en grounding visual en imágenes médicas: localizar lesiones en tomografías, resonancias magnéticas, rayos X, ecografías y endoscopias.

La cuantización OptiQ asigna un bit-width distinto a cada capa (116 capas a 4 bits y 134 a 8 bits) en lugar de aplicar un 4 bits uniforme, y conserva tanto la torre de visión en bf16 como la cabeza de especulación MTP, de modo que el modelo sigue admitiendo entrada de imagen y decodificación especulativa. El repositorio ocupa 8,2 GB en disco.

Es relevante porque, aunque la cuantización se realizó sin volver a medir la asignación de bits en este modelo concreto (se reutilizó la de Qwen3.5-9B-OptiQ-4bit), permite desplegar un modelo multimodal médico de 9B en portátiles Apple (y en GPUs consumer) con un formato nativo de MLX y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión bf16 y cabeza de especulación MTP; etiqueta de arquitectura `qwen3_5` |
| Parametros totales | 9B (designación del modelo base; el recuento de parámetros es no verificado) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OptiQ mixed-precision: 116 capas a 4 bit y 134 capas a 8 bit; torre de visión en bf16; KV cache en precisión mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `optiq/mtp.safetensors`, `optiq_vision.safetensors`; caché KV `kv_config.json` |
| Tamano en disco | 8,2 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

MentX-MedGround-9B se entrena a partir de Qwen3.5-9B como modelo médico de visión-lenguaje orientado a grounding visual (localización de regiones/lesiones) en modalidades de imagen médica: CT, MRI, rayos X, ecografía y endoscopia. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO).

La versión OptiQ conserva íntegra la torre de visión en bf16 (fichero `optiq_vision.safetensors`), por lo que la codificación de imágenes no se cuantiza, y mantiene la cabeza MTP de especulación en `optiq/mtp.safetensors` para decodificación especulativa en MLX. La asignación de bits por capa (116 a 4 bits, 134 a 8 bits) se reutilizó de Qwen3.5-9B-OptiQ-4bit por compartir arquitectura y tamaños de capa.

## Capacidades

- Generación de texto y razonamiento sobre contexto conversacional multi-turno.
- Codificación de imágenes (pipeline image-text-to-text) y grounding visual para localizar lesiones en CT, MRI, rayos X, ecografía y endoscopia.
- Capacidades de instrucción y matemáticas heredadas de Qwen3.5 (según benchmarks de la familia OptiQ en Qwen3.5-9B).
- Soporte de tool calling / function calling (evidencia indirecta: BFCL-V3 en la familia Qwen3.5-9B-OptiQ-4bit).
- Decodificación especulativa mediante cabeza MTP conservada.
- Modo de pensamiento/razonamiento: no especificado; si la model card original menciona etiquetas think, están en el modelo fuente.
- Idiomas: no disponibles.

## Casos de uso

- Localización de lesiones en producción asistencial como apoyo a radiología: el modelo recibe la imagen y devuelve regiones candidatas; su torre de visión en bf16 evita la pérdida de precisión que sufriría si se cuantizara.
- Triage en urgencias con rayos X o TAC: ejecución local en portátiles Apple o estación de trabajo permite prefiltrar estudios sin enviar datos a la nube.
- Segundas lecturas en resonancia magnética: conversación multi-turno sobre una imagen para pedir findings estructurados y comparar zonas.
- Investigación médica con datos sensibles: cuantización a 8,2 GB en disco facilita ejecutar en un equipo on-premise bajo licencia Apache 2.0.
- Prototipos de informe asistido con visión: uso de la API compatible con OpenAI/Anthropic (`optiq serve`) para integrar el modelo en pipelines existentes.
- Endoscopia y ecografía en entornos con hardware limitado: el tamaño reducido y la decodificación especulativa MTP permiten inferencia interactiva en Apple Silicon.
- **Advertencia en todos los casos**: modelo de investigación, no dispositivo médico; su salida puede ser incorrecta y no sustituye diagnóstico profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para este modelo. La model card incluye la tabla de la familia OptiQ medida sobre Qwen3.5-9B-OptiQ-4bit (misma asignación de bits, no medida en este modelo):

| Métrica (Qwen3.5-9B-OptiQ-4bit) | Puntuación |
|---|---:|
| MMLU (5-shot, 1000 muestras) | 69,1 % |
| GSM8K (1000 muestras, 3-shot CoT) | 81,7 % |
| IFEval (set completo, strict) | 71,2 % |
| BFCL-V3 simple (200 llamadas) | 91,0 % |
| HumanEval (164 problemas, pass@1) | 81,1 % |
| HashHop (recuperación en contexto largo) | 25,0 % |
| **Capability Score** (media de 6) | 69,85 |

Para los resultados del modelo base MentX-MedGround-9B (p.ej. benchmarks médicos de grounding), consultar la model card del modelo fuente.

## Requisitos de hardware

- VRAM/unificada estimada para inferencia: ~8,2 GB de pesos en disco más overhead de caché KV y activaciones; recomendable al menos 12-16 GB de memoria unificada en Apple Silicon o VRAM equivalente.
- GPUs recomendadas: Apple Silicon (M-series, con 16 GB o más de memoria unificada) es el objetivo nativo (MLX). En NVIDIA, GPUs con ≥16 GB de VRAM (RTX 4070 Ti/4080/4090, A100, H100) para adaptar/ejecutar los pesos.
- Cabe en GPU consumer: sí, con 16 GB o más (RTX 4080/4090, portátiles Apple M-series de gama alta); con 12 GB queda muy justo por el overhead de la torre de visión y KV cache.
- Opciones de despliegue: `mlx-optiq` (`optiq serve`, con API compatible OpenAI/Anthropic), LM Studio (atención: su descargador aplana `optiq/`, mover `mtp.safetensors` de vuelta a `optiq/`), y MLX directamente. vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados en esta versión (formato MLX).
- Latencia y throughput: no disponibles (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B-OptiQ-4bit | 9B (base), ~8,2 GB en disco | No disponible | No medido (heredado de Qwen3.5-9B-OptiQ-4bit: Capability Score 69,85) | Apache 2.0 | MLX/safetensors en HF |
| MentX-MedAI/MentX-MedGround-9B (fuente) | 9B | No disponible | Ver model card fuente | Apache 2.0 (según esta card) | HF, sin cuantizar |
| Qwen3.5-9B-OptiQ-4bit | 9B | No disponible | MMLU 69,1 %, HumanEval 81,1 %, IFEval 71,2 % | Apache 2.0 (comunidad) | MLX/safetensors en HF |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | HF |

Nota: las alternativas mostradas comparten base Qwen3.5-9B. No se aportan comparativas con otros VLM médicos en la información disponible.

## Limitaciones y advertencias

- **Modelo de investigación, no dispositivo médico**: la salida puede ser incorrecta y no reemplaza consejo, diagnóstico ni tratamiento profesional.
- **La cuantización no está validada clínicamente**: la model card indica que se comprobó el parecido de la salida con el modelo fuente, no la precisión clínica.
- **Asignación de bits no medida en este modelo**: se reutilizó la de Qwen3.5-9B-OptiQ-4bit; puede no ser óptima para el modelo médico.
- **Alucinación**: riesgo habitual de VLM; especialmente crítico en grounding visual médico.
- **Idiomas y contexto**: no se declara cobertura de idiomas ni longitud de contexto; HashHop en la familia (25,0 %) indica debilidad en recuperación en contexto largo.
- **Licencia Apache 2.0**: permite uso comercial, sin garantías; revisar política de uso si se aplica a decisiones clínicas.
- **Despliegue**: dependiente de MLX/Apple Silicon; en LM Studio el descargador aplana `optiq/` y pierde la cabeza MTP si no se corrige la ruta.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio HF: https://huggingface.co/mlx-community/MentX-MedGround-9B-OptiQ-4bit
- Modelo fuente: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización de referencia: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Proyecto mlx-optiq: https://mlx-optiq.com/
- Catálogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentación mlx-optiq: https://mlx-optiq.com/docs/
