# kondurivarun/qwen2.5-1.5b-react-base-sft-grpo

## Resumen

`kondurivarun/qwen2.5-1.5b-react-base-sft-grpo` es un ajuste fino del modelo Qwen2.5-1.5B orientado a razonamiento tipo ReAct (Reasoning + Acting) y uso de herramientas (tool calling). Lo publica el usuario kondurivarun en Hugging Face y se construye en dos fases: primero un SFT (supervised fine-tuning) sobre el modelo base, y después un entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo utilizada habitualmente para mejorar el razonamiento y el seguimiento de instrucciones.

El modelo cuenta con 1.543.714.304 parámetros (aproximadamente 1.500 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 3,1 GB. Está pensado para tareas de agente conversacional, donde el modelo alterna razonamiento interno y llamadas a herramientas en un bucle ReAct. El acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que ejemplifica el pipeline moderno de entrenamiento de agentes pequeños: un modelo de 1.5B parámetros es suficientemente ligero para ejecutarse en hardware de consumo, y el uso de SFT + GRPO con etiquetas think permite obtener comportamientos de razonamiento estructurado sin necesidad de modelos de decenas de miles de millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2) |
| Parámetros totales | 1.543.714.304 (~1.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de la familia Qwen2.5, un transformer decoder-only con atención completa y RoPE. Sobre esa base se aplica un ajuste fino supervisado (SFT) que da lugar al modelo intermedio `kondurivarun/qwen2.5-1.5b-react-base-sft`, y posteriormente un entrenamiento con GRPO, una variante de optimización de política que compara múltiples respuestas generadas para una misma entrada y refuerza las mejores según una recompensa. Esta combinación se emplea habitualmente para mejorar la calidad del razonamiento y la adherencia a formatos estructurados.

La especialización declarada en las etiquetas del repositorio es `react`, `tool-calling` y `agent`, lo que indica que el ajuste está orientado a que el modelo genere trazas de razonamiento y acciones de llamada a herramientas. El entrenamiento se realizó con la librería Unsloth, según la etiqueta `unsloth`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó DPO adicional.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento estructurado tipo ReAct, con alternancia entre pensamiento y acción (etiquetas think).
- Soporte de tool calling / function calling para invocar herramientas externas.
- Comportamiento orientado a agentes y razonamiento multi-paso.
- Capacidad multilingüe limitada: el repositorio declara únicamente inglés.
- No se declaran capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Agentes de consulta a APIs: el modelo puede generar llamadas a funciones en un bucle ReAct, decidiendo qué herramienta invocar y cómo interpretar la respuesta, lo que lo hace adecuado para asistentes que consultan bases de datos o servicios REST.
- Automatización de tareas de soporte técnico: con su formato de razonamiento y tool calling, puede gestionar conversaciones multi-turno donde necesita consultar documentación o sistemas internos antes de responder.
- Prototipado de agentes en local: al tener 1.5B parámetros, permite iterar rápidamente en máquinas de desarrollo sin GPU de datacenter, lo que acelera la experimentación con pipelines de agentes.
- Generación de código asistida con herramientas: puede integrarse en entornos donde el modelo decide ejecutar comandos o consultar un intérprete para resolver problemas de programación.
- Enrutamiento y clasificación de consultas: su tamaño reducido permite usarlo como primera capa de un sistema multi-agente, decidiendo qué subtarea delegar a modelos mayores.
- Investigación sobre RL para agentes: sirve como referencia reproducible de un pipeline SFT + GRPO con Unsloth para estudiar cómo el refuerzo afecta al comportamiento de tool calling en modelos pequeños.
- Evaluación de formatos de razonamiento: útil para comparar la calidad de trazas ReAct generadas por modelos de 1.5B frente a alternativas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache, en torno a 4-5 GB en total.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB; en 4 bits: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en precisión completa, y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversión a GGUF), endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kondurivarun/qwen2.5-1.5b-react-base-sft-grpo | 1.5B | No disponible | ReAct, tool calling, agentes | Apache 2.0 | Gated en HF |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (según documentación de Qwen) | Instrucciones generales | Apache 2.0 | Público en HF |
| Qwen2.5-1.5B (base) | 1.5B | 32K (según documentación de Qwen) | Modelo base | Apache 2.0 | Público en HF |

La comparativa se limita a la familia Qwen2.5 porque el modelo deriva directamente de ella. Los datos de contexto de los modelos Qwen2.5 originales provienen de la documentación pública de Qwen y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa. No se dispone de datos de rendimiento comparativo del ajuste GRPO frente a los modelos base.

## Limitaciones y advertencias

- Sesgos: al ser un ajuste fino sobre Qwen2.5 con datos no documentados, pueden persistir sesgos del modelo base y adquirir sesgos específicos del dataset de SFT y GRPO.
- Riesgo de alucinación: en tareas de agente, el modelo puede inventar llamadas a herramientas o argumentos incorrectos; es necesario validar las salidas antes de ejecutarlas.
- Idioma: el repositorio declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- Contexto: no se ha publicado la longitud de contexto soportada; conviene verificarla antes de usarlo en conversaciones largas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, por lo que no hay evidencia externa de calidad en producción.
- Formato de razonamiento: el modelo genera etiquetas think; los pipelines que lo consuman deben parsearlas correctamente y evitar exponerlas al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-base-sft-grpo
- Modelo base intermedio: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-base-sft
- Qwen2.5-1.5B (modelo original de referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
