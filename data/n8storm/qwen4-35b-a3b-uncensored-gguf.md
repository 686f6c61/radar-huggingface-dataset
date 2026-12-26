# N8STORM/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario N8STORM y generada con la herramienta AtomicChat. Se trata de una variante "uncensored" obtenida mediante abliteración, es decir, la eliminación selectiva de las direcciones de activación asociadas al rechazo, junto con cuantización con matrices de importancia (imatrix). El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de entrada de imagen y texto.

El interés de esta ficha radica en que ofrece el modelo en formato ejecutable con llama.cpp, orientado a despliegue local, con licencia Apache 2.0 heredada del modelo base. La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, si bien el repositorio advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de la etiqueta.

El repositorio tiene un tamaño de 517,5 GB, coherente con la publicación de múltiples variantes de cuantización en un mismo espacio. El modelo fue creado el 26 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "qwen4"; el sufijo A3B sugiere mezcla de expertos, sin confirmar) |
| Parametros totales | No disponible (recuento sin verificar segun el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas; el catalogo enlazado menciona 24 tamanos adicionales en GSQ-RCO) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio etiquetado tambien con safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B: no se especifica si emplea atención completa, atención lineal, estado recurrente o una combinación híbrida, ni el número de capas, cabezas o expertos. La etiqueta "qwen4" y el pipeline image-text-to-text indican que el modelo base es multimodal con entrada de imagen y texto, pero no se documenta el mecanismo de fusión visual.

En cuanto al proceso de derivación, el modelo es una versión abliterada del base: se han eliminado las direcciones de rechazo para reducir las negativas del modelo a peticiiones sensibles, y posteriormente se ha cuantizado con matrices de importancia (imatrix) para preservar la precisión en los canales de mayor activación. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. Tampoco se indica la metodología exacta de abliteración ni el impacto medido sobre capacidades.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas concretos no documentados).
- Entrada multimodal de imagen y texto, según el pipeline declarado image-text-to-text.
- Razonamiento y generación de código: capacidades presumibles por la familia Qwen4, no verificadas en documentación.
- Comportamiento "uncensored": el modelo está modificado para reducir rechazos ante peticiones consideradas sensibles.
- Ejecución local con llama.cpp y formatos derivados (GGUF, GSQ-RCO, MLX, Basalt, Strata, Unlooped).
- No se documenta soporte explícito de tool calling, function calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Investigación sobre abliteración y seguridad de modelos: permite evaluar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles y su tasa de falsos positivos.
- Despliegue local en estaciones de trabajo con llama.cpp: el formato GGUF permite ejecutar el modelo sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite experimentar con consultas sobre imágenes combinadas con texto.
- Estudios de cuantización con imatrix: las múltiples variantes publicadas (incluidas GSQ-RCO y Unlooped) sirven para comparar fidelidad frente a tamaño de archivo.
- Generación de texto sin restricciones de contenido en contextos de red teaming y pruebas de robustez.
- Experimentación en macOS con Apple Silicon mediante la variante MLX enlazada, y en tarjetas RTX 50 mediante la variante Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio advierte explícitamente que no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no especificadas; el autor enlaza variantes para NVIDIA RTX 50 (Basalt) y Apple Silicon (MLX).
- Cabe en GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: llama.cpp; Atomic Chat (aplicación de escritorio open source); servidor API de AIMLAPI; motor Strata; formato GSQ-RCO; MLX para Apple Silicon; Basalt para RTX 50.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | No disponible (etiqueta 35B-A3B) | No disponible | No disponible | Apache 2.0 | Hugging Face (N8STORM) |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para estos modelos en la información proporcionada, por lo que la comparación se limita a disponibilidad y licencia declarada.

## Limitaciones y advertencias

- La abliteración puede degradar capacidades de razonamiento, instrucciones de seguridad y coherencia en tareas complejas; no se aportan métricas de regresión.
- Riesgo de alucinación no cuantificado; el modelo no incluye documentación sobre pruebas de fiabilidad.
- Sesgos conocidos no documentados; al eliminar direcciones de rechazo aumenta la probabilidad de generar contenido dañino, ofensivo o legalmente problemático.
- Licencia Apache 2.0 heredada: permite uso comercial, pero no exime de responsabilidad sobre el contenido generado ni de posibles restricciones derivadas del uso de la variante modificada.
- El recuento de parámetros está marcado como no verificado por el repositorio; no debe usarse para dimensionar hardware.
- Idiomas soportados no documentados.
- Contexto máximo no documentado.
- Repositorio sin descargas ni validación de la comunidad en la fecha de consulta; conviene verificar la integridad de los archivos antes de su uso en producción.
- Variantes "Unlooped" y "GSQ-RCO" indican formatos propietarios o alternativos; su compatibilidad con herramientas estándar no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/N8STORM/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Código de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API de AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
