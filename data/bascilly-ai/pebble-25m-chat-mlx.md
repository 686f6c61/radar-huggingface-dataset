# bascilly-ai/Pebble-25M-Chat-MLX

## Resumen

Pebble-25M-Chat-MLX es la conversión a formato MLX (float16) del modelo conversacional Pebble-25M-Chat, desarrollado por bascilly-ai. Se trata de un modelo de lenguaje de escala muy reducida, con 24.486.710 parámetros reales según los pesos en safetensors, pensado para ejecutarse íntegramente en Apple Silicon mediante el framework MLX. Su interés principal no es la capacidad bruta, sino servir como implementación de referencia de una arquitectura híbrida poco habitual: una mezcla 3:1 de capas Mamba2 (state space model) y capas de atención.

El modelo emplea la arquitectura propietaria `pebble_25m` (compartida con la variante `pebble_10m`), que combina capas SSM de Mamba2 con capas de atención transformer en proporción tres a una. Esta elección busca reducir el coste computacional y de memoria del mecanismo de atención en contextos largos, manteniendo la capacidad de modelado de dependencias locales. Al ser una conversión del checkpoint base Pebble-25M-Chat, hereda su ajuste conversacional.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 25M de parámetros que cabe holgadamente en cualquier Mac con Apple Silicon; por otro, advierte de una limitación práctica importante: ni `mlx_lm.load` ni el motor `mlx-lm` de LM Studio registran de forma nativa el tipo de modelo `pebble_25m`, por lo que es necesario usar el runner incluido `run_pebble_mlx.py`. Toda la implementación (modelo, configuración y runner) es código abierto en texto plano dentro del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención, proporción 3:1 (tipo `pebble_25m`) |
| Parametros totales | 24.486.710 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (formato MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, float16) |
| Modelo base | bascilly-ai/Pebble-25M-Chat |
| Libreria | mlx |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |
| Descargas / likes | 0 / 4 |

## Arquitectura y entrenamiento

La arquitectura es una híbrida secuencial en la que por cada tres capas Mamba2 se intercala una capa de atención, según indica la model card. Mamba2 es un modelo de espacio de estados (SSM) con dinámica selectiva que procesa secuencias en tiempo lineal respecto a la longitud, lo que reduce el coste frente a la atención cuadrática. La combinación 3:1 busca conservar parte de la capacidad de atención exacta para dependencias globales mientras el grueso del cómputo recae en las capas SSM. El identificador de arquitectura registrado es `pebble_25m`, y el modelo se distribuye con `custom_code` (archivos `modeling_pebble.py` y `configuration_pebble.py`), lo que implica que la carga requiere `trust_remote_code=True` o el runner específico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado más allá de la denominación "Chat" del checkpoint base. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio diseño híbrido Mamba2/atención. La conversión a MLX se limita a un cambio de formato a float16 para ejecución en Apple Silicon; no se indica ningún reentrenamiento ni ajuste posterior.

## Capacidades

- Generación de texto conversacional: el checkpoint es la variante "Chat" del modelo base, orientada a diálogo multi-turno.
- Razonamiento y código: no hay evidencia documentada de capacidades específicas; con 25M de parámetros el alcance es muy limitado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución nativa en Apple Silicon mediante MLX en float16.

## Casos de uso

- Experimentación con arquitecturas híbridas SSM/atención: el modelo permite estudiar en local cómo se comporta una mezcla 3:1 Mamba2:atención a escala pequeña, inspeccionando el código de `modeling_pebble.py` y modificando la proporción o el tamaño de las capas.
- Pruebas de integración en pipelines MLX: sirve como caso de prueba para validar runners personalizados y flujos de descarga con `hf download` antes de escalar a modelos mayores con la misma arquitectura.
- Docencia y demostraciones de state space models: con 25M de parámetros se puede ejecutar en un portátil Apple Silicon y mostrar el funcionamiento interno de Mamba2 sin infraestructura GPU.
- Desarrollo de runners y herramientas de inferencia: al no estar registrado en `mlx_lm`, es un banco de pruebas realista para implementar soporte de tipos de modelo personalizados en herramientas propias.
- Validación de conversiones de formato: útil para comprobar el proceso de conversión de safetensors a MLX float16 y verificar la fidelidad de los pesos frente al checkpoint original.
- Pruebas de latencia y memoria en Apple Silicon: permite medir el consumo de un modelo híbrido pequeño en distintos chips (M1, M2, M3, M4) y comparar con un transformer denso equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 24,5M de parámetros en float16, los pesos ocupan aproximadamente 49 MB; el consumo total incluye activaciones y caché, pero queda muy por debajo de 1 GB en cualquier configuración razonable.
- Memoria unificada: al ser MLX, se ejecuta sobre la memoria unificada de los chips Apple Silicon, no sobre VRAM de GPU dedicada.
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No aplica a GPU NVIDIA o AMD en este formato.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con Apple Silicon; no está pensado para GPU de consumo NVIDIA en este repositorio (habría que recurrir al checkpoint original en otro formato).
- Opciones de despliegue: runner incluido `run_pebble_mlx.py` (requiere `mlx`, `huggingface_hub` y `tokenizers`). `mlx_lm.load` y el motor `mlx-lm` de LM Studio no registran el tipo `pebble_25m` de forma nativa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Pebble-25M-Chat-MLX | 24,5M | Híbrida Mamba2:atención 3:1 | no disponible | no disponible | MLX safetensors |
| Pebble-25M-Chat (base) | 24,5M | Híbrida Mamba2:atención 3:1 | no disponible | no disponible | safetensors |
| Modelos transformer densos de ~25M (p. ej. variantes TinyLlama/SmolLM de escala similar) | ~25M | Transformer denso | variable | variable | safetensors/GGUF |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, arquitectura y formato.

## Limitaciones y advertencias

- Escala muy reducida: con 24,5M de parámetros, la calidad de generación, el razonamiento y el conocimiento factual serán muy limitados; no es adecuado para tareas de producción que exijan precisión.
- Riesgo elevado de alucinación y de respuestas incoherentes en temas especializados o conversaciones largas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en diálogos extensos.
- Idiomas no declarados: no hay garantía de soporte correcto del castellano ni de otros idiomas.
- Licencia no disponible: antes de cualquier uso comercial es imprescindible contactar con el autor o consultar el repositorio del modelo base para confirmar los términos.
- Requiere código personalizado (`custom_code`): la carga con `mlx_lm.load` o LM Studio falla; hay que usar `run_pebble_mlx.py` o pasar `trust_remote_code=True` tras revisar el código.
- El repositorio reporta 0 descargas y tamaño de 0.0 GB, lo que puede indicar que los pesos no están completamente subidos o que las métricas no se han actualizado; conviene verificar la integridad de los archivos antes de desplegar.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-MLX
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
- Perfil del autor: https://huggingface.co/bascilly-ai
- Framework MLX: https://github.com/ml-explore/mlx
- Documentación de MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Mamba2 (referencia de arquitectura): https://github.com/state-spaces/mamba
