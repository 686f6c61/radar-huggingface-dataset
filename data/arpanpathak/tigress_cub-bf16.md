# arpanpathak/tigress_cub-BF16

## Resumen

Tigress Cub v2.1 (BF16) es un ajuste fino del modelo google/gemma-4-26B-A4B-it, un transformer de arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. Lo desarrolla el autor independiente arpanpathak y se publica en Hugging Face como checkpoint fusionado en precision completa BF16, pensado para servir como base de conversiones (GGUF, AWQ) y para seguir aplicando tecnicas de ajuste como LoRA o DPO.

El modelo se especializa en programacion de sistemas, computacion cientifica, razonamiento agentico y lo que el autor denomina "humildad intelectual" (calibracion de la incertidumbre en las respuestas). Se entreno en una plataforma Jetson AGX Thor mediante LoRA SFT en BF16 seguido de DPO con 64 pares de preferencias, y hereda del modelo base una ventana de contexto de 131.072 tokens. Es relevante porque demuestra un flujo de ajuste completo (SFT + DPO) sobre un MoE grande ejecutado en hardware de borde, y porque ofrece variantes cuantizadas (NVFP4 y FP8) para distintos rangos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso, derivado de Gemma 4 |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 (este repo), FP8 y NVFP4 (repos separados del mismo autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE disperso con 26B parametros totales y 4B activos por token. El ajuste se realizo en dos fases sobre una Jetson AGX Thor. La fase 1 consistio en SFT con LoRA en BF16 (rango 32, alpha 64) manteniendo congelados los routers del MoE, sobre 1.893 secuencias y aproximadamente 3,25 millones de tokens del dataset arpanpathak/scientific-computing-and-autonomous-systems-programming (licencia Apache 2.0). La fase 2 aplico DPO con 64 pares de preferencias de alto contraste (rango 16, alpha 32, beta 0,1, learning rate 5e-6, 2 epocas), con una perdida de entrenamiento de 0,6438 y una precision de recompensas entre el 75 % y el 100 %.

El checkpoint publicado es la fusion en BF16 de los adaptadores LoRA sobre el modelo base, sin cuantizacion adicional. El autor publica tambien variantes cuantizadas selectivas en NVFP4 (17,6 GiB, para Blackwell) y FP8 (aproximadamente 28 GiB, para Hopper y Ada), lo que permite desplegar el mismo ajuste en distintos rangos de hardware.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento agentico y encadenamiento de pasos (multi-step reasoning).
- Programacion de sistemas y computacion cientifica, areas objetivo del dataset de ajuste.
- Soporte de tool calling y function calling (el ejemplo de vLLM activa `--enable-auto-tool-choice` con parser `gemma4`).
- Modo de razonamiento con etiquetas think, gestionado mediante `--reasoning-parser gemma4`.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (pipeline image-text-to-text en los tags), aunque el pipeline declarado en el repo es text-generation.
- Calibracion de la incertidumbre ("intellectual humility") como rasgo entrenado explicitamente en el DPO.
- Cache de prefijos y prefill troceado en vLLM para cargas de contexto largo.

## Casos de uso

- Asistente de programacion de sistemas: el modelo puede generar y revisar codigo de bajo nivel (gestion de memoria, concurrencia, drivers) gracias al ajuste especifico en sistemas y a sus 131.072 tokens de contexto, que permiten incluir archivos completos y trazas de compilacion en el prompt.
- Analisis de codigo cientifico: para revisar notebooks y scripts de simulacion numerica, el ajuste en computacion cientifica reduce errores conceptuales en algebra lineal, integracion numerica y tratamiento de errores de punto flotante.
- Agente autonomo con herramientas: con tool calling activado en vLLM, el modelo puede orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en pipelines de automatizacion.
- Atencion tecnica especializada: conversaciones multi-turno con contexto largo para diagnostico de fallos en entornos de computacion de alto rendimiento, aprovechando la ventana de 131k tokens para adjuntar logs extensos.
- Generacion de codigo en CI/CD: integrado como servicio vLLM con cache de prefijos, puede atender solicitudes de revision y parcheo de codigo en pipelines de integracion continua.
- Despliegue en borde: las variantes NVFP4 y FP8 del mismo ajuste permiten ejecutar el modelo en Jetson AGX Thor, RTX 50-series o GPUs Hopper, habilitando inferencia local en robots o sistemas embebidos.
- Evaluacion de incertidumbre: el entrenamiento en "humildad intelectual" lo hace adecuado para escenarios donde el modelo debe declarar cuando no sabe, como asistencia en dominios tecnicos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 52 GB de pesos mas overhead de KV cache; el autor indica que el repo ocupa unos 49 GiB en disco y recomienda A100/H100 de 80 GB.
- Variante FP8: aproximadamente 28 GiB, apta para H100, L40S, A100 40/80 GB y GPUs Ada/Hopper.
- Variante NVFP4: 17,6 GiB, para NVIDIA Blackwell (Jetson AGX Thor, RTX 50-series, B200, Colab G4 de 96 GB).
- No cabe en GPUs de consumo con 24 GB en BF16; en NVFP4 podria caber en RTX 50-series de gama alta.
- Despliegue recomendado con vLLM (`vllm serve`), con soporte de prefix caching y chunked prefill. El autor menciona conversion a GGUF y AWQ como uso previsto del checkpoint BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tigress Cub v2.1 BF16 | 26B totales / 4B activos (MoE) | 131.072 | Gemma Terms of Use | Hugging Face (arpanpathak) |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible | Gemma Terms of Use | Hugging Face (Google) |
| Tigress Cub FP8 | 26B totales / 4B activos (MoE) | 131.072 | Gemma Terms of Use | Hugging Face (arpanpathak) |
| Tigress Cub NVFP4 | 26B totales / 4B activos (MoE) | 131.072 | Gemma Terms of Use | Hugging Face (arpanpathak) |

La comparativa principal es frente al modelo base: Tigress Cub anade ajuste especifico en sistemas y computacion cientifica, DPO para calibracion y soporte de tool calling y razonamiento con parser de vLLM. Frente a las otras variantes del mismo autor, la diferencia es unicamente de precision y hardware objetivo.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado.
- El ajuste se hizo sobre un dataset pequeno (1.893 secuencias, 3,25 millones de tokens) y un DPO con solo 64 pares, lo que limita la generalizacion fuera de los dominios objetivo.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; el entrenamiento en "humildad intelectual" no lo elimina.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de produccion.
- El checkpoint BF16 requiere GPUs de 80 GB; para hardware menor hay que usar las variantes FP8 o NVFP4 o convertir a GGUF/AWQ.
- El ejemplo de despliegue usa parsers especificos (`gemma4`) que pueden no estar disponibles en todas las versiones de vLLM.
- No hay benchmarks publicados, por lo que el rendimiento real frente al modelo base no esta verificado de forma independiente.
- El recuento de parametros de la ficha de Hugging Face aparece marcado como no verificado; los datos de 26B/4B provienen de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arpanpathak/tigress_cub-BF16
- Variante NVFP4: https://huggingface.co/arpanpathak/tigress_cub
- Variante FP8: https://huggingface.co/arpanpathak/tigress_cub-FP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/arpanpathak/scientific-computing-and-autonomous-systems-programming
- Plataforma y paper: https://github.com/arpanpathak/thor-thunder-tigress-platform
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
