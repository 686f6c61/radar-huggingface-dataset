# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` es una conversión cuantizada a 4 bits en formato MLX de un Gemma 4 de 12B parámetros con ajuste de instrucciones y "abliteración" (supresión de la dirección de rechazo aprendida durante el alineamiento). Lo publica el usuario divinetribe, que parte del modelo `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, y lo empaqueta específicamente para ejecución local en Apple Silicon mediante la librería MLX y `mlx-vlm`.

El objetivo es ofrecer un modelo conversacional sin filtros de rechazo, ejecutable en un Mac con 24-32 GB de memoria unificada sin conexión a la nube ni claves de API. El repositorio ocupa 11,0 GB, lo que encaja con una cuantización de 4 bits con grupo de tamaño 64. La arquitectura de origen es Gemma 4 (variante "unified"), y el modelo está orientado a generación de texto en inglés.

Su relevancia actual radica en la combinación de tres factores: un tamaño de 12B manejable en hardware de consumo, una cuantización MLX nativa para el ecosistema de Apple y un ajuste que elimina los rechazos del modelo base, algo demandado por quienes despliegan agentes locales con herramientas como el stack `claude-code-local` del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer; conversión con mlx-vlm |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma (licencia upstream de Google) |
| Formato de pesos | MLX safetensors (librería mlx, pipeline text-generation) |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 en su variante "unified", una arquitectura transformer de la familia Gemma de Google, con ajuste de instrucciones (it) y posterior abliteración realizada por OpenYourMind. La abliteración es una técnica de edición de pesos que identifica y suprime la dirección en el espacio de activaciones asociada a los rechazos, de modo que el modelo deja de negarse ante peticiones benignas pero "edgy" sin necesidad de reentrenamiento completo.

Sobre esa base, divinetribe aplica una cuantización a 4 bits con tamaño de grupo 64 usando MLX, orientada a la inferencia en Apple Silicon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización MLX y la abliteración.

## Capacidades

- Generación de texto conversacional en inglés con ajuste de instrucciones.
- Razonamiento y respuesta a peticiones generales de conocimiento, con supresión de rechazos ante contenido sensible pero no dañino (efecto de la abliteración).
- Ejecución local en Apple Silicon sin conexión a la nube ni claves de API.
- Integración como modelo de agente en el stack `claude-code-local` mediante un servidor MLX con API compatible con Anthropic.
- Compatibilidad con `mlx-vlm` para generación desde línea de comandos.
- Capacidades de visión: el autor indica que el modelo se convirtió con `mlx-vlm` y que forma parte de una colección de modelos "multimodal abliterated MLX vision audio", aunque la model card no detalla las modalidades concretas soportadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la metadata.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede actuar como backend de un agente tipo Claude Code ejecutándose íntegramente en el dispositivo, sin enviar código a servicios externos, gracias a su integración con el servidor MLX de `claude-code-local`.
- Desarrollo y pruebas de agentes en Apple Silicon: sirve como modelo de referencia de 12B para validar pipelines de agentes multi-paso en un portátil con 24-32 GB de memoria unificada antes de escalar a modelos mayores.
- Generación de texto creativo sin filtros: útil para escritura de ficción, guiones o contenido con temáticas sensibles donde los modelos alineados suelen rechazar peticiones legítimas.
- Prototipado de aplicaciones de chat offline: permite construir demos conversacionales que funcionan sin conexión y sin coste de API, con latencia local y privacidad total de los datos.
- Investigación sobre alineamiento y abliteración: permite estudiar el efecto de la supresión de la dirección de rechazo en el comportamiento del modelo comparándolo con el Gemma 4 original.
- Evaluación de cuantización en hardware de consumo: sirve para medir el impacto de la cuantización 4-bit MLX en calidad de respuesta y velocidad frente a versiones de mayor precisión.
- Inferencia de visión en local (si se confirma el soporte multimodal): procesamiento de imágenes y texto en el dispositivo sin subir datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 11,0 GB en disco; el autor indica que funciona cómodamente en un Mac de 24 GB y que es la opción ligera frente al modelo de 31B, que resulta ajustado en 32 GB.
- GPU recomendadas: Apple Silicon (M-series) con al menos 24 GB de memoria unificada; el autor menciona MacBook como plataforma objetivo.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no se indica soporte para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: `mlx-vlm` (generación desde CLI), `mlx-lm` y el servidor MLX del proyecto `claude-code-local`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | 12B | no disponible | MLX 4-bit | Gemma | Hugging Face (1.784 descargas) |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | safetensors (base) | Gemma | Hugging Face |
| Versión 31B de la colección del autor | 31B | no disponible | MLX | Gemma | Hugging Face (colección divinetribe) |

El modelo se distingue de su base por la cuantización 4-bit MLX, que reduce el peso a 11 GB y lo hace viable en Macs de 24 GB, frente a la versión completa de 12B en safetensors. Dentro de la colección del autor, el 31B ofrece mayor capacidad pero requiere más memoria (ajustado en 32 GB), por lo que el 12B es la opción ligera.

## Limitaciones y advertencias

- La abliteración suprime los rechazos del modelo base; esto aumenta el riesgo de generar contenido inapropiado y no constituye una mejora de capacidades.
- Riesgo de alucinación estándar en modelos de 12B, agravado por la cuantización a 4 bits, que puede degradar ligeramente la precisión.
- Idiomas: solo inglés; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia sin verificación.
- Licencia Gemma: el uso está sujeto a los términos de la licencia upstream de Google, incluida su política de uso prohibido; la abliteración no exime de esas obligaciones.
- Formato MLX exclusivo para Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en servidores Linux estándar sin reconversión.
- La model card incluye datos de descargas y estrellas del autor que pueden no coincidir con las métricas actuales del repositorio.
- El recuento de parámetros de 12B procede del nombre del modelo y no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Colección de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Librería MLX: https://github.com/ml-explore/mlx
