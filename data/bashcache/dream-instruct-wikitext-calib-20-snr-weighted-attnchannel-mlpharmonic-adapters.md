# BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) creado por BashCache sobre un modelo base derivado de Dream-org/Dream-v0-Instruct-7B. El modelo base combina el modelo instructivo Dream de 7.000 millones de parametros con una poda estructurada del 20 % en los pesos de atencion y MLP, guiada por puntuaciones SNR-weighted K-FAC calculadas sobre WikiText-2. El adaptador se ha entrenado con fines de ajuste fino sobre WikiText-2, C4 y Alpaca.

La relevancia tecnica del trabajo esta en la combinacion de poda de canales con adaptadores de bajo rango: las rows q/k/v y las columnas o de la atencion se podan por separado, y la puntuacion de cada canal MLP es la media armonica de los canales gate, up y down. El resultado son MLP con anchos intermedios por capa, lo que exige parches de compatibilidad sobre el codigo estandar de Dream antes de cargar los pesos.

El repositorio tiene 1,2 GB y se publico el 30 de diciembre de 2026. A pesar de que el nombre incluye "instruct", se trata de una variante experimental de investigacion: el modelo base y el adaptador pertenecen a un mismo autor sin documentacion de benchmarks ni de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (PEFT) sobre modelo base podado (Dream-v0-Instruct-7B) |
| Parametros totales | No disponible (modelo base de 7B; adaptador LoRA r=8, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors/GGUF no especificado |

## Arquitectura y entrenamiento

El modelo base procede de Dream-org/Dream-v0-Instruct-7B, un modelo instructivo de 7.000 millones de parametros del proyecto Dream. Sobre esa base se aplica una poda estructurada con objetivo de esparsidad del 20 % en los pesos de atencion y MLP, usando puntuaciones SNR-weighted K-FAC calculadas con WikiText-2 como conjunto de calibracion. En atencion, las rows de las proyecciones q, k y v y las columnas de la proyeccion o se puntuan individualmente; en MLP, la puntuacion de canal es la media armonica de los canales gate, up y down.

Como consecuencia de la poda, las capas MLP tienen anchos intermedios distintos por capa (`intermediate_sizes` en `config.json`), lo que el codigo estandar de Dream no carga de forma nativa: hay que aplicar antes `dream_compat_patches` (en `utils/dream_utils.py` del codigo de poda). El adaptador LoRA tiene rango 8, alpha 32 y dropout 0,1, y se ha ajustado fino sobre WikiText-2, C4 y Alpaca. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto: por herencia del modelo base Dream-v0-Instruct-7B, orientado a instrucciones.
- Razonamiento y codigo: el modelo base incorpora capacidades de razonamiento e instrucciones, aunque no hay evaluacion publicada del adaptador.
- Tool calling y function calling: no disponible en la informacion del repositorio.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible; no se declaran idiomas.
- Capacidades especiales: no disponibles (ni vision, ni audio, ni modo de pensamiento documentados).

## Casos de uso

- Investigacion sobre compresion de modelos: el adaptador y el modelo base sirven para reproducir experimentos de poda estructurada con SNR-weighted K-FAC y evaluar la perdida de calidad frente al Dream-v0-Instruct-7B original en tareas de generacion e instrucciones.
- Ajuste fino eficiente en recursos limitados: al ser un adaptador PEFT con rango reducido (r=8), permite adaptar el modelo base podado a nuevos dominios sin reentrenar los 7B completos.
- Evaluacion de la interaccion entre poda y LoRA: útil para comparar adaptadores sobre un backbone podado al 20 % frente a modelos no podados en tareas de WikiText-2, C4 y Alpaca.
- Despliegue experimental en entornos de baja VRAM: la poda del 20 % de atencion y MLP reduce el tamaño del backbone y puede facilitar la inferencia en GPU de gama media, aunque requiere los parches de compatibilidad.
- Fine-tuning idiomático en castellano: partiendo de un corpus multilingue como C4 o Alpaca, el adaptador puede reentrenarse para tareas de generacion en castellano, aunque no hay datos sobre su calidad multilingue.
- Base para experimentos de distillation o pruning-aware fine-tuning: al conservar puntuaciones por canal (q/k/v rows, o columns, MLP gate/up/down), el repositorio permite probar estrategias de recuperacion de rendimiento tras la poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Un backbone de 7B en bf16 requiere aproximadamente 14 GB de VRAM; con poda del 20 % habria que reducir esa cifra proporcionalmente, pero no se documenta el tamaño efectivo del modelo tras la poda.
- GPU recomendadas: A100 (40/80 GB) o H100 (80 GB) para el modelo completo sin cuantizacion; RTX 4090 (24 GB) para inferencia en bf16 con margen, siempre que se apliquen los parches de compatibilidad.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB) y en modelos de 16-24 GB con cuantizacion; no hay datos confirmados.
- Opciones de despliegue: inferencia con la libreria `peft` sobre el modelo base usando `dream_compat_patches`; despliegue con vLLM, TGI, llama.cpp u Ollama no esta documentado en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters | 7B (backbone podado 20 %) + LoRA | No disponible | No disponible | Repositorio HF (0 descargas, 0 likes) |
| Dream-org/Dream-v0-Instruct-7B | 7B | No disponible | No disponible | Modelo base publicado por Dream-org |
| PEFT/LoRA estandar sobre Llama-3-8B-Instruct | 8B + LoRA | 8K (tipico) | Llama 3 | Amplia disponibilidad en HF |
| Qwen2-7B-Instruct con LoRA | 7B + LoRA | 32K (tipico) | Apache 2.0 | Amplia disponibilidad en HF |

No hay disponibles benchmarks del adaptador ni del modelo base en la informacion proporcionada, por lo que la comparativa de rendimiento no puede completarse con cifras.

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes al momento de la ficha, sin pipeline declarado ni documentacion de uso mas alla del README.
- Requiere parches: el modelo estandar de Dream no carga los MLP con anchos por capa; es obligatorio aplicar `dream_compat_patches` antes de la inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idioma no declarado: no hay garantias sobre castellano u otros idiomas.
- Sesgos y alucinacion: no hay evaluacion publicada; un modelo podado al 20 % puede degradar la calidad de generacion respecto a la version completa.
- Longitud de contexto desconocida: no se especifica la ventana; no se debe asumir contexto largo.
- Estado del modelo base: `BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic` depende del autor, sin licencia ni idiomas declarados.
- Fecha futura de creacion (2026-12-30) respecto a la documentacion habitual de la comunidad: revisar la reproducibilidad y el soporte antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic
- Modelo original Dream-v0-Instruct-7B: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B (referenciado en la model card)
- Libreria PEFT: https://huggingface.co/docs/peft
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
