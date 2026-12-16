# dendriteholdings/Ingot-VIII-35B

## Resumen

Ingot-VIII-35B es un modelo de lenguaje publicado por dendriteholdings como espejo público del ganador de una competición de cuantización en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se aproxima a él. El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35B de parámetros nominales, del que este repositorio ofrece una versión cuantizada en formato GGUF.

La relevancia del modelo es fundamentalmente metodológica: no es un modelo entrenado desde cero, sino el resultado de un proceso competitivo de cuantización evaluado con una métrica objetiva de divergencia KL frente al profesor en BF16. En su evaluación ganadora obtuvo una KL de 0,14998 por token de respuesta frente a 0,16933 del modelo que desbancó, lo que documenta de forma cuantitativa la fidelidad de la cuantización.

El repositorio tiene un tamaño de 20,0 GB y los metadatos del Hub indican 55.518.065.792 parámetros totales en los pesos. La ejecución requiere un fork específico de llama.cpp (DendriteLabs), ya que llama.cpp estándar no soporta el layout del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantización concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-VIII-35B.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del profesor Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. No se ha entrenado desde cero: los pesos son la subida del minero, byte a byte, y el proceso de producción consiste en cuantizar el profesor y evaluar la fidelidad de la copia. La métrica de selección es la divergencia KL(profesor ‖ modelo) de las distribuciones del siguiente token sobre los tokens de respuesta de cada dominio, ponderando los dominios por su peso en las muestras; cuanto menor, más fiel es la copia.

La evaluación que coronó a este modelo arrojó una KL de 0,14998 frente a 0,16933 del modelo anterior. No se dispone de información sobre el número de tokens de entrenamiento del profesor, la composición del dataset ni si hubo fases de RLHF o DPO, ya que este repositorio solo documenta el proceso de cuantización. Como innovación técnica destacable, el modelo se ejecuta con decodificación especulativa de tipo n-gram (`--spec-type ngram-mod`) en el fork de llama.cpp de DendriteLabs, y admite un proyector multimodal opcional para entrada de imágenes.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones específicas en este repositorio.
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Decodificación especulativa n-gram para acelerar la inferencia.
- Capacidad multimodal opcional: admite entrada de imágenes si se añade el proyector `Ingot-genesis-35B-Q2-mmproj` (Q8_0 o BF16), aunque la calidad de imagen no está evaluada.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia pública de una cuantización ganadora en competición, útil para investigadores que comparan métodos de cuantización midiendo KL frente a un profesor BF16.
- Despliegue local en estaciones de trabajo con GPU: al estar en GGUF y ejecutarse con llama-server, puede levantarse en un equipo con GPU consumer o profesional siguiendo el fork de DendriteLabs, con decodificación especulativa n-gram para reducir latencia.
- Asistente conversacional autoalojado: el pipeline `conversational` y la plantilla de chat con `--jinja` permiten integrarlo en un chatbot interno sin depender de APIs externas.
- Experimentación con modelos MoE cuantizados: útil para estudiar el comportamiento de un MoE de 35B nominales en formato GGUF y medir el impacto de la cuantización en tareas de generación.
- Prototipado multimodal: añadiendo el proyector mmproj de genesis se puede probar entrada de imágenes en un pipeline local, asumiendo que la calidad no está validada.
- Reproducción de benchmarks de fidelidad: el repositorio documenta el comando y el commit exactos (`40e2018`) para reproducir la evaluación con la que el modelo fue coronado.
- Integración en pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` facilita su exposición tras una API compatible con OpenAI mediante llama-server.

## Benchmarks y rendimiento

| Metrica | Ingot-VIII-35B | Modelo anterior (king) |
|---|---|---|
| KL(profesor ‖ modelo), evaluación ganadora | 0,14998 | 0,16933 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica documentada es la divergencia KL frente al profesor BF16 en la evaluación de Ingot.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,0 GB, por lo que se necesita al menos ~20 GB de VRAM para cargar los pesos completos en GPU; con descarga parcial a CPU (`-ngl` menor que 99) el requisito baja a costa de latencia.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con 24 GB o más (RTX 4090, RTX A6000) para carga completa; en GPUs de 16 GB o menos será necesario offload parcial.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con carga completa; en GPUs de 16 GB solo con offload parcial.
- Opciones de despliegue: llama.cpp fork de DendriteLabs en el commit `40e2018` con `llama-server -m Ingot-VIII-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estándar no ejecuta este archivo. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible. Se recomienda `--spec-type ngram-mod` (decodificación especulativa n-gram) para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-35B | 55.518.065.792 (metadatos Hub) | no disponible | KL 0,14998 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (profesor) | 35B nominales (A3B) | no disponible | referencia BF16 | no disponible | Hugging Face |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face, incluye proyector mmproj |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (MoE de ~35B cuantizados).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); llama.cpp estándar no ejecuta el archivo, lo que limita la portabilidad y el soporte a largo plazo.
- El modelo es una cuantización del profesor, no un modelo entrenado: la fidelidad está medida solo en la evaluación de Ingot (KL 0,14998), sin benchmarks estándar publicados.
- La capacidad multimodal es experimental: el proyector mmproj fue creado para genesis, no para estos pesos, y la calidad de imagen no está evaluada.
- Riesgo de alucinación y sesgos: no documentados en el repositorio; al heredar el comportamiento del profesor Qwen4-35B-A3B, arrastra los sesgos de este.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe concreto.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificarla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Los pesos son la subida del minero byte a byte; el crédito y la responsabilidad del contenido corresponden al minero.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VIII-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector mmproj Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector mmproj BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
