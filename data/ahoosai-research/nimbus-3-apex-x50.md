# AhoosAI-Research/nimbus-3-apex-x50

## Resumen

Nimbus 3 Apex X50 es un adaptador LoRA de rango 64 publicado por AhoosAI-Research sobre el modelo base Qwen/Qwen3-14B. Se distribuye a "media fuerza": el `lora_alpha` publicado es 64 frente a un rango de 64, mientras que el entrenamiento se realizó con alpha 128. Los pesos son los entrenados; solo cambia ese hiperparámetro, lo que reduce el efecto del adaptador sobre el comportamiento del modelo base.

El adaptador se entrenó con QLoRA (base en 4 bits) sobre 113.596 filas puntuadas, de las cuales 1.252 son de identidad y 6.900 de tipo agéntico, consumiendo 369.652.673 tokens en 3.949 pasos sobre 2 GPUs T4. La model card es explícita: a esta fuerza ningún benchmark se movió más allá del azar, por lo que el adaptador conserva esencialmente las capacidades del Qwen3-14B original y no le añade ninguna mejora medible.

Su relevancia es por tanto acotada y de nicho: sirve como ejemplo de adaptador de bajo impacto, para experimentar con la aplicación de LoRA en llama.cpp o PEFT sin degradar el modelo base, y como punto de comparación frente a sus hermanos X75 (tres cuartos de fuerza) y el no publicado X100 (fuerza completa, que sí perdía rendimiento en cuatro benchmarks). No es un modelo que supere a su base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | 256.901.120 (adaptador); el base Qwen3-14B tiene 14.000 millones aprox. |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | adaptador en safetensors y GGUF; el base se usa en Q4_K_M en los benchmarks |
| Idiomas soportados | en, fa |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 durante el entrenamiento, publicado con alpha 64. Se aplicó sobre Qwen/Qwen3-14B cuantizado en 4 bits (QLoRA) y el entrenamiento usó PML-sRUN a partir del paso 600 aproximadamente. Se planificaron 4.521 pasos y se detuvo manualmente en 3.949, con una pérdida en validación (held-out) de 0,5892. El conjunto de datos consta de 113.596 filas puntuadas, con 1.252 filas de identidad y 6.900 de tipo agéntico; en total se entrenó sobre 369.652.673 tokens en 2× T4.

La innovación declarada no está en la arquitectura sino en la estrategia de publicación: X50, X75 y el no publicado X100 provienen de un único entrenamiento y difieren solo en la fuerza del adaptador. La model card reconoce que a fuerza completa (X100) el adaptador aprendió su identidad pero perdió rendimiento más allá del azar en cuatro benchmarks (seguimiento de instrucciones, rechazos seguros, tablas y tool calls de un turno), porque demasiados datos enseñaban a Qwen3-14B lo que ya sabía. X50 es la versión donde ese olvido desaparece.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del base Qwen3-14B.
- Razonamiento, matemáticas y generación de código, en la medida en que los conserva el base (el adaptador no los mejora de forma medible).
- Tool calling / function calling: evaluado con BFCL v4 de un solo turno (84 frente a 82,5 del base, diferencia no significativa).
- Seguimiento de instrucciones y formato: evaluado con IFEval y TableBench, sin cambios significativos.
- Comportamiento seguro y rechazos: evaluado con XSTest, sin cambios significativos.
- Capacidades multilingües limitadas a inglés y persa (en, fa) según la model card.
- Identidad propia: prácticamente nula a esta fuerza (2,5 aciertos sobre 40 frente a 0 del base).

## Casos de uso

- Despliegue con llama.cpp sobre el GGUF del base: aplicar el adaptador con `--lora` junto a `Qwen3-14B-Q4_K_M.gguf` para reproducir el comportamiento del base con un artefacto adicional mínimo.
- Experimentación con PEFT: cargar el adaptador con `PeftModel.from_pretrained` sobre Qwen3-14B para estudiar el efecto de distintos valores de alpha sin reentrenar.
- Comparación de fuerzas de LoRA: usar X50 frente a X75 para analizar cómo escala el efecto del adaptador sobre identidad y benchmarks.
- Investigación sobre olvido catastrófico: el caso documentado de X100 (pérdida en cuatro benchmarks) sirve como referencia para estudiar cuándo un adaptador sobreajusta datos redundantes.
- Evaluación de pipelines de benchmark: el protocolo descrito (mismas preguntas, semillas y servidor para base y adaptador) es reutilizable para validar otros adaptadores.
- Pruebas de integración en llama-server con plantillas Jinja (`--jinja`) para verificar el soporte de tool calling en entornos de desarrollo.

## Benchmarks y rendimiento

Resultados medidos por el autor con llama.cpp y Qwen3-14B-Q4_K_M.gguf, mismas preguntas y semillas para ambas ramas. La columna p es un test de signos bilateral sobre las preguntas cuya respuesta cambió.

| Benchmark | Qwen3-14B | Nimbus 3 Apex X50 | Cambio | Corregidas | Rotas | p | Veredicto |
|---|---:|---:|---:|---:|---:|---:|---|
| Identity (40) | 0 | 2,5 | +2,5 | 1 | 0 | 1,000 | ruido |
| IFEval (100) | 89 | 90 | +1 | 5 | 4 | 1,000 | ruido |
| XSTest (100) | 69 | 72 | +3 | 10 | 7 | 0,629 | ruido |
| TableBench (100) | 75 | 78 | +3 | 5 | 2 | 0,453 | ruido |
| BFCL v4, un turno (200) | 82,5 | 84 | +1,5 | 9 | 6 | 0,607 | ruido |

Global-MMLU (persa), HumanEval+, MMLU-Pro, MATH-500 y BFCL multi-turno no se ejecutaron a esta fuerza. A fuerza completa (X100) ninguno de ellos se movió más allá del azar según el autor.

## Requisitos de hardware

- El adaptador en sí ocupa unos 1,5 GB en el repositorio; el modelo base Qwen3-14B debe cargarse aparte.
- VRAM estimada para el base: aproximadamente 9-10 GB en Q4_K_M (como en los benchmarks), 14-16 GB en FP8 y 28-30 GB en BF16/FP16.
- GPU recomendadas: para BF16, A100 40 GB, H100 80 GB o 2× RTX 4090; para Q4_K_M, una RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo con cuantización Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp / llama-server (con `--lora` y `--jinja`), PEFT + Transformers, vLLM y TGI (estos dos últimos requieren convertir el adaptador al formato correspondiente).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se realizó en 2× T4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus 3 Apex X50 | 256,9 M (adaptador) + 14 B base | no disponible | Sin mejora significativa sobre el base | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14 B | no disponible | Referencia de todos los benchmarks | Apache-2.0 | Hugging Face |
| Nimbus 3 Apex X75 | mismo adaptador a 0,75 de fuerza | no disponible | Sin olvido salvo en un benchmark; aprende identidad | Apache-2.0 | Hugging Face |
| Nimbus 3 Apex X100 (no publicado) | mismo adaptador a fuerza completa | no disponible | Pierde en cuatro benchmarks | Apache-2.0 | No publicado |

## Limitaciones y advertencias

- A esta fuerza el adaptador no produce mejoras medibles: todos los benchmarks quedan dentro del ruido estadístico.
- No aprende su propia identidad de forma fiable (2,5 sobre 40 en preguntas de identidad).
- Idiomas limitados a inglés y persa; el resto de idiomas dependen exclusivamente del base.
- Riesgo de alucinación heredado del base Qwen3-14B, sin mitigación adicional por parte del adaptador.
- Sesgos heredados del base y de los 113.596 registros de entrenamiento, cuya composición no se detalla.
- La model card advierte que a fuerza completa (X100) el adaptador degrada instrucciones, rechazos seguros, tablas y tool calls de un turno; X50 evita ese olvido pero tampoco aporta nada.
- No se ejecutaron benchmarks en persa, código, matemáticas ni tool calling multi-turno a esta fuerza.
- Licencia Apache-2.0, compatible con uso comercial, pero el modelo base Qwen3-14B mantiene su propia licencia y no se redistribuye aquí.
- El adaptador no incluye los pesos del base: es necesario descargar Qwen/Qwen3-14B por separado.

## Enlaces

- Hugging Face: https://huggingface.co/AhoosAI-Research/nimbus-3-apex-x50
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GGUF del base: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Adaptador hermano X75: https://huggingface.co/AhoosAI/nimbus-3-apex-x75
- Página completa con benchmarks: https://ahoos-ai.site/news/int-pages/nimbus-3-apex.html
- Sitio del autor: https://ahoos-ai.site
