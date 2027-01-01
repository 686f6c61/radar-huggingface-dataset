# Indexnusrefather/Carissime-30B-q8-LoRA

## Resumen

Carissime-30B-q8-LoRA es un ajuste fino (LoRA) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario Indexnusrefather en Hugging Face. El modelo está especializado en generación de texto creativo y roleplay (RP), y se distribuye en formato GGUF con cuantización Q8, lo que facilita su despliegue en entornos de inferencia local con llama.cpp u Ollama.

El ajuste se realizó sobre 170 millones de tokens de datos de alta calidad procedentes del dataset Indexnusrefather/DSV-4.1-1017-RP-COT, y emplea la librería Unsloth para el entrenamiento. Los tags indican compatibilidad con transformers y text-generation-inference, aunque el formato principal de pesos es GGUF.

Por su naturaleza (una LoRA de Q8 sobre un modelo base de 30B), el modelo es relevante como ejemplo de adaptación ligera y accesible para casos de uso conversacionales y creativos, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. No se dispone de información detallada sobre la arquitectura interna, el contexto o los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del tag `transformers`; detalles internos no disponibles) |
| Parametros totales | 30B (según el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (GGUF); posible Q4/Q5 no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también se menciona transformers/safetensors en tags) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. La arquitectura subyacente es un transformer de 30.000 millones de parámetros, aunque la model card no proporciona detalles sobre el número de capas, dimensiones ocultas, mecanismos de atención o si se emplea alguna técnica híbrida (SSM, atención lineal, etc.). El entrenamiento se realizó con Unsloth, lo que indica un proceso de fine-tuning eficiente en memoria.

El dataset de entrenamiento es Indexnusrefather/DSV-4.1-1017-RP-COT, con 170 millones de tokens de alta calidad orientados a roleplay y creatividad. No se documenta si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card menciona que es posible modificar el factor de escala de la LoRA editando los metadatos del GGUF (concretamente el parámetro alpha) si aparecen problemas, lo que sugiere que la LoRA se ha fusionado o exportado con un escalado configurable.

## Capacidades

- Generación de texto creativo y conversacional, especialmente orientado a roleplay (RP).
- Capacidad de seguir personajes y mantener coherencia en diálogos multi-turno (según el dominio de entrenamiento).
- No se documentan capacidades de razonamiento matemático, generación de código, visión o audio.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Multilingüe: únicamente inglés según la model card.
- No se menciona modo "thinking" ni etiquetas think.

## Casos de uso

- **Roleplay conversacional**: el modelo está entrenado explícitamente para RP, por lo que puede mantener personajes y tramas en sesiones prolongadas. Adecuado para aplicaciones de entretenimiento, juegos de texto o chatbots de personajes.
- **Generación creativa de ficción**: útil para escribir relatos, diálogos o guiones con un tono narrativo consistente, gracias al entrenamiento en datos de alta calidad del dataset DSV-4.1-1017-RP-COT.
- **Asistentes de escritura para autores**: puede servir como herramienta de co-creación literaria, sugiriendo continuaciones o variaciones de escenas.
- **Prototipado rápido de chatbots temáticos**: al estar en GGUF Q8, puede desplegarse en local con llama.cpp u Ollama para pruebas de concepto sin necesidad de infraestructura cloud.
- **Investigación sobre fine-tuning con LoRA**: el modelo sirve como ejemplo reproducible de adaptación de un modelo de 30B con Unsloth y exportación a GGUF, útil para estudiar técnicas de ajuste eficiente.
- **Generación de contenido para juegos de rol de mesa**: puede generar descripciones de escenarios, PNJ y respuestas de personajes en tiempo real, con la ventaja de la licencia Apache 2.0 para uso comercial.
- **Evaluación de modelos "uncensored"**: al derivar de una base uncensored, puede emplearse en estudios comparativos sobre sesgos y filtros de seguridad en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 30B en Q8, se requerirían aproximadamente 30-35 GB de VRAM (cálculo orientativo: ~1 byte por parámetro más overhead). No confirmado por el autor.
- GPU recomendadas: A100 40GB, H100 80GB, o configuraciones multi-GPU con RTX 4090 (24GB) en tensor paralelo. No se proporcionan datos específicos.
- Cabe en GPU de consumo: una RTX 4090 (24GB) no podría cargar el modelo completo en Q8; sería necesario usar cuantizaciones menores (Q4) o descarga parcial a CPU. No disponible confirmación.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (según tags), transformers con Unsloth. No se documenta vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-30B-q8-LoRA | 30B | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos de roleplay de 30B (p. ej., fine-tunes de Llama 30B) | ~30B | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- **Sesgos conocidos**: al derivar de un modelo "uncensored", es probable que presente menos filtros de seguridad y mayor riesgo de generar contenido inapropiado. No se documentan análisis de sesgo.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- **Limitaciones de contexto e idioma**: solo inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la model card. Se recomienda verificar la licencia del modelo base.
- **Caveats para producción**: el modelo se distribuye principalmente como GGUF Q8, lo que limita su integración en pipelines que esperan safetensors o formatos estándar de transformers. La edición manual de metadatos alpha en GGUF puede ser necesaria para ajustar el comportamiento de la LoRA, lo que añade complejidad operativa.
- **Madurez**: el repositorio tiene 0 descargas y fue creado en 2027-01-01, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-30B-q8-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
