# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s2

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-hin-b-s2 es un checkpoint de investigacion publicado por AdaptiveChunking dentro del proyecto beetle-hnet, un marco experimental centrado en tokenizacion dinamica a nivel de byte y arquitecturas H-Net. El modelo tiene 124.979.328 parametros y se ha entrenado sobre 2.000 millones de bytes (2B) de datos FineWeb, con un enfoque declarado "monolingual" orientado al hindi (sufijo `hin`), aunque la model card lista hasta doce idiomas en el dataset de entrenamiento.

La relevancia de este checkpoint es metodologica mas que de producto: forma parte de una matriz de experimentos (schedule B, seed 2, dechunk ema) disenada para estudiar el efecto de estrategias de chunking adaptativo en la tokenizacion byte-level y en la arquitectura H-Net. No es un modelo listo para produccion ni un asistente conversacional: es un artefacto reproducible con checkpoints intermedios, estado completo del entrenador y sondas de frontera sobre FLORES+.

El repositorio ocupa 21,0 GB e incluye multiples ramas `step-N` con pesos, configuracion y estado resumible del entrenador, lo que facilita la replicacion del experimento y el analisis de la evolucion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet), tokenizacion byte-level con dynamic chunking |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible en metadatos; la model card lista en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my en el dataset |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `config.json` y `training_config.yaml` por rama) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en el repositorio beetle-hnet (`architecture=hnet`), con un objetivo declarado `objective=parity` y un esquema de entrenamiento `schedule=B`. La tokenizacion es byte-level con dynamic chunking y decodificacion mediante `dechunk=ema`. El entrenamiento se ejecuto durante 15.219 pasos con batch de 32 y secuencias de 2.048 bytes, sobre un corpus FineWeb de 2B de bytes. La semilla empleada es la 2.

El repositorio sigue un layout estilo Beetle: ramas `step-N` con checkpoints en una programacion log2 consciente de fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase del objetivo, mas el paso final). Cada rama contiene `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo resumible del entrenador en `training_state/checkpoint.pt`. La rama `main` incluye los pesos y la configuracion del ultimo paso, ademas de `log.jsonl`, `final.json` y sondas de frontera FLORES+ en `probe/` una vez finalizado el run. Los tensores atados se almacenan una sola vez en `model.safetensors`; `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

## Capacidades

- Modelo de lenguaje a nivel de byte con tokenizacion dinamica; no es un asistente instruido ni dispone de plantilla de chat documentada.
- Generacion de texto autoregresiva sobre secuencias de bytes, con chunking adaptativo.
- Capacidad multilingue potencial derivada del dataset de entrenamiento (doce idiomas listados en la model card), aunque el sufijo `hin` sugiere un foco en hindi.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan modos especiales como thinking mode, vision o audio.
- Sondas de frontera FLORES+ incluidas en la rama `main` para evaluar comportamiento en cambios de idioma.

## Casos de uso

- Investigacion en tokenizacion byte-level: el checkpoint permite reproducir y comparar la estrategia de dynamic chunking frente a tokenizadores BPE o unigram convencionales, usando las ramas `step-N` para analizar la evolucion por fases.
- Estudio de arquitecturas H-Net: sirve como referencia empirica para evaluar el comportamiento de H-Net a escala 125M con secuencias de 2.048 bytes y objetivo parity.
- Analisis de fronteras entre idiomas: las sondas FLORES+ en `probe/` permiten medir como el modelo segmenta y predice cambios de idioma en texto multilingue.
- Replicacion de experimentos de entrenamiento: el estado resumible en `training_state/checkpoint.pt` permite reanudar el entrenamiento desde cualquier paso intermedio y validar la reproducibilidad con seed 2.
- Comparativas de esquemas de programacion de checkpoints: la programacion log2 consciente de fases facilita estudiar que pasos intermedios son informativos para analisis de convergencia.
- Base para fine-tuning controlado en hindi: al estar entrenado sobre FineWeb con foco declarado en hindi y licencia Apache 2.0, puede servir como punto de partida para experimentos de adaptacion supervisada en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124.979.328 parametros, en FP32 los pesos ocupan aproximadamente 0,5 GB; en FP16/BF16 unos 0,25 GB. La VRAM real dependera del overhead de activaciones y de la longitud de secuencia (entrenado con 2.048 bytes).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en precision reducida; para entrenamiento o reanudacion desde `training_state/checkpoint.pt` se recomienda al menos 16-24 GB (RTX 4090, A10, L4) y, para reproducir el run completo, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors; no se publican conversiones a GGUF, ni configuraciones para vLLM, TGI, llama.cpp u Ollama. La carga se realiza via `huggingface_hub` y `torch.load` segun el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-b-s2 | 124.979.328 | no disponible (entrenado con 2.048 bytes) | H-Net byte-level con dynamic chunking | Apache 2.0 | Hugging Face (AdaptiveChunking) |
| GPT-2 124M | 124M | 1.024 tokens | Transformer decoder clasico con BPE | MIT | Ampliamente disponible |
| Pythia 160M | 162M | 2.048 tokens | Transformer decoder con tokenizador GPT-NeoX | Apache 2.0 | EleutherAI |
| SmolLM-135M | 135M | 2.048 tokens | Transformer decoder con tokenizador BPE | Apache 2.0 | HuggingFaceTB |

La comparativa es aproximada: los tres modelos de referencia son transformers decoder con tokenizadores subword, mientras que este checkpoint emplea H-Net con tokenizacion byte-level y dynamic chunking. No hay datos de benchmarks publicados para este modelo que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de investigacion sin benchmarks publicados; no hay evidencia de calidad en tareas downstream.
- La model card no documenta sesgos conocidos, pero el entrenamiento sobre FineWeb puede heredar sesgos del corpus web.
- El riesgo de alucinacion no esta evaluado y el modelo no esta alineado con instrucciones ni con RLHF/DPO documentado.
- La longitud de contexto efectiva no esta documentada; el entrenamiento se realizo con secuencias de 2.048 bytes, lo que no equivale a 2.048 tokens.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no esta pensado para produccion y carece de evaluaciones de seguridad.
- El sufijo `hin` sugiere foco en hindi, pero la model card lista doce idiomas en el dataset; no hay evaluacion por idioma.
- El repositorio pesa 21,0 GB por la inclusion de multiples ramas `step-N` y estados del entrenador; descargar solo la rama necesaria es recomendable.
- No se publican conversiones a formatos de inferencia eficiente (GGUF, TensorRT-LLM), lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (dataset de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- FLORES+ (sondas de frontera): https://github.com/facebookresearch/flores
