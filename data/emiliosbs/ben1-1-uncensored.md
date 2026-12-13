# Emiliosbs/Ben1.1-Uncensored

## Resumen

Ben1.1-Uncensored es un modelo de lenguaje conversacional de 1.543.714.304 parámetros (1,54B) publicado por Emiliosbs bajo la marca LoqAI. Se trata de un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct en su variante cuantizada a 4 bits (`unsloth/qwen2.5-coder-1.5b-instruct-bnb-4bit`), distribuido en formato safetensors fp16 con un tamaño de repositorio de 3,1 GB. Emplea la arquitectura Qwen2 (`Qwen2ForCausalLM`) con 28 capas, tamaño oculto de 1536, 12 cabezas de atención y 2 cabezas KV.

El modelo se presenta en su model card como el primer lanzamiento de la serie Ben, conservado públicamente como punto de partida de la línea. No resuelve un problema técnico novedoso ni introduce innovaciones arquitectónicas: es un derivado de un modelo base ya existente, orientado a generación de texto y conversación en inglés. Su relevancia actual es limitada y de carácter más documental que práctico, ya que el propio autor remite a Ben 2.0 y Ben 3.0 para usos reales.

La información disponible es escasa y el propio repositorio reconoce que no se documentó el proceso de entrenamiento: no hay lista de datasets, hiperparámetros, curva de pérdida ni registro de hardware. El único indicio es la etiqueta de Unsloth en la configuración (`unsloth_version: 2026.8.15`). Con 19 descargas y 1 like en el momento de la consulta, se trata de un modelo de muy baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only, 28 capas, hidden size 1536, 12 cabezas de atencion, 2 cabezas KV, embeddings atados |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones segun config; longitud de secuencia de entrenamiento no registrada |
| Tipos de cuantizacion | pesos publicados en fp16; el base de partida era bnb-4bit; no se documentan otras variantes (GGUF, AWQ, GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo, ~3,1 GB) |
| Vocabulario | 151.936 tokens |
| Formato de prompt | ChatML (`<|im_start|>role` ... `<|im_end|>`) |
| Libreria | transformers |
| Modelo base | `unsloth/qwen2.5-coder-1.5b-instruct-bnb-4bit` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2, con 28 capas, dimensión oculta de 1536, 12 cabezas de atención con 2 cabezas KV (atención con query grouping, GQA) y embeddings atados entre entrada y salida. El vocabulario es de 151.936 tokens y la configuración admite hasta 32.768 posiciones de contexto. El punto de partida es una copia cuantizada a 4 bits de Qwen2.5-Coder-1.5B-Instruct, un modelo originalmente orientado a código e instrucciones.

No se documenta el entrenamiento. La model card indica explícitamente que no hay lista de datasets, hiperparámetros, curva de pérdida, notas de hardware ni registro de entrenamiento; solo consta la etiqueta de Unsloth en la configuración, que confirma el uso de esa herramienta pero no qué se ejecutó. Tampoco se registra si hubo RLHF, DPO u otra fase de alineamiento, ni qué datos se emplearon para el ajuste "uncensored" que da nombre al modelo. No se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con formato de prompt ChatML.
- Generación de código y respuestas a instrucciones, heredadas del base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento básico y aritmética simple, con las limitaciones propias de un modelo de 1,5B parámetros.
- Soporte de tool calling / function calling: no documentado en el repositorio; el base Qwen2.5-Coder-Instruct lo soporta, pero no hay confirmación de que se conserve tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento "uncensored": el nombre lo sugiere, pero no se documenta ningún filtrado ni comportamiento de rechazo.

## Casos de uso

- Experimentación y aprendizaje: el modelo cabe en cualquier GPU de consumo y sirve para probar pipelines de inferencia con transformers y plantillas ChatML sin coste de infraestructura.
- Prototipado rápido de asistentes conversacionales: su tamaño de 1,54B permite iterar en local sobre diálogos multi-turno en inglés antes de migrar a un modelo mayor.
- Generación de código en entornos de prueba: al derivar de Qwen2.5-Coder, puede emplearse para autocompletar fragmentos o sugerir funciones en scripts de desarrollo, siempre con revisión humana.
- Referencia comparativa de la serie Ben: útil para estudiar la evolución hacia Ben 2.0 y Ben 3.0 en trabajos de evaluación de fine-tunings.
- Despliegue en hardware limitado: con 3,1 GB en fp16 y aproximadamente 1,6 GB en cuantización de 8 bits, es viable en GPUs integradas o placas como Jetson para demos offline.
- Generación de texto creativo sin restricciones aparentes: para experimentos de escritura o lluvia de ideas donde se prefiera un modelo sin filtrado documentado, asumiendo la responsabilidad sobre la salida.
- Base para nuevos fine-tunings: al ser Apache-2.0 y pequeño, sirve como punto de partida para ajustes específicos de dominio con Unsloth o LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluación registrada: ni pérdida, ni benchmark, ni comparación con Ben 2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16; alrededor de 1,6 GB en cuantización de 8 bits; en torno a 1 GB en 4 bits (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las de gama alta quedan sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas modernas e incluso en algunas integradas con memoria unificada.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ben1.1-Uncensored | 1,54B | 32.768 | Apache-2.0 | Hugging Face (19 descargas) | Sin evaluación ni receta documentada |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | Apache-2.0 | Hugging Face, ampliamente adoptado | Modelo base; benchmarks publicados por Alibaba |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache-2.0 | Hugging Face, ampliamente adoptado | Variante generalista del mismo tamaño |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache-2.0 | Hugging Face | Alternativa pequeña con evaluación publicada |

La comparación de rendimiento con estas alternativas no está disponible para Ben1.1-Uncensored, ya que no se han publicado métricas. Frente al base Qwen2.5-Coder-1.5B-Instruct, la diferencia principal es el ajuste adicional sin documentar y la supuesta eliminación de filtros, no una mejora medible.

## Limitaciones y advertencias

- Entrenamiento no documentado: sin datasets, hiperparámetros ni curva de pérdida, no es posible saber qué se optimizó ni qué sesgos se introdujeron.
- Sin evaluación: no hay benchmark, pérdida final ni comparación con otros modelos, por lo que no se puede afirmar qué tareas domina.
- Sin filtrado de seguridad documentado: el nombre indica "uncensored" y el repositorio no registra comportamiento de rechazo ni filtrado; la responsabilidad del contenido generado recae en quien lo ejecuta.
- Errores propios de modelos pequeños: hechos incorrectos afirmados con confianza, aritmética débil y memoria efectiva corta.
- Solo inglés: no se garantiza calidad en castellano ni en otros idiomas.
- No apto para uso médico, legal, financiero ni crítico para la seguridad.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder conviene verificar las condiciones del base original.
- Riesgo de alucinación elevado por el tamaño reducido y la ausencia de datos de alineamiento conocidos.
- Adopción muy baja (19 descargas, 1 like): sin comunidad que valide su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emiliosbs/Ben1.1-Uncensored
- Modelo base: https://huggingface.co/unsloth/qwen2.5-coder-1.5b-instruct-bnb-4bit
- Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
