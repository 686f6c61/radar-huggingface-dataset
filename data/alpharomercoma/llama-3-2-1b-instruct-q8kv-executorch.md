# alpharomercoma/Llama-3.2-1B-Instruct-q8kv-ExecuTorch

## Resumen

Exportación experimental de Llama 3.2 1B Instruct a formato ExecuTorch (`.pte`) para ejecución en CPU mediante XNNPACK, con la peculiaridad de almacenar la caché KV en int8 en lugar de fp32. Los pesos están cuantizados en 4 bits con GPTQ (grupo 32), las activaciones en int8 dinámico y los embeddings en int8, siguiendo el esquema de otras exportaciones ExecuPack del mismo autor.

El modelo está construido específicamente para una ventana de contexto de 2.048 tokens y no forma parte de una release oficial de ExecuPack: se trata de un experimento de alpharomercoma orientado a medir el impacto de la caché KV cuantizada en dispositivos móviles Android. Los resultados preliminares en un MediaTek Dimensity 9500s reportan unos 28,8 tok/s de decodificación con prompts de 1.916 tokens y 40 tok/s con prompts cortos.

Su relevancia radica en que demuestra que la cuantización de la caché KV a int8 reduce el uso de memoria residente (de 1.156 a 1.057 MB en el estudio de referencia) y acelera la decodificación (de 40 a 56 tok/s) con una degradación de calidad mínima a profundidades de ~1,9k tokens, lo que abre la puerta a desplegar LLMs en smartphones con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ExecuTorch |
| Parámetros totales | 1,24 mil millones (heredados de Llama 3.2 1B Instruct) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (ventana fijada en el archivo `.pte`) |
| Tipos de cuantización | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | No disponible en la información proporcionada (heredados de Llama 3.2: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés según la model card original de Meta) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | `.pte` (ExecuTorch) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct de Meta, un transformer decoder-only denso con atención causal estándar y RoPE, entrenado por Meta con datos multilingües y ajustado con instrucciones (SFT y RLHF/DPO según la documentación pública de Llama 3.2). Sobre ese checkpoint, el autor aplica un pipeline de exportación a ExecuTorch 1.5.1 con cuantización GPTQ de 4 bits (grupo 32) para los pesos, cuantización dinámica int8 para las activaciones y embeddings, y —la innovación principal— cuantización de la caché KV a int8 mediante la primitiva `quantize_kv_cache` de ExecuTorch.

La exportación fija una ventana de 2.048 tokens en el propio archivo `.pte`, por lo que no hay conmutador en tiempo de ejecución para ampliar el contexto. El autor indica que la prueba de humo en host (generación greedy a través del `TextLLMRunner` en C++) pasó correctamente, y que las mediciones en dispositivo se realizaron con el runtime CPU on-device de ExecuServe 0.1.2 sobre Android 16.

## Capacidades

- Generación de texto en inglés y otros idiomas soportados por Llama 3.2 (no verificados en esta exportación).
- Razonamiento básico y respuesta a instrucciones conversacionales (hereda el ajuste instruct del modelo base).
- Generación de código y matemáticas elementales (limitadas por el tamaño de 1B parámetros).
- Ejecución en CPU de dispositivos móviles Android mediante XNNPACK, sin necesidad de GPU ni aceleradores dedicados.
- Ventana de contexto fija de 2.048 tokens, adecuada para prompts cortos y conversaciones de pocos turnos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni modo de razonamiento extendido en esta exportación.

## Casos de uso

- Asistentes conversacionales on-device: el modelo cabe en un móvil Android y responde a unos 28-40 tok/s, suficiente para chatbots locales sin conexión con prompts de hasta ~2k tokens.
- Autocompletado y resumen de notas cortas: la ventana de 2.048 tokens cubre correos, mensajes o apuntes breves; la caché KV en int8 reduce la memoria residente a ~1 GB, viable en terminales de gama alta.
- Clasificación y extracción de información en el borde: tareas de etiquetado de texto o extracción de campos estructurados ejecutadas localmente para preservar privacidad, sin enviar datos a la nube.
- Pruebas de concepto de cuantización KV: investigadores que quieran reproducir o extender el estudio de `experimentalmachines.org` sobre el impacto de la caché int8 en calidad y rendimiento.
- Asistencia offline en aplicaciones de campo: escenarios sin conectividad (zonas rurales, aviación, minería) donde se requiere generación de texto local con presupuesto de memoria ajustado.
- Evaluación de pipelines ExecuTorch/ExecuServe: sirve como referencia para validar integraciones de `LlmModule` en apps Android antes de adoptar exportaciones ExecuPack estables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de rendimiento en dispositivo:

| Métrica | Valor | Contexto |
|---|---|---|
| Decodificación (prompt corto) | ~40 tok/s | MediaTek Dimensity 9500s, Android 16, ExecuServe 0.1.2 |
| Prefill (prompt de 1.916 tokens) | 263 tok/s | Mismo dispositivo |
| Decodificación (prompt de 1.916 tokens, 80 tokens generados) | 28,8 tok/s | Mismo dispositivo |
| Decodificación con caché int8 vs fp32 (estudio de referencia) | 40 → 56 tok/s | Tres móviles Android, tres libros, profundidad 1,9k |
| Prefill con caché int8 vs fp32 (estudio de referencia) | 335 → 336 tok/s | Mismo estudio, primeros 2k tokens |
| Memoria residente tras carga (int8 vs fp32) | 1.156 → 1.057 MB | Mismo estudio |
| KL por token vs modelo HF fp32 (profundidad 1,9k) | −0,011 (IC 95%: −0,020 a −0,001) | Mejor con int8 |
| KL por token vs modelo HF fp32 (profundidad 32,5k) | +0,028 | Peor con int8 (fuera de esta ventana) |

El autor advierte que estas cifras provienen de una única familia de dispositivos y una muestra pequeña, por lo que deben considerarse provisionales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,0 GB de memoria residente tras la carga según las mediciones del estudio de referencia (1.057 MB con caché int8).
- GPU recomendadas: no aplica; el modelo está exportado para CPU con XNNPACK.
- Cabe en consumer GPU: sí, pero el objetivo declarado es ejecución en CPU móvil; en GPU se usaría el checkpoint original de Llama 3.2 1B Instruct, no este `.pte`.
- Dispositivos objetivo: smartphones Android con CPU moderna (probado en MediaTek Dimensity 9500s con Android 16).
- Opciones de despliegue: ExecuTorch `LlmModule` o ExecuServe (`execuserve --model <carpeta>`), colocando `tokenizer.json` junto al `.pte`.
- Latencia y throughput: ~28,8 tok/s de decodificación con prompts largos (~1,9k tokens) y ~40 tok/s con prompts cortos en el dispositivo probado; prefill de 263 tok/s a 1.916 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-1B-Instruct-q8kv-ExecuTorch) | 1,24B | 2.048 tokens | `.pte` (ExecuTorch) | Llama 3.2 Community | Caché KV int8, pesos 4-bit GPTQ, orientado a CPU móvil |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k tokens (original) | safetensors | Llama 3.2 Community | Checkpoint original en fp16/bf16, requiere GPU o CPU con suficiente RAM |
| Exportaciones ExecuPack estándar (mismo autor) | 1,24B | Variable según exportación | `.pte` | Llama 3.2 Community | Caché KV en fp32; este modelo es un experimento no incluido en la release |
| Llama-3.2-3B-Instruct | 3,21B | 128k tokens (original) | safetensors | Llama 3.2 Community | Mayor calidad pero más memoria y cómputo; no cabe cómodamente en móvil |

La ventaja diferencial de esta exportación es la caché KV en int8, que reduce memoria y acelera decodificación a costa de una ventana de contexto muy recortada (2.048 tokens frente a los 128k del modelo original).

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta explícitamente como "experiment" y no como parte de una release ExecuPack; no hay garantía de estabilidad ni soporte.
- Ventana de contexto fija de 2.048 tokens: no se puede ampliar en tiempo de ejecución; insuficiente para tareas que requieran contexto largo.
- Calidad degradada a profundidades altas: el estudio de referencia muestra que la caché int8 empeora la KL a 32,5k tokens (+0,028), aunque mejora ligeramente a 1,9k (−0,011); fuera de la ventana de 2k el comportamiento no está caracterizado para este archivo.
- Muestras pequeñas: las mediciones provienen de una familia de dispositivos y un conjunto reducido de textos, por lo que son provisionales.
- Riesgo de alucinación: inherente a un modelo de 1B parámetros; no apto para tareas que exijan alta fiabilidad factual sin verificación.
- Sesgos: heredados de Llama 3.2 (sesgos de género, idioma y dominio presentes en los datos de entrenamiento de Meta); no se documenta mitigación específica en esta exportación.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial está permitido con condiciones (atribución, límite de 700 millones de usuarios mensuales, políticas de uso aceptable); es necesario revisar `LICENSE.txt`.
- Compatibilidad: requiere ExecuTorch 1.5.1 o superior y el runtime adecuado (ExecuServe 0.1.2 o `LlmModule`); no es un checkpoint utilizable con llama.cpp, vLLM ni Ollama.
- Idiomas no verificados: la model card no declara idiomas soportados para esta exportación; se asumen los de Llama 3.2 pero no hay validación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/Llama-3.2-1B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Estudio sobre caché KV: https://experimentalmachines.org/research/kv-cache/
- Repositorio ExecuTorch: no disponible en la información proporcionada
- ExecuServe: no disponible en la información proporcionada
