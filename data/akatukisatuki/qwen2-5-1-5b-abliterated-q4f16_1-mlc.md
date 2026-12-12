# Akatukisatuki/Qwen2.5-1.5B-abliterated-q4f16_1-MLC

## Resumen

Qwen2.5-1.5B-abliterated-q4f16_1-MLC es una conversión al formato MLC/WebLLM del modelo Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3, publicado por el usuario Akatukisatuki. No se trata de un modelo entrenado desde cero, sino de una compilación de pesos ya existentes (una variante "abliterated" del Qwen2.5-1.5B-Instruct de Alibaba) empaquetada con la cuantización q4f16_1 para su ejecución en navegador mediante WebLLM y en runtime MLC-LLM.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 1.500 millones de parámetros y una ventana de contexto de 32.768 tokens (según la especificación de la familia Qwen2.5-1.5B-Instruct). La particularidad de la variante "abliterated" es que se ha aplicado una técnica de edición de pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo responde a solicitudes que el modelo instruct original tendería a declinar.

Su relevancia práctica es acotada pero concreta: permite ejecutar un modelo de 1,5B cuantizado a 4 bits directamente en el navegador del cliente sin backend, lo que habilita aplicaciones de privacidad por diseño, demos sin coste de inferencia y prototipado rápido. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está redactada en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con RoPE, SwiGLU y RMSNorm; compilado para MLC-LLM |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | q4f16_1 (4 bits de pesos con activaciones en float16), formato MLC |
| Idiomas soportados | no disponible en la model card; la familia Qwen2.5 declara soporte de multiples idiomas, entre ellos ingles y chino |
| Licencia | no disponible en el repositorio; la model card remite a la licencia del modelo base |
| Formato de pesos | MLC (artefactos compilados para MLC-LLM/WebLLM); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas, normalización RMSNorm pre-norm, activación SwiGLU y embeddings posicionales rotatorios. Sobre esa base, el autor del modelo base (Goekdeniz-Guelmez) aplicó una edición de pesos de tipo "abliteration", que consiste en identificar y restar la dirección de activación asociada al rechazo y volver a proyectar los pesos de las capas afectadas. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO en esta variante.

La contribución concreta de este repositorio es la conversión a MLC: se reutilizan la configuración y el tokenizador de mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC y se sustituyen únicamente los pesos, cuantizados a q4f16_1. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal ni modos de razonamiento extendido).

## Capacidades

- Generación de texto conversacional multi-turno en el rango propio de un modelo de 1,5B.
- Razonamiento básico y resolución de problemas sencillos; capacidad limitada en tareas de varios pasos.
- Generación de código de complejidad baja a media, sin garantías de corrección en proyectos grandes.
- Aritmética y matemáticas elementales, con fiabilidad decreciente a medida que aumenta el número de operaciones.
- Respuestas a solicitudes que el modelo instruct original rechazaría, por efecto de la edición abliterated.
- Ejecución en navegador mediante WebLLM con aceleración WebGPU, y en runtime MLC-LLM nativo.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información del repositorio; heredable del formato de chat de Qwen2.5-Instruct, sin verificación documentada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido con etiquetas think: no documentado en esta variante.

## Casos de uso

- Asistente embebido en una aplicación web: el modelo se carga en el navegador del usuario a través de WebLLM y responde sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos estrictos de privacidad.
- Demostraciones y prototipos sin coste de inferencia: al ejecutarse en el cliente, se elimina el gasto de GPU en servidor durante la fase de validación de producto.
- Clasificación y extracción de información en local: tareas de etiquetado de texto, resumen de documentos cortos o extracción de campos estructurados en flujos donde el texto no puede salir del dispositivo.
- Generación de texto de relleno y variaciones: redacción de descripciones, respuestas plantilla o textos auxiliares en herramientas de edición, donde la latencia del navegador es aceptable.
- Filtrado y preprocesado de prompts: uso como primera etapa para reformular o normalizar consultas antes de enviarlas a un modelo mayor en servidor.
- Investigación sobre alineamiento y seguridad: la variante abliterated permite estudiar empíricamente cómo se distribuye la dirección de rechazo en un modelo pequeño y qué efectos tiene su eliminación.
- Aplicaciones offline empaquetadas como PWA: al residir los pesos en caché del navegador, el asistente funciona sin conexión tras la primera carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB en cuantización q4f16_1; la inferencia requiere aproximadamente 1-1,5 GB de memoria de dispositivo, incluyendo caché KV para contextos moderados.
- GPU de escritorio recomendadas: cualquier GPU con soporte WebGPU razonable, como RTX 3060, RTX 4060 o superiores; en servidor, A100 o H100 no aportan ventaja frente a GPUs de gama media por el tamaño del modelo.
- GPU de consumo: cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y en iGPU recientes con WebGPU (por ejemplo, Apple Silicon o Intel Arc integradas), aunque el rendimiento depende del backend.
- Despliegue: WebLLM en navegador (Chrome/Edge con WebGPU), runtime MLC-LLM nativo; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin reconvertir los pesos a otro formato.
- Latencia y throughput: no disponibles; en WebGPU se espera un rendimiento de decodificación del orden de decenas de tokens por segundo en GPU de escritorio, sin cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-abliterated-q4f16_1-MLC (este) | 1,5B | 32.768 | MLC q4f16_1 | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF, MLC | Apache 2.0 (familia Qwen2.5) | Amplia, con versiones MLC oficiales |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Amplia, con soporte en Ollama y llama.cpp |
| Gemma 2 2B Instruct | 2,6B | 8.192 | safetensors, GGUF | Gemma Terms of Use | Amplia, con soporte en Ollama y llama.cpp |

La comparación directa en rendimiento no es posible porque este repositorio no publica benchmarks. Frente a las alternativas, su ventaja es la disponibilidad en formato MLC listo para WebLLM con pesos modificados; su desventaja es la ausencia de licencia declarada y de métricas verificables.

## Limitaciones y advertencias

- La edición abliterated elimina el rechazo aprendido, por lo que el modelo puede generar contenido ofensivo, inseguro o ilegal sin filtros internos; requiere moderación externa en producción.
- Riesgo elevado de alucinación: con 1,5B de parámetros, la fidelidad factual es baja y las respuestas largas tienden a desviarse.
- La licencia no está declarada en el repositorio; la model card remite a la del modelo base, de modo que el uso comercial queda sujeto a verificar la licencia de Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3 y, en última instancia, la de Qwen2.5.
- La model card está en japonés y no documenta idiomas soportados; el rendimiento en castellano no está verificado y probablemente sea inferior al de inglés o chino.
- El formato MLC limita la portabilidad: no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- El repositorio no tiene descargas ni validación comunitaria; no hay evidencia de que la conversión sea correcta más allá de la afirmación del autor.
- El contexto declarado de 32.768 tokens corresponde a la familia base; no se ha verificado que la compilación MLC lo soporte íntegramente en WebLLM.
- Sin pipeline declarado ni evaluación publicada, no es recomendable como dependencia en sistemas críticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Akatukisatuki/Qwen2.5-1.5B-abliterated-q4f16_1-MLC
- Modelo base: https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3
- Configuración y tokenizador de referencia: https://huggingface.co/mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Proyecto WebLLM: https://github.com/mlc-ai/web-llm
