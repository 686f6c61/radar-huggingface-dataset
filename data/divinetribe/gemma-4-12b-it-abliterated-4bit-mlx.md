# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

gemma-4-12B-it-abliterated-4bit-mlx es una cuantizacion en 4 bits del modelo abliterated Gemma 4 12B de OpenYourMind, empaquetada especificamente para Apple Silicon mediante la libreria MLX. El autor de la conversion y cuantizacion es divinetribe (Matt Macosko), que publica una coleccion de modelos abliterated optimizados para Mac. El modelo resuelve el problema de ejecutar un LLM de 12B parametros en un MacBook con memoria unificada limitada: el repo pesa 11 GB y funciona comodamente en maquinas de 24-32 GB de RAM.

La "abliteracion" es una tecnica que suprime la direccion de rechazo interna del modelo, de modo que no se niega a peticiones benignas pero incomodas. Conviene subrayar que esto no mejora las capacidades del modelo base: es una modificacion de comportamiento, no de rendimiento. La arquitectura subyacente es Gemma 4 (variante "unified" segun el tag del repo), convertida con mlx-vlm, con 11.959.730.224 parametros totales segun los safetensors.

Es relevante ahora porque permite inferencia local, sin nube ni API key, de un modelo de 12B en hardware de consumo Apple. Se integra como drop-in en el stack claude-code-local del mismo autor, que expone una API compatible con Anthropic sobre MLX. La licencia es la Gemma original, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer denso |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de OpenYourMind/gemma-4-12B-it-abliterated-uncensored, que a su vez deriva de Gemma 4 12B instruction-tuned. La arquitectura es la de Gemma 4 en su variante "unified", un transformer denso de aproximadamente 12B parametros. La conversion y cuantizacion se realizaron con mlx-vlm, herramienta del ecosistema MLX de Apple para modelos multimodales y de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de tratarse de un modelo instruction-tuned. La innovacion tecnica destacable de esta ficha concreta es la cuantizacion 4-bit con group size 64 para MLX, que reduce el peso a 11 GB manteniendo el formato safetensors nativo de MLX. La abliteracion, realizada por OpenYourMind, modifica las activaciones para eliminar la direccion de rechazo; no se documentan detalles tecnicos del procedimiento en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento general e instrucciones (modelo instruction-tuned).
- Generacion de codigo y tareas de programacion, con integracion en el stack claude-code-local.
- Modo "uncensored": no rechaza peticiones benignas pero incomodas gracias a la abliteracion.
- Ejecucion 100% on-device en Apple Silicon, sin API key ni conexion a la nube.
- Compatibilidad con el servidor MLX-native de API Anthropic del proyecto claude-code-local.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Vision: el tag indica arquitectura "gemma4_unified" y conversion con mlx-vlm, pero no se documenta soporte de vision en la model card.

## Casos de uso

- Asistente de codigo local en MacBook: se puede apuntar MLX_MODEL al repo y usar el modelo como motor de un agente de codigo on-device mediante el stack claude-code-local, sin enviar codigo a la nube.
- Prototipado de agentes autonomos en Apple Silicon: el modelo cabe en 24-32 GB de memoria unificada, lo que permite iterar sobre tareas de agente con retroalimentacion del sistema de archivos local.
- Inferencia privada de texto sensible: al ejecutarse completamente on-device, es adecuado para procesar documentos o conversaciones que no deben salir del equipo.
- Desarrollo de aplicaciones macOS/iOS con MLX: sirve como modelo de referencia para probar pipelines de generacion de texto integrados en apps nativas de Apple.
- Experimentacion con modelos abliterated: util para investigadores que estudian el comportamiento de modelos sin rechazo en entornos controlados y locales.
- Sustitucion de API en pruebas offline: permite desarrollar y testear flujos conversacionales sin coste de API ni latencia de red, usando la API compatible con Anthropic del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~11 GB para los pesos en 4-bit; se recomienda un minimo de 24 GB de memoria unificada y funciona comodamente en 32 GB.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; la model card menciona explicitamente MacBook de 24 GB y 32 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y esta pensado para Apple Silicon; no se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo Apple: si, en chips M-series con 24 GB o mas.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), mlx-lm, y el servidor MLX-native de claude-code-local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-4bit-mlx (este) | ~12B | no disponible | 4-bit MLX | gemma | Apple Silicon |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | ~12B | no disponible | completa | gemma | generica |
| Gemma 4 12B it (original) | ~12B | no disponible | completa | gemma | generica |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de otros fabricantes. La diferencia principal frente al modelo base es el formato MLX 4-bit y la orientacion a Apple Silicon; frente al Gemma 4 original, la abliteracion y la ausencia de rechazo.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que puede producir contenido inapropiado; no es una mejora de capacidad y requiere uso responsable.
- Riesgo de alucinacion inherente a los modelos de ~12B; no se documentan evaluaciones de fidelidad.
- Idioma limitado al ingles segun la metadata; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana grande en produccion sin verificarla.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, incluida la politica de uso aceptable; la abliteracion no exime de cumplirla.
- Formato MLX exclusivo para Apple Silicon; no es desplegable en CUDA ni en servidores x86 sin reconversion.
- Modelo de la comunidad (divinetribe / OpenYourMind), sin garantias de soporte ni mantenimiento; verificar la integridad de los pesos antes de usarlo en produccion.
- La model card incluye enlaces de apoyo economico y datos de contacto del autor; no constituyen aval tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repo claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- MLX: https://github.com/ml-explore/mlx
