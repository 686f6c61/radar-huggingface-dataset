# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

`gemma-4-12B-it-abliterated-4bit-mlx` es una cuantizacion en 4 bits (group size 64) para MLX de un Gemma 4 de 12.000 millones de parametros en variante instruct y "abliterated", es decir, con la direccion de rechazo suprimida mediante tecnicas de abliteracion. Lo publica el usuario divinetribe, que convierte y cuantiza el modelo base `OpenYourMind/gemma-4-12B-it-abliterated-uncensored` (quien realizo la abliteracion) para que funcione en Apple Silicon mediante el framework MLX. El objetivo es disponer de un modelo conversacional local en Mac, sin nube ni claves de API, dentro de un presupuesto de memoria de alrededor de 11 GB.

El modelo se posiciona como la variante ligera del catalogo de divinetribe: segun la model card, funciona con holgura en un Mac de 24 GB y con comodidad en uno de 32 GB, donde la version de 31B resulta ajustada. Emplea la arquitectura Gemma 4 (unified) y se ha convertido con mlx-vlm, por lo que el paquete sirve como sustituto directo en el stack claude-code-local, que expone una API compatible con Anthropic sobre MLX nativo.

Su relevancia ahora es practica: ofrece una alternativa local y sin censura a APIs propietarias para tareas conversacionales en equipos de sobremesa Apple, con un peso de repositorio de 11,0 GB y 1.713 descargas registradas en Hugging Face. La model card advierte explicitamente de que la abliteracion no mejora capacidades, solo elimina el rechazo ante peticiones benignas pero sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), convertida con mlx-vlm |
| Parametros totales | 12B (segun nombre del modelo; dato no verificado en la card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con group size 64 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (MLX), tamano del repo 11,0 GB |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | OpenYourMind/gemma-4-12B-it-abliterated-uncensored |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 4 en su variante unificada, segun indica la model card, y el paquete se ha convertido con `mlx-vlm`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La innovacion principal de esta publicacion no es arquitectonica, sino de distribucion: se cuantiza el modelo base a 4 bits en MLX con group size 64, reduciendo el peso a un repositorio de 11,0 GB para permitir inferencia en memoria unificada de Apple Silicon.

El proceso de abliteracion, realizado por OpenYourMind sobre la version instruct de Gemma 4, suprime la direccion de rechazo del modelo para que no decline peticiones benignas aunque resulten incomodas. Tal como matiza el autor, no se trata de una mejora de capacidad: es una modificacion del comportamiento ante solicitudes, y el usuario sigue sujeto a la licencia Gemma original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Integracion con `mlx-vlm`, lo que sugiere soporte para entrada multimodal dentro del pipeline de Gemma 4 unificada, aunque la model card no detalla que modalidades concretas acepta.
- Ejecucion completamente local en Apple Silicon, sin dependencia de nube ni de API keys.
- Uso como sustituto directo en el stack `claude-code-local`, que expone una API compatible con Anthropic sobre MLX nativo.
- Comportamiento "uncensored": reduce los rechazos ante peticiones benignas pero sensibles.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: se puede ejecutar con `python -m mlx_vlm.generate` como sustituto de una API en la nube, manteniendo datos sensibles fuera de proveedores externos y aprovechando que la cuantizacion 4-bit cabe en aproximadamente 11 GB de memoria unificada.
- Sustituto de backend en `claude-code-local`: la model card indica que este repositorio es un drop-in del stack de Claude Code Local apuntando `MLX_MODEL` a esta ruta, útil para equipos que quieren un agente de programacion 100 % local sobre Apple Silicon.
- Prototipado de agentes en portatil: la arquitectura Gemma 4 unificada y la conversion con mlx-vlm permiten experimentar con flujos de razonamiento y agentes antes de escalar a un servidor, sin coste de inferencia externa.
- Procesamiento de documentos internos en sectores regulados: al ejecutarse en el propio Mac y sin telemetria de un proveedor externo, encaja en entornos donde enviar texto a la nube no es viable, siempre que se respete la licencia Gemma.
- Investigacion sobre alineacion y abliteracion: este modelo permite comparar el comportamiento de un Gemma 4 12B instruido frente a su version abliterated y cuantizada, por ejemplo midiendo la tasa de rechazos y la deriva de calidad en tareas de evaluacion.
- Demostraciones offline en eventos y talleres: la ausencia de dependencias de red o API hace que sea util para sesiones practicas en portatil, siempre que las tareas sean en ingles y no requieran contexto muy largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 11 GB de peso en disco segun la model card; el autor la describe como "11 GB and happy on a 24 GB Mac". En Apple Silicon esta memoria se reparte de la memoria unificada del sistema.
- GPU recomendadas: chips Apple Silicon (M-series) con al menos 24 GB de memoria unificada; con 32 GB se indica que corre con comodidad. No hay datos para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No es directamente ejecutable en RTX 4090 u otras GPU CUDA sin reconvertir el modelo a otro formato.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`) y el stack `claude-code-local` con servidor compatible con la API de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-4bit-mlx (este) | 12B | no disponible | 4-bit MLX (safetensors) | Gemma | Hugging Face, 1.713 descargas |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | no disponible | Gemma (heredada) | Hugging Face (modelo base) |
| Variante 31B del catalogo divinetribe | 31B | no disponible | MLX (segun coleccion) | Gemma | Hugging Face, no ejecutable comodamente en Mac de 32 GB segun la card |

No hay datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a tamano, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo: el modelo puede responder a peticiones sensibles que el Gemma 4 original rechazaria. El autor recomienda uso responsable.
- La abliteracion no es una mejora de capacidad; la card indica explicitamente que no incrementa el rendimiento en tareas.
- Idiomas: etiquetado solo para ingles (`language: en`). No hay garantia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no especificada en la card, lo que dificulta planificar despliegues que dependan de ventanas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calidad en la informacion disponible.
- Licencia Gemma: se hereda la licencia del modelo base; cualquier uso comercial debe cumplir los terminos de Gemma, que incluyen politicas de uso prohibido. No es una licencia permisiva tipo Apache o MIT.
- Formato MLX: no es portable a GPU CUDA ni a servidores Linux sin reconvertir los pesos.
- El recuento de parametros del codigo de tamano es oficial de 12B pero el recuento de parametros de la plataforma no esta verificado; los requisitos de VRAM derivados de las cifras de la card pueden variar con la longitud de la secuencia.
- La model card incluye enlaces y estadisticas autopromocionales (estrellas en GitHub, descargas) procedentes del autor; conviene tratarlos como informacion no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub principal: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub: https://github.com/nicedreamzapp
- Leaderboard de agentes locales (Agent-12): https://nicedreamzapp.github.io/agent12/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b
- Financiacion: https://github.com/sponsors/nicedreamzapp
- Pagina de software del autor: https://nicedreamzwholesale.com/software/
