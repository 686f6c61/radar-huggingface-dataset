# MrNaveen/NeuroBrain-Instruct-70M

## Resumen

HybridBrain-Instruct-70M es un modelo de lenguaje causal de 74,41 millones de parametros desarrollado por MrNaveen y publicado bajo licencia Apache 2.0. Se trata de un modelo instruct entrenado desde cero en PyTorch, con una arquitectura hibrida propia denominada HybridBrain-V2 que sustituye la atencion cuadratica estandar por una combinacion de atencion local de ventana deslizante y una memoria asociativa recurrente de complejidad lineal. El objetivo es reducir el coste computacional y el crecimiento del estado recurrente en secuencias largas manteniendo capacidad de recuperacion asociativa a largo plazo.

El modelo encaja en la categoria de modelos pequenos de investigacion y prototipado: 74,41M de parametros, vocabulario de 16.384 tokens BPE y una ventana de contexto de 1.024 tokens en preentrenamiento y 512 en SFT. Su interes radica en la arquitectura: demuestra una implementacion completa y reproducible (paquete `hybridbrain` en PyPI, repositorio GitHub y paper en Zenodo) de un transformer hibrido con memoria hebbiana de rango bajo, cuantizacion no documentada y despliegue en entornos de muy bajos recursos.

La relevancia actual es la de un caso de estudio abierto sobre arquitecturas O(N) alternativas a la atencion cuadratica, no la de un modelo competitivo frente a LLMs de escala similar. Los resultados declarados se limitan a perdida de validacion/test en su propio corpus y a dos benchmarks de razonamiento en zero-shot (PIQA y ARC-Easy) con precisiones modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2 (hibrida O(N)): atencion de ventana deslizante causal + memoria hebbiana de pesos rapidos de rango bajo + FFN SwiGLU con RMSNorm |
| Parametros totales | 74.849.420 (74,41M) segun metadatos del Hub; embeddings de entrada/salida atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (preentrenamiento) / 512 tokens (SFT) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16, ~149 MB en safetensors) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); libreria `hybridbrain` |

## Arquitectura y entrenamiento

La arquitectura HybridBrain-V2 se compone de 12 bloques hibridos con dimension oculta de 640, escala residual 1/sqrt(2·num_layers), y dos mecanismos diferenciados: por un lado, un mixer de sintaxis local mediante atencion causal de ventana deslizante de 128 tokens con 10 cabezas, dimension de cabeza 64 y RoPE; por otro, una memoria asociativa de largo alcance implementada como pesos rapidos hebbianos por bloques (chunked), de rango 192, con factor de decaimiento 0,98, alpha 0,1, chunk_size 128 y gating sigmoide aprendido. La FFN utiliza SwiGLU con mlp_ratio 2,8 (hidden_dim 1.792) y RMSNorm. El tokenizador es un BPE SentencePiece propio de 16.384 tokens.

El entrenamiento se realizo desde inicializacion aleatoria (perdida inicial ~9,86) en tres fases. La fase 1 (1.000M de tokens) uso una mezcla educativa y narrativa (FineWeb-Edu, SimpleStories, Wikipedia y PG-19), alcanzando perdida de validacion de 3,0167 y de test de 3,0966. La fase 2 (300M de tokens) aplico un cooldown con 50% Cosmopedia-v2, 30% FineWeb-Edu y 20% SimpleStories, bajando la perdida de validacion a 2,6479 y la de test a 2,6284 (perplejidad 13,85). La fase 3 realizo SFT supervisado con 67.631 pares de instrucciones en ingles libres de tokens desconocidos (alpaca-cleaned, dolly-15k, no_robots y queensland-ai-meetup-sft-v2) con mascara en tokens de prompt, llegando a una perdida de validacion SFT de 2,2643 (perplejidad 9,62). No se documentan etapas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, con salida completada y tarea de causal language modeling.
- Seguimiento de instrucciones y conversacion de un turno o varios, gracias a la fase de SFT con formateo de chat.
- Recuperacion asociativa de dependencias a larga distancia dentro de la ventana de contexto, mediante la memoria hebbiana de pesos rapidos.
- Razonamiento de sentido comun fisico y conocimiento escolar elemental en modo zero-shot (PIQA y ARC-Easy), aunque con rendimiento limitado.
- Eficiencia computacional de orden O(N) en atencion, con estado recurrente acotado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo ingles declarado; otros idiomas no disponibles.
- Capacidades de vision, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Prototipado y ensenanza de arquitecturas hibridas O(N): el modelo sirve como implementacion de referencia completa (codigo, tokenizador, pesos y paper) para investigar atencion de ventana local combinada con memoria asociativa en entornos academicos o de formacion.
- Despliegue en dispositivos con recursos muy limitados: con ~149 MB en bfloat16, cabe en CPUs, Raspberry Pi o moviles, permitiendo generar texto offline sin GPU dedicada.
- Experimentos de investigacion sobre memoria de largo alcance: la memoria hebbiana de rango bajo permite estudiar como se degrada o mantiene la recuperacion asociativa al variar window_size, rank o decay dentro de los 1.024 tokens de contexto.
- Generacion de historias y texto creativo en ingles: el modelo usa SimpleStories en su corpus y esta ajustado para completar prompts narrativos con `generate_text`.
- Asistentes conversacionales de dominio cerrado con presupuesto minimo: con 512 tokens de contexto SFT, se pueden construir chatbots de preguntas frecuentes o tutorias basicas de ingles en servidores modestos.
- Evaluacion comparativa de mecanismos de atencion: al exponer benchmarks abiertos (PIQA, ARC-Easy) y perdida de test en su propio corpus, sirve como baseline reproducible frente a transformers pequenos equivalentes en tareas de razonamiento elemental.
- Prototipos embebidos en pipelines de CI para test de regresiones de arquitectura: el paquete `hybridbrain` y los pesos permiten integrar el modelo en pruebas automatizadas de nuevos metodos de atencion o memoria sin coste de inferencia relevante.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, split validation | Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, split test | Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | Perplexity | 9,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~300-500 MB en bfloat16 (pesos de 149 MB mas estado intermedio y cache local de ventana de 128 tokens); en FP32 rondaria 600 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) funciona con holgura; tambien es viable en A100/H100 sin aprovechar su capacidad, por lo que no se recomiendan para este tamano.
- Cabe en GPU consumer y en hardware sin GPU: si, cabe en cualquier GPU consumer e incluso en CPU, Raspberry Pi o moviles, dado el tamano reducido del modelo.
- Opciones de despliegue: libreria `hybridbrain` (PyTorch) es la unica soportada oficialmente; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridBrain-Instruct-70M | 74,41M | 1.024 / 512 tokens | Hibrida O(N): atencion local + memoria hebbiana | Apache 2.0 | Hugging Face, PyPI, GitHub, Zenodo |
| GPT-2 small | 124M | 1.024 tokens | Transformer causal estandar | MIT | Hugging Face, ecosistema amplio |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Transformer decoder con RoPE | Apache 2.0 | Hugging Face, amplio soporte |

HybridBrain-Instruct-70M se posiciona entre los modelos mas pequenos de la categoria, con una arquitectura no estandar que prioriza el escalado lineal y la memoria asociativa. Frente a GPT-2 small y TinyLlama-1.1B, carece de resultados comparativos publicados en benchmarks comunes; los unicos datos disponibles son PIQA (63,5) y ARC-Easy (39,5), y no hay mediciones equivalentes en esta ficha para los modelos alternativos. El ecosistema de despliegue es mucho mas limitado que el de los transformers estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus en ingles de dominio educativo y narrativo (FineWeb-Edu, SimpleStories, Cosmopedia-v2), es previsible sesgo anglocentrico y de estilo formal, aunque no se mide.
- Riesgo de alucinacion: alto en tareas factuales dado el tamano (74,41M) y la ausencia de RLHF; la perplejidad de 13,85 en test indica un modelo de baja capacidad respecto a LLMs actuales.
- Limitaciones de contexto e idioma: solo ingles soportado; contexto efectivo de 1.024 tokens en base y 512 en SFT; no apto para tareas que requieran dependencias mas alla de la ventana o multilingues.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card indica licencia Apache 2.0, mientras que el paper en Zenodo v1.0.0 se publica con CC BY 4.0.
- Caveat para produccion: los benchmarks oficiales son declarados por el autor y no estan verificados (`verified: false` en el model-index). La libreria `hybridbrain` es una dependencia propia, sin soporte en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita opciones de despliegue y optimizacion.
- El repositorio ocupa ~0,2 GB y el modelo no dispone de cuantizaciones publicadas; portar a GGUF u otros formatos requeriria desarrollo propio por la arquitectura personalizada.
- La model card referencia la entrada `MrNaveen/hybridbrain-Instruct-70M` (sin el prefijo NeuroBrain-), mientras que la URL del Hub es `MrNaveen/NeuroBrain-Instruct-70M`, lo que puede causar ambiguedad en scripts de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo base referenciado en la model card: https://huggingface.co/MrNaveen/hybridbrain-70M
- Modelo instruct referenciado en la model card: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Repositorio GitHub (HybridBrain-LLM): https://github.com/proj24ai-26/HybridBrainLM
- Paquete PyPI: `pip install hybridbrain`
- Paper en Zenodo (v1.0.0, CC BY 4.0): https://doi.org/10.5281/zenodo.25792139
