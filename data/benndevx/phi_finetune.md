# benndevx/phi_finetune

## Resumen

Phi-4 GRPO Reasoning Model es un ajuste fino del modelo Phi-4 de Microsoft (14B parámetros) publicado por el usuario benndevx en Hugging Face. El modelo se ha entrenado mediante Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo, utilizando la librería Unsloth para reducir el consumo de memoria durante el entrenamiento. Su objetivo es forzar al modelo a externalizar cadenas de razonamiento estructuradas antes de emitir una respuesta final, empleando para ello etiquetas XML personalizadas: el razonamiento se encapsula en etiquetas denken y la solución en etiquetas answer.

El modelo parte de la base unsloth/phi-4, una versión cuantizada y optimizada del Phi-4 original, y se ha afinado sobre el dataset openai/gsm8k, centrado en problemas matemáticos de primaria. El resultado es un adaptador LoRA (grpo_saved_lora) junto con una exportación cuantizada en formato GGUF (Q4_K_M) lista para su uso en llama.cpp y Ollama. El repositorio ocupa 34,9 GB e incluye checkpoints intermedios del entrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo práctico de ajuste fino con RL sobre un modelo de 14B en hardware de consumo; por otro, advierte de que se trata de un experimento de autor individual con muy poca validación pública (0 likes, 479 descargas) y sin benchmarks formales publicados. El modelo está etiquetado como compatible con endpoints, text-generation-inference y llama.cpp, y declara soporte para inglés, alemán, español y francés, aunque el entrenamiento se ha realizado exclusivamente sobre datos en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Phi-4) con ajuste fino LoRA + GRPO |
| Parámetros totales | 14.659.507.200 (14,66B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Phi-4 soporta 16K, pero no se confirma para este ajuste) |
| Tipos de cuantización | GGUF Q4_K_M (exportación incluida); el adaptador LoRA se puede cargar en 4 bits vía Unsloth |
| Idiomas soportados | en, de, es, fr (declarados; entrenamiento solo en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M), checkpoints intermedios |

## Arquitectura y entrenamiento

El modelo se construye sobre Phi-4, un transformer decoder-only de 14,66B parámetros desarrollado por Microsoft. Sobre esa base se aplica un ajuste fino con LoRA (adaptadores de bajo rango) y posteriormente un entrenamiento de refuerzo mediante GRPO, una variante de PPO que estima la ventaja relativa dentro de un grupo de respuestas generadas para la misma pregunta, eliminando la necesidad de un modelo crítico separado. La implementación se ha realizado con Unsloth, que optimiza el uso de memoria y acelera las iteraciones de RL, permitiendo entrenar en GPUs de consumo.

El dataset de entrenamiento declarado es openai/gsm8k, un conjunto de problemas matemáticos de primaria con soluciones paso a paso. La innovación principal es el formato de salida: el modelo aprende a emitir primero un bloque de razonamiento delimitado por etiquetas denken y después la respuesta final dentro de etiquetas answer. Según la model card, el modelo transita de respuestas directas a cadenas de comparación detalladas; por ejemplo, al comparar 9.11 y 9.9, verifica explícitamente el dígito de las décimas dentro del bloque de pensamiento antes de concluir que 9.9 es mayor. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset más allá de gsm8k, ni si se aplicaron fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto conversacional con formato de chat (etiquetas im_start e im_end).
- Razonamiento estructurado explícito: emite cadenas de pensamiento dentro de etiquetas denken antes de la respuesta final en etiquetas answer.
- Resolución de problemas matemáticos de tipo GSM8K, incluyendo comparaciones numéricas y aritmética básica.
- Razonamiento multi-paso guiado por el formato de etiquetas, lo que facilita la interpretabilidad del proceso.
- Soporte declarado de cuatro idiomas (inglés, alemán, español, francés), aunque el entrenamiento se ha realizado en inglés.
- Compatibilidad con llama.cpp, Ollama y text-generation-inference para despliegue.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking nativo más allá del formato de etiquetas personalizado.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede resolver problemas de aritmética y comparación numérica mostrando el razonamiento paso a paso dentro de las etiquetas denken, lo que permite al estudiante seguir la lógica y detectar errores. Es adecuado por su entrenamiento específico sobre GSM8K.
- Generación de explicaciones interpretables en pipelines educativos: al separar el razonamiento de la respuesta final, un sistema puede extraer y auditar el bloque de pensamiento antes de mostrar la solución al usuario.
- Prototipado de agentes de razonamiento en local: gracias a la exportación GGUF Q4_K_M, se puede desplegar en llama.cpp u Ollama en un portátil o estación de trabajo sin GPU dedicada, útil para experimentar con formatos de razonamiento estructurado.
- Investigación en RL aplicado a LLMs: el repositorio incluye checkpoints intermedios y el adaptador LoRA final, lo que permite reproducir o extender el entrenamiento GRPO con Unsloth en hardware de consumo.
- Evaluación de formatos de salida estructurados: sirve como banco de pruebas para comparar la calidad de respuestas con y sin cadena de razonamiento explícita en tareas de matemáticas.
- Filtrado y verificación de respuestas en entornos de bajo recursos: al ser un modelo de 14B cuantizado a 4 bits, puede integrarse en flujos de validación de cálculos sencillos donde no se dispone de infraestructura en la nube.
- Base para ajustes finos posteriores en otros dominios: al estar liberado bajo licencia MIT y en formato LoRA, es sencillo reutilizarlo como punto de partida para tareas de razonamiento en otros idiomas o materias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe cualitativamente la transición del modelo hacia cadenas de comparación detalladas, sin cifras de accuracy, MMLU, GSM8K ni HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 requiere aproximadamente 29 GB; en cuantización Q4_K_M (GGUF) se reduce a unos 8-9 GB, y en 4 bits vía Unsloth a unos 8 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen o Q8; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en Q4_K_M en GPUs con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070), y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli con el GGUF), Ollama, text-generation-inference, transformers con Unsloth para cargar el adaptador LoRA en 4 bits.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benndevx/phi_finetune | 14,66B | no disponible | LoRA + GRPO sobre gsm8k | MIT | Hugging Face, GGUF incluido |
| microsoft/phi-4 | 14,66B | 16K | SFT + DPO sobre datos sintéticos y web | MIT | Hugging Face, ampliamente validado |
| unsloth/phi-4 | 14,66B | 16K | Base cuantizada de phi-4 | MIT | Hugging Face |
| Qwen2.5-14B-Instruct | 14,7B | 32K | SFT + RLHF | Apache 2.0 | Hugging Face, benchmarks públicos |

El modelo de benndevx se diferencia de phi-4 original por el formato de razonamiento con etiquetas y el ajuste GRPO específico para GSM8K, pero carece de la validación y los benchmarks públicos del modelo base. Frente a Qwen2.5-14B-Instruct, ofrece menor contexto declarado (sin confirmar) y menor documentación de rendimiento, aunque su licencia MIT es más permisiva que Apache 2.0 en algunos contextos corporativos.

## Limitaciones y advertencias

- Entrenamiento limitado a un único dataset (openai/gsm8k) de problemas matemáticos de primaria; el rendimiento en otras tareas puede degradarse respecto al Phi-4 original.
- Sin benchmarks públicos ni evaluaciones independientes: 0 likes y 479 descargas indican escasa validación por parte de la comunidad.
- Riesgo de alucinación en el bloque de razonamiento: el modelo puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente fuera del dominio matemático.
- Soporte multilingüe declarado (en, de, es, fr) pero no verificado: el entrenamiento se ha realizado solo en inglés, por lo que la calidad en español, alemán y francés es incierta.
- Longitud de contexto no confirmada para este ajuste; el formato de etiquetas consume tokens adicionales, reduciendo el espacio efectivo para la respuesta.
- El formato de salida con etiquetas denken y answer requiere parseo específico en producción; no es un formato estándar de chat.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de estas capacidades.
- Licencia MIT permite uso comercial, pero al derivar de Phi-4 conviene revisar los términos del modelo base de Microsoft por si hubiera restricciones adicionales.
- Repositorio de 34,9 GB con checkpoints intermedios: la descarga completa es costosa y puede no ser necesaria si solo se busca el GGUF.
- Fecha de creación futura (2026-11-27) en los metadatos, lo que sugiere posibles inconsistencias en la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benndevx/phi_finetune
- Modelo base: https://huggingface.co/unsloth/phi-4
- Modelo original Phi-4 de Microsoft: https://huggingface.co/microsoft/phi-4
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
