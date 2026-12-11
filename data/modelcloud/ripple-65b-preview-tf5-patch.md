# ModelCloud/Ripple-65B-Preview-tf5-patch

## Resumen

Ripple-65B-Preview-tf5-patch es un parche de compatibilidad, no un modelo completo. Lo publica ModelCloud para adaptar el código personalizado del modelo Ripple-65B-Preview (de ricursiveAI) a la API de caché de Transformers 5.x. El repositorio contiene únicamente el fichero `modeling_ricursive.py` corregido y un `PATCH.diff`; no incluye pesos, y debe usarse junto con el checkpoint original de `ricursiveAI/Ripple-65B-Preview`.

El problema que resuelve es concreto: el código remoto original se escribió contra la API de caché de Transformers 4.x y, bajo Transformers 5.x, fallaba en el propio prefill de `generate()`, decodificaba de forma incorrecta en lotes con padding y se rompía al generar secuencias más largas que la ventana deslizante (`sliding_window`). El parche corrige la gestión de máscaras causales, `position_ids`, la ventana deslizante sobre caché híbrida y la inyección de `GenerationMixin`.

Por tanto, esta ficha describe el parche y, de forma indirecta, el modelo al que acompaña (Ripple-65B-Preview, de 65B parámetros según su nombre). No hay información disponible sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentación proporcionada. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se denomina "ricursive"; el parche menciona capas de atención deslizante e híbridas, RoPE y MLP) |
| Parametros totales | 65B (según el nombre del modelo base; no confirmado en la documentación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (existe un parámetro `sliding_window` configurable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio del parche no contiene pesos; el checkpoint original se carga vía `transformers` con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base más allá de los detalles que revela el parche: usa RoPE (se mencionan fases RoPE y `position_ids`), atención con caché híbrida (capas de atención deslizante que retienen como máximo `sliding_window` claves y capas de atención completa que crecen indefinidamente), embeddings atados (`tied embeddings`), cabezas de proyección con soporte de tensor parallelism y una MLP con chunking por filas para acotar la memoria de activaciones en prefill. El nombre "ricursive" sugiere una arquitectura propia del autor original, pero no se detalla.

El parche en sí no entrena nada: modifica el código de inferencia y entrenamiento para que funcione con Transformers 4.x y 5.x. Entre los cambios técnicos destacan la reconstrucción de `cache_position` cuando falta, la derivación de `position_ids` por fila a partir de la máscara de padding, la corrección de la máscara causal (0.0 para claves visibles, `finfo.min` para el resto), el anclaje de la ventana deslizante a la primera clave que aún conserva la caché, la herencia explícita de `GenerationMixin`, el soporte de gradient checkpointing con gradientes de value-residual y el uso de `logits_to_keep` para limitar la entrada de la LM head durante inferencia. No hay datos sobre tokens de entrenamiento, composición del dataset ni RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva mediante `generate()` de Transformers, con soporte de decodificación con y sin caché.
- Decodificación por lotes con padding izquierdo, con resultados bit-idénticos a la generación sin padding según la validación del autor.
- Generación más allá de la ventana deslizante, incluyendo la ruta de evicción de la caché híbrida.
- Decodificación asistida (assisted decoding) preservada tras la ventana en Transformers 4.
- Prompts basados solo en embeddings (`inputs_embeds`) y bloques de tokens nuevos en generación con caché.
- Entrenamiento con gradient checkpointing y embeddings atados compatibles con Transformers 4 y 5.
- Soporte de tensor parallelism en las cabezas de atención (anchuras de proyección locales).
- Devolución opcional de pesos de atención sin alterar la salida de SDPA.
- No hay información disponible sobre tool calling, capacidades de agente, multilingüismo, visión, audio ni modos de razonamiento explícito.

## Casos de uso

- Migración de pipelines existentes a Transformers 5.x: equipos que ya sirven Ripple-65B-Preview con Transformers 4.x pueden aplicar el parche y actualizar la librería sin reescribir el código remoto del modelo.
- Servicio de inferencia con lotes y padding: el parche corrige la decodificación de lotes con padding izquierdo, lo que permite agrupar peticiones de distinta longitud en un mismo batch sin degradar la calidad de las filas cortas.
- Generación de documentos largos: al corregir la ventana deslizante y la evicción de la caché híbrida, se pueden producir secuencias que superen `sliding_window` sin el `RuntimeError` de tamaños de máscara.
- Fine-tuning del modelo base: el parche implementa gradient checkpointing con gradientes de value-residual y embeddings atados, lo que reduce el coste de memoria en entrenamiento.
- Despliegue en tensor parallel: las cabezas de atención usan anchuras de proyección locales, lo que facilita repartir el modelo de 65B entre varias GPU.
- Evaluación y depuración de modelos con código remoto: la validación bit-idéntica entre rutas con caché y sin caché, y entre lotes con padding y sin él, sirve como base para tests de regresión en integraciones con `trust_remote_code=True`.
- Integración en entornos con decodificación asistida: el parche conserva la decodificación asistida tras la ventana en Transformers 4, útil en pipelines de baja latencia con modelos draft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada por el autor es funcional, no de calidad: `generate()` funciona bajo Transformers 5.22.2; la generación con y sin caché es bit-idéntica, incluida la ruta de evicción tras `sliding_window`; los lotes con padding izquierdo decodifican de forma bit-idéntica a las mismas filas sin padding; y la implementación parcheada es bit-idéntica a un parche de referencia independiente en logits de prefill, decodificación, rutas con padding y sin caché.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 65B parámetros, la inferencia en FP16 requeriría del orden de 130 GB de pesos, cifra que se deduce del tamaño y no de documentación del modelo; no hay datos de cuantización publicados.
- GPU recomendadas: no disponible en la documentación. Por tamaño, un modelo de 65B excede la memoria de una RTX 4090 (24 GB) en cualquier precisión razonable sin cuantización agresiva u offloading.
- Compatibilidad con GPU de consumo: no confirmada; no hay información sobre cuantizaciones GGUF ni soporte en llama.cpp u Ollama.
- Opciones de despliegue: carga vía `transformers` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`; el parche menciona tensor parallelism y decodificación asistida, pero no documenta integración con vLLM, TGI ni otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La documentación no identifica modelos comparables de la misma familia ni ofrece datos de rendimiento que permitan una comparación rigurosa. El propio repositorio es un parche de compatibilidad, no un modelo independiente, por lo que su comparación natural es con el código original de `ricursiveAI/Ripple-65B-Preview`, que corrige.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo un parche. Sin el checkpoint original de `ricursiveAI/Ripple-65B-Preview` no sirve para inferencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python arbitrario del repositorio; conviene auditar el fichero antes de usarlo en producción.
- La validación reportada es del propio autor y se limita a una versión concreta (Transformers 5.22.2) y a pruebas de equivalencia funcional, no a evaluaciones de calidad del modelo.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni comportamiento del modelo base.
- Aunque la licencia declarada es Apache 2.0, esta se aplica al parche; la licencia y condiciones del checkpoint original deben verificarse por separado en su repositorio.
- El parche modifica rutas de entrenamiento (gradient checkpointing, embeddings atados); no hay datos publicados sobre su estabilidad en entrenamientos largos.
- No hay información sobre cuantización, por lo que el despliegue en hardware limitado queda sin guía documentada.

## Enlaces

- Repositorio del parche: https://huggingface.co/ModelCloud/Ripple-65B-Preview-tf5-patch
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
