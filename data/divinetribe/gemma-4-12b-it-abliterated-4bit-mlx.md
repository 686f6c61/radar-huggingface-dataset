# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` es una cuantizacion en 4 bits (formato MLX, grupo de 64) de un Gemma 4 de 12B con ajuste instructivo y "abliterated", es decir, con la direccion de rechazo suprimida para reducir negativas ante peticiones benignas pero sensibles. Lo publica el usuario divinetribe a partir del modelo base `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, y esta empaquetado especificamente para Apple Silicon mediante `mlx-vlm`.

El problema que resuelve es ejecutar un modelo de 12B en local en un Mac sin depender de la nube ni de claves de API, con un peso de repositorio de 11,0 GB que, segun la model card, cabe con holgura en un Mac de 24 GB de memoria unificada. Es relevante ahora porque encaja en flujos de agentes locales (el autor lo integra como pieza de su stack `claude-code-local`, que expone una API compatible con Anthropic sobre MLX) y porque la cuantizacion 4-bit de MLX reduce el coste de memoria frente a los pesos en precision completa.

La arquitectura declarada es Gemma 4 (variante "unified"), con 12B de parametros segun el nombre del modelo, licencia Gemma y soporte de idioma declarado unicamente en ingles. No hay informacion sobre longitud de contexto, datos de entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer; conversion con mlx-vlm |
| Parametros totales | 12B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (formato MLX, libreria `mlx` / `mlx-lm` / `mlx-vlm`) |

Datos adicionales del repositorio: tamano del repo 11,0 GB, 1.768 descargas, 1 like, pipeline `text-generation`, creado el 2026-06-05 y actualizado el 2026-12-18. Modelo base: `OpenYourMind/gemma-4-12B-it-abliterated-uncensored` (relacion: quantized).

## Arquitectura y entrenamiento

Se trata de un modelo de la familia Gemma 4 en su variante "unified", convertido y cuantizado con `mlx-vlm` a 4 bits con group size 64. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion ni si incorpora mecanismos hibridos), por lo que esos datos deben considerarse no disponibles.

El modelo original es un ajuste instructivo (`-it`) sobre el que se ha aplicado "abliteration", una tecnica que identifica y suprime la direccion de activacion asociada al rechazo para que el modelo no se niegue ante peticiones benignas pero "edgy". El autor de la abliteration es OpenYourMind; la conversion a MLX y la cuantizacion son de divinetribe. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste instructivo (`-it`), orientado a seguir instrucciones.
- Supresion de la direccion de rechazo (abliteration): reduce negativas ante peticiones benignas pero sensibles.
- Ejecucion local en Apple Silicon via MLX, con soporte de `mlx-vlm` y `mlx-lm`.
- Integracion como backend de agentes locales: la model card lo describe como pieza "drop-in" del stack `claude-code-local`, que expone una API compatible con Anthropic.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o function calling: no disponible (no se documentan en la informacion proporcionada).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede ejecutarse como backend de un servidor compatible con la API de Anthropic (via `claude-code-local`), permitiendo flujos de asistencia de programacion sin salida a la nube y sin claves de API, con 11 GB de pesos en un Mac de 24 GB.
- Prototipado de agentes en Apple Silicon: al estar en formato MLX y ser compatible con `mlx-vlm`, sirve para probar pipelines de agentes y tareas multi-paso en hardware de escritorio antes de pasar a produccion.
- Generacion de texto conversacional con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en escenarios con contenido sensible donde no se puede usar un API externo.
- Evaluacion de tecnicas de abliteration: util para investigadores que quieran comparar el comportamiento de un Gemma 4 12B con y sin supresion de la direccion de rechazo en tareas benignas pero potencialmente filtradas.
- Despliegue en entornos sin conectividad: un Mac con 24 GB o mas puede servir un modelo de 12B en 4 bits para tareas de generacion de texto sin red ni servicios externos.
- Experimentacion con cuantizacion 4-bit en MLX: el repositorio sirve como referencia de conversion y cuantizacion (group size 64) de un modelo Gemma 4 12B, reutilizable para otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan aproximadamente 11 GB (tamano del repo); la model card indica que funciona con holgura en un Mac de 24 GB y que es la variante "ligera" frente a un 31B que resulta ajustado en 32 GB.
- Hardware objetivo: Apple Silicon (etiquetas `apple-silicon`, `macbook`, `on-device`). No se mencionan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o superior; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), `mlx-lm` y el stack `claude-code-local` con la variable `MLX_MODEL` apuntando al repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | 12B | no disponible | 4-bit MLX (group 64) | gemma | Hugging Face, 1.768 descargas |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored (base) | 12B | no disponible | no disponible | gemma | Hugging Face |
| Otros modelos de la coleccion divinetribe (Gemma 4 12B a Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer 30B) | 12B-70B | no disponible | MLX | variable | Hugging Face, coleccion "Abliterated MLX for Apple Silicon" |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria; los datos de la tabla se limitan a lo declarado en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration no es una mejora de capacidades: suprime la direccion de rechazo y puede aumentar la probabilidad de generar contenido sensible o inapropiado; el autor recomienda uso responsable.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; como cualquier modelo generativo de 12B, puede producir afirmaciones incorrectas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se indica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.
- Licencia: se mantiene la licencia Gemma del modelo base; el uso comercial y la redistribucion estan sujetos a sus terminos, que no se detallan en la informacion disponible.
- Plataforma: el formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin reconversion.
- Cuantizacion 4-bit: la perdida de precision frente a los pesos originales no esta cuantificada en la informacion disponible.
- El recuento de parametros del repositorio figura como "sin verificar"; el tamano de 12B procede del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- MLX: https://github.com/ml-explore/mlx
