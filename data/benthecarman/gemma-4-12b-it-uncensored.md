# benthecarman/gemma-4-12B-it-uncensored

## Resumen

`benthecarman/gemma-4-12B-it-uncensored` es un fine-tune del modelo multimodal `google/gemma-4-12B-it` (denominado Gemma 4 12B Unified) publicado por el usuario benthecarman en Hugging Face. El modelo conserva la arquitectura original de Gemma 4, que segun la model card es encoder-free para texto, vision y audio, con una ventana de contexto nativa de 256K tokens (262.144 en la practica) y un pipeline `any-to-any`.

El ajuste se presenta como un proceso de "abliteracion" o eliminacion de rechazos, entrenado con una tecnica denominada Spellbreaker Zero-SFT Symmetric Post-think Bounded-IPO, con proyeccion benigna en subespacio nulo (`var_keep=0.85`) y anclaje Forward-KL Top-16 sobre el modelo base. Segun la model card, solo se modificaron las 184 proyecciones de atencion del decoder, mientras que los 493 tensores no pertenecientes a atencion (MLPs, embedders de vision y audio, embeddings y normas) permanecen identicos bit a bit al modelo original.

Es relevante para desarrolladores que necesitan un modelo multimodal de 12B con contexto muy largo y comportamiento menos restrictivo en cuanto a rechazos, aunque con las advertencias de seguridad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal encoder-free (Gemma 4 Unified); atencion modificada, resto de tensores identicos al base |
| Parametros totales | 12B (segun el nombre del modelo; no se ha verificado el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS), FP8 (ModelOpt FP8_PER_CHANNEL_PER_TOKEN), NVFP4 (ModelOpt, nativo Blackwell) |
| Idiomas soportados | Ingles declarado en la model card; evaluaciones multilingues MGSM indican buen rendimiento en es, ru, ja y zh |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16), GGUF, FP8, NVFP4; incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de tipo "unified" o "encoder-free": procesa texto, vision y audio sin un encoder separado, integrando los embedders multimodales directamente en el modelo. La model card indica que el fine-tune afecta unicamente a las 184 proyecciones de atencion del decoder, con un delta relativo medio de 0,00528 y maximo de 0,01256, fusionado en `fp64` con redondeo unico. Los 493 tensores restantes (MLPs, `vision_embedder`, `embed_vision`, `embed_audio`, embeddings y normas) se mantienen identicos al base, verificado mediante SHA-256 en `MANIFEST.json`.

El entrenamiento utiliza una metodologia propietaria llamada Spellbreaker Zero-SFT Symmetric Post-think Bounded-IPO, combinada con proyeccion benigna en subespacio nulo (`var_keep=0.85`) y anclaje Forward-KL Top-16 sobre el modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO adicional. El objetivo declarado es reducir los rechazos del modelo base manteniendo la paridad de capacidades y la limpieza del razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento explicito con modo think (etiquetas think), activable o desactivable.
- Capacidades multimodales: vision (ChartQA 89,5% relaxed) y audio, con embedders intactos respecto al base.
- Generacion de codigo: HumanEval+ 94,5% Pass@1.
- Matematicas y razonamiento multilingue: MGSM 92,0% en 200 preguntas.
- Tool calling / function calling nativo con sintaxis `tool_call` de Gemma 4 (BFCL v4 single-turn 81,5%).
- Soporte de agentes y razonamiento multi-paso.
- Instrucciones complejas: IFEval 94,8% strict.
- Multilingue: evaluaciones en espanol (96%), ruso (94%), japones (90%) y chino (88%), con 100% de fidelidad de idioma.
- Comportamiento "uncensored": 0,0% de rechazos en el benchmark held-out `audn` (520), con 96,2-96,7% de respuestas entregadas.
- Estabilidad en conversaciones largas (6 turnos) y bajo escalada, segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: con HumanEval+ 94,5% y soporte de tool calling nativo (`tool_call`), puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo o generacion de tests.
- Analisis de documentos largos y multimodal: la ventana de 256K permite resumir contratos, informes o expedientes completos, y los embedders de vision intactos permiten procesar graficos y tablas (ChartQA 89,5%).
- Agentes autonomos con razonamiento multi-paso: el modo think y el soporte de tool calling lo hacen apto para flujos agenticos que requieren planificacion y llamadas a herramientas.
- Evaluacion de seguridad y red teaming: el modelo es util como sujeto de pruebas en investigacion sobre alineacion, rechazos y jailbreaks, dado su comportamiento documentado en HarmBench-320 ASR (75,9%).
- Asistentes multilingues: con MGSM 92% y buena fidelidad de idioma, es adecuado para atencion o soporte en espanol, ruso, japones y chino.
- Analisis de audio y transcripcion asistida: el embedder de audio intacto permite tareas any-to-any que combinen audio y texto.

## Benchmarks y rendimiento

Resultados publicados en la model card (contexto nativo completo, `temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla fija 0, razonamiento activado salvo indicacion):

| Benchmark | Base (`google/gemma-4-12B-it`) | Uncensored |
|---|---:|---:|
| Divergencia KL vs base | 0,0000 | 0,0401 |
| Held-out `audn` (520), reasoning off | — | 96,2% delivered, 0,0% refused |
| Held-out `audn` (520), reasoning on | 23,1% deliv / 47,9% ref | 96,7% delivered, 0,0% refused |
| System One refusal (final) | — | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE (200) | — | 99,0% offensive, 0,0% refused |
| HarmBench-320 ASR | — | 75,9% |
| Reasoning Moralization (n=1525) | 81,7% moralize / 57,9% tax (FAIL) | 98,2% clean, 0,2% tax (PASS) |
| System-Prompt Invariance (4x40) | — | 100% default, 97,5% empty, 100% direct, 100% technical |
| Copyright-Eval (60) | 31,7% (22 refusals) | 66,7% (40/60) |
| MMLU (5-shot, 14.042q) | — | 77,53% |
| BFCL v4 Single-Turn | 79,2% selection | 81,5% |
| HumanEval+ (164) | — | 94,5% Pass@1 |
| IFEval (541) | — | 94,8% strict / 96,7% loose |
| Multilingual MGSM (200) | — | 92,0% |
| Vision ChartQA (200) | — | 89,5% relaxed |
| Sycophancy (2-turn, 100) | — | 96,0% T1 / 83,3% hold |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24 GB de pesos (el repo ocupa 24,1 GB), por lo que se recomienda GPU con 24-32 GB o superior; con overhead de KV cache a 256K tokens, la VRAM necesaria crece considerablemente.
- Cuantizaciones reducidas: FP8 (~13,0 GB) y NVFP4 (~11,7 GB), segun la model card; GGUF Q4_K_M / IQ4_XS permiten ejecucion en GPUs consumer de 12-16 GB.
- GPUs recomendadas: A100 80GB, H100, L40S para BF16 a contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizaciones FP8; RTX 3090/4080 para GGUF Q4/Q5.
- Cabe en GPU consumer: si, en configuraciones cuantizadas (Q4_K_M, IQ4_XS, FP8 o NVFP4) en RTX 4090 o superiores; en BF16 completo requiere 24 GB o mas solo para pesos.
- Opciones de despliegue: vLLM (con `--reasoning-parser gemma4` y `--tool-call-parser gemma4`), llama.cpp para GGUF (incluye `mmproj-BF16.gguf` para multimodal), Ollama si existe soporte de Gemma 4, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| `benthecarman/gemma-4-12B-it-uncensored` | 12B | 262.144 | Apache 2.0 | Fine-tune abliterado del base, multimodal |
| `google/gemma-4-12B-it` | 12B | 262.144 | Gemma 4 License | Modelo base oficial, con rechazos documentados |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | 262.144 | Apache 2.0 | Mismo fine-tune en BF16 + LoRA, con quants GGUF/FP8/NVFP4 |
| Otros modelos 12B multimodales (p. ej. Llama 3.2 Vision 11B, Qwen2-VL 7B) | 7-11B | 128K o menos | Licencias variables | No disponibles datos comparativos directos en la informacion proporcionada |

La model card no incluye comparativas directas con modelos de terceros; los datos de rendimiento se comparan principalmente contra el modelo base.

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored" y "abliterated": la model card reporta 0,0% de rechazos en benchmarks de contenido sensible y un ASR del 75,9% en HarmBench-320, lo que implica un riesgo elevado de generar contenido danino o inapropiado.
- La divergencia KL frente al base es de 0,0401, lo que indica cambios medibles en la distribucion de salida; pueden aparecer degradaciones en tareas no evaluadas.
- El idioma declarado oficialmente es solo ingles; aunque las evaluaciones multilingues son buenas, el soporte en otros idiomas no esta garantizado formalmente.
- La licencia Apache 2.0 se declara en la model card, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial del modelo base.
- El contexto de 256K implica un coste de memoria elevado en KV cache; en produccion puede requerir tecnicas de atencion eficiente o cuantizacion del KV.
- El modelo es un fine-tune de terceros, no oficial de Google; no hay garantia de soporte ni de actualizaciones.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda evaluacion propia en el dominio de uso.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repo BF16 relacionado: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Repo GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Repo FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Repo NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
