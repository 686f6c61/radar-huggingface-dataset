# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

gemma-4-12B-it-abliterated-4bit-mlx es una cuantizacion en 4 bits del modelo OpenYourMind/gemma-4-12B-it-abliterated-uncensored, una variante "abliterated" de Gemma 4 12B en su version instruct. La ha publicado el usuario divinetribe (Matt Macosko) en formato MLX, el framework de Apple para inferencia en silicio de Apple, con el objetivo de ejecutar el modelo de forma local en Macs sin depender de la nube ni de claves de API.

El modelo conserva la arquitectura Gemma 4 (unified) del original, con 11.959.730.224 parametros (aproximadamente 12B), y se distribuye cuantizado en 4 bits con group size 64, lo que reduce el peso del repositorio a unos 11 GB. Segun la model card, esto permite ejecutarlo con comodidad en un Mac de 32 GB de memoria unificada y de forma ajustada en uno de 24 GB.

La relevancia de esta ficha radica en dos factores: por un lado, es un ejemplo de despliegue on-device de un modelo de ~12B en hardware de consumo Apple; por otro, incorpora la tecnica de "abliteration", que suprime la direccion de rechazo del modelo base para evitar negativas ante peticiones benignas pero controvertidas. El autor advierte explicitamente de que esto no mejora las capacidades del modelo y de que sigue vigente la licencia Gemma de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer; conversion con mlx-vlm |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX), repositorio de 11,0 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint OpenYourMind/gemma-4-12B-it-abliterated-uncensored, que a su vez deriva de Gemma 4 12B instruct. La arquitectura es la de Gemma 4 en su variante "unified", segun los tags del repositorio, y la conversion a MLX se realizo con la herramienta mlx-vlm. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original, mas alla de que se trata de una version instruct.

La innovacion principal respecto al modelo base es la abliteration, aplicada por OpenYourMind: una intervencion sobre los pesos que elimina la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a peticiones benignas pero incomodas. El autor de la cuantizacion subraya que esto no constituye una mejora de capacidades. La cuantizacion a 4 bits con group size 64 es la aportacion de divinetribe y esta pensada para reducir el consumo de memoria en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct de Gemma 4 12B.
- Modo "uncensored": la abliteration suprime la direccion de rechazo, por lo que el modelo no declina peticiones benignas pero controvertidas.
- Ejecucion local en Apple Silicon mediante MLX, sin conexion a la nube ni claves de API.
- Integracion como backend en la pila claude-code-local, que expone una API compatible con Anthropic sobre MLX.
- Capacidades de agente local: la model card lo presenta como uno de los modelos del leaderboard Agent-12 de tareas de agente evaluadas por el sistema de ficheros.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido, aunque el tag "gemma4_unified" y la conversion con mlx-vlm sugieren compatibilidad con el pipeline multimodal de Gemma 4; este extremo no se confirma en la model card.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en la pila claude-code-local apuntando la variable MLX_MODEL al repositorio, de modo que un Mac ejecute tareas de generacion y edicion de codigo sin enviar datos a la nube. Es adecuado por su tamano de 12B y su formato MLX nativo.
- Agente autonomo en el escritorio: al formar parte del leaderboard Agent-12, puede usarse como modelo de razonamiento para tareas de agente evaluadas por el sistema de ficheros (crear, mover y editar archivos), con la ventaja de que todo el estado permanece en la maquina.
- Prototipado de aplicaciones conversacionales en ingles: sirve para iterar sobre prompts y flujos conversacionales en un Mac de 24-32 GB antes de pasar a un despliegue en servidor, gracias a su ventana de contexto (no documentada) y a su naturaleza instruct.
- Investigacion sobre alineamiento y abliteration: permite estudiar como se comporta un modelo de 12B tras eliminar la direccion de rechazo, comparando respuestas con el Gemma 4 original en el mismo hardware.
- Generacion de contenido creativo sin filtros en local: util para escritura de ficcion, guiones o dialogos con tematicas sensibles, donde el modelo base rechazaria peticiones que el usuario considera legitimas.
- Despliegue de un asistente personal offline en un MacBook: con 11 GB de pesos, el modelo cabe en un portatil de Apple Silicon y puede atender consultas puntuales sin coste por token ni dependencia de red.
- Evaluacion comparativa de cuantizaciones: al existir una version de 31B en el mismo catalogo, permite medir en el mismo hardware la relacion entre tamano, latencia y calidad para decidir que tier desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas del leaderboard Agent-12, y tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 11 GB de pesos en 4 bits; la model card indica que funciona con comodidad en un Mac de 32 GB y de forma ajustada en uno de 24 GB, dejando margen para el contexto y el runtime.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (por ejemplo, MacBook Pro con chip M-series Pro o Max). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo Apple: si, en equipos con 24-32 GB de memoria unificada; en un Mac de 16 GB el margen seria muy reducido y no se recomienda.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), la pila claude-code-local y, en general, el ecosistema MLX/MLX-LM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles de forma nativa con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-4bit-mlx (este) | ~12B | no disponible | 4 bits MLX | gemma | Hugging Face, formato MLX |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored (base) | ~12B | no disponible | pesos completos | gemma | Hugging Face |
| Version 31B del catalogo divinetribe (mencionada en la model card) | ~31B | no disponible | 4 bits MLX | gemma | Hugging Face, requiere mas memoria |
| Gemma 4 12B instruct original | ~12B | no disponible | no disponible | gemma | Hugging Face / Google |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo del modelo: puede generar contenido que el Gemma original bloquearia, con el riesgo asociado en entornos de produccion y ante usuarios finales.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion; la cuantizacion a 4 bits puede degradar ligeramente la calidad respecto a los pesos completos.
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo con garantias.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma de Google; la abliteration no exime de cumplirlos.
- Hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales sin reconversion.
- Madurez: el repositorio tiene pocas descargas (2127) y un solo like, por lo que la validacion comunitaria es escasa.
- La model card incluye afirmaciones promocionales (estrellas en GitHub, descargas agregadas) que no constituyen evidencia tecnica del rendimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- MLX: https://github.com/ml-explore/mlx
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
