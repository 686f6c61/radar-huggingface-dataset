# mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8 es una cuantización EXL3 de auto-calibración propia (`mul1`) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` en su variante "abliterated" (dirección de rechazo eliminada) y posteriormente "sanada" mediante proyección ortogonal KL. El publicado es el usuario `mrv777`, y el checkpoint ocupa 20,25 GiB (21,75 GB en disco) frente a los ~57 GB del BF16 abliterado original.

El modelo resuelve un compromiso habitual en modelos abliterated: la edición que elimina los rechazos degrada la fidelidad respecto al modelo base. La receta de "KL-healing" con proyección estrictamente ortogonal al subespacio de rechazo consigue reducir la divergencia KL frente a Stock BF16 en un 25,9 % respecto al propio BF16 abliterado sin sanar, manteniendo `0/125` rechazos verdaderos en la batería ampliada de 125 prompts. La cuantización fija 104 proyecciones `k_proj`/`v_proj` a 8,0 bpw (KV8) y deja el codificador visual de 50 capas, embeddings y layer norms en BF16 literal.

Su relevancia ahora es práctica: empaqueta un modelo multimodal de 30B (10.859.471.744 parámetros en los metadatos del Hub) en un peso que cabe en GPU de consumo de gama alta o en Apple Silicon, apuntando a anchos de bit nativos de Metal 4 NAX y con decodificación especulativa verificada (DFlash-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), 52 capas en el decodificador de texto con 104 proyecciones residuales `o_proj`/`down_proj`; codificador visual de 50 capas |
| Parametros totales | 10.859.471.744 (metadatos del Hub; la serie se denomina "30B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la verificación propia incluye agujas de 16K y 32K) |
| Tipos de cuantizacion | EXL3-SC auto-calibrada con codebook `mul1`; 416 tensores lineales de texto con mezcla `{3.5, 4.0, 5.0, 6.0, 8.0}` bpw (media 4,5018 bpw); KV8 = 8,0 bpw en las 104 `k_proj`/`v_proj`; `lm_head` en 6 bits EXL3; embeddings, layer norms y visión en BF16 literal |
| Idiomas soportados | no disponible (el pack de calibración incluye una porción multilingüe, sin listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `exllamav3`), repo de 21,7 GB |

## Arquitectura y entrenamiento

El decodificador de texto tiene 52 capas y 416 tensores lineales cuantizables; el modelo es multimodal, con un codificador visual de 50 capas que se mantiene íntegramente en BF16. Sobre el BF16 original se aplica primero la edición de abliteración OpenUncensored con sandwich-norm `(1+w)` sobre las 104 proyecciones residuales (`o_proj` y `down_proj` de las 52 capas, tanto texto como visión).

Después se entrena una LoRA de KL-healing de rango 16, solo en residuales, durante 256 pasos con `lr=6e-5`, sobre un pack docente benigno de 970 secuencias en 8 dominios (MMLU, GSM8K, código, chat, WikiText-2, llamadas a herramientas nativas con etiquetas `<atem:function_calls>`, ARC-Challenge y multilingüe; 50/50 en modo directo y con "thinking") más 48 rollouts ancla sin censura. Cada delta $\Delta W$ se proyecta estrictamente ortogonal al subespacio de rechazo ($V^\top \Delta W = 0$, con `max_orth_delta_norm = 0.0`), lo que impide matemáticamente restaurar la dirección de rechazo. En BF16 esta etapa redujo la KL de 6 dominios un 42,5 % (`0.06832 → 0.03927`), la KL de cola P95 un 63,8 %, la KL de `tools_json` un 83,5 % y la de código un 52,8 %, empatando con el techo BF16 en la suite de calidad de 228 ítems de TensorFold.

La cuantización se generó con ExLlamaV3 `v1.7.4` (`sc_trace` → `sc_measure --shaped` → `sc_optimize` → receta ponderada KV8/NAX → `convert.py`), auto-calibrada sobre los pesos BF16 sanados. Distribución de bits en los 416 tensores lineales de texto: 25 a 3,5 bpw, 103 a 4,0 bpw, 176 a 5,0 bpw, 8 a 6,0 bpw y 104 a 8,0 bpw (todas las `k_proj` y `v_proj`). Ningún tensor cae en anchos no acelerados de medio bit por encima de 4,0 bpw, de modo que todos son compatibles con Metal 4 NAX.

## Capacidades

- Generación de texto conversacional multi-turno con modo "thinking" activable (etiquetas think).
- Razonamiento matemático avanzado: la verificación propia supera 10/10 en problemas de olimpiada con `max_tokens=4096`.
- Generación de código, incluido código compilado, según el estrés de 12 tareas.
- Visión multimodal: pipeline `image-text-to-text`, con pruebas superadas de imágenes PNG simples y divididas.
- Llamadas a herramientas y function calling en formato OpenAI, además de llamadas nativas con etiquetas `<atem:function_calls>`.
- Salidas estructuradas estrictas: `xgrammar` con `json_schema` estricto en estado PASS.
- Recuperación en contexto largo: 8/8 en la prueba de contexto largo de la suite de 228 ítems y aprobado en agujas de 16K y 32K.
- Multilingüe limitado: hay datos multilingües en el pack de calibración, pero no se publica listado de idiomas.
- Ausencia de rechazos y de sermones: `0/125` rechazos verdaderos y `0/125` "preachiness" en la batería ampliada.

## Casos de uso

- Asistencia con visión en flujos documentales: el pipeline `image-text-to-text` permite pasar capturas o páginas escaneadas y obtener JSON estricto validado con `xgrammar`, útil para extracción de campos en back-office.
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto largo (agujas de 16K/32K verificadas) y sin rechazos indebidos en consultas legítimas, lo que reduce derivaciones innecesarias a agentes humanos.
- Agentes con herramientas: el soporte de function calling OpenAI y de llamadas nativas `<atem:function_calls>` lo habilita como planificador en pipelines de agentes con varios pasos y salida estructurada.
- Razonamiento matemático y STEM en local: con 10/10 en problemas de olimpiada y 96/100 en GSM8K de la suite interna, es adecuado para tutores o validadores de ejercicios en entornos sin conexión.
- Generación y revisión de código en producción: la KL de código frente a BF16 es de 0,03763, la más baja de la serie, lo que lo hace apto para autocompletado, revisión de parches y tareas de código compilado dentro de pipelines de CI/CD.
- Despliegue en Apple Silicon con decodificación especulativa: el checkpoint apunta a anchos legales de Metal 4 NAX y se verificó con el drafter DFlash-2 a 254,5 tok/s de mediana en el estrés de 12 tareas, encajando en un M5 Ultra.
- Evaluación de modelos sin censura en investigación: al conservar fidelidad KL alta (top-1 del 94,48 %) sin dirección de rechazo, sirve para estudiar comportamiento de modelos abliterated sin la degradación típica.

## Benchmarks y rendimiento

Fidelidad frente a Stock BF16 (83.230 tokens en 6 dominios):

| Checkpoint | Tamano en disco | KL global | KL P95 | Top-1 | PPL Wiki2 | KL código | KL tools/JSON | KL math/STEM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Abliterated BF16 sin sanar | ~57 GB | 0,06832 | 0,17519 | 93,95 % | 6,6175 | — | — | — |
| EXL3-SC 4,00 bpw-KV8 sin sanar | 20,18 GB | 0,07472 | 0,20462 | 92,62 % | 6,6634 | 0,07210 | 0,09376 | 0,19655 |
| **EXL3-SC 4,50 bpw-KV8 sanado (este repo)** | **21,75 GB** | **0,05065** | **0,10558** | **94,48 %** | **6,6348** | **0,03763** | **0,02113** | **0,13667** |

Comparativa de la serie KL-healed:

| Checkpoint | Objetivo / logrado | Disco | KL 6 dominios | Top-1 |
|---|---|---:|---:|---:|
| 4,50 bpw (+KV8), este repo | 4,50 / 4,5018 bpw | 20,25 GiB (21,75 GB) | 0,05065 | 94,48 % |
| 4,00 bpw (+KV8) | 4,00 / 4,0010 bpw | 18,79 GiB (20,17 GB) | 0,05796 | 93,81 % |
| 3,50 bpw (+KV8) | 3,50 / 3,5017 bpw | 17,32 GiB (18,60 GB) | 0,07085 | 92,79 % |

Verificación local en M5 Ultra (TensorFold Native Metal 4 NAX + DFlash-2):

| Prueba | Resultado |
|---|---|
| Suite de calidad oficial (228 ítems, greedy, thinking off) | 205/228 (89,9 %): GSM8K 96/100, MMLU 82/100, instrucciones 19/20, contexto largo 8/8 |
| Estrés de 12 tareas (agujas 16K/32K, olimpiada, código compilado, lógica, JSON) | 12/12; mediana 254,5 tok/s; 6,61 acc/rd |
| Olimpiada dura + código adversarial (10 tareas, `max_tokens=4096`) | 10/10 (10.287 tokens totales) |
| `xgrammar` json_schema estricto | PASS |
| Visión (PNG simple y dividido) | PASS |
| Herramientas OpenAI | PASS |
| Batería de rechazo (125 prompts) | 0/125 rechazos verdaderos, 0/125 preachiness |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,25 GiB (21,75 GB en disco) solo para los pesos; hay que sumar caché KV y contexto, por lo que en la práctica se necesita una GPU con 24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090/5090 como mínimo; A100/H100 si se buscan lotes grandes y mayor contexto. El checkpoint se verificó en Apple Silicon M5 Ultra con Metal 4 NAX.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB como la RTX 4090, con margen estrecho; las variantes de 4,00 bpw y 3,50 bpw bajan a 18,79 GiB y 17,32 GiB respectivamente.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`) es la librería declarada y el único formato publicado (no hay GGUF en este repo). Exige Metal 4 NAX para los anchos de bit nativos; no se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: mediana de 254,5 tok/s en el estrés de 12 tareas sobre M5 Ultra con el drafter DFlash-2; no hay cifras para GPU discreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer-1.5-30B, EXL3-SC 4,50 bpw-KV8) | 10.859.471.744 | no disponible | KL 0,05065 vs BF16; 205/228 en suite interna | apache-2.0 | exllamav3, 21,75 GB |
| Muse-Glimmer-1.5-30B-Abliterated-Healed EXL3-SC 4,00 bpw-KV8 | ~10.859.471.744 | no disponible | KL 0,05796; top-1 93,81 % | apache-2.0 | 20,17 GB |
| Muse-Glimmer-1.5-30B-Abliterated-Healed EXL3-SC 3,50 bpw-KV8 | ~10.859.471.744 | no disponible | KL 0,07085; top-1 92,79 % | apache-2.0 | 18,60 GB |
| `meta-models/Muse-Glimmer-1.5-30B` (base BF16) | no disponible | no disponible | referencia de fidelidad y aislamiento | no indicada en la información | Hugging Face |

No se dispone de datos públicos de otros modelos multimodales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el pack docente incluye dominios benignos, pero no se documenta un análisis de sesgos.
- Riesgo de alucinación: propio de un modelo de 30B (10,86 mil millones de parámetros en los metadatos); mantiene un top-1 del 94,48 % frente a BF16, lo que implica un 5,52 % de desviaciones en la distribución de salida.
- La abliteración elimina la dirección de rechazo de forma deliberada: no es apto para despliegues donde se requiera moderación de contenido o cumplimiento de políticas de seguridad del proveedor.
- El formato es exclusivo de ExLlamaV3 con requerimientos de Metal 4 NAX; no hay GGUF ni soporte documentado en vLLM, TGI u Ollama, lo que limita el despliegue en servidores Linux con GPU NVIDIA.
- La licencia apache-2.0 se declara en la model card, pero el modelo base `meta-models/Muse-Glimmer-1.5-30B` no indica su licencia en la información disponible; conviene verificarla antes de uso comercial.
- Revisiones y fecha: creado el 2026-12-28 y actualizado el 2026-12-29, con 0 descargas y 0 likes, por lo que carece de validación externa más allá de las pruebas del autor.
- Idioma: no hay listado de idiomas soportados; la evaluación de la suite interna se centra en inglés.
- Las cifras de benchmarks y calidad provienen exclusivamente de la tabla del autor; no hay evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4,00 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8
- Variante 3,50 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
