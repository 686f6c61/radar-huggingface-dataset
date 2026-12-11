# DefaultDF/Qwen4-35B-A3B-heretic-uncensored-i1-IQ4_XS-multilingual-fix-GGUF

## Resumen

Qwen4-35B-A3B-heretic-uncensored-i1-IQ4_XS-multilingual-fix-GGUF es una cuantización GGUF de un modelo derivado de la familia Qwen4, concretamente de la variante Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token. El autor del empaquetado es el usuario de Hugging Face DefaultDF, que parte del checkpoint "heretic-uncensored" de mradermacher y le fusiona dos adaptadores LoRA orientados a corregir la fuga de caracteres chinos (Hanzi) y de palabras latinas en texto cirílico.

El modelo resuelve un problema muy concreto de los finetunes abliterated (sin censura) sobre bases Qwen4: el tokenizador BPE a nivel de byte filtra tokens Hanzi aislados en texto ruso y deja colar palabras en inglés o romance dentro de respuestas en ruso. La solución aplicada consiste en fusionar en el tensor `output.weight` dos LoRA (una de rango 37 multilingüe y otra de rango 1 específica para ruso) en lugar de aplicarlas en tiempo de ejecución, lo que elimina el coste de VRAM (~1,9 GB) y la penalización de velocidad de decodificación (~40 %) asociados a `--lora`.

Es relevante para desarrolladores que necesitan un modelo conversacional sin restricciones de contenido, con buen soporte de ruso e inglés, capaz de correr en GPUs de consumo de 16 GB mediante cuantización IQ4_XS y decodificación especulativa con la cabeza MTP integrada. No es un modelo de propósito general para producción empresarial, sino una herramienta especializada para roleplay, generación creativa y experimentación con modelos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 bloques + cabeza MTP integrada (`blk.40`), 912 tensores |
| Parametros totales | 56.376.690.560 (~56,4 B según safetensors; nominal 35B-A3B en la nomenclatura del modelo) |
| Parametros activos | ~3 B por token (A3B) |
| Longitud de contexto | 131.072 tokens (128K), configurable en llama.cpp y RustingStrata |
| Tipos de cuantizacion | IQ4_XS (imatrix) en este repo; el base de mradermacher ofrece otras variantes i1 |
| Idiomas soportados | Ruso (ru) e inglés (en); multilingüe con corrección de fuga Hanzi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 31.945.418.016 bytes, 29,8 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4 con 40 bloques y una cabeza de decodificación especulativa MTP (Multi-Token Prediction) integrada como `blk.40`. La variante "heretic-uncensored" procede de un proceso de abliteration sobre el checkpoint original, que elimina la dirección de rechazo en el espacio de activaciones. Sobre esa base, DefaultDF fusiona dos LoRA en el tensor `output.weight` (shape `[2048, 248320]`, cuantizado en Q6_K): una de rango 37 (alpha 37) para corregir la fuga de Hanzi en todos los idiomas, y otra de rango 1 (alpha 1) derivada del detector `eu_cyrl` y reajustada para checkpoints abliterated, que elimina palabras latinas residuales en texto ruso.

La fusión se realiza desquantizando `output.weight` de Q6_K a FP32, sumando ambas matrices delta (`ΔW = B1·A1 + B2·A2`, con escala alpha/rank = 1.0 en cada una) y recuantizando con el cuantizador de referencia de llama.cpp b13043 (`make_qx_quants(16, 32, rmse_type=1)` + `quantize_row_q6_K_impl`), con 256 valores por bloque y 210 bytes por bloque. Solo ese tensor difiere del IQ4_XS original de mradermacher; el resto es byte-idéntico. La verificación reporta error de round-trip ≤ 0,3–1,6 % de `max|W|` por grupo de filas, dentro de la precisión de Q6_K, y reproducción exacta del resultado de aplicar el LoRA de rango 1 en runtime (0,17 frente a 0,19 palabras latinas sueltas por 1000 caracteres). No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset original de Qwen4.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 128K tokens).
- Roleplay y narrativa creativa sin restricciones de contenido (abliterated/uncensored).
- Razonamiento con modo thinking (etiquetas think) y presupuesto configurable (por defecto 8192 tokens).
- Generación de código (verificado con prompt de control en Python que mantiene corrección).
- Soporte multilingüe efectivo para ruso e inglés, con corrección de fuga de caracteres Hanzi y de palabras latinas en cirílico.
- Decodificación especulativa mediante cabeza MTP integrada, que acelera la generación.
- Compatible con endpoints (`endpoints_compatible`) y con el formato de plantillas Jinja de llama.cpp.
- No se documenta soporte de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Roleplay y ficción interactiva en ruso: el modelo mantiene voz narrativa en ruso con una tasa de 0,19 palabras latinas sueltas por 1000 caracteres, lo que lo hace adecuado para personajes y escenas largas en SillyTavern u otros frontends conversacionales.
- Generación creativa sin censura: útil para escritura de ficción adulta, terror o temas sensibles donde los modelos alineados rechazan la petición, gracias al proceso de abliteration.
- Asistente conversacional bilingüe ruso-inglés: con 128K de contexto puede mantener historiales largos mezclando prompt principal en inglés, ficha de personaje en ruso e historial en ruso sin degradar el idioma.
- Experimentación con técnicas de merging de LoRA: el repo documenta el proceso completo de fusión, verificación y cuantización, sirviendo como referencia reproducible para investigadores que quieran fusionar adaptadores en tensores de salida.
- Inferencia en GPU de consumo: con IQ4_XS y 5518/10496 expertos residentes en una RTX 4060 Ti de 16 GB, permite desplegar un MoE de ~56B en hardware asequible.
- Generación de código en entornos sin restricciones: el control con prompt de Python mantiene corrección, útil para prototipado rápido o generación de scripts en pipelines internos.
- Investigación sobre sesgos y alineación: al ser un modelo abliterated, sirve para estudiar qué comportamientos emergen al eliminar la dirección de rechazo y cómo afecta a la calidad multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de velocidad y calidad de fuga lingüística en Windows con RTX 4060 Ti 16 GB, Ryzen 7 5700X, 32 GB DDR4-3200, RustingStrata 1.7.0, contexto 128K, KV q8, `--cache-ram 4096`, `--mtp 1`, thinking on (8192), temperature 0.85 / top_p 0.95 / top_k 20 / min_p 0, sobre 6 escenas distintas:

| Variante | Expertos en GPU | Decodificación | CJK | Palabras latinas / 1k caracteres | Tokens con script mixto |
|---|---:|---:|---:|---:|---:|
| IQ4_XS base, sin LoRA | 5518 / 10496 | 55–58 t/s | raro | 0,7–1,1 | 0–1 por respuesta |
| IQ4_XS base + rango-37 en runtime | 4575 / 10496 | 32–37 t/s | 0 | 0,6–1,4 | 0–1 |
| Este repo (ambos fusionados) | 5518 / 10496 | 45–50 t/s | 0 | 0,19 | 0–1 |

## Requisitos de hardware

- VRAM estimada: el fichero IQ4_XS ocupa 29,8 GiB; con `--n-cpu-moe 18` y 5518/10496 expertos en GPU cabe en una tarjeta de 16 GB, dejando el resto de expertos en RAM del sistema.
- GPU recomendadas: RTX 4060 Ti 16 GB (medido por el autor), RTX 4080/4090 16–24 GB, A100/H100 para despliegue completo en GPU sin offload de expertos.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con offload parcial de expertos a CPU; requiere al menos 32 GB de RAM DDR4 para el ejemplo medido.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--spec-type draft-mtp`, `--reasoning on`), RustingStrata (`rustingstrata serve --gpu --mtp 1`). No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 45–50 t/s de decodificación en el hardware medido con ambos LoRA fusionados, frente a 32–37 t/s aplicando el rango-37 en runtime y 55–58 t/s sin LoRA. El uso de `top_k = 20` es crítico: con top-k desactivado aparecen fugas de Hanzi y palabras latinas y el thinking se alarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B heretic-uncensored + LoRA fusionados) | ~56,4 B totales / ~3 B activos | 128K | Apache 2.0 | GGUF IQ4_XS | Sin censura, corrección ruso/multilingüe, MTP |
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF | ~56,4 B totales / ~3 B activos | 128K | Apache 2.0 | GGUF (varias cuantizaciones i1) | Base sin LoRA fusionados; fuga Hanzi y latina residual |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador sobre Qwen4-35B-A3B | 128K (heredado) | no disponible | safetensors (LoRA) | Rango 37, corrige Hanzi en todos los idiomas |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA | adaptador sobre Qwen4-35B-A3B | 128K (heredado) | no disponible | safetensors (LoRA) | Rango 1, corrige palabras latinas en ruso |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede degradar la coherencia en tareas de razonamiento complejo y aumentar la probabilidad de respuestas dañinas o inapropiadas en producción.
- Riesgo de alucinación: al no haber benchmarks publicados, no se puede cuantificar la fiabilidad factual; el modo thinking con presupuesto de 8192 tokens puede alargar respuestas sin garantizar corrección.
- Fuga lingüística residual: aunque reducida a 0,19 palabras latinas por 1000 caracteres, sigue existiendo; las muestras del autor son pequeñas y no constituyen una garantía.
- Sesgos: no documentados por el autor; al derivar de Qwen4 sin datos de alineación adicionales, hereda los sesgos del modelo base y del proceso de abliteration.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y los LoRA de terceros pueden tener condiciones adicionales no detalladas en la información disponible.
- Dependencia de parámetros de muestreo: `top_k = 20` es obligatorio para evitar fugas de Hanzi y latinas; desviarse del recetario (temperature 0.85 / top_p 0.95 / top_k 20 / min_p 0) degrada la calidad.
- No añadir `--lora` en runtime: los adaptadores ya están fusionados y aplicarlos de nuevo duplica las máscaras.
- Soporte limitado de idiomas: solo ruso e inglés están declarados; el rendimiento en castellano u otros idiomas no está verificado.
- Requiere hardware con al menos 16 GB de VRAM más 32 GB de RAM para el escenario medido; el offload de expertos a CPU introduce latencia adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DefaultDF/Qwen4-35B-A3B-heretic-uncensored-i1-IQ4_XS-multilingual-fix-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ruso: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo original Qwen4-35B-A3B (referencia de licencia): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
