# AxiomicLabs/GPT-X3-150M

## Resumen

GPT-X3-150M es un modelo de lenguaje base de pequeno tamano (149,4 millones de parametros) desarrollado por Axiomic Labs como tercera generacion de su familia GPT-X. Emplea una arquitectura hibrida denominada TX5, que combina capas GDN2 (atención lineal de estado) con capas de atención completa gated GQA en una proporcion 3:1, sumando 24 capas en total. El modelo se entrena desde cero con un presupuesto de 75.000 millones de tokens de computo y una ventana de contexto de 2048 tokens.

Su relevancia reside en la eficiencia de datos: segun el autor, supera a SmolLM2-135M de Hugging Face en el Intelligence Index utilizando aproximadamente 27 veces menos tokens de entrenamiento (75B frente a 2T). Ademas, se posiciona como el primer modelo por debajo de 150M de parametros en superar un Intelligence Index de 30, liderando la Open SLM Leaderboard con 33,05 puntos. El modelo esta publicado bajo licencia Apache 2.0 y orientado exclusivamente al idioma ingles.

La ficha se basa en la model card publicada por el autor, que incluye especificaciones de arquitectura, desglose de parametros y resultados de benchmarks propios. No se dispone de informacion adicional fuera de la proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TX5 hibrida (GDN2 + gated GQA, proporcion 3:1) |
| Parametros totales | 149.400.930 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (block_size) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura TX5 consta de 24 capas que alternan tres capas GDN2 por cada capa de atencion completa gated GQA (18 GDN2 + 6 gated GQA). Las capas GQA incorporan normalizacion de query y key mediante OffsetRMSNorm y RoPE aplicado sobre 32 de las 64 dimensiones de cabeza, con 9 cabezas de query y 3 cabezas KV (agrupacion 3:1). Las embeddings estan atadas (tied) y el vocabulario es de 65.536 tokens, usando el tokenizador de LFM2.5 sin token BOS. La activacion es SiLU, la normalizacion RMSNorm y el dropout es cero. El MLP SwiGLU tiene un ratio oculto de 2,75 (1.584 unidades).

El entrenamiento se realizo en 143.052 pasos sobre dos GPUs, con un batch global de 524.288 tokens de computo por paso. Durante el primer 30% del entrenamiento se empleo prediccion de seis tokens objetivo por posicion (TST), para pasar despues a prediccion estandar del siguiente token. El total asciende a 75.000 millones de tokens de computo y aproximadamente 187.500 millones de tokens brutos. El optimizador es una combinacion de Muon (para pesos matriciales) y AdamW (para embeddings, normas y sesgos). La mezcla de datos es fija con nueve fuentes, en lugar de progresiva, para evitar problemas de adaptacion en modelos pequenos.

## Capacidades

- Generacion de texto en ingles con un modelo base (no ajustado para instrucciones de forma explicita, aunque entrenado con datasets SFT).
- Razonamiento aritmetico basico y resolucion de problemas matematicos (evaluado con ArithMark-3, 50,90%).
- Comprension lectora y sentido comun (HellaSwag 46,16%, PIQA 71,33%).
- Razonamiento cientifico de nivel basico (ARC-Easy 59,64%, ARC-Challenge 31,31%).
- Capacidad multilingue limitada: solo ingles declarado.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo thinking, vision ni audio.
- Entrenado sobre datasets de codigo y matematicas (UltraData-Code, UltraData-Math), aunque no se publican benchmarks especificos de codigo.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en cualquier GPU consumer y permite iterar sobre prompts y flujos conversacionales con contexto de 2048 tokens, suficiente para dialogos de varios turnos cortos.
- Clasificacion y etiquetado de texto: al ser un modelo base entrenado con datos diversos, puede adaptarse mediante fine-tuning ligero para tareas de analisis de sentimiento, categorizacion o extraccion de entidades en ingles.
- Generacion de texto en dispositivos con recursos limitados: sus 149M de parametros permiten despliegue en CPU o GPUs de gama baja, ideal para aplicaciones embebidas o edge computing.
- Educacion e investigacion: sirve como banco de pruebas para estudiar arquitecturas hibridas GDN2/GQA y tecnicas de eficiencia de datos en modelos pequenos.
- Generacion de codigo asistida en entornos con restricciones de hardware: aunque no se publican resultados de HumanEval, el entrenamiento sobre UltraData-Code sugiere cierta capacidad para autocompletar fragmentos simples.
- Tareas de razonamiento aritmetico basico: con un 50,90% en ArithMark-3, puede emplearse en calculos sencillos o como componente en pipelines de validacion matematica.
- Fine-tuning para dominios especificos: la licencia Apache 2.0 y el tamano reducido facilitan el ajuste sobre datos propietarios para sectores como legal, sanitario o financiero en ingles.

## Benchmarks y rendimiento

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-X3-150M | 149M | 33,05 | 46,16% | 59,64% | 31,31% | 71,33% | 50,90% |
| LFM2.5-350M-Base | 354,5M | 30,50 | 44,98% | 68,86% | 40,96% | 67,68% | 35,90% |
| Boris-2-Preview-1 | 144M | 27,91 | 45,23% | 58,38% | 29,95% | 69,21% | 37,60% |
| cagliostro-v3.5 | 146,35M | 27,49 | 43,41% | 53,75% | 29,35% | 68,06% | 45,30% |
| SmolLM2-135M | 135M | 27,13 | 43,22% | 58,63% | 29,69% | 68,44% | 39,20% |
| Gemma-3-270M | 268,1M | 25,16 | 41,33% | 57,11% | 28,24% | 68,66% | 35,60% |
| MobileLLM-R1-140M-base | 140M | 24,64 | 33,84% | 49,92% | 24,74% | 63,22% | 65,70% |
| GPT-2 Medium | 354,8M | 19,68 | 39,33% | 43,35% | 24,91% | 66,10% | 34,60% |

El Intelligence Index normaliza por azar HellaSwag, ARC combinado, PIQA y ArithMark-3, con pesos de 1,00, 1,00, 1,00 y 0,65 respectivamente. Los datos provienen de la Open SLM Leaderboard del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB para los pesos (149M x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,15 GB; en 4 bits, unos 0,08 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia en tiempo real.
- Cabe holgadamente en GPUs consumer e integradas; tambien en dispositivos moviles con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama si se generan pesos GGUF (no confirmado), vLLM y TGI para serving (compatibilidad no verificada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Int Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GPT-X3-150M | 149M | 2048 | 33,05 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8192 (tipico) | 27,13 | Apache 2.0 | Hugging Face |
| LFM2.5-350M-Base | 354,5M | no disponible | 30,50 | no disponible | Hugging Face |
| Gemma-3-270M | 268,1M | no disponible | 25,16 | Gemma license | Hugging Face |

GPT-X3-150M lidera el Intelligence Index entre los modelos de su categoria segun los datos del autor, superando a SmolLM2-135M y a modelos de mayor tamano como LFM2.5-350M-Base y Gemma-3-270M. Sin embargo, su contexto de 2048 tokens es inferior al de SmolLM2-135M, que soporta ventanas mas amplias.

## Limitaciones y advertencias

- Modelo base no ajustado explicitamente para seguir instrucciones; puede requerir fine-tuning para tareas conversacionales.
- Entrenado exclusivamente en ingles; no se garantiza un rendimiento aceptable en otros idiomas.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas factuales o matematicas complejas.
- No se documentan sesgos especificos, pero al entrenarse con datos web y sinteticos puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Los benchmarks provienen de la leaderboard del propio autor, lo que puede introducir sesgo de seleccion o metodologia no independiente.
- No se dispone de informacion sobre cuantizaciones oficiales ni compatibilidad verificada con frameworks de serving como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset SFTset-SLM: https://huggingface.co/datasets/AxiomicLabs/SFTset-SLM
- Dataset FactBase-DCLM: https://huggingface.co/datasets/AxiomicLabs/FactBase-DCLM
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
