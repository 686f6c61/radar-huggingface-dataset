# kataguru/Mistral-5-Nano-95B-QuantWise-GGUF

## Resumen

Mistral-5-Nano-95B es un modelo MoE de gran escala (95,19 B de parámetros totales, 7 B activos) desarrollado a partir de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Este repositorio, publicado por kataguru, contiene cuantizaciones GGUF de precisión mixta sin poda (*zero-pruning*) del modelo base, obtenidas mediante la técnica QuantWise en su versión v2 junto con `zsign-v2_full`, un método de equilibrado de signos para expertos con activación `squared_relu`. El pipeline declarado es `image-text-to-text`, con soporte de visión Pixtral, razonamiento multimodal y decodificación especulativa mediante *multi-token prediction* (MTP).

El problema que resuelve es la cuantización agresiva de MoE con activaciones `squared_relu`: el cuantizador estándar de `llama.cpp` asigna los ceros exactos de los pesos a valores positivos de la rejilla, generando un sesgo DC que degrada la calidad (KLD de 0,7763 en la configuración de referencia). QuantWise reduce ese sesgo y permite ejecutar un modelo de 95 B en 48 GiB de VRAM o incluso en una sola RTX 5090 de 32 GiB con la variante de 29 GiB.

Es relevante ahora por la combinación de tres factores: la arquitectura latent-space MoE con expertos `squared_relu`, el soporte multilingüe (inglés, finés, alemán, francés, italiano, checo y húngaro) con visión y MTP, y que las cuantizaciones son 100 % compatibles con `llama.cpp`, LM Studio y Ollama sin cambios en el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE en espacio latente con expertos `squared_relu` (gateless), bloque Pixtral de visión y cabeza MTP de decodificación especulativa |
| Parametros totales | 95,19 B (según la model card del repositorio) |
| Parametros activos | 7 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: MXFP4, IQ3_S + zsign-v2_full, IQ2_S + zsign-v2_full, IQ2_XS, Q8_0 (tronco no experto), Q4_K_M + Q6_K (embd/output) |
| Idiomas soportados | Inglés (en), finés (fi), alemán (de), francés (fr), italiano (it), checo (cs), húngaro (hu) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (license: other) |
| Formato de pesos | GGUF; archivos auxiliares `mmproj` (BF16, 3,15 GiB) y `mtp` (MXFP4/BF16, 4,75 GiB) |

Datos adicionales: tamaño del repositorio 87,0 GB; pipeline `image-text-to-text`; autor kataguru; fecha de creación 2026-12-25, actualización 2026-12-29; 12.389 descargas y 1 like.

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture-of-Experts en espacio latente de 95,19 B de parámetros totales y 7 B activos. Sus expertos usan activaciones `squared_relu(h) = max(0, h)²` sin compuerta, que alimentan la proyección `ffn_down_exps`. Según la model card, entre el 9,3 % y el 29,7 % de los pesos nativos MXFP4 son ceros exactos (por ejemplo, L00 = 29,70 %, L03 = 21,04 %, L02 = 19,48 %, L01 = 16,39 %). El modelo incorpora además un proyector de visión Pixtral y una cabeza MTP para decodificación especulativa.

La cuantización QuantWise introduce dos innovaciones técnicas descritas por el autor. La primera, `zsign-v2_full`, calcula desde `llama-imatrix` el error esperado de cada peso cero (μ_j en los primeros momentos) e inicializa el acumulador de equilibrado de cada fila con el residuo de cuantización no cero; a continuación asigna bits de signo de forma voraz de mayor a menor. Según la card, esto reduce el sesgo DC por fila ×662 (0,0834 → 0,000126) y el KLD ×15,7 frente al `llama.cpp` estándar (0,7763 → 0,0494). La segunda, la ley de asignación `UP > DOWN` para `squared_relu`, se apoya en el perfilado de 58,72 M de neuronas en 46 dominios: al elevar al cuadrado las activaciones, `ffn_up_exps` acumula el error cuadrático, por lo que recibe mayor precisión que `ffn_down_exps`. El perfilado muestra que las 12 capas MoE superiores concentran el 89,61 % de la energía protegida (L01/blk.04 alberga el 30,67 %) y que las 10 capas más frías (35,7 % de los bytes de expertos) solo representan el 2,93 %.

## Capacidades

- Generación de texto y razonamiento multimodal mediante el pipeline `image-text-to-text` (entrada de imagen y texto).
- Visión a través del proyector Pixtral incluido en `mmproj-Mistral-5-Nano-95B-A7B-BF16.gguf`.
- HTML5 Canvas y código Python verificado por el autor: la variante de 29 GiB pasa un script Python de 459 líneas (6/6 tests) y 600 líneas de HTML5 Canvas (`node --check` correcto).
- Decodificación especulativa con la cabeza MTP independiente (`mtp-*.gguf`), que según la card aporta un incremento de velocidad del 19,8 % en codificación Python (170,8 → 204,5 tok/s).
- Multilingüe: inglés, finés, alemán, francés, italiano, checo y húngaro; la card cita 0/120 de contaminación CJK/cirílico en la variante de 29 GiB.
- Compatibilidad nativa con el ecosistema `llama.cpp` (LM Studio, Ollama) sin parches.
- Soporte de tool calling / function calling y modo de agente: no disponible en la información proporcionada.

## Casos de uso

- Ejecución de un MoE de 95 B en una sola GPU de consumo: la variante de 29 GiB (30,05 GiB) cabe en una RTX 5090 de 32 GiB y alcanza 200–213 tok/s, lo que permite servir un modelo de esta escala en estaciones de trabajo de un solo acelerador.
- Despliegue en servidores multi-GPU: la variante de 42 GiB (43,11 GiB) en 2× 24 GiB o 2× 32 GiB ofrece una calidad cercana a la nativa (GPQA-198 del 75,25 % frente al 75,76 % nativo) manteniendo el 100 % de las proyecciones `ffn_up_exps` en MXFP4.
- Asistentes multilingües en lenguas nórdicas y de Europa central: el modelo cubre finés, checo y húngaro con soporte declarado; la variante v4.1 citada en el aviso alcanza 69,50 % en Kotus-200 de finés.
- Procesamiento de documentos con imagen y texto: con el `mmproj` BF16 de 3,15 GiB el modelo puede recibir capturas, diagramas o páginas escaneadas junto a la instrucción textual.
- Codificación asistida en local: generación de código Python y HTML/JavaScript validada por el autor, con ganancia adicional de velocidad usando el borrador MTP (`+19,8 %` en Python).
- Investigación sobre cuantización de MoE: los archivos `recipes/` incluyen la tabla exacta `--tensor-type-file`, el código C/OpenMP `zsign_opt.c` y el script `apply_zsign_opt_gguf.py`, lo que permite reproducir el proceso de cuantización y comparar algoritmos.
- Evaluación bajo cuantización controlada: el repositorio proporciona `SHA256SUMS.txt` y tablas de KLD y GPQA-198 para medir la degradación por nivel de cuantización antes de llevarlo a producción.

## Benchmarks y rendimiento

| Metrica | Variante 42 GiB (v2) | Variante 29 GiB (v2) | Modelo base / nativo | Notas |
|---|---|---|---|---|
| Avg KLD | 0,0447 | no disponible (tabla de la card truncada) | no disponible | Medido con `llama-imatrix` sobre 46 dominios |
| KLD frente a `llama.cpp` estándar | 0,0494 vs 0,7763 (×15,7) | no disponible | — | Específico de `zsign-v2_full` |
| GPQA-198 | 75,25 % | 75,76 % − 7,6 pp | 75,76 % | Modelo nativo MXFP4 |
| Kotus-200 (finés) | no disponible | no disponible | 56,50 % (v2) / 69,50 % (v4.1 citada) | Aviso de la card sobre la versión v4.1 |
| Euro-120 (contaminación de idioma) | no disponible | 0/120 | no disponible | Variante 29 GiB |
| Throughput | 170,8 tok/s (2× RTX 5090) | 200–213 tok/s (1× RTX 5090) | — | Con MTP en Python: 204,5 tok/s |

La model card se trunca en la sección de benchmarks ("End-to-E…"), por lo que no se han publicado en la información disponible más resultados completos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Variante de 42 GiB (43,11 GiB): requiere 48 GiB de VRAM, es decir, 2× 24 GiB, 2× 32 GiB o Mac con 64 GiB o más. Throughput declarado: 170,8 tok/s en 2× RTX 5090.
- Variante de 29 GiB (30,05 GiB): cabe en una sola RTX 5090 de 32 GiB o en Mac con 48 GiB o más. Throughput declarado: 200–213 tok/s en 1× RTX 5090.
- Proyector de visión `mmproj` BF16 (3,15 GiB): se carga en GPU con la variante de 42 GiB o en CPU mediante `--no-mmproj-offload` con la de 29 GiB.
- Borrador MTP (4,75 GiB, MXFP4/BF16): opcional con `-md`; la card indica que se libera de 1,0 a 1,6 GiB de VRAM al separar `blk.40` en un GGUF independiente (`--no-mtp`).
- Opciones de despliegue: `llama.cpp`, LM Studio y Ollama (compatibilidad total con el motor estándar, sin overhead de bytes).
- No cabe en GPU de consumo de menos de 32 GiB según los tamaños declarados; no se proporcionan datos de latencia ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B QuantWise (este repo) | 95,19 B totales / 7 B activos | no disponible | GPQA-198 75,25 % (42 GiB) y 67,9–75,76 % según variante; KLD 0,0447 | `mistral-5-ecosystem-open-weight-license` | GGUF en Hugging Face (este repo, 12.389 descargas) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base nativo) | 95,19 B / 7 B | no disponible | GPQA-198 75,76 %; 122,9 tok/s implícitos (38,9 % más lento que la variante QuantWise 42 GiB) | no disponible | Hugging Face |
| `kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF` | 95,19 B / 7 B | no disponible | Kotus-200 69,50 % (finés), GPQA-198 75,76 %, Euro-120 0/120 | no disponible | Hugging Face (versión actual recomendada por el autor) |
| `kataguru/Mistral-5-Nano-95B-QuantWise-v2-42GiB.gguf` | 95,19 B / 7 B | no disponible | Kotus-200 56,50 %, GPQA-198 75,25 % | no disponible | Retirado del repositorio según el aviso de la card |

No se han encontrado en la información disponible otros modelos de la misma categoría (MoE de ~95 B con visión y MTP) para comparar.

## Limitaciones y advertencias

- El aviso de la model card indica que esta versión v2 está superada por `kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF` y que los archivos v2 han sido retirados del repositorio; el enlace de descarga activo apunta a v4.1, no a v2.
- La variante de 29 GiB pierde 7,6 puntos porcentuales en GPQA-198 frente al modelo nativo y, según la card, tiene menor recall en hechos nicho o estatutos poco frecuentes.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": hay que leer `LICENSE.md` antes de cualquier uso comercial; las condiciones concretas (territorio, umbral de usuarios o restricciones de redistribución) no se detallan en la información disponible.
- La cuantización introduce sesgo DC positivo en los expertos `squared_relu` si no se aplica `zsign-v2_full`; la variante v2 está corregida, pero el aviso sobre `llama.cpp#35179` sugiere que otras cuantizaciones de terceros del mismo modelo pueden presentar el problema.
- Existe riesgo de alucinación en hechos poco representados y en idiomas fuera de los siete declarados (en, fi, de, fr, it, cs, hu).
- La model card está truncada en la sección de benchmarks; no hay datos completos de KLD ni de otros benchmarks para la variante de 29 GiB.
- Los datos de throughput (170,8 y 200–213 tok/s) corresponden a configuraciones concretas (2× RTX 5090 y 1× RTX 5090) y no deben extrapolarse a otras GPUs.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse ningún valor para planificación de cargas de producción.
- El pipeline es `image-text-to-text`, pero no se documenta la resolución de imagen, el número de tokens visuales ni el límite de imágenes por petición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-GGUF
- Versión recomendada v4.1: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Zenodo DOI citado en el aviso (v4.1): https://doi.org/10.5281/zenodo.25700661
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Issue de `llama.cpp` referenciada en la card: https://github.com/ggml-org/llama.cpp/issues/35179
- Repositorio del motor de inferencia: https://github.com/ggml-org/llama.cpp
