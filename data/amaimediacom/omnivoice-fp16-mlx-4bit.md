# AMAImediacom/OmniVoice-FP16-MLX-4bit

## Resumen

OmniVoice-FP16-MLX-4bit es una cuantización en 4 bits con pesos no cuantizados en FP16, empaquetada por AMAImediacom para ejecutarse con MLX sobre Apple Silicon (M1 y posteriores) a través de Metal. Deriva del modelo OmniVoice del repositorio original k2-fsa/OmniVoice, y forma parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform. El paquete está pensado para inferencia local de voz y traducción en macOS, con un tamaño total de repositorio de 0,8 GB.

La cuantización conserva en FP16 los pesos no cuantizados, las escalas y los sesgos del convertidor original, mientras que los pesos cuantizados usan almacenamiento afín de 4 bits con desquantización al vuelo en MLX. El paquete incluye pesos adaptadores LoRA locales, scripts de servidor TTS y de verificación, y un único shard `model.safetensors`. La fecha de publicación del paquete es diciembre de 2026, con 44 descargas y sin likes en el momento de la consulta.

Es relevante porque combina un modelo de voz con un formato de cuantización optimizado para hardware Apple Silicon, un nicho poco cubierto por las herramientas estándar de GGUF y vLLM. No obstante, la información pública del repositorio es escasa en cuanto a parámetros, contexto, licencia e idiomas, por lo que las filas correspondientes se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (adaptación local NOESIS); arquitectura base de voz/TTS o traducción, no detallada |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (grupos de 4 bits, U32 o U8) con pesos no cuantizados en FP16 |
| Idiomas soportados | no disponible |
| Licencia | heredada del repositorio original k2-fsa/OmniVoice; archivo LICENSE incluido, no detallada |
| Formato de pesos | safetensors (un shard, `model.safetensors`); metadatos en `mlx_manifest.json` / `model.safetensors.index.json` |

Ficha técnica adicional disponible: 313 tensores F16 y 199 tensores U8 en las cabeceras de safetensors; dtype de `config.json` igual a float32; tamaño de carpeta 804 MB; runtime objetivo `mlx_lm` para modelos causales o de traducción y `mlx_audio` para modelos de voz y TTS.

## Arquitectura y entrenamiento

El paquete se describe como una adaptación local de la arquitectura OmniVoice dentro del marco DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators) de AMAImedia. La arquitectura original corresponde al repositorio k2-fsa/OmniVoice, pero la model card no proporciona detalles sobre el tipo de red, número de capas, cabezas de atención, mecanismo de atención ni tamaño de vocabulario. El proceso de cuantización sí está documentado: se mantienen en FP16 los pesos no cuantizados, escalas y sesgos del convertidor ascendente, y los pesos cuantizados se almacenan en formato afín de 4 bits con desquantización al vuelo durante la ejecución en MLX.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO, ni proceso de ajuste de los adaptadores LoRA incluidos. Los scripts `apply_omnivoice_lora_mlx_20261221.py`, `run_omnivoice_4bit_direct_20261221.py`, `run_with_adapter_direct_20261221.py` y `verify_omnivoice_rowwise_local_20261221.py` acompañan al paquete, pero la model card no detalla su contenido ni resultados de validación.

## Capacidades

- Generación de voz y síntesis de habla (TTS), según la referencia a `mlx_audio` y los scripts de servidor TTS incluidos.
- Traducción o modelos causales, según la referencia a `mlx_lm` y a la plataforma de doblaje multilingüe.
- Ejecución local en macOS Apple Silicon mediante MLX y Metal, sin necesidad de GGUF ni de una segunda copia del modelo.
- Carga directa con el runtime MLX (`mlx_lm.load` y `generate`, o el cargador correspondiente de `mlx_audio`).
- Aplicación de adaptadores LoRA locales incluidos en el paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, razonamiento multi-paso, visión y audio de entrada: no disponibles.

## Casos de uso

- Doblaje automatizado multilingüe: el paquete forma parte de la plataforma NOESIS de automatización de doblaje, por lo que puede usarse como componente de síntesis de voz en un pipeline de localización de contenido audiovisual en macOS.
- Servidor TTS local: los archivos `tts_server_omnivoice_4bit_20261221.py` y los registros asociados permiten desplegar un servidor de síntesis de voz en una máquina Apple Silicon con 804 MB de disco y memoria unificada.
- Prototipado de voz en portátiles Mac: al ejecutarse con MLX y Metal, es adecuado para pruebas de TTS sin GPU dedicada, aprovechando la memoria unificada de los chips M-series.
- Evaluación de cuantización 4-bit en audio: útil para investigadores que comparan la calidad de una cuantización afín de 4 bits con pesos no cuantizados en FP16 frente al modelo original.
- Integración con adaptadores LoRA: los scripts `apply_omnivoice_lora_mlx_20261221.py` y `run_with_adapter_direct_20261221.py` permiten experimentar con ajuste ligero sobre el modelo base congelado.
- Inferencia de traducción o generación causal en local: si el modelo base es de traducción, puede cargarse con `mlx_lm` para tareas de texto en macOS sin conexión.
- Verificación de calidad de cuantización: el script `verify_omnivoice_rowwise_local_20261221.py` y el archivo `adapter_vs_baseline_4bit_20261221.json` sugieren un flujo de comparación entre el adaptador y la línea base cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete incluye `adapter_vs_baseline_4bit_20261221.json`, pero su contenido no se detalla en la model card.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el tamaño de carpeta es de 804 MB, lo que da una cota inferior del espacio en memoria unificada necesario, sin contar activaciones ni el runtime.
- GPU recomendadas: Apple Silicon M1 o posterior (la model card menciona M1 Max y otros chips M-series). No se mencionan GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente; no está dirigido a GPU NVIDIA de consumo.
- Opciones de despliegue: MLX (`mlx_lm` para modelos causales o de traducción, `mlx_audio` para voz y TTS); los scripts de servidor TTS incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-FP16-MLX-4bit (AMAImediacom) | no disponible | no disponible | heredada de k2-fsa/OmniVoice, no detallada | Apple Silicon (MLX) | Hugging Face, 44 descargas |
| OmniVoice original (k2-fsa/OmniVoice) | no disponible | no disponible | ver repositorio original | no disponible | Hugging Face, fecha de creación 2026-03-30 |
| Alternativas de TTS local | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos suficientes para comparar rendimiento ni parámetros con modelos alternativos.

## Limitaciones y advertencias

- La model card no detalla el número de parámetros, la longitud de contexto, los idiomas ni la licencia exacta; la licencia es heredada del repositorio original y debe consultarse el archivo LICENSE incluido.
- El recuento de parámetros no está verificado, por lo que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El modelo está restringido a macOS con Apple Silicon y runtime MLX; no es directamente portable a entornos Linux, CUDA ni a servidores estándar de inferencia.
- La cuantización a 4 bits puede degradar la calidad respecto a los pesos originales en FP16 o BF16; no se han publicado evaluaciones cuantitativas en la información disponible.
- El paquete incluye adaptadores LoRA locales cuyo origen y entrenamiento no se detallan, lo que dificulta la reproducibilidad.
- No hay evidencia publicada de sesgos, tasas de alucinación ni comportamiento multilingüe.
- El uso comercial está sujeto a los términos del repositorio original y de los autores de los pesos; no se confirma disponibilidad comercial en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/OmniVoice-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/k2-fsa/OmniVoice
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones (Boosty): https://boosty.to/amaimediacom
- Donaciones (DonateX): https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- Donaciones (DonationAlerts): https://www.donationalerts.com/r/djbionicl
