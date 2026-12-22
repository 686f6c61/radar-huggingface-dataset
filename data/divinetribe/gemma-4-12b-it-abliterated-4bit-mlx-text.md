# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Gemma 4 12B IT Abliterated 4-bit MLX (text-only) es una cuantizacion en 4 bits para Apple Silicon de Gemma 4 12B Instruct, el modelo de lenguaje de Google, tras un proceso de abliteracion (eliminacion de la direccion de rechazo) realizado por OpenYourMind y empaquetado por divinetribe. El modelo resuelve un problema de compatibilidad concreto: el checkpoint oficial `google/gemma-4-12B-it` se distribuye con `model_type: gemma4_unified` (texto, vision y audio en un unico peso), y la version de `mlx-lm` disponible en PyPI (0.31.3) carece de loader para ese tipo, por lo que las conversiones estandar fallan con `Model type gemma4_unified not supported`.

Esta variante elimina las torres multimodales (`vision_embedder`, `embed_vision`, `embed_audio`) y reetiqueta el modelo como `gemma4`, conservando los pesos cuantizados a 4 bits sin recuantizar. El resultado es un modelo solo texto de 12B que se carga directamente con `mlx_lm` en Macs con Apple Silicon, con un peso aproximado de 7 GB y un requisito practico de 24-32 GB de memoria unificada.

Su relevancia es doble: por un lado, permite ejecutar un modelo de 12B en local en un MacBook sin parches ni forks; por otro, la abliteracion elimina los mecanismos de rechazo del modelo instruct, lo que lo hace atractivo para investigacion sobre seguridad y para casos de uso donde las politicas de contenido de Google resultan restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, `model_type: gemma4` tras reetiquetado; original `gemma4_unified` con torres de vision y audio eliminadas) |
| Parametros totales | 12B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); pesos preservados byte a byte desde la build 4-bit original |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (MLX), repositorio de 11,0 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | OpenYourMind/gemma-4-12B-it-abliterated-uncensored; google/gemma-4-12B-it |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, no un entrenamiento nuevo. La cadena de procedencia es: `google/gemma-4-12B-it` (modelo instruct oficial de Google, multimodal en su forma `gemma4_unified`) pasa por una abliteracion realizada por OpenYourMind que produce `gemma-4-12B-it-abliterated-uncensored`, se cuantiza a 4 bits en MLX y finalmente divinetribe elimina los tensores de las torres de vision y audio, conservando unicamente los tensores `language_model.*` y reetiquetando el tipo de modelo a `gemma4` para que el loader estandar de `mlx_lm` lo acepte.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original de Google. La innovacion tecnica de este repositorio es de empaquetado: la eliminacion de las torres multimodales y el reetiquetado permiten cargar el modelo con `mlx_lm` sin aplicar el parche de la PR #1349 de mlx-lm (fusionada en `main` el 2026-06-05 pero no publicada en PyPI en el momento de escribir la model card). La abliteracion, por su parte, es una tecnica de edicion de pesos que proyecta fuera la direccion de rechazo en las capas de atencion y MLP, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo instruct base de Gemma 4.
- Modo instruct (`-it`), orientado a seguir instrucciones y mantener conversaciones multi-turno.
- Comportamiento "uncensored": la abliteracion reduce los rechazos del modelo ante peticiones que el modelo original declinaria.
- Sin capacidades multimodales: las torres de vision y audio fueron eliminadas en esta build.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; el autor lo incluye en su proyecto Claude Code Local como uno de los modelos candidatos para tareas de agente, pero sin datos de evaluacion en esta ficha.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Ejecucion local en MacBook con Apple Silicon: el modelo se carga con `pip install mlx-lm` y `mlx_lm.load(...)` sin parches, ocupando unos 7 GB de pesos en 4 bits, lo que permite inferencia en un Mac de 24-32 GB de memoria unificada sin conexion a red.
- Servidor local compatible con API de Anthropic: el autor lo integra en Claude Code Local, un servidor MLX nativo que expone la API de Anthropic en local, de modo que herramientas cliente de Claude Code pueden apuntar a este modelo en lugar de a la nube.
- Investigacion sobre seguridad y abliteracion: al eliminar la direccion de rechazo, el modelo sirve para estudiar como se distribuyen las capacidades de rechazo en el espacio de pesos y para comparar comportamiento antes y despues de la edicion, con la advertencia de que se trata de un modelo sin filtros de contenido.
- Generacion de texto en ingles para prototipado rapido: la carga directa con `mlx_lm` y el tamano de 12B lo hacen adecuado para iterar prompts y evaluar respuestas en local antes de pasar a modelos mayores o a despliegues en servidor.
- Aplicaciones de escritorio con privacidad por diseno: al ejecutarse integramente en el dispositivo, el modelo es apto para procesar texto sensible (documentos internos, notas) sin enviar datos a servicios externos.
- Base para cuantizaciones y ajustes posteriores: al estar en formato MLX safetensors y con el tipo de modelo normalizado a `gemma4`, sirve como punto de partida para LoRA/QLoRA locales o para conversion a otros formatos en el ecosistema Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7 GB de pesos en 4 bits; la model card indica que funciona comodamente en un Mac de 32 GB y que el objetivo minimo es un Mac de 24 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (MacBook Pro, Mac Studio). No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 24 GB o mas; no en GPUs NVIDIA de consumo por incompatibilidad de formato.
- Opciones de despliegue: `mlx-lm` (carga y generacion via Python), servidor MLX con la variable de entorno `MLX_MODEL`, y el servidor MLX-native de Claude Code Local del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text | 12B (4-bit MLX) | no disponible | Solo texto | Gemma | Hugging Face, MLX |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B (4-bit MLX) | no disponible | Solo texto | Gemma | Hugging Face, MLX |
| mlx-community/gemma-4-12B-it (4-bit/8-bit/bf16) | 12B | no disponible | Texto + vision + audio | Gemma | Hugging Face, MLX (requiere mlx-lm con soporte `gemma4_unified`) |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | Texto (segun nombre) | Gemma | Hugging Face (modelo base de esta conversion) |

La diferencia clave frente a las builds de `mlx-community` es la compatibilidad con `mlx-lm` 0.31.3: esta variante carga sin parche, mientras que las estandar fallan con `gemma4_unified not supported`. Frente al modelo base abliterado de OpenYourMind, esta build anade la cuantizacion 4-bit MLX y la eliminacion de torres multimodales. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo: no es apto para despliegues publicos sin una capa de moderacion adicional, y puede generar contenido que el modelo original de Google declinaria.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 12B, puede inventar hechos, y la abliteracion puede aumentar la confianza en respuestas incorrectas al reducir la tendencia a declinar.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo original sin verificacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que incluyen obligaciones de atribucion y una politica de uso prohibido; la redistribucion de versiones modificadas (como esta abliterada) debe revisarse con cuidado frente a esos terminos.
- La model card del autor senala que la ventaja de compatibilidad con `mlx-lm` desaparecera cuando se publique en PyPI la PR #1349, que ya esta fusionada en `main`; a partir de entonces, la unica diferencia frente a las builds estandar sera la abliteracion.
- No hay resultados de benchmarks publicados para esta build concreta, por lo que el rendimiento real frente al modelo original no esta cuantificado.
- El recuento de parametros de 12B procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterado: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Build 4-bit MLX de origen (con torres multimodales): https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Build equivalente de 31B: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- PR de mlx-lm que anade soporte `gemma4_unified`: https://github.com/ml-explore/mlx-lm/pull/1349
