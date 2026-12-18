# ersalomo23/qwen2.5-1.5b-legal-id-sft

## Resumen

`ersalomo23/qwen2.5-1.5b-legal-id-sft` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B, publicado por el usuario ersalomo23 en Hugging Face. El modelo base utilizado es la variante cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit`), y el entrenamiento se realizó con las herramientas de Unsloth y la librería TRL de Hugging Face, lo que según la model card permite un entrenamiento "2x más rápido".

El nombre del repositorio sugiere un ajuste orientado al dominio legal en indonesio ("legal-id"), aunque la model card no documenta el conjunto de datos de entrenamiento, el idioma real de los datos ni los objetivos específicos del ajuste. Se trata de un modelo de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) con licencia Apache 2.0, pensado para generación de texto conversacional.

Su relevancia es limitada: el repositorio presenta cero descargas y cero "likes" en el momento de la consulta, y la documentación es mínima (plantilla estándar de Unsloth sin detalles técnicos del ajuste). Es útil como ejemplo de flujo de trabajo de fine-tuning ligero, pero no como modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (el modelo base de partida estaba cuantizado en 4 bits con bitsandbytes; los pesos publicados están en safetensors) |
| Idiomas soportados | Inglés (según metadatos del Hub); el nombre del repositorio sugiere posible uso en indonesio, pero no está documentado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de tipo transformer decoder-only con atención completa y mecanismos estándar de la familia Qwen2.5. El ajuste se realizó mediante SFT (supervised fine-tuning) partiendo de la versión cuantizada en 4 bits de Unsloth del Qwen2.5-1.5B, utilizando Unsloth junto con TRL de Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF o DPO, ni hiperparámetros del ajuste. La model card únicamente indica que el entrenamiento fue "2x más rápido" gracias a Unsloth, sin cuantificar tiempos, pasos ni recursos empleados. Tampoco se documenta ninguna innovación técnica adicional más allá del propio proceso de fine-tuning eficiente en memoria.

## Capacidades

- Generación de texto conversacional en inglés (según los metadatos del Hub).
- Hereda las capacidades del modelo base Qwen2.5-1.5B: razonamiento básico, generación de código y matemáticas de nivel moderado, aunque el ajuste SFT puede haber alterado estas habilidades.
- Soporte de tool calling / function calling: no confirmado para este ajuste (el modelo base Qwen2.5 lo soporta, pero la model card no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: los metadatos solo declaran inglés; el nombre del repositorio sugiere posible orientación a indonesio en el dominio legal, pero no hay evidencia en la documentación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Prototipado de asistentes legales en indonesio**: el nombre del repositorio indica un ajuste orientado al dominio legal en indonesio; podría emplearse como punto de partida para experimentar con respuestas a consultas legales básicas, aunque requeriría validación exhaustiva por la falta de documentación sobre los datos de entrenamiento.
- **Fine-tuning iterativo de bajo coste**: al partir de una base cuantizada en 4 bits y haberse entrenado con Unsloth, sirve como ejemplo reproducible de flujo SFT ligero para desarrolladores que quieran adaptar modelos de 1,5B a dominios específicos con recursos limitados.
- **Generación de texto conversacional en inglés**: puede desplegarse como chatbot ligero en entornos con restricciones de VRAM, aprovechando su tamaño reducido (~1,5B parámetros) para inferencia en GPU de consumo.
- **Investigación sobre ajuste supervisado**: útil como caso de estudio para comparar el efecto de SFT sobre un modelo base cuantizado frente al modelo original sin ajustar.
- **Evaluación de riesgos de modelos no documentados**: sirve como ejemplo práctico de por qué es necesario auditar repositorios con model cards mínimas antes de integrarlos en pipelines.
- **Generación de borradores de texto legal**: en un escenario controlado con revisión humana, podría asistir en la redacción de borradores simples, siempre que se valide su comportamiento real mediante pruebas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 3,1 GB en precisión completa (fp16/bf16) según el tamaño del repositorio; alrededor de 1-1,5 GB con cuantización de 4 bits (GGUF Q4).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso GPUs integradas con suficiente memoria compartida en cuantización 4 bits.
- **Opciones de despliegue**: transformers (librería declarada), text-generation-inference (tag incluido), y previsiblemente llama.cpp, Ollama o vLLM tras conversión a GGUF, aunque no está documentado por el autor.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ersalomo23/qwen2.5-1.5b-legal-id-sft | ~1,5B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste SFT no documentado |
| Qwen/Qwen2.5-1.5B | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial) | Modelo base original, documentación completa |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial) | Variante instruida oficial, con benchmarks publicados |
| unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Base cuantizada en 4 bits usada para este ajuste |

## Limitaciones y advertencias

- **Documentación mínima**: la model card no describe el dataset, el proceso de entrenamiento ni los objetivos del ajuste; no es posible evaluar su calidad sin pruebas propias.
- **Riesgo de alucinación**: al ser un ajuste SFT de un modelo de 1,5B, la tendencia a inventar información es alta, especialmente en dominios especializados como el legal.
- **Idioma incierto**: los metadatos declaran inglés, pero el nombre del repositorio sugiere indonesio; el comportamiento real en ambos idiomas no está verificado.
- **Sesgos conocidos**: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre los datos de entrenamiento impide confirmar que no haya problemas de licencias de terceros en el dataset.
- **Advertencia para producción**: con cero descargas y cero validaciones comunitarias, no se recomienda su uso en producción sin una evaluación exhaustiva previa.
- **Contexto**: aunque el modelo base soporta 32.768 tokens, no se confirma que el ajuste preserve esa ventana.

## Enlaces

- Hugging Face: https://huggingface.co/ersalomo23/qwen2.5-1.5b-legal-id-sft
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5-1.5B (modelo original): https://huggingface.co/Qwen/Qwen2.5-1.5B
