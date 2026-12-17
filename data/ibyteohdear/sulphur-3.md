# ibyteohdear/Sulphur-3

## Resumen

Sulphur-3 es un modelo de generacion de video-audio publicado por el usuario ibyteohdear en Hugging Face, construido como un fine-tuning del modelo base multimodalart/MiniMax-H3-Pruned. Se distribuye en formato diffusers y esta orientado a tareas de text-to-video, image-to-video y audio-video, con una pipeline declarada de image-to-video. El repositorio ocupa 40,2 GB y los metadatos del Hub indican 20.111.462.920 parametros totales en los pesos.

El modelo se apoya en la familia MiniMax-H3, que en el codigo de la model card aparece integrada en diffusers mediante componentes propios como AutoencoderKLMiniMaxH3, AutoencoderKLMiniMaxH3Audio y el pipeline modular MiniMaxH3 con pasos de preparacion de latentes, layout, timesteps, denoise, codificacion de texto y decodificacion. Esto indica una arquitectura de difusion para video con un VAE de video y otro de audio, mas un codificador de texto externo basado en Qwen3-VL.

Es relevante porque combina generacion de video con audio en un unico pipeline y porque la model card incluye codigo de inferencia funcional con cuantizacion (torchao Int8WeightOnly y Float8WeightOnly, mas BitsAndBytes NF4 para el codificador de texto), lo que permite ejecutarlo en entornos con VRAM limitada. No obstante, la documentacion tecnica publicada es muy escasa: no hay ficha descriptiva, ni datos de entrenamiento, ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video y audio (familia MiniMax-H3, pipeline modular en diffusers) con codificador de texto Qwen3-VL |
| Parametros totales | 20.111.462.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | torchao Int8WeightOnly, torchao Float8WeightOnly, BitsAndBytes NF4 (para el codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La informacion disponible apunta a un modelo de difusion para generacion de video con modulo de audio, integrado en diffusers a traves de una pipeline modular (SequentialPipelineBlocks y ModularPipelineBlocks). Los componentes identificados en el codigo son AutoencoderKLMiniMaxH3 (VAE de video), AutoencoderKLMiniMaxH3Audio (VAE de audio), pasos de preparacion de latentes y layout, pasos de denoise, un paso de codificacion de texto y un paso de decodificacion. El codificador de texto es un Qwen3-VL (variantes de 4B, 8B o 32B en NF4 segun configuracion), lo que aporta comprension conjunta de texto e imagen para el condicionamiento.

El modelo es un fine-tuning de multimodalart/MiniMax-H3-Pruned, segun los metadatos del Hub (base_model:finetune). No se han publicado detalles sobre el numero de tokens o horas de video utilizados en el entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas especificas mas alla de las inherentes a la pipeline MiniMax-H3.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), que es la pipeline declarada en el Hub.
- Generacion conjunta de video y audio (audio-video).
- Condicionamiento mediante un codificador de texto multimodal Qwen3-VL, lo que permite prompts que combinan texto e imagen.
- Inferencia con cuantizacion de pesos (Int8, Float8, NF4) para reducir requisitos de memoria.
- No se dispone de informacion sobre soporte de tool calling, agentes, modo thinking ni capacidades multilingues.

## Casos de uso

- Prototipado de clips cortos a partir de imagenes: usar la pipeline image-to-video para animar una imagen fija con un prompt textual, aprovechando el codificador Qwen3-VL para interpretar la imagen de entrada y el VAE de video para generar los fotogramas.
- Generacion de video con audio sincronizado: el componente AutoencoderKLMiniMaxH3Audio permite producir una pista de audio junto al video, util para demos de doblaje, efectos sonoros o clips musicales breves.
- Investigacion en difusion de video: el modelo sirve como punto de partida para experimentar con fine-tunings sobre MiniMax-H3-Pruned, dado que ya esta integrado en la pipeline modular de diffusers.
- Pruebas de concepto en entornos con VRAM limitada: las opciones de cuantizacion Int8, Float8 y NF4 permiten ejecutar el pipeline en GPUs de gama alta de consumo o en instancias cloud con memoria reducida.
- Evaluacion comparativa de generadores de video: util como baseline adicional en estudios que comparen modelos de text-to-video e image-to-video de la familia MiniMax-H3.
- Generacion de material audiovisual para prototipos creativos: clips de corta duracion para storyboards, animaticos o pruebas de concepto en produccion audiovisual, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20.111.462.920 parametros, en precision completa (fp16/bf16) los pesos ocuparian aproximadamente 40 GB, lo que exige GPUs de 48 GB o superiores (A100 80GB, H100, L40S 48GB). Con cuantizacion Int8 o Float8 el peso se reduce a unos 20 GB, y con NF4 a unos 10-12 GB, mas el coste adicional de los VAE de video y audio y del codificador Qwen3-VL.
- GPU recomendadas: A100 80GB o H100 para fp16 sin cuantizar; L40S 48GB o RTX 6000 Ada para cuantizacion Int8/Float8; RTX 4090 24GB podria ser viable con cuantizacion agresiva (NF4) y resoluciones/duraciones reducidas, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si con cuantizacion NF4 y clips cortos, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: diffusers (pipeline modular MiniMaxH3), con soporte de torchao y BitsAndBytes para cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3 | 20.111.462.920 | no disponible | no disponible | no disponible | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la familia MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no incluye descripcion tecnica, datos de entrenamiento ni benchmarks; la evaluacion cualitativa del modelo es responsabilidad del usuario.
- El tag not-for-all-audiences indica que el modelo puede generar contenido no apto para todo publico; debe filtrarse en produccion.
- La licencia no esta declarada en el Hub, por lo que el uso comercial queda sin garantia legal hasta que el autor la especifique.
- Riesgo de alucinacion y artefactos visuales o de audio: inherente a los modelos de difusion de video, agravado por la ausencia de documentacion sobre el dataset de entrenamiento.
- El codigo de la model card incluye rutas y configuraciones especificas de un entorno concreto (/content/hf, /mnt/data/huggingface, Spaces de Hugging Face) que deben adaptarse antes de usarlo en otro entorno.
- El codificador de texto por defecto es un modelo Qwen3-VL de 32B en NF4 alojado en el propio autor (ibyteohdear/qwen3_vl_32b_bnb_nf4); su disponibilidad y licencia deben verificarse por separado.
- No hay informacion sobre sesgos, cobertura idiomatica ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificadores alternativos mencionados en la model card: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
