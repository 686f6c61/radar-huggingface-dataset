# hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-3.125BPW es una cuantización de precisión mixta asimétrica (3,125 bits por peso) del modelo MoE DeepSeek-V4.1-Flash-1214, que conserva 549.000 millones de parámetros totales y una rama Engram de 196.600 millones. La publica el usuario hstolte en Hugging Face como checkpoints safetensors empaquetados en el formato propietario HTR-W1.1 («K3Plus»), con licencia MIT y un tamaño de repositorio de 376,6 GB. El objetivo es ejecutar un MoE de escala frontera en una única GPU AMD Strix Halo de 128 GB (Radeon 8060S, `gfx1151`) mediante streaming de expertos desde NVMe, en lugar de truncar a menor bitwidth o repartir en varios aceleradores.

La ficha declara una fidelidad de cuantización QuantMark del 96,47 % (92,05 % Top-1 exacto, KL exacta de 0,0390 en fp64) y una perplejidad de 3,668 frente a 3,664 del profesor FP8/FP4 oficial en el conjunto KLD4 de seis dominios. El rendimiento publicado en ese hardware es de 29,5–35,4 tok/s en decodificación multi-turno asentada, 54,3–74,7 tok/s en modo solo GPU y 1.489 tok/s de prefill con ventana caliente de 24.700 tokens.

La relevancia actual es doble: por un lado, demuestra un esquema de cuantización mixta guiado por Fisher que mantiene casi intacta la calidad del modelo base a 3,125 bpw; por otro, exige un runtime propio en C++20 (`HTR-Loom-Serve-DeepSeek`), ya que llama.cpp, vLLM y Transformers no pueden cargar estos pesos. La información disponible no detalla la arquitectura interna del modelo base ni datos de entrenamiento, por lo que varias filas de especificaciones figuran como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214; detalles internos no disponibles) |
| Parametros totales | 549B (MoE), incluida una rama Engram de 196,6B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el runtime documenta ventanas calientes de 24,7K tokens y reanudación exacta de prefijo en múltiplos de 128) |
| Tipos de cuantizacion | Precisión mixta asimétrica HTR-W1.1 «K3Plus» a 3,125 bpw: `K3.00` (`k4=12`) uniforme en `w13` (gate+up) y `K4.00` (`k4=16`) en `w2` (down-projection) en las 15 capas de mayor Fisher (`L00, L01, L23, L27, L29–L39`); `K3.00` en las 25 capas restantes |
| Idiomas soportados | en, zh, multilingüe (según metadatos de la model card; el campo language de la ficha de HF figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en HTR-W1.1 (`K3Plus`); no es GGUF ni BF16/FP8 estándar |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 549.000 millones de parámetros con una rama Engram de 196.600 millones y, según la model card, está pensado para entrada imagen-texto (`pipeline_tag: image-text-to-text`). Esta ficha es una cuantización del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no un modelo entrenado desde cero: no se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacada es la asignación asimétrica de precisión guiada por la información de Fisher: cada experto enrutado usa `K3.00` (`k4=12`) en las proyecciones `w13` (gate y up) y eleva `w2` (down-projection) a `K4.00` (`k4=16`) en las 15 capas con mayor Fisher (Pool B, 14,0625 MiB por experto), manteniendo `K3.00` en las 25 capas restantes (Pool A, 12,65625 MiB por experto). En total, el checkpoint ocupa 208,1 GiB de pesos incluido el borrador DSpark-5, de los cuales 197,75 GiB corresponden al flujo de expertos enrutados que se sirve a través de una caché UMA de ~95–105 GiB (aproximadamente entre 7.400 y 8.200 expertos calientes, cerca del 50 % del total). El runtime emplea dos pools con look-ahead del router real, `io_uring` con `O_DIRECT` y reparto entre uno o dos NVMe Gen4, prefill Layer-First Super-Block, reanudación de prefijo en fronteras de 128 y decodificación especulativa DSpark-5 con `--spec-shed`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto gestionado mediante prefijos guardados.
- Comprensión de imagen y texto (`image-text-to-text`, visión nativa en el runtime).
- Razonamiento de varios pasos y modo de pensamiento con etiquetas think (documentado en el benchmark KLD4 como dominio «Reasoning»).
- Generación y razonamiento de código (dominio «Code» en KLD4, con 0,0235 de KL y 97,33 % de Top-1).
- Tool calling en formato `|DSML|`, soportado por el servidor con API HTTP/SSE compatible con OpenAI y Anthropic.
- Capacidades multilingües declaradas para inglés, chino y multilingüe.
- Ejecución en entornos sin Python, sin PyTorch y sin Docker en la ruta de servicio (binario C++20 nativo).

## Casos de uso

- Inferencia local de un MoE de 549B en estación de trabajo: con una única Strix Halo de 128 GB y uno o dos NVMe Gen4 se obtienen 29,5–35,4 tok/s en decodificación asentada, lo que permite usar el modelo en una máquina de escritorio sin depender de clústeres.
- Asistentes de programación en local: el dominio de código mantiene 97,33 % de Top-1 y 0,0235 de KL frente al profesor, y el servidor expone API compatible con OpenAI, de modo que puede conectarse a extensiones de editor sin adaptar el cliente.
- Atención al cliente multi-turno: la reanudación exacta de prefijo en fronteras de 128 tokens evita recalcular el historial de conversación y reduce la latencia en diálogos largos.
- Documentos con imágenes: al ser un modelo image-text-to-text con visión nativa en el runtime, puede procesar capturas, diagramas o páginas escaneadas junto con texto.
- Agentes con llamadas a herramientas: el soporte de tool calling en formato `|DSML|` y la API compatible con Anthropic permiten integrarlo en orquestadores de agentes existentes.
- Evaluación y comparación de cuantizaciones: investigadores que estudian compresión extrema de MoE pueden usar los datos de QuantMark y KLD4 para contrastar esquemas de 3 bpw frente a GGUF UD-IQ2_XXS y UD-Q2_K_XL.
- Servicio interno en hardware AMD no NVIDIA: al no depender de CUDA ni de PyTorch, encaja en entornos con GPU RDNA 3.5 y memoria unificada.

## Benchmarks y rendimiento

| Metrica | HTR-W1.1 3.125 bpw | Profesor FP8/FP4 oficial | GGUF UD-IQ2_XXS (128 GB) | GGUF UD-Q2_K_XL (192 GB) |
|---|---|---|---|---|
| QuantMark Top-1 exacto | 92,05 % | no disponible | no disponible (-4,97 pts frente a HTR) | no disponible |
| KL exacta ponderada por tokens (fp64) | 0,0390 | no disponible | 0,1057 | 0,0677 |
| QuantMark Fidelity | 96,47 % | no disponible | no disponible | no disponible |
| Macro KL 10 dominios | 0,0360 | no disponible | no disponible | no disponible |
| PPL en KLD4 | 3,668 | 3,664 | no disponible | no disponible |
| KLD4 Top-1 / Top-5 | 92,68 % / 99,30 % | no disponible | no disponible | no disponible |
| KLD4 KL (Reasoning) | 0,0106 (97,24 % Top-1) | no disponible | no disponible | no disponible |
| KLD4 KL (Code) | 0,0235 (97,33 % Top-1) | no disponible | no disponible | no disponible |
| Decodificación AR (Strix Halo) | 25,5 tok/s | no disponible | 20,7 tok/s | no disponible |
| DSpark variable (128 GB) | 21,8 tok/s | no disponible | no disponible | 20,1 tok/s |
| Prefill (16K–24,7K) | 1.468–1.486 tok/s | no disponible | no disponible | no disponible |

Nota: los resultados de UD-IQ2_XXS y UD-Q2_K_XL provienen de los benchmarks publicados por Gufo y se citan en la model card; no se han publicado datos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: el runtime mantiene en memoria una caché UMA de ~95–105 GiB para expertos calientes; el checkpoint completo pesa 208,1 GiB y se streamea desde NVMe.
- GPU recomendada: AMD Strix Halo con 128 GB de memoria unificada (Radeon 8060S, `gfx1151`). Los pesos y los kernels `k3p` Wave32-SoA están construidos específicamente para esa arquitectura; no se documenta soporte en A100, H100 ni RTX 4090.
- Almacenamiento: uno o dos NVMe Gen4 con `O_DIRECT` y `io_uring`; límite de anchos de banda será el cuello de botella en prefill en frío.
- Despliegue: exclusivamente mediante `HTR-Loom-Serve-DeepSeek` v0.0.7 o superior, en host desnudo, sin Docker, sin PyTorch y sin Python en la ruta de servicio. llama.cpp, vLLM y Transformers no cargan estos pesos.
- Latencia y throughput: 29,5–35,4 tok/s en decodificación multi-turno asentada; 54,3–74,7 tok/s solo GPU; techo de 25,5 tok/s en caliente con T=1; prefill de 1.489 tok/s con ventana caliente de 24.700 tokens, 1.100 tok/s en frío desde NVMe y 1.083 tok/s a 7.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Precisión | Contexto | Licencia | Hardware objetivo | Calidad |
|---|---|---|---|---|---|---|
| HTR-W1.1 3.125 bpw (este) | 549B MoE | 3,125 bpw mixto K3/K4 | no disponible | MIT | Strix Halo 128 GB + NVMe | KL 0,0390; PPL 3,668 |
| GGUF UD-IQ2_XXS | 549B MoE | ~2 bpw GGUF | no disponible | no disponible | Strix Halo 128 GB | KL 0,1057 |
| GGUF UD-Q2_K_XL | 549B MoE | ~2 bpw K-quant GGUF | no disponible | no disponible | 192 GB Gorgon Halo | KL 0,0677 |
| DeepSeek-V4.1-Flash-1214 (base) | 549B MoE | FP8/FP4 | no disponible | no disponible en esta ficha | no disponible | PPL 3,664 (profesor) |

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos no son compatibles con llama.cpp, vLLM ni Transformers, lo que limita la portabilidad y el mantenimiento a `HTR-Loom-Serve-DeepSeek`.
- Hardware específico: los kernels están optimizados para `gfx1151` (RDNA 3.5) en Strix Halo; no hay indicios de soporte en GPU NVIDIA o Apple.
- Requisito de almacenamiento y memoria alto: 208,1 GiB de pesos más una caché de 95–105 GiB implican al menos dos NVMe Gen4 y 128 GB de memoria unificada para un rendimiento válido.
- Precisión de 3,125 bpw: pese al 96,47 % de fidelidad QuantMark, hay una pérdida pequeña pero no nula frente al profesor (PPL 3,668 vs 3,664); los dominios menos representados pueden degradarse más.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad o seguridad en la información disponible.
- Idiomas: solo en, zh y multilingüe genérico; no se detalla calidad por idioma ni se confirma castellano como idioma de soporte.
- Longitud de contexto: no está publicada en la ficha, por lo que no puede asegurarse un máximo de contexto distinto del que gestione el runtime.
- Licencia MIT en la cuantización: los términos del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) no se detallan en la información disponible y podrían imponer condiciones adicionales.
- Modelo reciente y poco adoptado: 262 descargas y 3 likes en la fecha de actualización (30 de diciembre de 2026); no hay evidencia de uso en producción.

## Enlaces

- [Hugging Face: hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW](https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Runtime: HawgAuto/HTR-Loom-Serve-DeepSeek](https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek)
- [Release v0.0.7 del runtime](https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.7)
- [Benchmarks: HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons](https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons)
- [QuantMark: kindlingai/quantmark](https://github.com/kindlingai/quantmark)
- [Benchmarks publicados por Gufo para DeepSeek-V4.1-Flash](https://github.com/gufo-org/gufo/blob/main/docs/models/deepseek-v4.1-flash.md)
