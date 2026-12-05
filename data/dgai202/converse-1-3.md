# dgAI202/Converse-1.3

## Resumen

Converse 1.3 es un modelo de lenguaje de tipo texto desarrollado por dgAI, un proyecto independiente centrado en experimentación con IA y herramientas para desarrolladores. Se trata de un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, por lo que hereda su arquitectura transformer densa y su ventana de contexto de 32.768 tokens. El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,54 mil millones), lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia local.

La relevancia de esta publicación es limitada pero concreta: representa el primer lanzamiento público de la serie Converse de dgAI y establece una base documentada para futuras iteraciones (la hoja de ruta menciona Converse 1.4). El ajuste se realizó con LoRA sobre Qwen2.5-1.5B-Instruct usando Unsloth, con carga en 4 bits para reducir los requisitos de cómputo del entrenamiento. La model card indica que el modelo se distribuye en formato GGUF, pensado para su uso con runtimes de inferencia local compatibles.

Se trata, por tanto, de un modelo de conversación de bajo coste (la etiqueta del autor es "Low-Cost-Conversations"), orientado a entornos con recursos limitados y a desarrolladores que quieran experimentar con un modelo pequeño y de licencia permisiva. No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset de ajuste, lo que limita la evaluación objetiva de su calidad frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (basada en Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (segun la model card; el modelo base soporta mas idiomas, pero el ajuste se declara en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repo contiene safetensors; la model card indica distribucion en GGUF) |

## Arquitectura y entrenamiento

Converse 1.3 emplea una arquitectura transformer densa heredada de Qwen2.5-1.5B-Instruct. En un modelo denso se utilizan todos los parámetros en cada paso de inferencia, a diferencia de las arquitecturas Mixture-of-Experts (MoE), que activan solo un subconjunto de expertos. La model card no detalla la composición interna (número de capas, dimensiones de atención, uso de RoPE, etc.), por lo que esos datos no están disponibles en la información proporcionada.

El ajuste fino se realizó mediante LoRA (Low-Rank Adaptation) con el framework Unsloth y carga del modelo base en 4 bits. La configuración de entrenamiento publicada incluye: rango LoRA de 16, alpha de 16, dropout de 0, longitud máxima de secuencia de entrenamiento de 2.048 tokens y gradient checkpointing de Unsloth. Los módulos objetivo del LoRA son las proyecciones de atención y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. La ventana de contexto de 32.768 tokens es la especificación del modelo base y no debe confundirse con la longitud máxima de secuencia usada durante el ajuste (2.048 tokens).

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste sobre Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo (1,54B parámetros).
- Generación de código y tareas matemáticas sencillas, con el nivel esperable de un modelo de esta escala; no se han publicado evaluaciones específicas.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; el modelo base Qwen2.5 lo soporta, pero el ajuste LoRA puede haber alterado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés; el modelo base soporta más idiomas, pero no hay confirmación de que el ajuste los preserve.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto (entrada y salida).

## Casos de uso

- Asistentes conversacionales locales de bajo coste: el modelo cabe en hardware de consumo y puede ejecutarse con runtimes GGUF (llama.cpp, Ollama) para prototipos de chatbot en máquinas sin GPU dedicada, aprovechando su ventana de 32.768 tokens para conversaciones multi-turno moderadamente largas.
- Clasificación y extracción de información en inglés: con 1,54B parámetros y licencia Apache 2.0, es adecuado para tareas de etiquetado, resumen o extracción de entidades en pipelines por lotes donde el coste por token importa más que la precisión máxima.
- Generación de respuestas en entornos con restricciones de privacidad: al poder desplegarse en local, permite procesar texto sensible sin enviarlo a APIs externas, útil en sectores con requisitos de confidencialidad.
- Prototipado rápido de aplicaciones de IA: sirve como modelo de referencia para validar prompts, flujos de conversación y arquitecturas de aplicación antes de migrar a modelos mayores, gracias a su pequeño tamaño y a la compatibilidad con el ecosistema Qwen.
- Educación y experimentación: investigadores y estudiantes pueden ajustar o evaluar el modelo en hardware modesto, ya que el fine-tuning con LoRA y Unsloth es viable en una sola GPU de consumo.
- Generación de texto asistida en herramientas de desarrollo: integrable en editores o scripts para autocompletar documentación, mensajes de commit o texto técnico en inglés, con la ventaja de la licencia permisiva para su redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización de 4 bits (Q4), aproximadamente 1 GB de pesos más overhead de contexto; en 8 bits, alrededor de 1,6 GB; en FP16, unos 3,1 GB. Estas cifras son estimaciones a partir del número de parámetros y no proceden de la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; para cuantizaciones de 4 bits basta con 2 GB. Una RTX 3060, RTX 4060 o superior es suficiente. GPU de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI son compatibles con el modelo base en safetensors, pero la distribución oficial es GGUF, por lo que la ruta recomendada es llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 1,54B en cuantización 4 bits sobre GPU de consumo, cabría esperar decenas de tokens por segundo, pero se trata de una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Converse 1.3 | 1,54B | 32.768 | Apache 2.0 | GGUF / safetensors | Ajuste LoRA de Qwen2.5-1.5B-Instruct; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base; con evaluaciones publicadas por el equipo Qwen |
| Llama 3.2 1B Instruct | 1,24B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto, licencia con restricciones de uso |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 | Apache 2.0 | safetensors, GGUF | Alternativa pequeña de Hugging Face; contexto menor |

La comparación cuantitativa de rendimiento no está disponible, ya que Converse 1.3 no publica métricas propias. Frente a su modelo base, la única diferencia documentada es el ajuste LoRA con Unsloth, sin evidencia publicada de mejora o degradación.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alineación; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación elevado por su tamaño (1,54B parámetros): no es adecuado para tareas que requieran alta fiabilidad factual sin verificación externa.
- La ventana de contexto de 32.768 tokens es la del modelo base, pero el ajuste se entrenó con secuencias de 2.048 tokens; el rendimiento en contextos largos puede degradarse respecto al modelo original.
- Idioma: la model card declara únicamente inglés; el uso en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- El ajuste LoRA puede haber alterado capacidades del modelo base, como el tool calling o el multilingüismo, sin que se documente el alcance de esos cambios.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero deben respetarse los términos de la licencia del modelo base Qwen2.5-1.5B-Instruct y las atribuciones correspondientes.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar riesgos de contaminación o de sesgos introducidos por los datos de ajuste.
- La model card menciona distribución en GGUF, pero el repositorio contiene safetensors; conviene verificar los archivos disponibles antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgAI202/Converse-1.3
- Repositorio GitHub del autor (modelos Converse): https://github.com/scriptsnsenses-sys/dgAI/tree/main/Models/Converse/Converse%201.3
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
