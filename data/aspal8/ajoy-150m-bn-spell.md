# ASPal8/ajoy-150m-bn-spell

## Resumen

ajoy-150m-bn-spell es un modelo de generación de texto especializado en corrección ortográfica del bengalí moderno (*Chalit Bengali*): corrige errores de matras (`ি/ী`, `ু/ূ`), sibilantes (`শ/ষ/স`), nasales y retroflejas (`ন/ণ`, `র/ড়`, `ঁ`) y grupos consonánticos o *juktakshor* (`বিজঞান → বিজ্ঞান`, `বৃস্টি → বৃষ্টি`), dejando intactos números, términos técnicos en inglés y texto bengalí ya correcto. Es un ajuste fino del modelo base `ASPal8/ajoy-150m-base`, un Qwen3 entrenado desde cero para bengalí por el mismo autor dentro de la serie Nadi.

El modelo tiene 149.059.584 parámetros (aproximadamente 149 M), se distribuye bajo licencia Apache 2.0 en formatos safetensors y ONNX (cuantizado dinámicamente a QUInt8), y está pensado tanto para inferencia en servidor (PyTorch + SentencePiece) como para despliegue en navegador con Transformers.js. Su relevancia reside en cubrir una tarea poco atendida en modelos generalistas: la corrección gramatical y ortográfica de alta precisión para bengalí escaso en recursos, con métricas específicas de tarea (F0.5 de 0.8570 con guarda de edición segura y reducción de CER del 69,1 %).

El ajuste se realizó sobre unos 100.000 pares autosupervisados de bengalí *Chalit* limpio, con un 18 % de pares identidad (texto limpio que debe permanecer sin cambios) y una función de pérdida ponderada por token de edición que solo se calcula sobre la respuesta (`-100` en el prompt). El contexto máximo no está especificado en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de la familia Qwen3 (modelo base `ASPal8/ajoy-150m-base`) |
| Parametros totales | 149.059.584 (aproximadamente 149 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX con cuantización dinámica QUInt8 (fichero `onnx/model_quantized.onnx`); soporte para inferencia en bfloat16 en PyTorch |
| Idiomas soportados | Bengalí (`bn`); conserva términos técnicos en inglés y números sin modificar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `ASPal8/ajoy-150m-base`, un Qwen3 de 149,06 M de parámetros entrenado desde cero para bengalí dentro de la serie Nadi del autor. La arquitectura es un transformer causal estándar, con tokenización SentencePiece y plantilla de chat con etiquetas `im_start`/`im_end`. El objetivo del ajuste es la corrección de texto: dado un texto potencialmente ruidoso, el modelo devuelve la versión corregida.

El entrenamiento utilizó aproximadamente 100.000 pares autosupervisados de bengalí *Chalit* limpio procedentes de `wikimedia/wikipedia` y `HuggingFaceFW/fineweb-2`. Un 18 % de los pares son identidad (entrada y salida idénticas), lo que reduce el riesgo de sobrecorrección. La pérdida por token está ponderada por la edición y se aplica únicamente sobre los tokens de respuesta (con `-100` en la parte del prompt). El modelo se acompaña de un módulo de guarda de edición segura (`apply_safe_spell_guard` en `scripts/spell_utils.py`) que protege números, URL y palabras en inglés frente a cambios no deseados.

## Capacidades

- Corrección ortográfica de bengalí moderno *Chalit* en errores de matras vocálicas (`ি/ী`, `ু/ূ`), sibilantes (`শ/ষ/স`), nasales y retroflejas (`ন/ণ`, `র/ড়`, `ঁ`), grupos consonánticos o *juktakshor* y halant, aspiración consonántica, y espaciado/orden.
- Preservación de texto bengalí correcto (pares identidad: 64,6 % de conservación con guarda).
- Preservación de números, URL y términos técnicos en inglés mediante la guarda de edición segura.
- Generación determinista (`do_sample=False`) orientada a corrección, no a generación creativa.
- Plantilla de chat compatible con `text-generation-inference` y `endpoints_compatible`.
- Exportación ONNX cuantizada para inferencia en CPU o en navegador vía Transformers.js (tokenizador con `byte_fallback=True`).
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Corrección ortográfica en editores de texto bengalí: el modelo recibe una frase y devuelve la versión corregida, integrándose como paso de posprocesado o sugerencia inline en un editor web; la versión ONNX QUInt8 corre en navegador sin servidor.
- Normalización de texto para pipelines de NLP en bengalí: antes de alimentar un clasificador, traductor o sistema de extracción, se aplica el corrector para reducir el CER del 69,1 % medido por el autor, mejorando la consistencia de las características de entrada.
- Limpieza de corpus scrapeados (Wikipedia, Common Crawl vía fineweb-2): corregir errores tipográficos sistemáticos en datos de entrenamiento o búsqueda documental para reducir el ruido ortográfico del corpus.
- Búsqueda y recuperación documental: corregir las consultas del usuario en bengalí antes de la búsqueda para que coincidan con términos indexados correctamente (por ejemplo, `বৃস্টি` frente a `বৃষ্টি`), mejorando el recall.
- Moderación y preprocesado de contenido generado por usuarios: aplicar la corrección con guarda de edición segura para normalizar publicaciones o comentarios antes de almacenarlos o analizarlos, protegiendo URL y números.
- Despliegue en el borde o sin conexión: el artefacto ONNX QUInt8 permite ejecutar la corrección en dispositivos de bajo recurso, incluso en el navegador, sin infraestructura GPU; útil para extensiones o aplicaciones móviles de escritura en bengalí.
- Generación de datos sintéticos de entrenamiento: usar el modelo para producir pares ruido-corrección de forma masiva y autosupervisada sobre corpus bengalí, ampliando recursos para otras tareas.

## Benchmarks y rendimiento

Resultados de la evaluación publicada por el autor:

| Modo | F0.5 (principal) | Precision | Recall | Reduction CER | Reduction WER | Sobre-correccion | Conservacion texto limpio | Velocidad |
|---|---|---|---|---|---|---|---|---|
| Generacion directa | 0.7855 | 0.7787 | 0.8142 | -4.4% | +63.2% | 2.90% | 57.0% | 25.3 palabras/s |
| Con guarda de edicion segura | 0.8570 | 0.8682 | 0.8148 | +69.1% | +73.2% | 1.33% | 64.6% | 25.3 palabras/s |

Recall de corrección por categoría (con guarda):

| Categoria | Soporte | Corregidos | Recall |
|---|---|---|---|
| `matra_vowel` | 717 | 589 | 82.2% |
| `sibilant` | 111 | 87 | 78.4% |
| `nasal_retroflex` | 410 | 354 | 86.3% |
| `juktakshor_halant` | 327 | 245 | 74.9% |
| `aspiration_consonant` | 291 | 243 | 83.5% |
| `spacing_order` | 24 | 14 | 58.3% |
| `other` | 4 | 3 | 75.0% |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 0,3 GB de VRAM solo para pesos (149 M de parámetros × 2 bytes), más el margen de activaciones y KV cache; cabe en cualquier GPU con 1-2 GB de VRAM.
- ONNX QUInt8: tamaño de pesos de unos 0,15 GB aproximadamente; corre en CPU de forma viable y en navegador con Transformers.js.
- GPU recomendadas: cualquier GPU moderna, incluidas las de gama de entrada (GTX 1650, RTX 3050), y por supuesto RTX 4090, A100 o H100; para este tamaño son sobrecapacidad.
- Cabe holgadamente en GPU de consumo y en hardware integrado con CPU.
- Opciones de despliegue: PyTorch (`transformers` + SentencePiece), ONNX Runtime, Transformers.js en navegador, `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: el autor reporta 25,3 palabras por segundo en el entorno de evaluación; no se documenta hardware asociado ni latencias por solicitud.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros correctores ortográficos específicos para bengalí en la información proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ajoy-150m-bn-spell | 149 M | No disponible | Corrección ortográfica y juktakshor en bengalí | Apache 2.0 | Hugging Face (safetensors, ONNX) |
| ajoy-150m-base (base del modelo) | 149 M | No disponible | Generacion de texto en bengalí | No indicada en la informacion disponible | Hugging Face |
| Alternativas externas | No disponible | No disponible | Correccion ortografica en bengali | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance limitado a bengalí moderno *Chalit* (`চলিত ভাষা`); el bengalí arcaico o *Sadhu Bhasha* del siglo XIX quedó excluido del entrenamiento de la versión 1 y puede no corregirse con fiabilidad.
- Riesgo de sobrecorrección: 1,33 % con guarda de edición segura y 2,90 % sin ella; en producción se recomienda encarecidamente usar `apply_safe_spell_guard` para proteger números, URL y términos en inglés.
- Conservación de texto limpio moderada: 64,6 % con guarda, lo que implica que aproximadamente un tercio del texto correcto puede sufrir al menos una edición no deseada.
- Riesgo de alucinación inherente a un modelo de generación: aunque la tarea es de corrección, un transformer generativo puede introducir cambios no justificados, especialmente fuera de las categorías entrenadas.
- El recall es menor en `spacing_order` (58,3 %) y `juktakshor_halant` (74,9 %), por lo que errores de espaciado y de grupos consonánticos serán corregidos con más frecuencia parcialmente.
- La longitud máxima de contexto no consta; para párrafos largos conviene segmentar el texto en unidades manejables y evaluar si el modelo soporta la longitud requerida.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales para producción.
- El modelo es una versión v1 con 0 descargas y 0 likes en el momento del registro; no consta validación externa independiente más allá de la evaluación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-bn-spell
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia y https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Artefacto ONNX incluido en el repositorio: `onnx/model_quantized.onnx`
- Utilidad de guarda de edición segura incluida en el repositorio: `scripts/spell_utils.py`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
