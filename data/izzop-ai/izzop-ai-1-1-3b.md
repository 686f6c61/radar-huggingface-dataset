# Izzop-AI/izzop-ai-1.1-3b

## Resumen

izzop ai 1.1 (3B) es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct desarrollado por los equipos tixcon y lowyk y publicado bajo el identificador Izzop-AI/izzop-ai-1.1-3b. Hereda la arquitectura transformer de Qwen2.5 con 3.085.938.688 parámetros, una ventana de contexto de hasta 32.768 tokens (según la especificación de la familia base) y está orientado a conversación en ruso e inglés.

El modelo se distribuye en formato FP16 (safetensors) y en tres cuantizaciones GGUF (Q8_0, Q6_K y Q4_K_M), pensadas para su ejecución local mediante Ollama, llama.cpp y otros motores compatibles. Su interés práctico radica en ofrecer una alternativa ligera y de licencia Apache 2.0, ejecutable en tarjetas gráficas de consumo, para tareas de generación de texto y conversación en ruso, un idioma con menos oferta de modelos abiertos de este tamaño.

No se han publicado detalles sobre el procedimiento de ajuste, el volumen de datos adicionales utilizados ni evaluaciones comparativas, por lo que la caracterización técnica se apoya principalmente en la arquitectura heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Qwen2.5-3B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | FP16, GGUF Q8_0, GGUF Q6_K, GGUF Q4_K_M |
| Idiomas soportados | ruso, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen2.5-3B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con 3.085.938.688 parámetros, atención causal estándar y tokenizador multilingüe de Qwen2.5. Al derivar directamente de la versión Instruct, conserva por herencia las capacidades de seguimiento de instrucciones y conversación del modelo base, aunque la model card no documenta cambios estructurales ni modificaciones de la ventana de atención.

Los detalles del ajuste no están publicados: no se indica el número de tokens adicionales utilizados, la composición del dataset de fine-tuning, si se aplicó RLHF o DPO, ni la hiperparametrización empleada. Tampoco se especifica qué porcentaje de los datos de ajuste corresponde a ruso frente a inglés, ni si se realizaron procesos de alineación posteriores al ajuste supervisado. El autor únicamente señala que el modelo fue entrenado por los equipos tixcon y lowyk sobre la base Qwen 2.5 (3B).

## Capacidades

- Generación de texto y conversación multi-turno en ruso e inglés, con seguimiento de instrucciones heredado de Qwen2.5-3B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad moderada, acorde a un modelo de 3B parámetros.
- Generación de código y conocimiento técnico procedente del entrenamiento del modelo base, aunque el ajuste está orientado a chat.
- Ejecución local en CPU y GPU mediante GGUF en llama.cpp u Ollama, y en GPU con transformers o TGI.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y con text-generation-inference.
- Capacidades de tool calling o uso de agentes: no disponibles de forma documentada en la model card; las del modelo base no se garantizan tras el fine-tune.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno en ruso con un coste de inferencia bajo gracias a sus 3B parámetros, y la cuantización Q4_K_M de ~2,0 GB permite desplegarlo en una única GPU de consumo.
- Asistente conversacional embebido en aplicaciones locales: con el GGUF Q8_0 (~3,2 GB) se puede integrar un chatbot bilingüe ruso-inglés en dispositivos sin conexión mediante Ollama o llama.cpp.
- Prototipado rápido de chatbots con Ollama: el comando `ollama run hf.co/tixcon/izzop-ai-1.1-3b:Q4_K_M` permite disponer de un endpoint de conversación en minutos, útil para validar flujos antes de pasar a modelos mayores.
- Generación de texto en ruso para herramientas internas: redacción asistida de correos, resúmenes de documentos en ruso o normalización de consultas de usuario en un pipeline de datos.
- Clasificación y etiquetado ligero: uso como modelo generativo para asignar categorías o extraer campos estructurados en un corpus ruso con latencia mínima.
- Evaluación comparativa de fine-tunes en ruso: como referencia de partida frente a Qwen2.5-3B-Instruct original para estudiar el efecto de ajustes específicos de idioma en modelos de 3B.
- Ejecución en entornos con presupuesto reducido de VRAM: con Q4_K_M (~2,0 GB) cabe en GPUs de 4 GB y en CPU con cuantizaciones GGUF, lo que lo hace viable para portátiles o servidores sin aceleradora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB de pesos más overhead de KV cache y activaciones (entre ~7 y ~9 GB según longitud de contexto).
- GGUF Q8_0 (~3,2 GB): cabe en GPUs de 4-6 GB de VRAM.
- GGUF Q6_K (~2,6 GB): cabe en GPUs de 4 GB de VRAM.
- GGUF Q4_K_M (~2,0 GB): cabe en GPUs de 3-4 GB de VRAM o en CPU con 4 GB de RAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 para mayor margen de contexto; A100 o H100 solo si se requiere concurrencia alta.
- Cabe en GPUs de consumo prácticamente en cualquier modelo de 4 GB o más en cuantizaciones Q4_K_M, Q6_K y Q8_0; FP16 requiere al menos 8 GB.
- Opciones de despliegue: Ollama, llama.cpp, transformers, text-generation-inference y servidores compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la información publicada. En un modelo de 3B en cuantización Q4_K_M se espera una latencia por token baja en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| izzop-ai-1.1-3b | 3.085.938.688 | no disponible en model card (herencia Qwen2.5: hasta 32.768) | ru, en | Apache 2.0 | safetensors, GGUF | Fine-tune de Qwen2.5-3B-Instruct orientado a conversación en ruso |
| Qwen/Qwen2.5-3B-Instruct | 3.085.938.688 | hasta 32.768 tokens | multilingüe (incluye ru, en y otros) | Apache 2.0 | safetensors, GGUF (comunidad) | Modelo base; referencia obligada para comparar el efecto del fine-tune |
| Llama 3.2 3B Instruct | 3.210.000.000 (aprox.) | hasta 131.072 tokens | multilingüe (soporte parcial de ruso) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con contexto mucho mayor, pero licencia con restricciones adicionales |
| Gemma 3 4B (previa) | no disponible | no disponible | multilingüe | Gemma Terms of Use | safetensors, GGUF | Alternativa cercana en tamaño; licencia distinta a Apache 2.0 |

Comparativa basada en especificaciones conocidas de modelos de la misma categoría; no hay datos de rendimiento comparativos publicados para izzop-ai-1.1-3b.

## Limitaciones y advertencias

- Los detalles del fine-tune no están documentados: no se sabe qué datos se usaron ni si el ajuste degradó capacidades del modelo base, por lo que conviene validar en tareas reales antes de producción.
- Riesgo de alucinación presente, como en cualquier modelo de 3B parámetros; no hay evaluaciones publicadas que lo cuantifiquen.
- No hay resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) que permitan estimar su rendimiento frente al base o a alternativas.
- El soporte idiomático declarado se limita a ruso e inglés; otros idiomas pueden degradarse respecto a Qwen2.5-3B-Instruct original.
- La model card no especifica el soporte de tool calling ni de agentes; no debe asumirse su disponibilidad sin pruebas.
- Licencia Apache 2.0, permisiva para uso comercial, con la obligación de conservar avisos de licencia y atribución.
- La ventana de contexto efectiva no está confirmada en la model card; un ajuste podría haberla modificado respecto a los 32.768 tokens del base.
- El modelo es de reciente publicación (diciembre de 2026) y con pocas señales de comunidad (1 like en el Hub); existe riesgo de mantenimiento limitado o de retirada.
- El contenido visual de la model card corresponde a material promocional del autor y no a documentación técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Izzop-AI/izzop-ai-1.1-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Referencia de ejecución en Ollama (comando indicado en la model card): `ollama run hf.co/tixcon/izzop-ai-1.1-3b:Q4_K_M`
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
