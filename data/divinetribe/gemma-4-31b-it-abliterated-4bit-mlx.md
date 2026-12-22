# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantizacion de 4 bits en formato MLX del modelo `null-space/gemma-4-31b-it-abliterated`, que a su vez deriva de Gemma 4 31B en version instruction-tuned. El modelo ha sido sometido a un proceso de "abliteration" (proyeccion de la direccion de rechazo segun Arditi et al., 2024) para eliminar los mecanismos de negativa del modelo base, y posteriormente cuantizado en 4 bits afines con tamano de grupo 64 para su ejecucion en Apple Silicon.

El resultado ocupa aproximadamente 16-17 GB en disco y esta disenado para ejecutarse en Macs con 32 GB de memoria unificada o mas, con un throughput declarado de unos 15 tokens por segundo en un M4 Max usando `mlx-lm` 0.21 o superior. Su relevancia radica en que permite ejecutar localmente un modelo de 31B sin censura, sin dependencia de la nube ni claves de API, integrado en el stack `claude-code-local` del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), multimodal segun etiquetas del autor |
| Parametros totales | 31B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con enlace a licencia Gemma 4) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en version instruction-tuned, sobre el que se aplico abliteration mediante proyeccion de la direccion de rechazo (refusal-direction projection) siguiendo el metodo de Arditi et al. (2024). Posteriormente se cuantizo a 4 bits con cuantizacion affine y tamano de grupo 64 en el formato nativo de MLX para Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La model card no detalla innovaciones tecnicas adicionales del modelo base mas alla de la propia cuantizacion MLX y el proceso de abliteration. El modelo se etiqueta como multimodal, aunque la model card no describe las capacidades de vision en detalle.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo instruction-tuned (sufijo `-it` en el modelo base).
- Capacidades multimodales segun las etiquetas del autor (no detalladas en la model card).
- Comportamiento sin censura tras la abliteration: el modelo no aplica negativas por defecto.
- Compatible con `mlx-lm` para generacion local en Apple Silicon.
- Integracion con el stack `claude-code-local` mediante servidor MLX nativo compatible con la API de Anthropic.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Ejecucion local de un modelo de 31B en Mac: con 16-17 GB en disco y ~15 tok/s en M4 Max, el modelo permite inferencia de un LLM grande completamente offline en un MacBook con 32 GB o mas de memoria unificada, sin dependencia de servicios en la nube.
- Agentes de codigo locales: integrado en `claude-code-local`, el modelo actua como backend para ejecutar Claude Code en local sobre Apple Silicon mediante un servidor MLX compatible con la API de Anthropic.
- Flujos con requisitos de privacidad estrictos: al ejecutarse en local sin conexion, es adecuado para entornos con datos sensibles (legal, sanitario, NDA) donde no se permite enviar informacion a APIs externas.
- Investigacion sobre alineacion y seguridad: el proceso de abliteration lo convierte en una herramienta util para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo original.
- Prototipado de aplicaciones conversacionales en ingles: la cuantizacion de 4 bits reduce el coste de memoria y permite iterar rapidamente en desarrollo sobre hardware de consumo.
- Evaluacion de cuantizacion MLX: sirve como referencia practica para medir el impacto de la cuantizacion 4-bit affine (group size 64) frente al modelo BF16 original (~62 GB) en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada sin resultados (`results: []`).

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~16-17 GB en disco para los pesos cuantizados a 4 bits; se recomienda un Mac con 32 GB de memoria unificada como minimo y 64 GB o mas para mayor holgura.
- GPU recomendadas: Apple Silicon (M-series). El autor reporta ~15 tok/s en un M4 Max con `mlx-lm` 0.21+.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada. No esta disenado para GPU NVIDIA (formato MLX).
- Opciones de despliegue: `mlx-lm` (libreria `mlx`), servidor MLX del stack `claude-code-local` (`scripts/start-mlx-server.sh`).
- Latencia y throughput: ~15 tokens por segundo en M4 Max segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B (segun nombre) | no disponible | 4-bit MLX | Apache 2.0 | Apple Silicon |
| null-space/gemma-4-31b-it-abliterated | 31B | no disponible | BF16 (~62 GB) | Apache 2.0 | Multiplataforma |
| Gemma 4 31B IT (original) | 31B | no disponible | BF16 y otras | Gemma 4 License | Multiplataforma |

La diferencia principal frente al modelo base `null-space/gemma-4-31b-it-abliterated` es la cuantizacion a 4 bits en formato MLX, que reduce el tamano de ~62 GB a ~16-17 GB y lo hace ejecutable en Apple Silicon. Frente a la version original de Gemma 4 31B IT, anade la abliteration (eliminacion de negativas) y la cuantizacion MLX. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: el autor advierte explicitamente "Use responsibly — you are now the moderator". Puede generar contenido inapropiado o danino sin filtros.
- Riesgo de alucinacion: no hay datos especificos; al ser un modelo cuantizado a 4 bits, la precision puede degradarse respecto al BF16 original.
- Solo ingles declarado como idioma soportado.
- Restricciones de licencia: la model card declara Apache 2.0 pero enlaza a la licencia de Gemma 4 (`gemma_4_license`), lo que puede implicar terminos adicionales de uso; conviene revisar ambos documentos antes de uso comercial.
- El modelo esta disenado exclusivamente para MLX/Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en despliegues basados en vLLM o llama.cpp.
- El recuento de parametros (31B) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion de 4 bits puede afectar a tareas que requieren precision numerica (matematicas, codigo complejo).
- No se dispone de informacion sobre soporte de tool calling, agentes o contexto maximo.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Software del autor: https://nicedreamzwholesale.com/software/
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
