# moltherm4/ChemLLM-7B-Chat-1_5-SFT

## Resumen

ChemLLM-7B-Chat-1.5-SFT es un modelo de lenguaje especializado en química y ciencia de moléculas, desarrollado por el Shanghai AI Laboratory (AI4Physics Science) y distribuido en Hugging Face bajo el espacio `moltherm4`. Se presenta como el primer modelo de lenguaje de código abierto orientado específicamente a química y ciencia molecular, construido sobre la base de InternLM-2 y ajustado mediante fine-tuning supervisado (SFT) para conversación.

El modelo resuelve el problema de la baja competencia de los LLM generalistas en tareas químicas estructuradas (predicción de propiedades moleculares, razonamiento sobre reacciones, nomenclatura y síntesis), ofreciendo un modelo de 7B parámetros que puede desplegarse localmente. Su relevancia radica en que combina un backbone moderno (InternLM-2) con datos y ajuste específicos de dominio, y en que su licencia permite uso comercial gratuito bajo solicitud.

La ficha se basa exclusivamente en la información pública disponible en la model card y en los metadatos de Hugging Face; muchos detalles técnicos (número exacto de tokens de entrenamiento, benchmarks, cuantizaciones) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en InternLM-2 (familia InternLM) |
| Parametros totales | 7B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican variantes GGUF/AWQ/GPTQ en la información disponible) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | other (código Apache-2.0; pesos abiertos para investigación académica y uso comercial gratuito previa solicitud) |
| Formato de pesos | safetensors (repo de 11,7 GB; no se detalla) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only heredada de InternLM-2, un backbone de la familia InternLM desarrollada por Shanghai AI Laboratory. El ajuste se realiza mediante fine-tuning supervisado (SFT) sobre datos de dominio químico, partiendo de la versión chat 1.5 de ChemLLM. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales al SFT.

La innovación principal no es arquitectónica sino de dominio: el modelo se entrena y ajusta específicamente para tareas de química y ciencia molecular (representación de moléculas, reacciones, propiedades), lo que lo diferencia de los LLM generalistas. La model card menciona que el modelo se construye sobre InternLM-2 y que existe una versión 1.5 con mejoras respecto a la 1.0, pero no se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y chino con orientación a conversación multi-turno.
- Razonamiento y respuesta sobre conceptos químicos y ciencia molecular.
- Manejo de representaciones moleculares (SMILES y similares) según el dominio declarado, aunque la model card no detalla las tareas exactas soportadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la model card menciona un "Agent Chepybara" como demo, pero no detalla capacidades de agente del modelo.
- Capacidades multilingües limitadas a inglés y chino.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de química para investigadores: el modelo puede responder preguntas sobre propiedades moleculares y reacciones en inglés o chino, sirviendo como apoyo en laboratorio y documentación científica.
- Generación y revisión de SMILES: uso en pipelines de quimioinformática para proponer o validar representaciones moleculares, aprovechando el ajuste específico de dominio.
- Educación y tutoría en química: conversaciones multi-turno para explicar conceptos, con la ventaja de estar ajustado en el dominio frente a LLM generalistas.
- Prototipado de herramientas de descubrimiento de fármacos: como componente de un pipeline mayor para generar hipótesis o descripciones de compuestos, siempre con validación humana.
- Extracción de información de literatura química: procesamiento de texto científico en inglés o chino para resumir o estructurar datos, dado el soporte bilingüe.
- Integración en demos y APIs: la existencia de una demo pública (chemllm.org) y una API (api.chemllm.org) facilita su evaluación rápida antes de desplegar localmente.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 7B con pesos abiertos, puede ejecutarse en infraestructura propia para datos sensibles de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de química; el paper asociado (arXiv:2402.06852) podría contenerlas, pero no se han extraído en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 7B en precisión completa (FP16/BF16) se requieren aproximadamente 14-16 GB de VRAM; en cuantización de 8 bits, en torno a 8-10 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales para modelos de 7B, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090/4090 (24 GB) en FP16 y en GPUs profesionales A100/H100 para mayor throughput.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantización, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: no se detallan en la model card; al ser un modelo de la familia InternLM, es compatible con frameworks habituales (vLLM, llama.cpp, Ollama, TGI) siempre que se conviertan los pesos, pero no hay confirmación oficial en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemLLM-7B-Chat-1.5-SFT | 7B | no disponible | Química y moléculas | other (uso comercial gratuito previa solicitud) | Hugging Face, demo y API |
| InternLM-2 (base) | 7B | no disponible en esta ficha | Generalista | open (según versión) | Hugging Face |
| LLM generalistas de 7B (p. ej. Llama, Qwen) | 7B | variable | Generalista | variable | Hugging Face |

La comparativa se limita a señalar que ChemLLM se diferencia por su especialización en química, mientras que los modelos generalistas de 7B ofrecen cobertura más amplia pero menor profundidad en el dominio. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card incluye un disclaimer explícito: el LLM puede generar respuestas incorrectas y el usuario debe revisarlas bajo su propio riesgo.
- Riesgo de alucinación en contenidos químicos: al ser un modelo de 7B ajustado por SFT, puede inventar propiedades, reacciones o estructuras moleculares; se recomienda validación experta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo inglés y chino; no se declara soporte para español.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que dificulta planificar casos de uso con documentos largos.
- Restricciones de licencia: los pesos son abiertos para investigación académica y permiten uso comercial gratuito, pero para aplicar a una licencia comercial o resolver dudas debe contactarse con support@chemllm.org; el código es Apache-2.0.
- Caveat para producción: no se publican benchmarks, cuantizaciones ni guías de despliegue, por lo que la evaluación en producción requiere pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un espejo o una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm4/ChemLLM-7B-Chat-1_5-SFT
- Paper (arXiv): https://arxiv.org/abs/2402.06852
- Paper page en Hugging Face: https://huggingface.co/papers/2402.06852
- Demo: https://chemllm.org/
- Demo chat: https://chemllm.org/#/chat
- API Reference: https://api.chemllm.org/docs
- Noticia de Shanghai AI Lab: https://mp.weixin.qq.com/s/u-i7lQxJzrytipek4a87fw
- Contacto: support@chemllm.org
