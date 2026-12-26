# BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters

## Resumen

Los adaptadores `dream-base-wikitext-calib-30-snr-weighted-headwise-adapters` son un conjunto de adaptadores LoRA (PEFT) publicados por el usuario BashCache sobre un modelo base podado con criterios de importancia SNR-weighted K-FAC. El modelo de partida es `BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise`, que a su vez deriva de `Dream-org/Dream-v0-Base-7B`, un transformer de tipo diffusion language model de 7.000 millones de parametros orientado a generacion de texto por difusion.

El ajuste fino se ha realizado con LoRA de rango 8, alpha 32 y dropout 0.1 sobre WikiText-2 y C4, sobre una version del modelo podada hasta un 32% de sparsity objetivo en pesos de atencion y MLP. El modelo base aplica attention per head y MLP channel pruning; segun la model card, ningun head de atencion cayo por debajo del umbral, por lo que el prunado efectivo se concentro en los canales MLP, lo que introduce anchuras intermedias variables por capa (`intermediate_sizes` en `config.json`).

Es relevante porque documenta una combinacion poco frecuente: prunado estructurado guiado por K-FAC ponderado por SNR y adaptadores LoRA para recuperar capacidades tras la compresion. Su publicacion es experimental (0 descargas, 0 likes) y requiere parches de compatibilidad para cargar las anchuras MLP podadas en el codigo original de Dream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo diffusion language model (Dream-v0-Base-7B) con prunado estructurado de MLP y LoRA |
| Parametros totales | 7B (modelo base); adaptadores LoRA con r=8, alpha=32, dropout 0.1 |
| Parametros activos | No aplica (no es MoE); 32% de sparsity objetivo en atencion y MLP |
| Longitud de contexto | No disponible (heredada de Dream-v0-Base-7B; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo base es `Dream-org/Dream-v0-Base-7B`, un diffusion language model de 7.000 millones de parametros. Sobre esa base se aplico un prunado estructurado con puntuaciones SNR-weighted K-FAC, calibrado con WikiText-2 y con un objetivo de sparsity del 32% en los pesos de atencion y de MLP. La atencion se puntuo head por head; como ningun head quedo por debajo del umbral, el prunado efectivo recayo sobre los canales MLP, lo que produce una anchura intermedia distinta en cada capa (`intermediate_sizes` en `config.json`).

Sobre el modelo podado se entrenaron adaptadores LoRA (r=8, alpha=32, dropout 0.1) con datos de WikiText-2 y C4. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se uso RLHF o DPO. Tampoco documenta innovaciones como decodificacion especulativa o atencion lineal mas alla de las propias del modelo Dream original.

## Capacidades

- Generacion de texto autoregresiva/difusiva heredada de Dream-v0-Base-7B (generacion no autoregresiva por difusion).
- Razonamiento y comprension de lenguaje general, condicionados por el modelo base de 7B.
- Adaptacion con LoRA sobre WikiText-2 y C4 para recuperar capacidad tras el prunado.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multilingue especifico ni capacidades de vision o audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Requiere aplicar `dream_compat_patches` (utilidad `utils/dream_utils.py` del codigo de prunado) para que el codigo estandar de Dream cargue las anchuras MLP podadas.

## Casos de uso

- Investigacion en compresion de modelos: evaluar el impacto del prunado estructurado SNR-weighted K-FAC con un 32% de sparsity sobre un diffusion language model de 7B, comparando con modelos sin podar. Es adecuado porque el repositorio incluye tanto el modelo podado como los adaptadores LoRA de recuperacion.
- Experimentos de reduccion de huella en inferencia: desplegar un Dream de 7B podado al 32% en MLP para reducir memoria y coste de computo en entornos de investigacion con GPUs de tamano medio.
- Reproduccion de experimentos de K-FAC: el enlace al modelo base podado y a los adaptadores permite reproducir la calibracion con WikiText-2 y verificar los criterios de seleccion de canales MLP.
- Estudio de adaptadores LoRA como tecnica de recuperacion tras prunado: comparar r=8/alpha=32/dropout 0.1 sobre WikiText-2 y C4 frente a otros rangos y datasets.
- Desarrollo de utilidades de compatibilidad: el parche `dream_compat_patches` es un caso practico de integracion entre modelos con anchuras intermedias variables y codigo de inferencia estandar.
- Benchmarking de diffusion language models vs transformers: usar este checkpoint como punto de comparacion en tareas de generacion de texto en dominios cercanos a WikiText-2 y C4.
- Base para nuevos fine-tunings de bajo coste: al ser adaptadores PEFT, se pueden componer o continuar entrenando sobre el modelo base podado sin tocar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, un transformer de 7B en fp16 ocupa aproximadamente 14 GB, y los adaptadores LoRA con r=8 anaden muy poca memoria adicional (unos cientos de MB como maximo); con cuantizacion int8/4bit la huella puede reducirse a rangos de 7-8 GB y 4-5 GB respectivamente, si bien el modelo no documenta pesos cuantizados.
- GPU recomendadas: no disponible. En principio una GPU con 16-24 GB de VRAM (RTX 4090, A10, L4) seria suficiente para fp16 y una RTX 3090/4080 para int8/4bit, pero son estimaciones no verificadas en la informacion proporcionada.
- Cabe en GPU consumer: si, con cuantizacion, aunque no hay datos publicados que lo confirmen para este checkpoint.
- Opciones de despliegue: el codigo estandar de Dream no carga las anchuras MLP podadas; es necesario aplicar `dream_compat_patches` antes de la inferencia. No hay vLLM, llama.cpp, Ollama ni TGI documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters | 7B base, 32% sparsity MLP, LoRA r=8 | No disponible | No disponible | No disponible | HF (0 descargas) |
| Dream-org/Dream-v0-Base-7B | 7B | No disponible | No disponible | No disponible | HF |
| Modelos comparables de 7B (p. ej. familias Llama/Mistral 7B) | 7B | Tipicamente 8K-32K segun version | No comparable directamente | Segun modelo | HF |

Nota: no se dispone de datos publicados que permitan una comparativa cuantitativa con alternativas; la tabla solo recoge diferencias estructurales conocidas.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes; no ha sido validado por la comunidad.
- La licencia no esta documentada para los adaptadores ni para el modelo base, por lo que no se puede confirmar el uso comercial.
- El prunado con un 32% de sparsity en MLP puede degradar capacidades respecto al modelo original; no hay benchmarks publicados que cuantifiquen la perdida.
- La carga requiere aplicar `dream_compat_patches` para que el codigo de Dream lea `intermediate_sizes`; sin ese parche, la inferencia falla con el codigo estandar.
- No se documentan idiomas soportados ni longitud de contexto; la evaluacion multilingue es una incognita.
- Riesgo de alucinacion no cuantificado; como todo diffusion language model de 7B, puede generar texto plausible pero incorrecto.
- El ajuste con WikiText-2 y C4 no garantiza generalizacion fuera de esos dominios.
- Al ser un adaptador PEFT, debe cargarse sobre `BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise`, no sobre Dream-v0-Base-7B directamente.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters
- Modelo base podado: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise
- Modelo original Dream: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Codigo de prunado con `dream_compat_patches` (`utils/dream_utils.py`): no se proporciona URL directa en la informacion disponible.
