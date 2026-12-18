# lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF es una cuantización GGUF mixta experimental de Inkling 2 Mini Unbound v3.1 (nokeepai), a su vez derivado de Inkling 2 Mini de Thinking Machines Lab. Lavender Computing realizó la cuantización y la evaluación del export. El modelo base tiene 26.070.385.152 parámetros totales y arquitectura MoE (según las etiquetas del repositorio), orientado a generación de texto en inglés.

La relevancia de este checkpoint reside en la técnica de cuantización: GSQ (arXiv:2604.18556) combinada con una búsqueda continua RCO (arXiv:2605.00649), que produce un archivo de 8,9 GB con 2,73410 bits por peso (límite nominal de 2,75). Es un export experimental: el update 300 no alcanzó los objetivos de retención (KLD ≤ 0,0595 nats y acuerdo top-1 ≥ 91,6%) y, según la propia model card, las métricas teacher-forced no garantizan rendimiento en código, tool use u otras tareas generativas.

El paquete contiene únicamente el modelo de texto y requiere soporte para la arquitectura `inkling2_loop` y tipos de tensor GGML como `Q1_0` y `Q2_0` en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `moe`); arquitectura GGML `inkling2_loop` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta GSQ40-RCO; tensores `Q1_0`, `Q2_0`, `IQ3_S` (embedding), `Q4_K` (output head), 478 tensores F32 fijos; 2,73410 bits por peso |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Inkling 2 Mini (Thinking Machines Lab), del que no se dispone de detalles de entrenamiento en la información proporcionada. La cuantización GSQ generó 4.226 elecciones empaquetadas sobre 226 tensores elegibles. La búsqueda continua RCO partió de cero, con cuatro muestras de Gumbel por actualización de Adam y un teacher nativo Unbound v3.1 como referencia. El objetivo fue la KLD teacher-to-student sobre los 64 tokens más probables más un bucket de cola. El corpus de calibración fueron 148 filas de Bartowski, incluida una fila de 1.189 tokens.

El export decodificó los logits sin perturbar del update 300 bajo el límite de bytes y copió los bytes empaquetados seleccionados. La búsqueda se detuvo en el update 300 con una confianza media de primera elección del 85,0%; 133 de los 226 tensores elegibles estaban en el 90% o por encima. El archivo ocupa 8.909.871.680 bytes y queda 51.823.216 bytes por debajo del límite de 8.961.694.896 bytes.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: no verificados; la model card advierte explícitamente que las métricas teacher-forced no establecen rendimiento en código ni en tool use.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles; el paquete contiene solo el modelo de texto.

## Casos de uso

- Evaluación de técnicas de cuantización extrema: el checkpoint sirve como referencia reproducible para comparar GSQ+RCO frente a cuantizaciones estándar (Q2_K, IQ2) usando la misma metodología de KLD y acuerdo top-1 descrita en la model card.
- Investigación sobre destilación de logits a baja precisión: el objetivo KLD sobre top-64 más cola permite estudiar cómo se degrada la distribución de salida al comprimir un MoE de 26B a ~2,73 bits por peso.
- Prototipado de inferencia local en llama.cpp: con 8,9 GB de archivo, permite probar la arquitectura `inkling2_loop` en entornos con memoria limitada, siempre que la build de llama.cpp incluya los tipos `Q1_0` y `Q2_0`.
- Generación de texto en inglés en entornos con restricciones de VRAM: el tamaño del archivo facilita desplegar un modelo de 26B parámetros en GPU de consumo, a costa de la degradación medida (KLD held-out de 0,21763).
- Reproducción de benchmarks de cuantización: el repositorio incluye `evaluation.json` con valores exactos, definiciones de scoring y procedencia, útil para validar pipelines de evaluación propios.
- Estudio de calibración con corpus pequeños: el uso de 148 filas de Bartowski (con una fila de 1.189 tokens) como corpus de calibración es un caso concreto para investigar el impacto del tamaño y composición del dataset de calibración en cuantizaciones MoE.

## Benchmarks y rendimiento

Métricas de fidelidad al teacher nativo v3.1 (scorer CUDA de llama.cpp). KLD de corpus completo sobre 302.097 posiciones predichas; panel held-out Unbound con 8 filas (16.376 posiciones); extractos de Bartowski in-corpus (766 posiciones).

| Export | KLD Bartowski completo | KLD / PPL / top-1 held-out Unbound | KLD / PPL / top-1 extractos Bartowski |
|---|---:|---:|---:|
| GSQ40 seed | 0,17958 | 0,21062 / 5,502 / 87,64% | 0,31963 / 9,676 / 82,25% |
| RCO u200 | 0,17286 | 0,22164 / 5,839 / 87,41% | 0,28454 / 10,601 / 84,73% |
| RCO u300 (este archivo) | 0,17454 | 0,21763 / 6,030 / 87,77% | 0,30917 / 11,291 / 81,72% |

El seed tiene la KLD held-out más baja, u200 la KLD de corpus completo más baja y u300 el mayor acuerdo top-1 held-out de los exports probados. Ninguno cumple los objetivos declarados de KLD ≤ 0,0595 nats y top-1 ≥ 91,6%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 8,9 GB; con overhead de contexto y buffers de llama.cpp, se estima un rango aproximado de 10-12 GB en GPU (estimación propia, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; cualquier GPU con ≥ 12 GB de VRAM podría alojar el modelo completo en una sola tarjeta.
- GPU de consumo: encaja en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) según la estimación anterior.
- Opciones de despliegue: llama.cpp (evaluado con el commit `dfdfca22` en CUDA); requiere soporte de `inkling2_loop` y de los tipos GGML `Q1_0` y `Q2_0`. Otras herramientas (vLLM, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~26B en GGUF de baja precisión).

## Limitaciones y advertencias

- Checkpoint experimental: no cumple los objetivos de retención (KLD ≤ 0,0595 nats, top-1 ≥ 91,6%). La KLD held-out medida es 0,21763 y el acuerdo top-1 es 87,77%.
- Las métricas teacher-forced no establecen rendimiento en código, tool use ni tareas generativas; no debe asumirse capacidad agéntica.
- Solo inglés; sin soporte multilingüe declarado.
- Requiere una build específica de llama.cpp con la arquitectura `inkling2_loop` y los tipos `Q1_0`/`Q2_0`; otras herramientas de inferencia pueden no cargar el archivo.
- Riesgo de alucinación: no evaluado en la información disponible; la degradación de logits respecto al teacher (KLD ~0,22 en held-out) sugiere mayor desviación de la distribución original.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del export y la falta de evaluación de tareas generativas desaconsejan su uso en producción sin validación propia.
- El paquete contiene solo el modelo de texto; no incluye componentes multimodales si el modelo base los tuviera.

## Enlaces

- Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/6966abffd2f447d3cf32d746a465a0fbdcb0de1e
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- llama.cpp (commit evaluado): https://github.com/ggml-org/llama.cpp/tree/dfdfca22bce36f66b4cfa3e6c96f0c4d92dac0fe
