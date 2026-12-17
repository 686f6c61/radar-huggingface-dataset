# ggufvault/VoxCPM2-i1-GGUF

## Resumen

VoxCPM2-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/VoxCPM2, publicada por el usuario ggufvault. Se trata de un modelo orientado a síntesis de voz (text-to-speech) con soporte de clonación de voz y diseño de voz, entrenado con arquitectura de difusión y capacidades multilingües en ocho idiomas (zh, en, ar, my, da, nl, fi, fr). La cuantización se ha realizado con llama.cpp mediante cuantizaciones no lineales IQ con protección de tensores de salida y embeddings en Q8_0.

El modelo base declara 2.29B parámetros en la model card, aunque los metadatos del Hub reportan 1.471.744.128 parámetros en los pesos completos. El repositorio ocupa 2.5 GB y ofrece tres variantes cuantizadas (IQ4_NL, IQ4_XS e IQ3_M) que caben en menos de 1 GB de disco y aproximadamente 1.5 GB de RAM/VRAM, lo que permite desplegar TTS multilingüe en hardware de consumo.

Su relevancia actual radica en que permite ejecutar localmente un modelo de voz con clonación y diseño de voz en Ollama, llama.cpp o LM Studio, sin depender de servicios en la nube, con licencia Apache 2.0 y compatibilidad con endpoints estilo OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (modelo de sintesis de voz, tags: diffusion, audio, voxcpm); detalles de la arquitectura interna no disponibles |
| Parametros totales | 2.29B segun model card; 1.471.744.128 segun metadatos del Hub (no disponible la explicacion de la discrepancia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | IQ4_NL (~4.50 bpw, 0.91 GB), IQ4_XS (~4.25 bpw, 0.87 GB), IQ3_M (~3.66 bpw, 0.75 GB); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repo ggufvault/VoxCPM2-GGUF |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como de difusión aplicada a audio y síntesis de voz (tags `diffusion`, `audio`, `tts`, `voxcpm`), con capacidades de clonación de voz (`voice-cloning`) y diseño de voz (`voice-design`). No se proporcionan detalles sobre la arquitectura interna (número de capas, mecanismo de atención, componente de audio) ni sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

La información disponible describe el proceso de cuantización: cuantizaciones no lineales IQ con protección de tensores de salida y embeddings en Q8_0, perfil `sota_protect`, calibración con el corpus `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought; composición: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con parámetros `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración). El chat template es ChatML, copiado de openbmb/VoxCPM2, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finés y francés.
- Clonación de voz a partir de muestras de referencia.
- Diseño de voz (voice design) para generar voces con características especificadas.
- Procesamiento de audio mediante arquitectura de difusión.
- Compatibilidad con el formato de chat ChatML y plantilla Jinja embebida en el GGUF (`--jinja`).
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Compatibilidad con endpoints estilo OpenAI (`llama-server`).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Síntesis de voz local para aplicaciones de accesibilidad: el modelo puede generar audio a partir de texto en ocho idiomas ejecutándose en hardware de consumo (menos de 1 GB de pesos en IQ4_XS), lo que permite integrar lectores de pantalla o asistentes de voz sin conexión a la nube.
- Clonación de voz para doblaje y locución: con las capacidades de voice cloning, se pueden generar locuciones con la voz de un hablante de referencia para vídeos, audiolibros o contenido formativo, siempre que se cuente con el consentimiento del hablante.
- Diseño de voces para personajes de videojuegos o asistentes virtuales: la función de voice design permite crear voces sintéticas con características definidas sin necesidad de grabar a un actor de voz.
- Atención al cliente con respuestas habladas: el modelo puede integrarse detrás de un servidor `llama-server` compatible con la API de OpenAI para generar respuestas de voz en sistemas de IVR o chatbots con salida de audio.
- Generación de audio multilingüe para e-learning: la cobertura de ocho idiomas permite producir material formativo hablado en chino, inglés, árabe, danés, neerlandés, finés, francés y birmano desde una única instalación local.
- Prototipado de pipelines de TTS en investigación: al estar disponible en GGUF con cuantizaciones IQ, los investigadores pueden evaluar el modelo en entornos con VRAM limitada (por ejemplo, portátiles con GPU de 4-8 GB) usando Ollama o llama.cpp antes de escalar a la versión completa.
- Integración en flujos de trabajo con LM Studio u Open WebUI: la disponibilidad del GGUF con chat template ChatML y compatibilidad con endpoints permite añadir salida de voz a interfaces de chat locales existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica comparaciones cualitativas entre cuantizaciones: IQ4_NL "outperforms Q4_K_S at similar size" e IQ3_M "outperforms Q3_K_M via importance calibration", sin cifras concretas.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1.5 GB para IQ4_NL (0.91 GB) e IQ4_XS (0.87 GB); ~1.4 GB para IQ3_M (0.75 GB).
- Cabe en GPUs de consumo: cualquier GPU con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y también en CPU con suficiente RAM.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo, GPUs de gama media como RTX 3060 o superiores permiten descarga completa en GPU (`-ngl 99`) con margen amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Parámetros de ejecución sugeridos en la model card: `-ngl 99 -fa auto -c 8192 --jinja`, temperatura 0.7 en el Modelfile de Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card solo compara internamente las cuantizaciones del propio modelo (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M) y menciona el repositorio hermano ggufvault/VoxCPM2-GGUF con K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) como alternativa de mayor tamaño dentro de la misma familia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2-i1-GGUF (IQ4_XS) | 2.29B (model card) / 1.47B (Hub) | no disponible | apache-2.0 | GGUF en Hugging Face |
| VoxCPM2-GGUF (K-quants) | mismos que el base | no disponible | apache-2.0 | GGUF en Hugging Face |
| openbmb/VoxCPM2 (base) | 2.29B (model card) | no disponible | apache-2.0 | safetensors en Hugging Face |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de voz multilingüe, es esperable que la calidad varíe entre idiomas (los ocho idiomas declarados incluyen lenguas con menos recursos como el birmano).
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones de fidelidad ni de inteligibilidad; las cuantizaciones de 3 y 4 bits pueden degradar la calidad de la síntesis respecto al modelo base.
- La longitud de contexto no está documentada; los ejemplos usan 8192 tokens, pero no se confirma como límite oficial.
- La discrepancia entre los parámetros declarados en la model card (2.29B) y los metadatos del Hub (1.471.744.128) no está explicada y conviene verificarla antes de planificar recursos.
- El pipeline declarado en el Hub es `text-generation`, aunque las etiquetas y la descripción corresponden a TTS; la integración con herramientas que esperan un modelo de texto puede requerir configuración adicional.
- Licencia Apache 2.0: permite uso comercial, pero el uso de clonación de voz implica obligaciones legales y éticas sobre consentimiento y derechos de imagen/voz que no cubre la licencia.
- El repositorio tiene 493 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros (ggufvault), no oficial de openbmb, por lo que la reproducibilidad de la calibración depende del autor.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su funcionamiento en pipelines que las requieran.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio hermano con K-quants estándar: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_XS.gguf
- Descarga directa IQ4_NL: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_NL.gguf
- Descarga directa IQ3_M: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ3_M.gguf
