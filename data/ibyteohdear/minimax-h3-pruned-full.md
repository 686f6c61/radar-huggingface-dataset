# ibyteohdear/MiniMax-H3-Pruned-full

## Resumen

MiniMax-H3-Pruned-full es un espejo autocontenido del checkpoint podado de MiniMax-H3, un modelo generativo multimodal de imagen a vídeo desarrollado originalmente por MiniMax. Este repositorio, publicado por el usuario ibyteohdear, no introduce pesos nuevos: reempaqueta en un único repositorio de Hugging Face todos los componentes que el índice modular de diffusers necesita para cargar el modelo podado, incluyendo los que el checkpoint podado tomaba prestados de la release base.

La motivación es operativa: algunas plataformas de serving montan exactamente un repositorio de Hugging Face por endpoint, de modo que un checkpoint que resuelve componentes desde varios repositorios no puede desplegarse. Al reescribir todas las rutas `pretrained_model_name_or_path` del `modular_model_index.json` hacia el propio repositorio, el modelo se carga sin dependencias externas en tiempo de inferencia.

El pipeline declarado es image-to-video y la librería es diffusers. El repositorio ocupa 144 GB e incluye un text encoder Qwen3-VL de 51 capas, el transformer podado, un transformer de referencia, VAE de vídeo, VAE de audio, tokenizer, processor y schedulers. Los pesos son idénticos byte a byte a los de los repositorios de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion modular para generacion de video (transformer + text encoder Qwen3-VL de 51 capas + VAE de video + VAE de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (incluye Acceptable Use Policy y ambito territorial) |
| Formato de pesos | safetensors (libreria diffusers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para generacion de vídeo a partir de imagen, empaquetado en el formato modular de diffusers. La pila incluye un text encoder basado en Qwen3-VL de 51 capas, un transformer principal podado, un transformer de referencia (`transformer_ref`), un VAE de vídeo, un VAE de audio, tokenizer, processor, scheduler y audio scheduler. La presencia de un VAE de audio sugiere capacidad de generar audio junto con el vídeo, aunque la model card no detalla el mecanismo.

Este repositorio concreto no entrena nada: es un reempaquetado. Los componentes del text encoder, transformer, transformer_ref y el código remoto `modeling_minimax_h3_pruned.py` provienen del commit `1a0ef5e65b639e84af81d883817968532180e9c7` de `multimodalart/MiniMax-H3-Pruned`; el VAE, audio VAE, tokenizer, processor, scheduler, audio scheduler y LICENSE provienen del commit `9ac0dd7aabc2c651fcf0ace4c00b2bffd9c8c8a6` de `MiniMaxAI/MiniMax-H3`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica relevante es de empaquetado, no de modelado: el `modular_model_index.json` reescribe todas las rutas de componentes hacia `lightweight/MiniMax-H3-Pruned-full`, de forma que ningún componente resuelve a otro repositorio en tiempo de carga. La carga exige `trust_remote_code=True` por la clase de transformer podada.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline image-to-video).
- Codificación de prompts de texto mediante un text encoder Qwen3-VL de 51 capas, lo que implica comprensión de instrucciones en lenguaje natural y, presumiblemente, capacidad multimodal de entrada.
- Generación de audio asociada al vídeo, inferida de la presencia de `audio_vae` y `audio_scheduler` en el pipeline.
- Carga autocontenida en un solo repositorio, apta para plataformas que montan un único repositorio por endpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking, visión o audio como modelo de lenguaje: no disponible como tales; la visión entra por el pipeline de vídeo, no por un LLM conversacional.

## Casos de uso

- Despliegue en plataformas de serving con un repositorio por endpoint: al ser autocontenido, se puede montar el repo completo sin resolver dependencias externas, lo que simplifica el arranque en entornos tipo endpoint único.
- Generación de vídeo a partir de una imagen fija para prototipado de producto: se parte de un fotograma clave y se anima con un prompt de texto, útil para maquetas de anuncios o demostraciones.
- Creación de clips cortos con audio sincronizado: el pipeline incluye VAE de audio y audio scheduler, lo que permite producir vídeo con pista sonora en una sola pasada.
- Pruebas de investigación sobre poda de modelos de vídeo: al conservar el `transformer_ref` junto al podado, sirve para comparar calidad y coste entre la variante completa y la recortada.
- Integración en pipelines de diffusers existentes: la estructura modular permite cargar el modelo con la API estándar de diffusers y sustituir componentes sin reescribir el código de inferencia.
- Reproducibilidad de experimentos: los pesos son idénticos byte a byte a los de los repositorios de origen y las rutas están fijadas a commits concretos, lo que facilita replicar resultados en entornos aislados.
- Generación de material audiovisual para prototipos de previsualización en estudios pequeños: el reempaquetado evita gestionar múltiples descargas y rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 144 GB en disco, lo que da una cota inferior del espacio de almacenamiento necesario, pero no de la VRAM, ya que el pipeline puede cargar componentes por etapas.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint y la presencia de transformer, transformer_ref y dos VAE, es razonable esperar requisitos de GPU de centro de datos (A100/H100) para carga completa, pero no hay dato confirmado.
- ¿Cabe en GPU de consumo? No disponible. Sin cifras de parámetros ni de VRAM no puede confirmarse.
- Opciones de despliegue: diffusers con `trust_remote_code=True` es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Pruned-full (este repo) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, repo unico autocontenido |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, componentes en varios repos |
| multimodalart/MiniMax-H3-Pruned | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, checkpoint podado de origen |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: es un espejo de pesos idénticos byte a byte; cualquier mejora o regresión proviene del checkpoint podado original.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto (`modeling_minimax_h3_pruned.py`) y añade superficie de riesgo en producción.
- La licencia MiniMax H3 Community License incluye una Acceptable Use Policy y un ámbito territorial; es imprescindible revisar ambos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del empaquetado.
- El tamaño de 144 GB complica el almacenamiento y la transferencia; conviene verificar la integridad de los pesos frente a los repositorios de origen.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe del text encoder no está garantizado para castellano.
- Riesgo de alucinación visual y de artefactos temporales inherente a los modelos de difusión de vídeo; no hay métricas publicadas que lo cuantifiquen.
- La poda puede degradar la calidad respecto al modelo base; el repo incluye `transformer_ref`, pero no se documenta cómo usarlo para comparar.
- Al ser un mirror, la autoría y el soporte corresponden a MiniMax y a multimodalart; los problemas de empaquetado deben reportarse al autor del mirror.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-full
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Checkpoint podado de origen: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Commit del checkpoint podado: https://huggingface.co/multimodalart/MiniMax-H3-Pruned/tree/1a0ef5e65b639e84af81d883817968532180e9c7
- Commit de la release base: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/9ac0dd7aabc2c651fcf0ace4c00b2bffd9c8c8a6
- Model card upstream del checkpoint podado: `README_upstream_pruned.md` (incluido en el repositorio)
