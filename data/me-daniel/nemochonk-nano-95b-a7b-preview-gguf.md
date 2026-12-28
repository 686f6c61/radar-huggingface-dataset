# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantización en formato GGUF del modelo mixtral de expertos Mistral 5 Nano Preview (NemoChonk 95B), publicado por el usuario Me-Daniel. El modelo base, desarrollado por Mistral junto con NVIDIA, cuenta con 95.192 millones de parámetros totales y 6.700 millones activos por token. Esta ficha es relevante porque facilita la ejecución del modelo en equipos con VRAM limitada: GPUs de 32, 40 y 48 GB, y Macs Apple Silicon con 48 o 64 GB de memoria unificada.

La cuantización se ha realizado con el método imatrix de llama.cpp y ofrece cuatro archivos con tamaños de 26,8, 30,7, 36,3 y 41,4 GB, además de un proyector multimodal (`mmproj`) de 1,8 GB que habilita la entrada de imágenes. El repositorio acumula más de 93.000 descargas, lo que indica una adopción significativa de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas recurrentes y de atención (32 capas recurrentes y 8 de atención) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.700.000.000 (aproximadamente) |
| Longitud de contexto | 128.000 tokens (probado con `-c 32768` y hasta 128K) |
| Tipos de cuantizacion | GGUF: DMix-IQ2_XXS (26,8 GB), DMix-Q2_K (30,7 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q3_K_S (41,4 GB) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) + mmproj Q8_0 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.000 millones de parámetros totales y 6.700 millones activos por token, según indica la model card. La arquitectura es híbrida: incorpora 32 capas recurrentes con estado de tamaño fijo y solo 8 capas de atención con caché creciente, lo que hace que el contexto largo tenga un coste de memoria reducido (aproximadamente 1,1 GiB adicionales al pasar de 32K a 128K tokens). El modelo procesa texto e imágenes, con un proyector multimodal separado.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización GGUF se realizó con imatrix de llama.cpp, y los archivos se ajustaron por tamaño según el hardware objetivo. El modelo funciona con llama.cpp desde la versión b13445 o posterior.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas.
- Entrada de imágenes: fotos, capturas de pantalla y gráficos (mediante el proyector mmproj de 1,8 GB).
- Capacidades de codificación y matemáticas (no detalladas en la model card).
- Capacidades multilingües: no documentadas.
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Funciona en GPUs NVIDIA y Apple Silicon mediante llama.cpp.

## Casos de uso

- Asistencia conversacional en local: el modelo puede mantener diálogos multi-turno con contexto de hasta 128K tokens, adecuado para usuarios que quieren un asistente sin conexión en una GPU de 32 GB o un Mac de 48 GB.
- Análisis de imágenes: con el proyector mmproj, puede describir fotos, interpretar gráficos y responder preguntas sobre capturas de pantalla, útil en flujos de trabajo de accesibilidad o documentación.
- Procesamiento de documentos extensos: la ventana de 128K tokens permite resumir o extraer información de informes largos sin particionado adicional.
- Desarrollo en entornos con hardware limitado: la cuantización IQ2_XXS de 26,8 GB permite ejecutar un modelo de 95B en GPUs consumer de 32 GB (RTX 5090) o en Macs de 48 GB, ampliando el acceso a modelos MoE grandes.
- Inferencia offline en equipos de investigación: útil para experimentos que requieren privacidad de datos y no pueden enviar información a APIs externas.
- Servidor local de demostración: con `llama-server --jinja` se puede montar un servidor en localhost para pruebas internas de modelos multimodales.
- Evaluación comparativa de cuantizaciones: los cuatro archivos permiten medir el equilibrio entre tamaño, calidad (KL divergence) y requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta métricas de divergencia KL respecto al modelo original:

| Archivo | Tamaño | KL divergence |
|---|---|---|
| DMix-IQ2_XXS | 26,8 GB | 0,127 |
| DMix-Q2_K | 30,7 GB | 0,0924 |
| DMix-IQ3_XXS | 36,3 GB | 0,0590 |
| DMix-Q3_K_S | 41,4 GB | 0,0460 |

Según el autor, el archivo de 26,8 GB es un 24 % más cercano al original que el UD-IQ2_XXS de Unsloth del mismo tamaño (KL 0,127 frente a 0,168).

## Requisitos de hardware

- VRAM según GPU y archivo (medido en una RTX PRO 6000, contexto 32K / 128K):

| Hardware | Archivo | Memoria GPU |
|---|---|---|
| GPU NVIDIA 32 GB (RTX 5090) | 26,8 GB | 25,9 / 27,0 de 31,8 GiB |
| GPU NVIDIA 32 GB solo para el modelo | 30,7 GB | 29,2 / 30,3 de 31,8 GiB |
| GPU NVIDIA 40 GB (A100 40GB) | 36,3 GB | 34,1 / 35,3 de 40 GiB |
| GPU NVIDIA 48 GB o superior (RTX 6000 Ada, RTX PRO 6000, L40S, A6000) | 41,4 GB | 39,1 / 40,3 de 48 GiB |
| GPU 24 GB con 32 GB+ de RAM | 26,8 GB | Expertos parciales en RAM (no medido) |
| Mac 48 GB | 30,7 GB | Aprox. 28,3 / 29,5 de 32 o 36 GiB |
| Mac 64 GB o superior | 41,4 GB | Aprox. 38,3 / 39,4 de 43 GiB+ |

- La entrada de imágenes añade unos 2,5 GiB de GPU. Cabe con el archivo de 26,8 GB en GPU de 32 GB, con el de 36,3 GB en GPU de 40 GB y con el de 41,4 GB en GPU de 48 GB o Mac de 64 GB. No cabe con el de 30,7 GB en GPU de 32 GB.
- Opciones de despliegue: llama.cpp (b13445 o posterior), `llama-server` con `--jinja`, y Ollama mediante conversión de GGUF.
- En un Mac de 48 GB con M5 Pro, el archivo de 30,7 GB generó aproximadamente 22 tokens por segundo.
- El contexto largo apenas cuesta memoria: 128K requiere unos 1,1 GiB más que 32K, gracias a las 32 capas recurrentes de estado fijo.
- En Mac, `sudo sysctl iogpu.wired_limit_mb=<MB>` permite ampliar la memoria asignada a la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / 6,7B activos | 128K | mistral-5-ecosystem-open-weight-license | GGUF en HF (93.307 descargas) |
| UD-IQ2_XXS de Unsloth (mismo modelo) | 95B totales | 128K | Igual | GGUF de 26,8 GB; KL 0,168 frente a 0,127 de este repo |
| Qwen4-35B-A3B-GGUF (Me-Daniel) | 35B totales / ~3B activos | No disponible | No disponible | 20 GB, cabe en GPU de 24 GB o Mac de 32 GB |
| Modelo base Mistral 5 Nano Preview | 95B totales / 6,7B activos | 128K | mistral-5-ecosystem-open-weight-license | Pesos originales en safetensors (repo del modelo base) |

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como cualquier modelo generativo grande, debe validarse en aplicaciones críticas.
- Idiomas: no se especifica la lista de idiomas soportados; no se garantiza el rendimiento en castellano.
- Licencia: la mistral-5-ecosystem-open-weight-license es una licencia "other" con restricciones que deben revisarse en LICENSE.md antes de uso comercial.
- Las cuantizaciones de 2 bits (IQ2_XXS y Q2_K) degradan la calidad respecto al original; la divergencia KL es de 0,127 y 0,0924 respectivamente.
- El archivo de 30,7 GB no admite entrada de imágenes en GPUs de 32 GB (31,7 / 32,8 GiB).
- En GPUs de 24 GB, los expertos se trasladan a RAM del sistema, lo que reduce la velocidad en una cantidad no medida.
- La entrada multimodal añade unos 2,5 GiB de VRAM.
- Requiere llama.cpp b13445 o posterior.

## Enlaces

- Repositorio HGUF: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo alternativo de Me-Daniel: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
