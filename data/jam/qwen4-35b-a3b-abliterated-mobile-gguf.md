# jam/Qwen4-35B-A3B-abliterated-mobile-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-mobile-GGUF es una redistribución cuantizada y podada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario jam en Hugging Face. El objetivo declarado es conseguir una build de unos 12,5 GB que pueda ejecutarse en CPU, sin GPU, en un teléfono Android de gama alta de 2025 con 16 GB de RAM. Para lograrlo, el autor aplica poda, destilación y precisión mixta sobre la versión abliterated de SC117, eliminando la conducta de rechazo del modelo original.

El artefacto se distribuye en formato GGUF con arquitectura `qwen4exp`, 36 bloques y 224 expertos por bloque con 4 expertos activos por token. Incluye además una cabeza opcional de predicción multi-token (MTP) como draft head para decodificación especulativa. No es un modelo listo para producción: requiere un motor parcheado (BigMoeOnEdge en un commit concreto) y el propio autor reconoce que es un artefacto de investigación con pérdida de calidad medible y velocidad lenta en móvil.

Su relevancia radica en explorar el límite práctico de ejecutar un MoE de gran tamaño en hardware de consumo sin GPU, y en documentar de forma transparente el coste en calidad de ese recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 36 bloques, 224 expertos por bloque, 4 activos por token |
| Parametros totales | 48.286.364.032 (metadatos del Hub); el archivo principal pesa 9,6 GB y el segundo 2,88 GB |
| Parametros activos | 4 de 224 expertos por token (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | 4096 tokens en la configuración de referencia (`-c 4096`) |
| Tipos de cuantizacion | GGUF con precisión mixta; tabla de embeddings n-gram de 1 bit por valor; opción `--expert-substitute 0.1` (sustitución de expertos con pérdida) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (split en 2 partes) + cabeza MTP opcional en GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos. Sobre la versión abliterated de SC117 (que elimina el comportamiento de rechazo), el autor aplica poda, destilación y precisión mixta para reducir el peso a ~12,5 GB. El resultado mantiene 36 bloques con 224 expertos cada uno y 4 expertos activos por token, y fue reentrenado específicamente para operar con 4 expertos por token (el metadato del archivo lo confirma).

Una innovación destacable es la tabla de embeddings n-gram (`per_layer_token_embd.weight`, 160.003.584 filas de 128 valores a 1 bit por valor), separada en el segundo archivo GGUF. También se incluye la cabeza MTP del modelo original como draft head independiente para decodificación especulativa. La capa de salida está recortada, lo que obliga a usar un loader parcheado; el autor indica que no se probó en llama.cpp estándar y no se espera que funcione.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código (capacidades heredadas del Qwen4-35B-A3B base, sin benchmarks publicados en esta ficha).
- Modo de pensamiento (thinking) disponible en la plantilla de chat de Qwen, aunque todas las mediciones del autor se hicieron con thinking desactivado.
- Decodificación especulativa mediante la cabeza MTP opcional (`--mtp --mtp-head`).
- Servidor compatible con la API de chat-completions de OpenAI (puerto configurable).
- Conducta abliterated: sin rechazos del modelo original.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Inferencia en móvil Android de gama alta: ejecución CPU-only en un dispositivo con 16 GB de RAM usando BigMoeOnEdge, pensado para experimentación con LLM local sin GPU.
- Servidor local en portátil sin GPU: el autor verificó el arranque en un Apple M3 de 24 GB en modo CPU, útil para pruebas de concepto de MoE en hardware de consumo.
- Investigación sobre poda y destilación de MoE: el repositorio documenta el proceso de recorte, precisión mixta y pérdida de calidad, sirviendo como referencia metodológica.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir el impacto de un draft head separado en throughput.
- Experimentos de alineación y seguridad: al ser abliterated, es útil para estudiar el efecto de eliminar el comportamiento de rechazo, siempre con las advertencias de uso responsable.
- Pruebas de motores de inferencia parcheados: sirve para validar cambios en loaders de llama.cpp y en BigMoeOnEdge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que midió calidad y velocidad en portátil, pero no incluye cifras concretas en la ficha; tampoco publica cifras de velocidad en teléfono.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal (CPU-only); en GPU, el peso total ronda los 12,5 GB más la cabeza MTP de ~0,9 GB.
- GPU recomendadas: no documentadas; el autor verificó en Apple M3 (24 GB, CPU only).
- Cabe en consumer GPU: sí, en GPUs con ≥16 GB de VRAM por el tamaño del archivo, aunque no se probó.
- Despliegue: exclusivamente BigMoeOnEdge en el commit `49c9a72` con tres parches; llama.cpp estándar no se espera que funcione por el recorte de la capa de salida.
- Latencia y throughput: no disponibles; el autor declara que es lento en teléfono y no publica cifras.
- Configuración de referencia: `--threads 4 --devices cpu --moe-stream --overlap --cache-mb 1950 -c 4096 --ubatch 512 --n-expert-used 4 --expert-substitute 0.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-mobile-GGUF (este) | 48,3B totales (MoE, 4 activos) | 4096 en config de referencia | Apache-2.0 | GGUF, motor parcheado |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | Apache-2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | no disponible | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Pérdida de calidad medible frente al modelo del que procede, reconocida por el autor.
- Requiere motor parcheado; el flujo estándar de llama.cpp no está soportado.
- El autor no publica cifras de velocidad en teléfono; solo confirma que es lento.
- Solo inglés y chino; sin soporte multilingüe documentado.
- Modelo abliterated: sin comportamiento de rechazo, con los riesgos de uso responsable que ello implica.
- La opción `--expert-substitute 0.1` es lossy y se usó en todas las mediciones, por lo que los resultados reales sin ella podrían diferir.
- El comportamiento con thinking activado no fue medido.
- El autor advierte de un incidente de malware en otro repositorio (`AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF`) y afirma que esta release no usa nada de él; la plantilla de chat se verificó contra la de Qwen.
- La build de Android no se repitió para esta release; solo se verificó en Apple M3.
- Licencia Apache-2.0 permite uso comercial, pero el estado de investigación y las limitaciones técnicas lo desaconsejan en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jam/Qwen4-35B-A3B-abliterated-mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor BigMoeOnEdge: https://github.com/Helldez/BigMoeOnEdge
- Informe de malware JFrog: https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/
- GGUF de SC117 (abliterated GSQ-RCO): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- GGUF de SC117 (abliterated UD): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
