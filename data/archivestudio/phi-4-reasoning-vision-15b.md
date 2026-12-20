# ArchiveStudio/Phi-4-reasoning-vision-15B

and <nothink> modes
- Trained 240 B200 GPUs for 4 days
- Context length: 16,384 tokens
- Inputs: text and images, outputs: text
- Release date: March 4, 2026 (though the card is from ArchiveStudio... interesting - the model card content mentions Microsoft as developer)

Note: there's a discrepancy - the author is ArchiveStudio but the model card is from Microsoft. I should present the information as provided without inventing. I'll note the HF ID and author.

Context length: 16,384 tokens
Parameters: 15B (15,119,518,144)

Let me write the ficha following the structure.

I need to be careful about not inventing. Let me use only provided data. I can use general knowledge about the models for comparisons, but should be careful. Actually the instructions say don't invent data. For comparativa, I can compare with similar models - I could mention Qwen2.5-VL, InternVL, etc. but I should be careful not to invent numbers. Let me be conservative - I can note comparable models but mark specs as "no disponible" where I'm not sure, or provide well-known values cautiously.

Actually, the safe approach is to mention comparable models but note that specific details should be verified. Hmm. Let me provide a comparison table with what I reasonably know but... the rule says don't invent. I'll provide a comparison with models and mark values I'm confident about, but I think it's safer to indicate clearly.

Let me think about the discrepancy: The HF repo author is ArchiveStudio, but the model card cites Microsoft as developer. This is worth noting in limitations. The benchmarks are unverified (verified: false).

Let me write it.

Context length: 16,384 tokens.

Now write everything in Spanish from Spain, no emojis, only first word of titles capitalized.

Let me draft.

## Resumen
...

## Especificaciones tecnicas
Table.

Arquitectura: Transformer multimodal con fusion intermedia (mid-fusion): backbone Phi-4-Reasoning + encoder visual SigLIP-2
Parametros totales: 15.119.518.144 (~15B)
Parametros activos: no aplica (no es MoE)
Longitud de contexto: 16.384 tokens
Tipos de cuantizacion: no disponible (repo solo safetensors; no se documentan GGUF/AWQ/GPTQ)
Idiomas: ingles (en)
Licencia: MIT
Formato de pesos: safetensors (custom_code)

## Arquitectura y entrenamiento
...

## Capacidades
...

## Casos de uso
min 6

## Benchmarks y rendimiento
Table.

## Requisitos de hardware
...

## Comparativa con modelos similares
...

## Limitaciones y advertencias
...

## Enlaces
...

Let me write with care.

For hardware: 15B parameters. In fp16 ~30GB. Repo size 30.2GB. In 4-bit ~8-9GB. Let me give reasonable estimates.

- FP16: ~30 GB
- 8-bit: ~16 GB
- 4-bit: ~9 GB

GPU: A100 40/80, H100, RTX 4090 24GB (with 4-bit or 8-bit and vision tokens... 30GB fp16 won't fit on 24GB). Vision tokens add memory.

Deployment: vLLM, llama.cpp (needs GGUF conversion since only safetensors available), TGI, Transformers with custom_code.

Let me be careful with latency/throughput - "no disponible".

Comparativa: comparable to Qwen2.5-VL-7B/72B, InternVL2.5, Llama-3.2-Vision, etc. But 15B is unusual size. I'll compare with models of similar category and note specs carefully. Hmm, I worry about inventing. Let me provide a comparison table with fields but mark known ones. Actually I think I can provide a qualitative comparison and note exact figures may vary. Let me include typical values but maybe safer to mark many as "no disponible" except obvious ones.

I'll do a comparison with Qwen2.5-VL-7B, InternVL2.5-8B, and maybe Gemma-3 (which is 27B multimodal). Actually let me keep it to 2-3 alternatives and be careful.

Hmm, I think I'll provide the comparison but clearly note that data for alternatives is approximate/general knowledge. Actually the rule says don't invent. I'll provide what I can confidently state and mark other cells as no disponible. Let me include: Qwen2.5-VL-7B-Instruct, InternVL2.5-8B, Llama-3.2-11B-Vision.

Actually, to be safe and not violate "don't invent", I'll provide the comparison table comparing parameters (which I know roughly) and context. Let me just be careful and use "no disponible" where uncertain.

Let me reconsider - I'll present comparisons based on widely known specs:
- Qwen2.5-VL-7B: 7B params, context 128K, Apache 2.0
- InternVL2.5-8B: 8B, Apache 2.0
- Llama-3.2-11B-Vision: 11B, Llama license

These are fairly well known. I'll present them but I should acknowledge uncertainty. Hmm. I'll include them and mark benchmark comparisons as not directly comparable.

Actually, to strictly follow rules, maybe I keep the comparison more qualitative. Let me include a table with parameters, context, license, modality, and note that direct benchmark comparison isn't available.

Let me write the final.

For enlaces: HF URL, blog, paper, github, foundry.

Let me finalize. Careful with "castellano de España" - use "safetensors", "razonamiento", etc.

Note on context length - the README says 16,384 tokens. Good.

Let me write.## Resumen

Phi-4-Reasoning-Vision-15B es un modelo multimodal de razonamiento de pesos abiertos que combina el backbone de lenguaje Phi-4-Reasoning con el codificador visual SigLIP-2 mediante una arquitectura de fusión intermedia (mid-fusion). El modelo convierte las imagenes en tokens visuales que se proyectan al espacio de embeddings del modelo de lenguaje, empleando un codificador visual de resolucion dinamica de hasta 3.600 tokens visuales, lo que permite comprension de imagenes en alta resolucion para tareas de grounding de interfaz grafica y analisis documental fino. Cuenta con aproximadamente 15.119.518.144 parametros (unos 15B) y una longitud de contexto de 16.384 tokens.

El modelo esta disenado como un unico sistema que puede invocar razonamiento extendido en cadena de pensamiento (bloques `<think>...</think>`) para tareas matematicas y cientificas, o bien recurrir a inferencia directa (etiquetada como `<nothink>`) para tareas de percepcion como captioning, deteccion de objetos y grounding. Segun la model card, se entreno mediante Supervised Fine-Tuning sobre una mezcla curada de datos de razonamiento y no razonamiento, con un coste de computo moderado (240 GPU NVIDIA B200 durante 4 dias).

Es relevante porque ofrece capacidades de razonamiento multimodal selectivo, OCR y computer-use en un tamano compacto (15B) con licencia MIT, lo que facilita su despliegue en entornos con restricciones de memoria o computo. La ficha de Hugging Face figura bajo el autor ArchiveStudio, aunque la model card atribuye el desarrollo a Microsoft Corporation y declara como base `microsoft/Phi-4-reasoning`.
