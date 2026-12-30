# f1rediablo/minigolfo-lorca-s101

## Resumen

`minigolfo-lorca-s101` es un modelo de lenguaje causal denso de 97,64 M de parámetros desarrollado por el usuario de Hugging Face `f1rediablo`, publicado el 30 de diciembre de 2026 bajo licencia Apache 2.0. Forma parte de la familia "Parámetro Minigolfo" y está etiquetado con `spanislm`, lo que apunta a un modelo orientado a lenguas ibéricas (español, catalán, gallego, euskera), aunque la model card no ofrece una lista explícita de idiomas soportados.

El modelo se presenta como una arquitectura experimental con numerosas innovaciones poco convencionales: atención con GQA 10/5, transformadores tipo Spline-KAN por canal, "Canon-A/C", "Value Residual v0", conexiones U-Net, XSA, Gated Attention y una mezcla adaptativa de salida en seis ramas con puntero de distancia relativa. Se entrenó sobre 500 M de tokens (2,948e17 FLOPs) con el optimizador NorMuon V4 y weight decay cauteloso, y reporta un BPB ponderado v1.2 de 1,0235.

Es relevante por su carácter de investigación reciente y su propuesta arquitectónica radical, pero conviene advertir que la model card no incluye pipeline declarado, ni benchmarks públicos, ni descripción de capacidades prácticas más allá del dato de perplejidad (BPB). El repo ocupa 2,0 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion GQA 10/5, Spline-KAN C1 por canal, Canon-A/C, Value Residual v0, U-Net skips, XSA y Gated Attention |
| Parametros totales | 97,64 M (16L × d=640) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `spanislm`; BPB reportado por ES, CA, GL, EU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 16 capas con dimensión oculta d=640, atención Grouped-Query con 10 cabezas de consulta y 5 de clave/valor, y una serie de componentes añadidos: transformadores Spline-KAN C1 por canal, módulos Canon-A/C, "Value Residual v0", conexiones de tipo U-Net entre capas, atención XSA y Gated Attention. La capa de salida emplea una doble tabla coprima de bigramas y una mezcla adaptativa en seis ramas con recencia aprendida, además de un puntero con distancia relativa y frecuencia causal.

El entrenamiento se realizó sobre 500 M de tokens sin reponderado del dataset, con un presupuesto de 2,948e17 FLOPs. Se usó el optimizador NorMuon V4 con weight decay cauteloso y `wd=0` sobre las tablas léxicas. No se menciona en la model card si hubo fases de RLHF, DPO u otra alineación preferencial.

## Capacidades

- Generación de texto autorregresiva en las lenguas evaluadas (ES, CA, GL, EU) según las métricas de BPB reportadas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte para agentes o razonamiento multi-paso.
- No se documenta soporte multimodal (visión, audio) en la información disponible.
- No se documenta modo "thinking" ni capacidades especiales adicionales.
- Capacidades multilingües inferibles parcialmente por los BPB por idioma (castellano, catalán, gallego, euskera), sin lista oficial de idiomas.

## Casos de uso

- **Evaluación de arquitecturas experimentales**: el modelo sirve como banco de pruebas para investigar el efecto de Spline-KAN, Value Residual y mezclas adaptativas de salida sobre la perplejidad frente a transformers convencionales del mismo tamaño.
- **Investigación en lenguas ibéricas de bajos recursos**: con métricas BPB desglosadas por ES, CA, GL y EU, permite comparar el comportamiento del modelo en gallego y euskera frente a alternativas monolingües o multilingües.
- **Reproducción de experimentos de optimización**: el uso documentado de NorMuon V4 y weight decay cauteloso hace del modelo una referencia reproducible para estudiar dinámicas de entrenamiento.
- **Fine-tuning rápido en hardware doméstico**: con ~97,6 M de parámetros, el ajuste completo en una GPU de 24 GB (RTX 3090/4090) es viable con precisión mixta y gradiente acumulado.
- **Prototipado educativo de modelos de lenguaje**: su tamaño reducido permite desplegarlo en un portátil para enseñar conceptos de tokenización, generación y evaluación de BPB.
- **Generación de texto de baja latencia en entornos con recursos limitados**: al ser denso y pequeño, puede ejecutarse en CPU o GPU de gama media para tareas cortas de autocompletado o generación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado es el BPB ponderado v1.2 (`ck_100`) = **1,0235**, con desglose por idioma:

| Metrica | Valor |
|---|---|
| BPB ponderado v1.2 (ck_100) | 1,0235 |
| BPB ES | 0,9212 |
| BPB CA | 1,0220 |
| BPB GL | 1,0759 |
| BPB EU | 1,1775 |

No hay comparativa con modelos similares en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 97,64 M de parámetros en FP16/BF16 se requieren aproximadamente 0,2 GB de pesos; en FP32, ~0,4 GB. Con overhead de inferencia y KV cache, cabe holgadamente en <1 GB de VRAM para contextos habituales.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090 24 GB) sobrada; también GPUs de datacenter como A100/H100 aunque son sobredimensionadas.
- **Cabe en CPU**: sí; puede ejecutarse en CPU con latencia aceptable para tareas cortas.
- **Opciones de despliegue**: no hay información oficial; por formato safetensors, es compatible con `transformers` si el repo expone `AutoModelForCausalLM`, y convertible a GGUF para llama.cpp/Ollama. No hay confirmación de soporte en vLLM ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| f1rediablo/minigolfo-lorca-s101 | 97,64 M | no disponible | Apache 2.0 | Hugging Face (safetensors) |
| GPT-2 (124M) | 124 M | 1024 | MIT | Amplia |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face |
| GPT-Neo (125M) | 125 M | 2048 | MIT | Hugging Face |

No se han publicado resultados comparativos de benchmarks entre estos modelos en la información disponible; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; los sesgos serán probablemente similares a los de modelos entrenados con 500 M de tokens sin filtros declarados.
- Riesgo de alucinación elevado por el tamaño reducido (97,64 M) y el bajo presupuesto de entrenamiento (500 M de tokens).
- Longitud de contexto no especificada, lo que limita su uso en tareas de contexto largo hasta que el autor la documente.
- Idiomas no listados oficialmente; el rendimiento fuera de ES/CA/GL/EU es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y no cuenta con validación de producción.
- No se han publicado benchmarks estándar ni evaluación humana; el único dato es el BPB reportado por el propio autor, no verificado externamente.
- El pipeline de inferencia no está declarado en Hugging Face, por lo que la integración directa con `transformers` puede requerir código personalizado de arquitectura.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia pública de comunidad ni soporte.

## Enlaces

- [Hugging Face: f1rediablo/minigolfo-lorca-s101](https://huggingface.co/f1rediablo/minigolfo-lorca-s101)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
