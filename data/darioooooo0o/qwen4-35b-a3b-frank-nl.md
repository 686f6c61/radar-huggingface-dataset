# darioooooo0o/Qwen4-35B-A3B-Frank-NL

## Resumen

Qwen4-35B-A3B-Frank-NL es una versión cuantizada del modelo Qwen/Qwen4-35B-A3B publicada por el usuario darioooooo0o en Hugging Face, que emplea el formato propietario Frank (FRK1) con el preset "near-lossless". El modelo base es un Mixture-of-Experts híbrido de gran tamaño con 56,82 mil millones de parámetros lógicos (de nombre comercial 35B-A3B), y esta versión reduce el contenedor de 113,65 GB en BF16 a 33,787 GB, lo que supone un ahorro de 3,36× con una media de 4,757 bits por peso.

La relevancia de la publicación radica en que su autor demuestra que la cuantización de un modelo MoE híbrido con tablas de embeddings de gran tamaño (PLE/Engram de 40,96 GB) puede hacerse con pérdida mínima usando un esquema no uniforme: GateRQ a 4 bits para las tablas de embeddings y NVFP4 empaquetado en 3D para los expertos MoE. La tarjeta compara esta aproximación con FP8-row y con RTN NVFP4 uniforme, mostrando que la divergencia KL en 6 dominios es 3,15× menor y que las "confident flips" se reducen 5,29× frente al RTN NVFP4 uniforme, sin colapso de perplejidad (-0,23% frente a +5,38% ΔPPL).

El repo tiene 0 descargas y 0 likes en el momento de la consulta, está licenciado como Apache 2.0 y requiere el plugin Frank más una build de vLLM con soporte para Qwen4MoeForConditionalGeneration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con 30 GDN + 10 QSA + 256 expertos top-8 + 4× Hyper-Connections (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56,82B lógicos (nombre comercial 35B-A3B); 3B activos según nomenclatura del modelo base |
| Parametros activos | 3B (según nombre del modelo base; dato no verificado en la tarjeta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Frank FRK1: NVFP4 (4/6 bits) empaquetado 3D para expertos MoE, FP8 en Layer-0, GateRQ 4 bits para PLE/Engram, media 4,757 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.frk1` (contenedor propio Frank, con plugin para vLLM y GGUF no disponible) |

## Arquitectura y entrenamiento

El modelo hereda la columna vertebral del Qwen/Qwen4-35B-A3B base: una combinación híbrida de 30 capas GDN (Gated Delta Networks) y 10 capas QSA (atención cuasi-lineal), con 256 expertos MoE y top-8 activación y 4 vías de Hyper-Connections. Adicionalmente, el modelo base contiene una tabla PLE/Engram de 40,96 GB en BF16 que constituye la mayor parte del peso. El autor no publica detalles sobre el entrenamiento del modelo base; únicamente describe el proceso de cuantización posterior.

La cuantización FRK1 se aplica bajo lo que el autor denomina "6-Law Non-Composition Firewall": las tablas PLE/Engram se comprimen 4,0× (de 40,96 GB a 10,24 GB) con un esquema GateRQ de 4 bits no Zipf; los expertos MoE se empaquetan en 3D con NVFP4 (4 o 6 bits) acompañado de ScaleSearch y QUASAR; la capa 0 mantiene protección FP8. El contenedor resultante tiene 1466 registros, SHA-256 verificado y 4,757 bits por peso. El autor declara una compresión de 3,36× sobre BF16 y un tamaño total de 33,787 GB.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Capacidad de visión mencionada explícitamente ("vision + embeddings") en el contenedor cuantizado.
- Soporte de tool calling / function calling heredado del modelo base (no detallado en la tarjeta).
- Razonamiento de múltiples pasos y trayectorias agénticas: el autor evalúa el modelo específicamente en "100-turn agentic trajectories" con métricas de KL, Top-1 y confident flips.
- Capacidades multilingües: no especificadas en la información disponible.
- Modo thinking y otros modos especiales: no disponible.

## Casos de uso

- Despliegue en producción con vLLM: la tarjeta documenta una línea de `vllm serve` con `--quantization frank` y `--load-format frank` que instala los expertos NVFP4 directamente en RoutedExperts de vLLM, por lo que el modelo está pensado para servirse como endpoint OpenAI-compatible con Marlin NVFP4 MoE en GPUs sm_80..sm_90 y FP4 nativo en Blackwell sm_100+.
- Aplicaciones agénticas de muchos turnos: el autor reporta 99,63% de Top-1 y 0,00% de confident flips en trayectorias de 100 turnos, apropiado para agentes que encadenen decenas de llamadas a herramientas sin degradación acumulada.
- Inferencia en una sola GPU de gama alta: el contenedor de 33,8 GB cabe en una H100 80 GB o en una L40S 48 GB con margen para KV-cache, lo que permite servir el modelo en entornos con una única GPU.
- Prototipado de investigación sobre cuantización MoE: al publicarse las métricas frente a FP8-row, RTN NVFP4 uniforme y BF16 exacto, sirve como referencia reproducible para estudiar el impacto de distintos esquemas de cuantización en modelos MoE híbridos.
- Sustitución del modelo base en pipelines existentes con restricciones de memoria: al mantener la interfaz `Qwen4MoeForConditionalGeneration` y usar vLLM estándar con el plugin Frank, puede intercambiarse por el BF16 reduciendo la huella de memoria 3,36×.
- Evaluación comparativa de calidad de cuantización en dominios específicos: el autor aporta métricas de KL en 6 dominios y valores CVaR 1% que pueden reproducirse para calibrar otros modelos en las mismas condiciones.
- Generación asistida con visión (si el modelo base la soporta): la tarjeta menciona explícitamente inclusión de los pesos de visión en el contenedor cuantizado, habilitando pipelines multimodal con un único fichero FRK1.

## Benchmarks y rendimiento

Los datos publicados en la tarjeta corresponden a una evaluación en Colab L4 comparando el modelo cuantizado frente al BF16 exacto ("teacher") con `ppl_ref = 2.7858`. Las métricas no son benchmarks estándar tipo MMLU o HumanEval: miden divergencia KL, CVaR y cambios de top-1.

| Metodo (Qwen/Qwen4-35B-A3B) | no_emb GB (bpw) | PLE / Engram | 6-Domain KL (↓) | CVaR 1% (↓) | Conf. Flips (≥1 nat) | ΔPPL | 100-Turn KL (↓) | 100-Turn Top-1 / cflip |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Stock BF16 (teacher) | 68,03 (16,00) | 40,96 GB (BF16) | 0,00 mnat | 0,0000 | 0,000% | +0,00% | 0,00 mnat | 100,0% / 0,000% |
| FP8-row (E4M3) | 34,17 (7,71) | 20,48 GB (FP8) | 23,06 mnat | 0,4087 | 0,561% | +0,16% | 2,61 mnat | 99,50% / 0,000% |
| Frank near-lossless (FRK1) | 20,14 (4,55) | 10,24 GB (GateRQ 4b) | 35,58 mnat | 0,4751 | 0,561% | -0,23% | 1,82 mnat | 99,63% / 0,000% |
| RTN NVFP4 uniform (Law-5 violation) | 19,14 (4,32) | 40,96 GB (BF16) | 112,04 mnat | 0,7342 | 2,965% | +5,38% | 5,94 mnat | 99,44% / 0,190% |

Resumen de resultados reportados por el autor:

- Frank FRK1 reduce 3,15× la KL en 6 dominios y 5,29× las confident flips respecto a RTN NVFP4 uniforme, eliminando el aumento de perplejidad (+5,38% → -0,23% ΔPPL).
- En trayectorias agénticas de 100 turnos supera a FP8-row (1,82 vs 2,61 mnat; 99,63% vs 99,50% Top-1) con un backbone 1,70× más pequeño y un PLE 2,0× más pequeño.
- No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: contenedor FRK1 de 33,787 GB; con overhead de activaciones y KV-cache se recomienda al menos 40-48 GB de VRAM para servir con vLLM.
- GPU recomendadas: NVIDIA H100 80 GB (sm_90, Marlin NVFP4 MoE), L40S 48 GB, A100 80 GB (sm_80), y Blackwell B100/B200 (sm_100+) con FP4 nativo. En GPUs con menos de 40 GB de VRAM no cabría sin offloading o sharding.
- Cabida en GPU de consumo: no disponible; con 33,8 GB de contenedor, una RTX 4090 de 24 GB no puede alojar el modelo completo. No hay confirmación de que se pueda servir en GPUs de consumo con tensor parallelism.
- Opciones de despliegue: vLLM con plugin Frank (`pip install "git+https://github.com/riceharvest/frank.git#egg=frank[hf,triton,vllm]"`); llama.cpp, Ollama y TGI no están confirmados por el autor. La tarjeta solo documenta el flujo con vLLM (`--quantization frank --load-format frank --language-model-only`) y la herramienta `frank inspect`.
- Latencia y throughput estimados: no disponible. El autor solo menciona que la evaluación completa se ejecutó en Colab L4 con pico de 4,34 GB (probablemente referido al proceso de verificación, no a inferencia completa).

## Comparativa con modelos similares

Se compara la variante FRK1 con las otras configuraciones del mismo modelo base evaluadas en la tarjeta.

| Modelo / variante | Parametros | Tamaño contenedor | Metrica clave (6-Domain KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 56,82B lógicos (35B-A3B) | 113,65 GB BF16 | 0,00 mnat (referencia) | Apache 2.0 | Hugging Face público |
| Qwen4-35B-A3B-FP8-row (E4M3) | 56,82B lógicos | ~54,6 GB (no_emb 34,17 + PLE 20,48) | 23,06 mnat | Apache 2.0 | No publicado como repo separado |
| Qwen4-35B-A3B RTN NVFP4 uniform | 56,82B lógicos | ~60,1 GB (no_emb 19,14 + PLE 40,96) | 112,04 mnat | Apache 2.0 | No publicado como repo separado |
| **Qwen4-35B-A3B-Frank-NL (este)** | 56,82B lógicos | 33,787 GB | 35,58 mnat | Apache 2.0 | Hugging Face (0 descargas, 0 likes al consultar) |

No se han identificado modelos comparables externos de terceros en la información proporcionada. Las variantes de la tabla corresponden al mismo modelo base y proceden de los benchmarks publicados en la propia tarjeta.

## Limitaciones y advertencias

- El modelo base es Qwen4-35B-A3B; los sesgos, limitaciones de idioma y riesgo de alucinación son los del modelo base y no se documentan en esta tarjeta.
- Al ser una cuantización de 4,757 bpw, puede haber pérdida en tareas específicas no cubiertas por las métricas del autor (solo se reportan KL en 6 dominios, CVaR y cambios de top-1 en trayectorias de 100 turnos).
- El formato FRK1 no es un estándar abierto externo: requiere el plugin Frank, una versión de vLLM con soporte para Qwen4MoeForConditionalGeneration y, previsiblemente, versiones específicas de la librería. No es convertible a GGUF con las herramientas habituales.
- No se ha publicado información sobre cuantizaciones de menor tamaño (por ejemplo 4 bits completos) ni sobre desempeño en GPUs de consumo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- El autor indica que el preset "near-lossless" es una denominación propia; el término no debe interpretarse como garantía formal de ausencia de pérdida.
- Licencia Apache 2.0 en el repo: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B antes de producción, ya que la cuantización no exime de cumplir sus términos si son distintos.
- El autor indica que la vía FP4 nativa requiere Blackwell (sm_100+); en GPUs Ampere/Hopper se sirve mediante Marlin NVFP4 MoE, con posibles diferencias de rendimiento no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/Qwen4-35B-A3B-Frank-NL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Frank (cuantización de pesos): https://github.com/riceharvest/frank
- Repositorio ManifoldKV (compresión de KV-cache): https://github.com/riceharvest/manifold-kv
- Repositorio UniSpec (decodificación especulativa): https://github.com/riceharvest/unispec
- Perfil en X del autor: https://x.com/imdariotoo
