# liodon-ai/Supra2.5-Ultra-Base-FP8

## Resumen

Supra2.5-Ultra-Base-FP8 es una cuantizacion en FP8 dinamico del modelo base SupraLabs/Supra2.5-Ultra-Base, publicada por Liodon AI. El modelo original esta etiquetado en Hugging Face como perteneciente a la familia Qwen3 (tag `qwen3`), lo que sugiere una arquitectura transformer derivada de dicha familia, aunque la model card del cuantizador no detalla la arquitectura del modelo fuente. El repositorio contiene unicamente los pesos cuantizados (0,2 GB frente a los 0,6 GB del original), con 148.864.256 parametros reales segun el recuento de safetensors.

La relevancia de esta publicacion es fundamentalmente practica: ofrece una version del modelo lista para servir con vLLM, TGI o SGLang con el esquema `FP8_DYNAMIC` de llm-compressor, que no requiere dataset de calibracion y por tanto no introduce sesgo de calibracion en los pesos. La cuantizacion reduce el tamano del checkpoint a un tercio y permite aprovechar las unidades de computo FP8 de las GPU NVIDIA con compute capability 8.9 o superior (Ada, Hopper y Blackwell).

Se trata de un modelo pequeno (en torno a 149 millones de parametros), orientado a generacion de texto conversacional. La informacion publicada es escasa: no se documentan idiomas soportados, contexto, datos de entrenamiento ni benchmarks, y la licencia figura como "other" sin terminos explicitos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun tag; sin detalle en la model card) |
| Parametros totales | 148.864.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 per-channel, activaciones FP8 per-token); `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La model card del cuantizador no describe la arquitectura interna del modelo original; el tag `qwen3` en Hugging Face apunta a una arquitectura transformer de la familia Qwen3, pero no se confirma en la documentacion disponible. El unico dato estructural cierto es el recuento de parametros (148.864.256) y el pipeline `text-generation`.

El proceso de cuantizacion se realizo con llm-compressor usando el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son un cast directo del original, sin sesgo de calibracion. La capa `lm_head` se deja sin cuantizar. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Despliegue compatible con vLLM, Text Generation Inference (TGI) y SGLang.

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el checkpoint FP8 se sirve directamente con `vllm serve liodon-ai/Supra2.5-Ultra-Base-FP8`, aprovechando las unidades FP8 de GPU Ada/Hopper para reducir el uso de memoria frente al modelo en BF16.
- Prototipado rapido de asistentes conversacionales: con solo 149 millones de parametros y 0,2 GB de pesos, el modelo cabe en cualquier GPU consumer moderna y permite iterar sobre prompts y flujos conversacionales con coste minimo.
- Despliegue en GPU de gama media con FP8: en tarjetas como L4 o L40S (compute capability 8.9) se puede ejecutar en FP8 nativo, lo que resulta adecuado para entornos de inferencia con presupuesto ajustado.
- Backend de TGI en contenedor: el modelo se puede levantar con el contenedor oficial de TGI (`--model-id liodon-ai/Supra2.5-Ultra-Base-FP8`), util para integrarlo en infraestructuras ya estandarizadas sobre TGI.
- Pruebas de integracion en pipelines SGLang: el checkpoint es compatible con `sglang.launch_server`, lo que permite evaluar el modelo dentro de stacks que usan SGLang para enrutado y batching.
- Evaluacion comparativa de cuantizacion: al ser un cast directo sin calibracion, sirve como referencia para medir la perdida de calidad de FP8 frente al modelo base en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para los pesos en FP8; el consumo real depende de la cache KV y de la longitud de contexto, que no se documenta.
- GPU recomendadas con FP8 nativo (compute capability >= 8.9): RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- En GPU anteriores a Ada/Hopper, vLLM y TGI descomprimen a un formato soportado, con lo que se pierde la ventaja de velocidad y memoria.
- Cabe en cualquier GPU consumer moderna, incluidas las RTX 40-series, por el reducido tamano del checkpoint.
- Opciones de despliegue: vLLM, Text Generation Inference (TGI) y SGLang, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se recogen los datos estructurales conocidos frente al modelo original.

| Modelo | Parametros | Formato | Tamano del repo | Licencia | FP8 nativo |
|---|---|---|---|---|---|
| Supra2.5-Ultra-Base-FP8 (este) | 148.864.256 | safetensors FP8 | 0,2 GB | other | Si |
| SupraLabs/Supra2.5-Ultra-Base | no disponible | no disponible | 0,6 GB (segun la model card) | other | No |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al no haber informacion sobre los datos de entrenamiento del modelo base no se pueden descartar sesgos heredados.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Longitud de contexto e idiomas soportados no declarados, lo que impide garantizar un comportamiento correcto en contextos largos o en idiomas distintos del entrenado.
- Licencia "other" sin terminos explicitos en la model card: es necesario consultar el repositorio del modelo base (SupraLabs/Supra2.5-Ultra-Base) antes de cualquier uso comercial.
- La cuantizacion FP8 puede degradar ligeramente la calidad frente al modelo en BF16; no se han publicado mediciones de esa perdida.
- El beneficio de FP8 solo se materializa en GPU con compute capability >= 8.9; en hardware anterior el modelo se descomprime y pierde la ventaja de rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Supra2.5-Ultra-Base-FP8
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Perfil del cuantizador (Liodon AI): https://huggingface.co/liodon-ai
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
