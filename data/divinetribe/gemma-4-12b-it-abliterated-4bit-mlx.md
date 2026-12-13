# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

gemma-4-12B-it-abliterated-4bit-mlx es una cuantización de 4 bits en formato MLX del modelo OpenYourMind/gemma-4-12B-it-abliterated-uncensored, una variante "abliterated" (con la dirección de rechazo suprimida) de Gemma 4 12B en su variante instruct. El modelo lo publica divinetribe (Matt Macosko), un desarrollador independiente centrado en inferencia local sobre Apple Silicon, y está empaquetado específicamente para ejecutarse en Macs mediante la librería mlx-vlm.

El problema que resuelve es doble: por un lado, ofrece una versión sin filtros de rechazo para casos de uso donde las negativas del modelo base resultan un obstáculo (investigación sobre alineamiento, generación creativa sin restricciones, pruebas de robustez); por otro, lo hace en un formato de 4 bits que ocupa unos 11 GB y cabe en un Mac de 24-32 GB de memoria unificada, sin nube ni clave de API.

La relevancia actual es práctica: es una de las pocas builds MLX de un Gemma 4 12B abliterated, pensada como drop-in para la pila claude-code-local del mismo autor, que permite ejecutar agentes de código totalmente en local sobre Apple Silicon. El modelo base es Gemma 4 (arquitectura "unified"), con 11.959.730.224 parámetros reales según los safetensors, licencia Gemma y soporte declarado únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer denso; conversión con mlx-vlm |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors en formato MLX; librería mlx |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits (group size 64) del checkpoint OpenYourMind/gemma-4-12B-it-abliterated-uncensored, que a su vez deriva de Gemma 4 12B instruct. La arquitectura subyacente es la de Gemma 4 en su variante "unified", un transformer denso de aproximadamente 12 000 millones de parámetros. La conversión y cuantización se realizaron con mlx-vlm, la herramienta de MLX para modelos multimodales, lo que sugiere que el checkpoint conserva la estructura completa del modelo original empaquetada para el runtime de Apple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; la model card no los detalla. La innovación técnica destacable es el proceso de "abliteration" aplicado por OpenYourMind: una modificación de los pesos que suprime la dirección interna asociada al rechazo de peticiones, de modo que el modelo deja de negarse a solicitudes benignas pero incómodas. El autor advierte explícitamente de que esto no es una mejora de capacidades, sino únicamente la eliminación del comportamiento de rechazo. La cuantización a 4 bits con group size 64 es la aportación de divinetribe y reduce el peso del repositorio a unos 11 GB.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones (variante instruct del modelo base).
- Generación de código, presumiblemente heredada de Gemma 4, aunque no verificada en la model card.
- Sin filtros de rechazo para peticiones benignas pero "edgy" gracias a la abliteration.
- Integración como backend en la pila claude-code-local mediante un servidor compatible con la API de Anthropic sobre MLX.
- Ejecución totalmente local y on-device en Apple Silicon, sin nube ni claves de API.
- Capacidades multimodales potenciales por el uso de mlx-vlm en la conversión, aunque no confirmadas explícitamente.
- Soporte de tool calling y agentes multi-paso: no confirmado en la información disponible; el autor lo posiciona como "fighter" en un leaderboard de agentes locales, lo que sugiere uso agéntico, pero sin datos técnicos.

## Casos de uso

- Agentes de código locales: el modelo está diseñado como drop-in para claude-code-local, apuntando la variable MLX_MODEL al repositorio, de modo que se puede ejecutar un agente de programación completamente en un Mac sin enviar código a la nube.
- Investigación sobre alineamiento y robustez: la variante abliterated permite estudiar cómo cambia el comportamiento del modelo al suprimir la dirección de rechazo, comparando respuestas con el Gemma 4 original.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido con temáticas sensibles donde los rechazos del modelo base interrumpen el flujo, ejecutándose en local por privacidad.
- Prototipado rápido en Mac: con 11 GB y compatibilidad con Macs de 24 GB, sirve para probar prompts y pipelines de generación de texto en un portátil sin infraestructura GPU.
- Procesamiento de texto privado: al ejecutarse on-device, es adecuado para resumir o transformar documentos confidenciales que no pueden salir del equipo.
- Evaluación comparativa de modelos locales: útil como fila en benchmarks de agentes sobre Apple Silicon (el autor mantiene el leaderboard Agent-12), comparando su rendimiento frente a otros modelos MLX del mismo catálogo.
- Sustitución de API en desarrollo: para desarrolladores que quieren iterar sobre una app basada en la API de Anthropic sin coste por token, usando el servidor MLX nativo del ecosistema claude-code-local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput; solo remite al leaderboard externo Agent-12 del autor, cuyos datos no se proporcionan aquí.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 11 GB para los pesos en 4 bits; el autor indica que funciona cómodamente en un Mac de 24 GB y con holgura en uno de 32 GB (donde el Gemma 4 31B del mismo catálogo va justo).
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 24 GB o más; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), mlx-lm y el servidor MLX-compatible con la API de Anthropic de claude-code-local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | ~12B | no disponible | MLX 4-bit | gemma | Hugging Face, 2.284 descargas |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored (base) | ~12B | no disponible | safetensors | gemma | Hugging Face |
| Gemma 4 31B abliterated MLX (mismo catálogo divinetribe) | ~31B | no disponible | MLX | gemma | Hugging Face; requiere más memoria (ajustado en 32 GB) |
| Llama 3.3 70B abliterated MLX (mismo catálogo) | ~70B | no disponible | MLX | llama | Hugging Face; solo para Macs de gama alta |

La comparativa se limita al ecosistema del propio autor porque no se dispone de datos de rendimiento que permitan contrastar con alternativas de otros formatos. La diferencia clave frente al base es el tamaño (11 GB frente al checkpoint completo) y el runtime (MLX frente a safetensors genéricos); frente a los modelos mayores del catálogo, la ventaja es el menor requisito de memoria a costa de capacidad.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, pero no mejora las capacidades: el modelo puede responder a peticiones que el Gemma original rechazaría, con el riesgo asociado de contenido inapropiado o dañino.
- Riesgo de alucinación inherente a un modelo de 12B; no se han publicado evaluaciones de fidelidad factual.
- Soporte de idiomas declarado únicamente en inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; la abliteration no altera estos términos.
- La cuantización a 4 bits puede degradar la calidad respecto al checkpoint original; no se han publicado comparativas de calidad entre ambos.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para tareas de contexto largo.
- Formato MLX exclusivo para Apple Silicon: no es desplegable en vLLM, TGI, llama.cpp ni GPUs NVIDIA sin reconversión.
- Modelo de autor independiente con 1 like y 2.284 descargas: menor validación comunitaria que los lanzamientos oficiales; conviene auditar el comportamiento antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- MLX (Apple): https://github.com/ml-explore/mlx
- Software del autor: https://nicedreamzwholesale.com/software/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
