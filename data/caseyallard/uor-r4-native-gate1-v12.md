# caseyallard/uor-r4-native-gate1-v12

## Resumen

UOR-R4 native Gate 1 v12 (UORL v4) es un artefacto de investigación publicado por el usuario caseyallard en Hugging Face, compuesto por dos ficheros de pesos en formato propietario `.uor-lut` orientados a inferencia entera (integer inference) y cuantización ternaria. No se trata de un modelo conversacional al uso: la propia model card lo describe como artefactos de investigación en fase pre-alpha que "no mantienen una conversación". El modelo se entrenó sobre un slice de 268 millones de tokens del dataset D87, con un tokenizador BPE a nivel de byte de 4.096 tokens.

La relevancia técnica del artefacto está en su enfoque: pesos ternarios servidos en CPU con paridad bit-exacta respecto a GPU, lo que apunta a una línea de trabajo sobre inferencia determinista y de bajo coste computacional. Se ofrecen dos variantes de tamaño: una de 6 bloques con dimensión 256 (etiquetada 256k) y otra de 8 bloques con dimensión 512 (etiquetada 1.5m).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño de 0.0 GB y no declara licencia, idiomas ni pipeline. La información disponible es muy limitada y procede exclusivamente de la model card; todo dato no cubierto se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura "hopf" sugiere un diseño propio no estándar; no se detalla en la model card) |
| Parámetros totales | no disponible (variantes de 6 bloques × d=256 y 8 bloques × d=512; el recuento exacto no se publica) |
| Parámetros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (tokenizador BPE a nivel de byte de 4.096 tokens; la ventana de contexto no se especifica) |
| Tipos de cuantización | ternaria (integer inference); formato propietario `.uor-lut` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.uor-lut` (artefacto propietario); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la estructura de bloques y dimensión (`6 x 256` y `8 x 512`). El nombre de los ficheros (`uor-hopf-...`) sugiere una topología propia del autor, pero no se aporta documentación sobre atención, capas o mecanismo de mezcla. Los pesos son ternarios y se sirven mediante inferencia entera, lo que implica que las operaciones se resuelven con aritmética de enteros en lugar de coma flotante.

El entrenamiento se realizó en una RTX 4090 ("wick") sobre un slice de 268 millones de tokens del dataset D87. La variante de 256k se entrenó durante 3.000 pasos (24,6 millones de tokens procesados) y la de 1.5m durante 2.000 pasos (16,4 millones de tokens). No se menciona uso de RLHF, DPO ni ninguna fase de alineación. El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens. Como innovación destacable, la model card reporta paridad bit-exacta entre GPU, CPU "wick" y CPU Apple M1, verificada mediante checksum, lo que es poco habitual y relevante para reproducibilidad.

## Capacidades

- Modelado de lenguaje a nivel de byte/token: el artefacto produce predicciones de siguiente token, evaluadas mediante bits-per-byte (BPB) y precisión top-1.
- Inferencia entera determinista: paridad bit-exacta verificada entre GPU, CPU x86 y CPU Apple M1 mediante checksum.
- Servicio en CPU: se ejecuta con la herramienta `uor-r4-cpu-serve --load-uorl <file> --tokenizer tokenizer.json`.
- No soporta conversación: la model card indica explícitamente que estos artefactos no mantienen un diálogo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en inferencia entera: servir los artefactos con `uor-r4-cpu-serve` para estudiar el comportamiento de pesos ternarios en CPU y comparar la paridad bit-exacta con GPU mediante los checksums publicados.
- Reproducción de resultados: los ficheros incluyen sha256, lo que permite verificar la integridad de los artefactos y reproducir las métricas de BPB y top-1 sobre el split held-out de 2 millones de tokens.
- Evaluación de tokenizadores de vocabulario reducido: el BPE de 4.096 tokens a nivel de byte permite experimentar con presupuestos de vocabulario muy ajustados en entornos con memoria limitada.
- Estudio de líneas base de modelado de lenguaje: comparar los 2.340 y 2.412 BPB frente a las líneas base unigram (4.184 BPB) y bigram (2.769 BPB) en el mismo split.
- Docencia y experimentación de bajo coste: al servirse en CPU y con artefactos pequeños, es adecuado para prácticas sobre cuantización ternaria y aritmética entera sin requerir GPU.
- Verificación de determinismo entre plataformas: usar los checksums para validar pipelines de despliegue que exijan resultados idénticos en x86 y Apple Silicon.

## Benchmarks y rendimiento

| Artefacto | Bloques × d | Pasos / tokens | BPB estimado (held-out) | Top-1 (serve) | Checksum GPU==CPU |
|---|---|---|---|---|---|
| uor-hopf-256k-gate1.uor-lut | 6 × 256 | 3.000 / 24,6M | 2,412 | 30,02% | 0x4c951e4933e4d738 |
| uor-hopf-1.5m-gate1.uor-lut | 8 × 512 | 2.000 / 16,4M | 2,340 | 31,85% | 0x596d47262f8c67f0 |
| Línea base unigram | no aplica | no aplica | 4,184 | no disponible | no aplica |
| Línea base bigram | no aplica | no aplica | 2,769 | 20,31% | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos están diseñados para servirse en CPU con inferencia entera, por lo que la huella en GPU no se documenta.
- GPU recomendadas: la model card menciona entrenamiento en RTX 4090 y verificación de paridad en GPU sin especificar el modelo exacto.
- CPU: soportado explícitamente en CPU x86 ("wick") y Apple M1 con paridad bit-exacta.
- ¿Cabe en GPU de consumo? El entrenamiento se realizó en una RTX 4090, pero no se publican requisitos de VRAM para inferencia.
- Opciones de despliegue: `uor-r4-cpu-serve --load-uorl <file> --tokenizer tokenizer.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (artefactos ternarios de investigación con formato propietario), y las únicas referencias son las líneas base estadísticas unigram y bigram incluidas en la propia model card.

## Limitaciones y advertencias

- Artefacto pre-alpha de investigación: la model card advierte explícitamente de que no mantiene conversaciones.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni restricciones, lo que impide evaluar su viabilidad en producción.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación: no evaluado; al ser un modelo de modelado de lenguaje sin alineación, la generación libre no es fiable.
- Formato propietario `.uor-lut`: requiere la herramienta de servicio del autor y no es compatible con ecosistemas estándar (safetensors, GGUF).
- Sin datos de sesgos, seguridad ni evaluación cualitativa.
- Repositorio sin descargas ni validación comunitaria; el soporte y la continuidad del proyecto no están garantizados.
- Fecha de creación registrada en 2026-12-12, posterior a la fecha habitual de consulta; conviene verificar la integridad de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/caseyallard/uor-r4-native-gate1-v12
