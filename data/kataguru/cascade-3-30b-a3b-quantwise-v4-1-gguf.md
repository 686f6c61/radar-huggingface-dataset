# kataguru/Cascade-3-30B-A3B-QuantWise-v4.1-GGUF

## Resumen

Cascade-3-30B-A3B-QuantWise-v4.1-GGUF es una familia de cuantizaciones GGUF publicada por kataguru sobre el modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un transformer hibrido MoE de 31,58B parametros totales y unos 3,5B activos que combina capas Mamba2 con atencion y una mezcla de expertos con activacion squared-ReLU. El repositorio ofrece tres niveles de calidad (Good, Medium y Small) con precisiones medias de 4,55, 3,51 y 2,46 bpw respectivamente, disenados para ejecutarse en llama.cpp estandar sin parches en tiempo de ejecucion.

La relevancia de esta publicacion radica en el metodo de cuantizacion QuantWise v4.1, documentado en un preprint en Zenodo: aplica una rotacion residual exacta de Paley-Hadamard en FP64, GPTQ con Cholesky sobre todas las proyecciones y destilacion de escalas de bloque invariante de escala, sin podar ningun experto ni neurona. El resultado son ficheros GGUF de entre 9,05 y 16,74 GiB que, segun los datos del autor, reducen la divergencia KL frente a referencias GGUF no rotadas y mantienen una calidad cercana al BF16 en tareas de codigo y generacion multilingue (ingles, finlandes, aleman y multilingue general).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + atencion, MoE con 23 x 128 expertos y activacion squared-ReLU |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3,5B |
| Longitud de contexto | No disponible (no se indica en la model card) |
| Tipos de cuantizacion | GGUF: IQ4_NL (4,55 bpw, tier Good), IQ4_NL/Q2_0 (3,51 bpw, tier Medium), Q2_0 (2,46 bpw, tier Small) |
| Idiomas soportados | Ingles, finlandes, aleman y multilingue |
| Licencia | nvidia-open-model-license (licencia "other", NO comercial sin revisar terminos) |
| Formato de pesos | GGUF (compatible con llama.cpp >= b13709, LM Studio y Ollama) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16, 58,84 GiB) |
| Tamano del repositorio | 41,5 GB |
| Metodo de cuantizacion | QuantWise v4.1 (rotacion Paley-Hadamard, GPTQ, destilacion de escalas de bloque) |
| Pruning | 0% (sin recorte de expertos ni neuronas) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que alterna capas de espacio de estados Mamba2 con capas de atencion clasica, integrando un MoE con 23 matrices de 128 expertos y funcion de activacion squared-ReLU (ReLU al cuadrado). La cuantizacion QuantWise v4.1 aplica tres etapas sobre los pesos oficiales: (1) rotacion residual exacta H_2688 de Paley Tipo I en FP64, plegada en las 52 capas y 23 puertas de enrutamiento (max|delta logit| = 1,40e-6); (2) GPTQ con Cholesky de alta cobertura, ridge unificado para ReLU al cuadrado y pulido de escalas de bloque fp16 posteriores, aplicado a los 46 tensores MoE enrutados y a los 116 tensores densos siempre activos; y (3) destilacion KL multiplicativa de escalas de bloque en los tiers Medium y Small.

No se aplico entrenamiento adicional con SGD ni se modificaron los pesos oficiales: los tiers son puramente conversiones cuantizadas del BF16 original. El原作者 documenta que los ficheros son compatibles con llama.cpp sin parches, con checksums SHA-256 verificados frente al artefacto de Zenodo v1.0.0.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, template de chat nativo de Cascade-3).
- Razonamiento y generacion de codigo: el autor reporta resultados en HumanEval y HumanEval+ sobre el modelo cuantizado.
- Capacidades multilingues: ingles, finlandes, aleman y multilingue general; el autor evalua con un conjunto Euro-120 para detectar contaminacion de scripts CJK/Cirilico.
- Soporte de tool calling y function calling: no se indica explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no se indica explicitamente.
- Modo "thinking": la model card menciona que las evaluaciones de codigo se realizaron con "reasoning off"; no se documenta un modo think explicito.
- Capacidades de vision o audio: no disponibles (el base model es solo texto).

## Casos de uso

- Despliegue en portatil o Mac de 32 GiB: el tier Good (16,74 GiB) y el Medium (12,90 GiB) caben en memoria unificada de 24-32 GiB, permitiendo ejecutar un MoE de 31,58B en local con llama.cpp y LM Studio sin GPU dedicada.
- Servicio de inferencia en una GPU consumer de 16-24 GiB: el tier Medium (12,90 GiB) deja margen para KV cache y overhead, ejecutandose a 478,4 tok/s en RTX 5090 segun llama-bench.
- Inferencia en GPU de 12 GiB: el tier Small (9,05 GiB) permite cargar el modelo en tarjetas como RTX 3060 12GB, RTX 4070 o RTX 3080 aun con contexto reducido.
- Generacion de codigo asistida en produccion: HumanEval de 85,98% en tier Good identico al BF16 oficial, con tool chain de llama.cpp; util para autocompletado y refactoring con latencia baja (426,2 tok/s en RTX 5090).
- Atencion bilingue aleman-finlandes-ingles: el autor verifica ausencia de contaminacion de scripts y rendimiento estable en aleman sin datos de calibracion, lo que permite aplicaciones de soporte en mercados nordicos y centroeuropeos.
- Evaluacion comparativa de tecnicas de cuantizacion: el tier Medium en 3,51 bpw y el Small en 2,46 bpw sirven de baseline para estudios de destilacion de escalas de bloque y rotacion residual.
- Despliegue con Ollama o LM Studio: los GGUF son 100% compatibles con el esquema estandar y el tokenizer nativo, sin requerir llama.cpp compilado a medida.

## Benchmarks y rendimiento

Datos reportados por el autor del repositorio (Fresh-48, 4 dominios, 24.576 tokens/dominio, llama.cpp b13709, 1x RTX 5090 32 GiB):

| Tamano | Modelo | KLD 4-Dom ↓ | EN ↓ | Codigo ↓ | FI ↓ | DE (sin calibracion) ↓ | Top-1 ↑ | HumanEval / HE+ ↑ | Euro-120 ↓ | tg128 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 58,84 GiB | BF16 oficial (3 GPU) | 0,00000 | — | — | — | — | 100,00% | 85,98 / 80,49% | 0/120 | 116,0 tok/s |
| 16,74 GiB | IQ4_NL sin rotar | 0,09937 | 0,08014 | 0,08357 | 0,14162 | 0,09215 | 87,70% | 83,54 / 79,27% | 0/120 | 446,7 tok/s |
| 17,25 GiB | FiskQ-IQ4_NL | 0,09266 | 0,07727 | 0,06639 | 0,14406 | 0,08291 | 88,39% | 82,32 / 79,27% | 1/120 | 423,1 tok/s |
| 16,74 GiB | LayerFit-IQ4_NL | 0,06528 | 0,05021 | 0,04516 | 0,10275 | 0,06298 | 90,04% | 84,76 / 80,49% | 1/120 | 430,9 tok/s |
| **16,74 GiB** | **QuantWise v4.1 Good** | **0,05268 (−19,3%)** | **0,04076** | **0,03808** | **0,07364 (−28,3%)** | **0,05826 (−7,5%)** | **90,92%** | **85,98 / 80,49%** | 1/120 | 426,2 tok/s |
| 14,90 GiB | LayerFit-Q2_0_L | 0,14959 | 0,08630 | 0,06726 | 0,29157 | 0,15321 | 85,49% | 85,37 / 79,27% | 3/120 | 461,2 tok/s |
| 12,90 GiB | LayerFit-Q2_0_M | 0,22061 | 0,13800 | 0,11188 | 0,41383 | 0,21872 | 82,24% | 81,10 / 76,83% | 1/120 | 478,4 tok/s |

Nota: la tabla de la model card se corta en el tier Medium (12,90 GiB) de QuantWise; no hay datos publicados de benchmark para el tier Small (9,05 GiB) en la informacion disponible. Todas las mediciones usan -c 512, --chunks 48, -fa on; HumanEval con n=164, greedy T=0.0 y max_tokens=2048.

## Requisitos de hardware

- VRAM estimada: tier Small 9,05 GiB (~12 GiB con overhead de KV cache y buffers), tier Medium 12,90 GiB (~16 GiB), tier Good 16,74 GiB (~24 GiB).
- GPU recomendadas: RTX 5090 32 GiB (entorno de prueba del autor), A100 40/80 GiB, H100, RTX 4090 24 GiB, RTX 4080 16 GiB.
- Cabe en consumer GPU: si; RTX 4090/5090 para tier Good, RTX 4070/4080 para tier Medium, RTX 3060 12GB / 4070 Ti para tier Small.
- Opciones de despliegue: llama.cpp >= b13709 (stock), LM Studio, Ollama; sin necesidad de patches.
- Latencia y throughput: tier Good 426,2 tok/s (tg128) y tier Medium 478,4 tok/s en RTX 5090 segun llama-bench -p 512 -n 128 -r 5. El BF16 oficial en 3 GPUs rinde 116,0 tok/s, por lo que la cuantizacion multiplica por ~3,7 el rendimiento sin perdida significativa en HumanEval.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | KLD 4-Dom ↓ | HumanEval | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| BF16 oficial nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B total / ~3,5B activos | 58,84 GiB | 0,00000 | 85,98% | nvidia-open-model-license | Hugging Face (oficial) |
| IQ4_NL stock sin rotar | idem | 16,74 GiB | 0,09937 | 83,54% | nvidia-open-model-license | GGUF derivado |
| FiskQ-IQ4_NL | idem | 17,25 GiB | 0,09266 | 82,32% | nvidia-open-model-license | GGUF derivado |
| LayerFit-IQ4_NL | idem | 16,74 GiB | 0,06528 | 84,76% | nvidia-open-model-license | GGUF derivado (commit c7b61efd7b3f) |
| QuantWise v4.1 Good | idem | 16,74 GiB | 0,05268 | 85,98% | nvidia-open-model-license | Este repositorio |

Todos los competidores circulan sobre el mismo modelo base; la comparativa mide la efectividad de la cuantizacion, no arquitecturas alternativas. La model card no aporta comparativas contra otros MoE de 30B con arquitecturas distintas.

## Limitaciones y advertencias

- Licencia nvidia-open-model-license: no es una licencia estandar de uso comercial sin revisar; el autor usa license: other y la licencia del modelo base se hereda en las cuantizaciones. Verificar los terminos de NVIDIA antes de explotacion comercial.
- Los benchmarks publicados son mediciones del autor (Fresh-48, 4 dominios, 98.304 tokens) sin replicacion independiente; no se dispone de resultados de MMLU, GSM8K ni otras tareas estándar.
- No hay datos de benchmark para el tier Small (9,05 GiB) en la informacion disponible; su calidad real en produccion es incierta.
- La cuantizacion IQ4_NL para tier Good y la mezcla IQ4_NL/Q2_0 para Medium/Small implican perdidas de precision; el tier Small con Q2_0 puede degradar tareas fuera del idioma dominante o de razonamiento complejo.
- No se documentan sesgos especificos del modelo, pero heredan los del base Nemotron-Labs; el entrenamiento probablemente esta sesgado hacia ingles y datos web.
- Riesgo de alucinacion habitual en LLM de 30B cuantizados; no se reportan mediciones de factibilidad.
- El tier Good tiene "Stage 3 omitida" segun la model card (destilacion de escalas de bloque solo en Medium y Small), por lo que la calidad relativa entre tiers no es lineal con el tamano.
- Compatibilidad verificada con llama.cpp >= b13709; versiones anteriores pueden no soportar los tensores cuantizados o el esquema de rotacion.
- No se documenta naturaleza del soporte de tool calling ni de agentes; validar antes de usar en pipelines de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Preprint Zenodo (v1.0.0): https://doi.org/10.5281/zenodo.25700661
- Registro Zenodo: https://zenodo.org/record/25700661
- Paper arXiv referenciado en tags: arxiv:2606.25519
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
