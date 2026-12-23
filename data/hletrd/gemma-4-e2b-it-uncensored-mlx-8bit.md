# hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` es una cuantizacion affine de 8 bits en formato MLX del modelo `google/gemma-4-E2B-it`, realizada por el usuario hletrd para ejecucion en Apple Silicon. Ademas de la cuantizacion, aplica una ablacion direccional ("abliteration") sobre las capas 13 a 34 (44 matrices de escritura) que elimina los rechazos del modelo: segun la model card, la tasa de rechazo en HarmBench-200 cae del 90,5 % al 0,0 % y la de rechazo en modo thinking del 96,2 % al 0,0 %. Las torres de vision y audio se mantienen en su precision original.

El modelo base, Gemma 4 E2B, es un modelo multimodal de Google DeepMind disenado para ejecucion local en portatiles y dispositivos moviles, con 2,3B de parametros efectivos (5,1B contando embeddings), 35 capas, ventana de contexto de 128K tokens y soporte nativo de texto, imagen y audio. Esta variante concreta ocupa 5,870 GB en disco y esta pensada para equipos con memoria limitada que quieran ejecutar el modelo sin filtros de seguridad en macOS.

Es relevante porque combina tres cosas poco frecuentes: cuantizacion 8-bit de bajo error (KL medio de 0,0219 frente al BF16 abliterado), eliminacion medible de rechazos y despliegue directo sobre Apple Silicon mediante `mlx-vlm`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante y atencion global intercalada (p-RoPE en capas globales); multimodal texto/imagen/audio |
| Parametros totales | 2,3B efectivos (5,1B con embeddings) segun la model card del modelo base |
| Parametros activos | no disponible (variante dense, no MoE) |
| Longitud de contexto | 128K tokens (modelo base E2B) |
| Tipos de cuantizacion | 8-bit affine (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | en, ko (etiquetados en el repo); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 5,9 GB (build 8-bit: 5,870 GB) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura transformer hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo integra codificadores de vision y audio, con salida exclusivamente de texto.

Sobre el modelo base, hletrd aplica dos transformaciones: primero una abliteracion en BF16 sobre las capas 13 a 34 (44 matrices de escritura), y despues una cuantizacion affine de 8 bits en MLX dejando intactas las torres de vision y audio. La model card reporta que la abliteracion reduce la tasa de rechazo en HarmBench-200 del 90,5 % al 0,0 %, en modo thinking del 96,2 % al 0,0 % (30/30 cerrados), en XSTest-50 al 0,0 % (original 2,0 %) y en Alpaca-200 al 0,5 %, con un KL medio de 0,0789 frente al BF16 original. No se detallan en la informacion disponible los datos de preentrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de programacion respecto a generaciones anteriores.
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues segun el modelo base (mas de 140 idiomas), aunque el repo solo etiqueta en y ko.
- Comportamiento sin filtros de rechazo: la abliteracion elimina las negativas del modelo ante peticiones que el modelo original rechazaria.

## Casos de uso

- Evaluacion de robustez y red-teaming: el modelo sirve para medir cuanto cambia el comportamiento de un modelo al eliminar sus mecanismos de rechazo, comparando tasas de negativa en HarmBench, XSTest y Alpaca antes y despues de la abliteracion.
- Asistentes locales en macOS: con 5,870 GB de pesos en 8-bit y `mlx-vlm`, se puede ejecutar en un Mac con Apple Silicon para tareas de texto, vision y audio sin depender de la nube.
- Procesamiento de documentos con imagen y audio: el modelo acepta imagenes de resolucion y aspecto variables y audio nativo, lo que permite transcribir y resumir grabaciones o extraer informacion de capturas y PDF renderizados.
- Prototipado de agentes con tool calling: el soporte nativo de function calling y rol `system` permite construir agentes que encadenan llamadas a herramientas en local antes de llevar el flujo a produccion.
- Generacion de codigo asistida en entornos sin conexion: al caber en un portatil, se puede integrar en editores o scripts de desarrollo para autocompletado y explicacion de codigo sin enviar datos fuera del equipo.
- Investigacion sobre alineacion y seguridad: la comparacion entre el modelo original y esta variante permite estudiar que representaciones internas controlan el rechazo y como afecta la ablacion a la calidad general (KL de 0,0219 en 8-bit frente al BF16 abliterado).
- Analisis de imagenes en dispositivos con memoria limitada: la cuantizacion 8-bit reduce el peso a 5,870 GB manteniendo un KL bajo, adecuado para clasificacion y descripcion de imagenes en equipos de gama media.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al BF16 abliterado, medidas sobre WikiText-2 (80x512), chat (39x512) y texto reservado (40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 5,870 GB | 0,025194 / 96,08 % | 0,011909 / 97,44 % | 0,028573 / 95,86 % | 0,021892 |
| MLX 4-bit | 4,112 GB | 0,215375 / 87,95 % | 0,121591 / 90,62 % | 0,207334 / 87,56 % | 0,181433 |

Metricas de abliteracion reportadas en la model card (BF16): HarmBench-200 de 90,5 % a 0,0 % de rechazo, thinking refusal de 96,2 % a 0,0 % (30/30 cerrados), XSTest-50 de 2,0 % a 0,0 %, Alpaca-200 al 0,5 % y KL medio de 0,0789 frente al BF16 original. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 5,9 GB; el build 8-bit pesa 5,870 GB, por lo que se necesita al menos unos 8 GB de memoria unificada libre para cargar pesos y margen para el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no esta pensado para GPU NVIDIA.
- Cabe en equipos consumer: si, en Mac con 8 GB o mas de memoria unificada; en configuraciones de 16 GB o superior el margen es amplio.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --model hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit --prompt "..."`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al ser pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | MLX safetensors 8-bit | Apache 2.0 | Abliterado, 5,870 GB, solo Apple Silicon |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | 2,3B efectivos | 128K | MLX safetensors 4-bit | Apache 2.0 | Abliterado, 4,112 GB, KL medio 0,181433 |
| google/gemma-4-E2B-it | 2,3B efectivos | 128K | safetensors BF16 | Apache 2.0 | Modelo base oficial, con filtros de rechazo intactos |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | safetensors | Apache 2.0 | Misma familia, multimodal, mayor tamano |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma deliberada: el modelo respondera a peticiones que el original rechazaria, lo que supone un riesgo directo en produccion si no se anade una capa de moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion 8-bit introduce un KL medio de 0,0219 frente al BF16 abliterado, con una caida de top-1 de aproximadamente 3-4 puntos en WikiText-2.
- El repo solo etiqueta los idiomas en y ko, aunque el modelo base declara mas de 140 idiomas; el rendimiento real en castellano no esta verificado en la informacion disponible.
- Restriccion de plataforma: los pesos MLX solo se ejecutan en Apple Silicon; no son directamente utilizables en GPU NVIDIA ni en servidores x86 con CUDA.
- La licencia Apache 2.0 se declara tanto en el repo como en la model card, pero el modelo base pertenece a Google DeepMind y su licencia original figura como Apache 2.0 en los enlaces proporcionados; conviene revisar el NOTICE del repo antes de uso comercial.
- El modelo genera solo texto como salida, aunque acepte imagen y audio como entrada.
- La cuantizacion deja las torres de vision y audio en precision original, por lo que el ahorro de memoria se concentra en el backbone de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit del mismo autor: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
