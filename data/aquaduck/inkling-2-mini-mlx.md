# aquaduck/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini-MLX es un repositorio de empaquetado y cuantizacion publicado por el usuario aquaduck en Hugging Face. No es un modelo entrenado desde cero: redistribuye una cuantizacion MLX en formato nvfp4 del modelo base `thinkingmachines/inkling-2-mini`, desarrollado por Thinking Machines. Ademas del archivo completo de pesos, incluye shards intermedios por capas para carga escalonada o distribuida mediante el formato de paquete `aqd mlx-package-v1`.

El modelo base Inkling-2-Mini tiene aproximadamente 26.400 millones de parametros y una arquitectura de transformer causal con attention de tipo GQA (24 cabezas de query y 8 de KV), 24 capas y dimension oculta de 2304. El paquete pesa 60,6 GB e incluye un archivo safetensors completo de unos 19,57 GB mas dos shards de capas (0-17 y 18-23). La cuantizacion nvfp4 es de 4 bits y, segun la propia model card, puede degradar la calidad respecto a las versiones de mayor precision del modelo original.

La relevancia de este repositorio radica en que facilita la ejecucion local o en nodos multiples del modelo en hardware Apple Silicon usando MLX, y su licencia es `other`, heredada del modelo base. No se han publicado datos de benchmark propios ni evaluaciones especificas para este repositorio; la model card remite a la documentacion de `thinkingmachines/inkling-2-mini` para capacidades y riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Inkling-2-Mini), GQA con 24 cabezas de query y 8 de KV, 24 capas, dimension oculta 2304 |
| Parametros totales | 26,4B (segun la model card; el alcance del recuento no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card indica "unknown tokens") |
| Tipos de cuantizacion | nvfp4 (4 bits) |
| Idiomas soportados | Multilingue (los mismos que el modelo base; no se enumeran idiomas concretos) |
| Licencia | other (heredada de thinkingmachines/inkling-2-mini) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de lenguaje causal de около 26,4B parametros con una arquitectura transformer estandar de 24 capas, dimension oculta 2304 y attention con grouped-query attention (24 cabezas de query, 8 cabezas de clave-valor). El repositorio aquaduck/Inkling-2-Mini-MLX no aplica entrenamiento ni fine-tuning alguno: toma la cuantizacion nvfp4 en MLX publicada en `thinkingmachines/Inkling-2-Mini`, que a su vez deriva de los pesos originales `thinkingmachines/inkling-2-mini`, y la redistribuye junto con dos shards intermedios de capas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas como RLHF, DPO o decodificacion especulativa. La unica innovacion de empaquetado destacable es el formato `aqd mlx-package-v1`, que divide el modelo en dos etapas con frontera en la capa 18 (shards `layers-0-18` y `layers-18-24`) para permitir carga escalonada o multi-nodo. Los shards no son una nueva cuantizacion: son cortes contiguos del modelo MLX completo. La model card advierte que estos shards no funcionan como modelos completos en mlx-lm estandar y requieren un cliente compatible (Aquaduck CLI o Desktop App).

## Capacidades

- Generacion de texto conversacional en modo multilingue, equivalente al modelo base.
- Modo thinking e instruct segun la plantilla de chat del modelo base; la model card advierte que otros formatos no funcionan correctamente.
- Razonamiento y tareas de lenguaje general heredadas de Inkling-2-Mini.
- Capacidad de carga escalonada por capas para inferencia multi-nodo o con memoria limitada.
- Compatibilidad con mlx-lm para el archivo completo `model-00001-of-00004.safetensors`.
- No disponible: soporte explicito de tool calling, function calling, agentes, vision, audio o codigo (no documentado en la informacion disponible).

## Casos de uso

- Ejecucion local en Apple Silicon: el archivo MLX nvfp4 completo (19,57 GB) puede cargarse con mlx-lm en equipos con memoria unificada suficiente, lo que permite inferencia privada sin GPU dedicada.
- Despliegue escalonado en memoria limitada: los shards `layers-0-18` (12,83 GB) y `layers-18-24` (7,72 GB) permiten cargar el modelo por etapas en clientes compatibles con `mlx-package-v1`, reduciendo el pico de memoria durante la carga.
- Inferencia distribuida multi-nodo: el corte en la capa 18 (maxStages: 2) facilita repartir el modelo entre dos nodos cuando no existe una maquina con memoria suficiente para el archivo completo.
- Chat conversacional multilingue: usando la plantilla de chat del modelo base en modo instruct, el modelo puede sostener conversaciones multi-turno; la ventana de contexto exacta no esta documentada.
- Experimentacion en modo thinking: la model card del modelo base documenta modos thinking e instruct, lo que permite comparar respuestas con y sin razonamiento explicito en tareas de analisis.
- Evaluacion comparativa de cuantizacion: al ser una version nvfp4 de 4 bits frente a los pesos originales, sirve para medir la degradacion de calidad introducida por la cuantizacion en tareas concretas del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a `thinkingmachines/inkling-2-mini`.

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo completo nvfp4 ocupa aproximadamente 19,57 GB, por lo que se necesita memoria unificada o VRAM al menos en ese orden de magnitud, mas overhead de ejecucion.
- Shards: `layers-0-18` ocupa unos 12,83 GB y `layers-18-24` unos 7,72 GB; pueden cargarse por separado en clientes compatibles con `mlx-package-v1`.
- GPU recomendadas: no hay recomendaciones de GPU en la informacion disponible. El formato es MLX, orientado a Apple Silicon; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato safetensors MLX no esta orientado a GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx-lm para el archivo completo; Aquaduck CLI o Aquaduck Desktop App para carga escalonada con shards. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| aquaduck/Inkling-2-Mini-MLX | 26,4B | no disponible | nvfp4 (4 bits) | other | safetensors MLX | Hugging Face (este repo) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | nvfp4 | other | MLX | Hugging Face |
| thinkingmachines/inkling-2-mini | 26,4B | no disponible | pesos base (sin cuantizar) | other | no disponible | Hugging Face |

No hay datos de rendimiento comparativo ni modelos alternativos de la misma categoria documentados en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion nvfp4 de 4 bits puede degradar la calidad respecto a las versiones de mayor precision del modelo original.
- Los shards `layers-*-*` no son modelos completos: no funcionan en mlx-lm estandar y requieren el cliente Aquaduck o un cliente compatible con `aqd mlx-package-v1`.
- La plantilla de chat debe ser la del modelo base, incluyendo los modos thinking e instruct; otros formatos no funcionan correctamente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas concretos soportados; la model card remite a la del modelo base.
- La longitud de contexto nativa es desconocida.
- La licencia es `other` heredada del modelo base; deben revisarse las condiciones del modelo base antes de cualquier uso comercial.
- El alcance del recuento de 26,4B parametros no esta verificado.
- No hay evaluaciones publicadas para este repositorio, por lo que no hay evidencia propia de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/inkling-2-mini
- Cuantizacion MLX fuente: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cliente Aquaduck: https://aquaduck.ai/download
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
