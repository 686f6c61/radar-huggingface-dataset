# moolvylabs/Morphy1.1-Chat-3B

## Resumen

Morphy1.1-Chat-3B es un modelo de lenguaje conversacional de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) desarrollado por moolvylabs. Se presenta como un asistente local ligero y de propósito general, orientado a diálogo natural y tareas de procesamiento de texto (redacción, edición, traducción, resumen y estructuración de información), más que a generación de código. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, lo que facilita su uso comercial y su integración en entornos de producción sin restricciones adicionales.

Según los metadatos de Hugging Face, el modelo está construido sobre la arquitectura Qwen2, una familia de transformers decoder-only ampliamente utilizada y con buen soporte en los principales frameworks de inferencia. La model card declara soporte para inglés (en) y ruso (ru), aunque la ficha de Hugging Face marca los idiomas como no disponibles; la información de la model card es la referencia más concreta al respecto.

Su relevancia actual reside en la combinación de tamaño reducido (3B), licencia permisiva y arquitectura estándar: permite desplegar un chatbot funcional en hardware de consumo y en entornos con recursos limitados, con un equilibrio razonable entre calidad conversacional y coste computacional. El repositorio ocupa 6,2 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) y deja margen para cuantizaciones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion estandar (GGUF, GPTQ, AWQ) mediante herramientas externas |
| Idiomas soportados | inglés (en) y ruso (ru) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atención causal estándar. No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de ajuste supervisado (SFT), RLHF o DPO. La model card únicamente describe el posicionamiento del modelo como asistente conversacional compacto, sin detallar el pipeline de entrenamiento ni innovaciones técnicas específicas (no se mencionan decodificación especulativa, atención lineal ni mecanismos híbridos).

El tamaño del repositorio (6,2 GB) es coherente con pesos en bf16/fp16 para 3,09 B de parámetros, sin que se indique la presencia de pesos cuantizados oficiales. Tampoco se documentan la longitud de contexto nativa ni detalles sobre el tokenizador más allá de la familia Qwen2 a la que pertenece.

## Capacidades

- Generación de texto conversacional multi-turno con mantenimiento de contexto.
- Procesamiento de texto: redacción, edición, resumen, traducción y estructuración de información.
- Generación de ideas: lluvia de ideas, esquemas y planes.
- Preguntas y respuestas de propósito general, con explicaciones simplificadas de conceptos.
- Soporte multilingüe limitado a inglés y ruso según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés y ruso en un equipo de sobremesa, gracias a su tamaño de 3B que permite inferencia en CPU o GPU modesta sin depender de la nube.
- Redacción y edición de textos: útil para reescribir correos, informes o publicaciones, con respuestas directas y sin relleno, según el enfoque declarado por el autor.
- Resumen de documentos: adecuado para condensar artículos o actas en entornos con requisitos de privacidad, al poder ejecutarse en local sin enviar datos a terceros.
- Traducción inglés-ruso: la model card declara ambos idiomas, por lo que puede emplearse en traducción bidireccional de textos cotidianos, con la cautela de validar calidad en dominios técnicos.
- Generación de ideas y esquemas: para lluvia de ideas, planes de proyecto o estructuras de contenido en fases tempranas de trabajo creativo.
- Atención al cliente de bajo coste: integrable como primer nivel de respuesta en chats de soporte, con la ventaja de la licencia Apache 2.0 para uso comercial y la posibilidad de desplegarlo en infraestructura propia.
- Prototipado rápido de aplicaciones de chat: al ser un modelo pequeño con arquitectura Qwen2 estándar, sirve como base para validar pipelines de inferencia (vLLM, llama.cpp, Ollama) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,2 GB de pesos, más overhead de activaciones y caché KV; en la práctica, entre 7 y 9 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para uso individual en fp16.
- Cabe en GPU de consumo: sí; en fp16 requiere al menos 8 GB de VRAM (RTX 3060 Ti/4060 Ti de 8 GB o superiores), y en cuantización de 4 bits puede ejecutarse en GPUs de 4-6 GB e incluso en CPU con llama.cpp.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con PyTorch; al ser safetensors de arquitectura Qwen2, es compatible con las herramientas que soportan esa familia.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Morphy1.1-Chat-3B | ~3,09 B | no disponible | Apache 2.0 | Hugging Face (safetensors) | Base Qwen2, idiomas en/ru |
| Qwen2.5-3B-Instruct | ~3,09 B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Hugging Face, Ollama, vLLM | Modelo de referencia de la familia Qwen2.5, con benchmarks publicados |
| Llama-3.2-3B-Instruct | ~3,21 B | 131.072 tokens (según documentación pública de Meta) | Llama 3.2 Community License | Hugging Face, Ollama, vLLM | Multilingüe amplio, licencia con restricciones para grandes despliegues |
| Phi-3.5-mini-instruct | ~3,8 B | 131.072 tokens (según documentación pública de Microsoft) | MIT | Hugging Face, Ollama, vLLM | Enfoque en razonamiento y código, licencia muy permisiva |

Los datos de contexto y licencia de los modelos comparados provienen de su documentación pública; los benchmarks de Morphy1.1-Chat-3B no están disponibles, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos; al ser un modelo derivado de Qwen2 y con datos de entrenamiento desconocidos, puede reproducir sesgos presentes en sus datos.
- Riesgo de alucinación inherente a los modelos de 3B: la precisión en temas factuales, matemáticas y razonamiento complejo será inferior a la de modelos mayores.
- Idiomas limitados a inglés y ruso según la model card; el rendimiento en castellano no está garantizado ni documentado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling fiable sin validación adicional.
- El modelo está orientado explícitamente a conversación y texto, no a código; no debe usarse como asistente de programación sin expectativas ajustadas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento ni sobre el cumplimiento normativo en dominios regulados.
- La longitud de contexto no está publicada; para aplicaciones con documentos largos debe validarse empíricamente antes de producción.
- El modelo tiene muy poca tracción (35 descargas y 2 likes en el momento de la consulta), lo que reduce la evidencia comunitaria sobre su calidad y estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
