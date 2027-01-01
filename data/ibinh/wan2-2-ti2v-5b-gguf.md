# iBinh/Wan2.2-TI2V-5B-GGUF

## Resumen

Wan2.2-TI2V-5B-GGUF es una cuantización en formato GGUF del modelo Wan-AI/Wan2.2-TI2V-5B, un modelo generativo de vídeo a partir de texto e imagen (text-image-to-video, TI2V) desarrollado por Wan-AI. Lo publica el usuario iBinh como réplica para su uso con FEIT Bot, sin reentrenamiento ni recompresión propia: los ficheros provienen de los repositorios públicos de Hugging Face del modelo original.

El modelo original cuenta con 4.999.787.712 parámetros en precisión completa y está orientado a la generación de clips de vídeo a partir de indicaciones textuales o de una imagen de partida. Esta variante GGUF reduce el peso total del repositorio a 3,4 GB, lo que facilita su ejecución en entornos con memoria limitada frente a los pesos originales en safetensors.

Es relevante porque permite desplegar un generador vídeo textual de casi 5.000 millones de parámetros en hardware de consumo mediante formatos cuantizados compatibles con llama.cpp, manteniendo la licencia Apache-2.0 del modelo base. No obstante, la model card es mínima y no documenta niveles de cuantización concretos, datos de entrenamiento ni evaluación, por lo que la ficha refleja solo lo verificable en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusión/generación de vídeo Wan2.2; no se detalla el bloque interno en la información disponible) |
| Parametros totales | 4.999.787.712 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (no se detallan los niveles de cuantización concretos incluidos en el repo) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la ficha proporcionada. El pipeline declarado es text-to-video y el modelo base Wan-AI/Wan2.2-TI2V-5B pertenece a la familia Wan2.2 de generación de vídeo, orientada a la tarea TI2V (texto a vídeo e imagen a vídeo). El término TI2V en el nombre sugiere soporte para condicionamiento tanto por texto como por imagen inicial.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) no están disponibles en la información aportada. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Esta variante GGUF, según su propia model card, es una réplica sin entrenamiento ni recompresión adicional por parte del autor: los ficheros provienen de los repositorios públicos del modelo original.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo condicionada por imagen (TI2V), según el nombre y el pipeline declarados.
- Soporte de idiomas inglés y chino en las indicaciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta explícitamente el uso en agentes o razonamiento multi-paso.
- No se documentan capacidades de thinking mode, visión de entrada como tarea de análisis, audio ni otras funciones especiales.

## Casos de uso

- Generación de clips cortos para prototipos de vídeo: usar el modelo en local con llama.cpp para producir clips a partir de una indicación de texto en inglés o chino, útil en pruebas de concepto.
- Creación de vídeo a partir de una imagen semilla: emplear el modo TI2V del modelo base para animar una imagen de partida (por ejemplo, un fotograma de producto o un escenario) en demos de marketing.
- Integración en un bot conversacional como el mencionado FEIT Bot: producir contenido audiovisual bajo demanda dentro de un flujo de chat.
- Herramientas educativas y demostraciones: generar material visual breve sin depender de servicios en la nube, aprovechando los 3,4 GB del repo GGUF.
- Experimentación de investigación en cuantización: comparar la calidad de salida del modelo GGUF frente a los pesos originales para estudiar el impacto de la cuantización en tareas de vídeo.
- Pruebas de despliegue en hardware de consumo: evaluar la viabilidad de ejecutar un generador de vídeo de ~5B parámetros en GPUs modestas antes de invertir en infraestructura mayor.
- Flujos de prototipado de storyboard: generar vistas animadas rápidas a partir de descripciones para validar guiones o conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma documentada. A partir de los parámetros (4.999.787.712 ≈ 5B) y del tamaño del repositorio (3,4 GB en GGUF), se puede orientar la estimación a varias unidades de GB de VRAM adicionales para los tensores de activación, pero no hay cifras oficiales en la información aportada.
- GPU recomendadas: no disponible en la información proporcionada. No se especifican modelos de GPU (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: plausible dado el formato GGUF y el tamaño del repo, pero no se documenta hardware de referencia ni rendimiento medido.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y derivados como Ollama o LM Studio; no se documenta compatibilidad con vLLM, TGI u otros motores en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información aportada de datos de benchmarks ni de especificaciones verificables de modelos alternativos de generación de vídeo en GGUF, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GGUF (iBinh) | 4.999.787.712 | No disponible | Apache-2.0 | GGUF | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B (modelo base) | 4.999.787.712 | No disponible | Apache-2.0 | No disponible en esta ficha | Hugging Face |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Model card mínima: el autor no documenta niveles de cuantización, métricas de calidad ni detalles de entrenamiento; la información disponible es muy escasa.
- La model card indica que la variante no ha sido entrenada ni recomprimida por el autor: los ficheros provienen de repositorios públicos de Hugging Face, sin garantía explícita de integridad más allá de la del modelo base.
- Riesgo de alucinación y artefactos visuales: al no haber evaluación publicada, no se conoce la calidad de generación de esta cuantización concreta.
- Idiomas limitados a inglés y chino: no se documenta soporte de español, lo que puede afectar a la calidad de las indicaciones en castellano.
- No se documenta uso comercial más allá de la licencia Apache-2.0 heredada del modelo base; conviene consultar el LICENSE del repositorio original Wan-Video/Wan2.2 antes de uso en producción.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin comunidad que valide su fiabilidad ni mantenimiento.
- Adecuación a producción: sin datos de latencia, calidad ni requisitos de hardware, no es un modelo validado para producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iBinh/Wan2.2-TI2V-5B-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia del proyecto Wan2.2: https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt
