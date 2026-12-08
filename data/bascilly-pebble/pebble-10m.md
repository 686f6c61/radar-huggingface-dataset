# bascilly-pebble/Pebble-10M

## Resumen

Pebble-10M es un modelo de generación de texto de muy pequeño tamaño (11.068.176 parámetros reales según los pesos en safetensors) publicado por bascilly AI y distribuido a través del repositorio espejo de la suborganización bascilly-pebble en Hugging Face. Se trata de un modelo base, no de un modelo afinado para instrucciones ni para conversación, entrenado únicamente en inglés. Su interés radica en su arquitectura híbrida Mamba2:Attention en proporción 3:1, una configuración poco habitual en modelos de esta escala que combina capas de espacio de estados con capas de atención clásica.

El modelo resuelve el problema de disponer de una arquitectura de referencia extremadamente ligera para experimentación, docencia y prototipado de pipelines de inferencia con capas Mamba2. Con unos 11 millones de parámetros, cabe en cualquier GPU consumer e incluso en CPU, lo que lo convierte en un banco de pruebas para estudiar el comportamiento de los híbridos SSM/Transformer sin coste de cómputo relevante.

La información pública disponible es muy escasa: la model card es únicamente un aviso de espejo que remite al repositorio original de bascilly-ai, y no se documentan datos de entrenamiento, benchmarks ni detalles de configuración más allá de la proporción 3:1 Mamba2:Attention y la licencia Apache 2.0. Cualquier dato no confirmado se marca como no disponible en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2:Attention en proporción 3:1 (capas Mamba2 y capas de atención) |
| Parámetros totales | 11.068.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantización a GGUF/otros no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code, requiere cargar código remoto del repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido que intercala capas Mamba2 (modelo de espacio de estados selectivo) con capas de atención en una proporción de 3 a 1, es decir, tres bloques Mamba2 por cada bloque de atención. Este diseño busca combinar la eficiencia lineal en longitud de secuencia de los SSM con la capacidad de recuperación exacta de la atención, un patrón que en modelos mayores se ha asociado a mejor throughput en contextos largos. El modelo incluye código personalizado (tag `custom_code`), por lo que la carga requiere `trust_remote_code=True` y depende de la implementación concreta publicada por el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras etapas de alineación, ni sobre innovaciones de decodificación. La model card del repositorio espejo no incluye ninguna sección técnica: únicamente indica que todos los pesos, la arquitectura y el entrenamiento pertenecen a bascilly AI y remiten al repositorio original `bascilly-ai/Pebble-10M`. Al ser un modelo base, no se ha sometido a un ajuste de instrucciones documentado.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prompt (modelo base, sin formato de instrucciones).
- Modelado de lenguaje general: continuación de texto, predicción de siguiente token y perplejidad sobre corpus en inglés.
- Arquitectura híbrida SSM/Attention que permite experimentar con inferencia de estado recurrente y atención clásica en el mismo modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades multimodales.

## Casos de uso

- Docencia y divulgación de arquitecturas híbridas: sirve para ilustrar en un cuaderno interactivo cómo se intercalan capas Mamba2 y de atención en proporción 3:1, inspeccionando los pesos y las activaciones sin necesidad de GPU dedicada.
- Pruebas de integración de `custom_code`: útil para validar que un pipeline de carga con código remoto (`trust_remote_code=True`) funciona antes de migrar a modelos mayores del mismo autor con la misma implementación.
- Benchmarking de infraestructura: con 11 millones de parámetros permite medir latencia, throughput y consumo de memoria de frameworks de inferencia (llama.cpp, vLLM si soporta la arquitectura, scripts propios) en CPU y GPU consumer sin cuellos de botella de memoria.
- Generación de texto de relleno y prototipos: para maquetar interfaces, demos o tests end-to-end de aplicaciones de generación de texto en inglés donde la calidad lingüística no es el criterio principal.
- Investigación sobre eficiencia de SSM: comparar el coste por token de las capas Mamba2 frente a las de atención dentro del mismo modelo para estudiar escalado en longitud de secuencia.
- Fine-tuning educativo: al ser un modelo base Apache 2.0 de tamaño reducido, es adecuado para ejercicios de ajuste supervisado sobre corpus pequeños en inglés y para estudiar el olvido catastrófico a esta escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 44 MB de pesos) y del orden de decenas de MB en fp16/bf16; el cuello de botella será el estado de las capas Mamba2 y el contexto, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU: es viable la inferencia en portátiles sin GPU dedicada.
- Opciones de despliegue: scripts propios con Transformers y `trust_remote_code=True`; el soporte en llama.cpp, Ollama, vLLM o TGI no está documentado y depende de que dichos frameworks implementen la arquitectura híbrida Mamba2:Attention concreta del autor.
- Latencia y throughput estimados: no disponibles; a esta escala serán dominados por el overhead del framework y no por el cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M | 11.068.176 | no disponible | Híbrida Mamba2:Attention 3:1 | Apache 2.0 | Hugging Face (repo original y espejo) |
| Modelos tipo GPT-2 small | ~124M | 1024 tokens | Transformer decoder | MIT (según variante) | Hugging Face |
| Modelos tipo TinyLlama | ~1.100M | 2048 tokens | Transformer decoder | Apache 2.0 | Hugging Face |
| Mamba original (variantes pequeñas) | variable | variable | SSM puro | Apache 2.0 | GitHub / Hugging Face |

La comparación con alternativas de la misma categoría (modelos base en inglés de menos de 200 millones de parámetros) es únicamente estructural: no hay datos de rendimiento publicados para Pebble-10M que permitan contrastar calidad. Frente a un GPT-2 small, Pebble-10M es un orden de magnitud menor en parámetros y apuesta por un híbrido SSM/Attention en lugar de un transformer puro.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está evaluado y previsiblemente será deficiente.
- Sesgos: no hay documentación sobre la composición del corpus de entrenamiento, por lo que no se pueden evaluar sesgos de género, raza o ideológicos; a esta escala y sin datos de alineación, el riesgo de salidas incoherentes u ofensivas es alto.
- Alucinación: la generación de hechos será poco fiable; no debe usarse como fuente de información.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide garantizar el comportamiento en secuencias largas.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero al incluir `custom_code` conviene auditar el código remoto antes de ejecutarlo en producción.
- Producción: sin benchmarks ni documentación de entrenamiento, no es recomendable para cargas de producción reales; su uso razonable es educativo o experimental.
- Repositorio espejo: este repositorio es una copia de `bascilly-ai/Pebble-10M`; para incidencias, actualizaciones o soporte debe consultarse el repositorio original.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/bascilly-pebble/Pebble-10M
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-10M
- Organización bascilly-ai: https://huggingface.co/bascilly-ai
