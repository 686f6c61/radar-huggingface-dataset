# catalyst-cooperative/Qwen3.5-9B-oQ8e-mtp-text

## Resumen

Qwen3.5-9B-oQ8e-mtp-text es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Catalyst Cooperative, una organización que publica datos abiertos sobre el sistema energético de Estados Unidos. La build está pensada exclusivamente para Apple Silicon y para equipos con 16 GB de memoria, con un peso total de 9,8 GB.

Se trata de una variante solo de texto: se ha eliminado el codificador de visión del modelo original, lo que ahorra 0,9 GB y permite dedicar ese margen a pesos de mayor precisión. La cuantización oQ8e se generó con oMLX 0.8.9 a partir de los pesos BF16 originales, usando los datos de calibración incluidos en oMLX. Se conserva la cabeza de predicción multi-token (MTP) para que los servidores compatibles puedan acelerar la generación.

La relevancia de esta ficha es doble: por un lado, documenta una build concreta para evaluar agentes locales en máquinas de 16 GB; por otro, ejemplifica el patrón de cuantizaciones específicas por plataforma (MLX) y por caso de uso (sin visión) que están proliferando en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, esquema oQ8e (oMLX 0.8.9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |
| Libreria | MLX |
| Modelo base | Qwen/Qwen3.5-9B |
| Modo | Solo texto (sin codificador de vision) |
| Tamano del repo | 9,8 GB |
| Cabeza MTP | Conservada |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-9B (tipo de atención, capas, etc.). Esta build es una cuantización post-entrenamiento: parte de los pesos BF16 del modelo original y los convierte a 8 bits mediante oMLX 0.8.9, usando los datos de calibración que distribuye oMLX. No se indica que haya habido entrenamiento adicional.

Las dos decisiones técnicas destacadas son la eliminación del codificador de visión (que reduce el tamaño en 0,9 GB y limita el modelo a texto) y la conservación de la cabeza de predicción multi-token (MTP), pensada para que servidores compatibles puedan acelerar la generación mediante decodificación especulativa con predicciones propias. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y conversación en inglés y otras lenguas; el conjunto exacto de idiomas no está disponible.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, aunque no se publican mediciones en esta ficha.
- Modo de pensamiento: el modelo base Qwen3.5 suele emplear etiquetas think, pero la model card de esta build no lo detalla.
- Predicción multi-token (MTP) conservada, útil para acelerar la decodificación en servidores compatibles.
- Sin capacidades de visión: el codificador de imágenes y vídeo se ha eliminado.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente multi-paso: no confirmadas, aunque es el caso de uso previsto por Catalyst Cooperative.

## Casos de uso

- Agentes locales con skills de datos energéticos: Catalyst Cooperative está desarrollando agent skills (docs.catalyst.coop/agent-skills) para que agentes de IA encuentren y usen sus datos abiertos del sistema energético de EE. UU.; esta build es su candidata para probar esos skills en Macs de 16 GB.
- Asistentes de consulta sobre conjuntos de datos abiertos: el modelo puede ejecutarse en local para responder preguntas sobre esquemas, columnas y relaciones de tablas sin enviar datos a servicios en la nube.
- Automatización de tareas de texto en macOS: al estar en formato MLX, encaja en flujos que usan oMLX y el ecosistema de Apple Silicon, con inferencia local y sin GPU dedicada.
- Evaluación de cuantizaciones: sirve como referencia para medir el impacto de la cuantización oQ8e frente a los pesos BF16 en tareas de texto y en máquinas con 16 GB.
- Servidores de generación con decodificación especulativa: la cabeza MTP conservada permite integrar el modelo en servidores que la aprovechen para reducir la latencia por token.
- Prototipado de agentes con presupuesto de memoria ajustado: para desarrolladores que necesitan un modelo de ~9B ejecutable en un Mac de 16 GB y no requieren entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 9,8 GB de pesos; la model card indica que está pensada para Macs con 16 GB de memoria.
- Plataforma: Apple Silicon con MLX; no está pensada para GPU NVIDIA ni CUDA.
- GPU recomendadas: no se indica un SoC concreto; cualquier Mac con 16 GB o más de memoria unificada.
- Opciones de despliegue: oMLX (directorio de modelos por defecto en ~/.omlx/models) y servidores MLX compatibles; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Descarga: `hf download catalyst-cooperative/Qwen3.5-9B-oQ8e-mtp-text --local-dir ~/.omlx/models/Qwen3.5-9B-oQ8e-mtp-text`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-oQ8e-mtp-text | 9B | No disponible | No | 8 bits oQ8e | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Si | BF16 | Apache 2.0 | General |
| Otras cuantizaciones de Qwen3.5-9B | 9B | No disponible | Si, salvo builds texto | No disponible | Apache 2.0 | No disponible |

La comparativa con modelos de otros laboratorios (por ejemplo, Llama o Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no puede leer imágenes ni vídeo; el codificador de visión se eliminó para ahorrar 0,9 GB.
- Diseñada exclusivamente para Apple Silicon y MLX; no se garantiza funcionamiento en CUDA u otras plataformas.
- La cuantización de 8 bits puede introducir pérdida de precisión en tareas sensibles; no se publican mediciones al respecto.
- El conjunto de idiomas soportados no está documentado en esta ficha.
- La longitud de contexto no está indicada.
- No hay datos de benchmarks ni de sesgos.
- Riesgo de alucinación y comportamientos de tool calling o agentes no verificados en esta build.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar también la licencia del modelo base enlazada por el autor.
- Recuento de parámetros sin verificar; el tamaño de 9,8 GB es el dato firme para planificar memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, así que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/catalyst-cooperative/Qwen3.5-9B-oQ8e-mtp-text
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- Agent skills de Catalyst Cooperative: https://docs.catalyst.coop/agent-skills/
- Issue de referencia: https://github.com/catalyst-cooperative/agent-skills/issues/92
- Perfil del autor: https://huggingface.co/catalyst-cooperative
