# Kawlyn/qwen3.5-9b-q4_k_m-loom

## Resumen

Kawlyn/qwen3.5-9b-q4_k_m-loom es un paquete compilado para el runtime HRX Loom (versión 0.3.0) de una cuantización Q4_K_M del modelo Qwen3.5-9B, desarrollado por el usuario Kawlyn como autor del empaquetado, mientras que el modelo base Qwen/Qwen3.5-9B pertenece a Qwen. El artefacto resuelve la ejecución local del modelo en GPU AMD de consumo de las generaciones RDNA4 y RDNA3 (etiquetas `@rdna4` y `@rdna3`), con soporte para presets `chat` y `chat-8gb`, y está verificado sobre una AMD Radeon RX 9060 XT de 8 GB (arquitectura `gfx1200`). Su relevancia radica en ofrecer un camino de despliegue reproducible en hardware AMD no NVIDIA mediante el runtime Loom y el gestor Lemonade, sin recompilar el modelo.

El autor describe Qwen3.5-9B como una arquitectura híbrida Gated DeltaNet de 9B parámetros, y los metadatos del Hub reflejan 8.953.803.264 parámetros en los pesos del modelo (≈8,95B). El repositorio ocupa 5,7 GB y está publicado bajo licencia Apache 2.0. La publicación se hizo el 27 de diciembre de 2026 y cuenta con 425 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet (tag `gated-deltanet`, `hybrid`); tag de librería `hrx-loom` |
| Parametros totales | 8.953.803.264 (≈8,95B, según metadatos del Hub) |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | 16K en preset `chat` (`rows=4`); 8K en preset `chat-8gb` (`rows=1`) para 8 GB de VRAM |
| Tipos de cuantizacion | Q4_K_M (tamaño del fichero: 5,68 GB); calibración con `imatrix` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag `gguf`), empaquetado como bundle HRX Loom |

## Arquitectura y entrenamiento

El paquete se basa en Qwen3.5-9B, al que el autor atribuye una arquitectura híbrida Gated DeltaNet. El artefacto en sí es un bundle compilado de HRX Loom v0.3.0 para kernels objetivo RDNA4 y RDNA3, con dos presets de ejecución documentados: `chat` con ventana de 16K y `rows=4`, y `chat-8gb` con ventana de 8K y `rows=1`. La cuantización Q4_K_M se ha calibrado con `imatrix`. La información proporcionada no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens, el pipeline de alineación (RLHF/DPO) ni innovaciones adicionales de decodificación.

La verificación del bundle se realizó sobre una AMD Radeon RX 9060 XT de 8 GB (`gfx1200`). No hay en la información disponible datos sobre el proceso de compilación de kernels, sobre el formato de bundle de Loom ni sobre los requisitos de versión exacta del runtime más allá de HRX Loom v0.3.0.

## Capacidades

- Generación de texto conversacional (tag `conversational`), con etiqueta `endpoints_compatible` que indica compatibilidad con APIs de tipo endpoints.
- Capacidad documentada para escenarios JSON y tools: 8/8 en el bloque «JSON/Tools» del informe de usabilidad del autor.
- Recuperación de información a largo plazo: 6/6 en la prueba NIAH (Needle In A Haystack) reportada por el autor.
- Razonamiento y código: la única cifra de rendimiento reportada es de código (55,6 tok/s), aunque no se detalla la tarea.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking explícito, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en estación de trabajo con GPU AMD RDNA4: el bundle se ejecuta mediante Lemonade (`lemonade pull Kawlyn/qwen3.5-9b-q4_k_m-loom`) y admite el preset `chat` con 16K de contexto, adecuado para sesiones multi-turno mantenidas en local sin depender de servicios en la nube.
- Despliegue en máquinas con RX 9060 XT (8 GB): el preset `chat-8gb` reduce la ventana a 8K y el número de filas (`rows=1`) para encajar en el presupuesto de VRAM de 8 GB, lo que permite ejecutar un modelo de ~9B en tarjetas de gama media de consumo.
- Llamadas a herramientas y salida JSON estructurada: el autor reporta 8/8 en JSON/Tools sobre el preset verificado, por lo que el modelo es una opción para pipelines con function calling donde se consumen respuestas en JSON.
- Recuperación sobre documentos largos: la puntuación 6/6 en NIAH respalda el uso en preguntas y respuestas sobre pasajes embebidos en una ventana de 8K-16K, siempre con recuperación previa (RAG) para mantener el fragmento relevante dentro del contexto.
- Generación de código asistida en local: con 55,6 tok/s medidos en la RX 9060 XT según el autor, el modelo es utilizable para autocompletado y generación de fragmentos en editores, sobre todo en entornos donde no se permite enviar código a servidores externos.
- Inferencia dentro de aplicaciones compatibles con endpoints: la etiqueta `endpoints_compatible` permite servir el modelo a través del runtime Loom y consumirlo con protocolos de API estándar desde aplicaciones que ya usan ese formato.
- Evaluación de la herramienta Loom en GPUs AMD RDNA3: el bundle está etiquetado para `@rdna3` además de `@rdna4`, así que puede servir para validar despliegues de inferencia en tarjetas AMD de generación anterior, siempre que el runtime soporte el kernel correspondiente.

## Benchmarks y rendimiento

Datos reportados por el autor del bundle para AMD Radeon RX 9060 XT (8 GB, `gfx1200`), preset Loom `@rdna4`:

| Metrica | Resultado |
|---|---|
| Generacion de codigo | 55,6 tok/s (0,40 tok/s/W) |
| Prefill 1K | 3.146 tok/s |
| Usabilidad | 18/18 (8/8 en JSON/Tools) |
| NIAH | 6/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay valores comparativos de otros modelos.

## Requisitos de hardware

- VRAM: el bundle está verificado en 8 GB con el preset `chat-8gb` (8K de contexto, `rows=1`); el preset `chat` (16K, `rows=4`) necesita más VRAM que 8 GB, aunque la cifra exacta no está disponible.
- GPUs objetivo: AMD RDNA4 y RDNA3 según las etiquetas del repo; el autor documenta verificación en Radeon RX 9060 XT (8 GB, `gfx1200`).
- GPU de consumo: cabe en una RX 9060 XT de 8 GB en configuración `chat-8gb`.
- Despliegue: HRX Loom v0.3.0 (`loom-serve`, tag `loom-serve`) y gestor Lemonade (`lemonade pull Kawlyn/qwen3.5-9b-q4_k_m-loom`). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI para este bundle concreto.
- Rendimiento: 55,6 tok/s en generación de código y 3.146 tok/s en prefill 1K, medidos en RX 9060 XT (8 GB) con Loom `@rdna4`.
- No hay datos de VRAM exacta por preset, ni de latencia en GPUs distintas de la RX 9060 XT.

## Comparativa con modelos similares

No hay datos de rendimiento de modelos alternativos en la información disponible que permitan una comparación numérica. Los únicos valores comparables presentes son las métricas del propio bundle en RX 9060 XT. Se listan a continuación las alternativas que podrían considerarse por tamaño o categoría, sin datos de rendimiento para contrastar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kawlyn/qwen3.5-9b-q4_k_m-loom | ≈8,95B | 16K (`chat`) / 8K (`chat-8gb`) | Apache 2.0 | Hub HF, runtime HRX Loom + Lemonade |
| Qwen/Qwen3.5-9B (base) | ≈8,95B (según el bundle derivado) | No disponible | Apache 2.0 (según el bundle derivado) | Hub HF |
| Otras cuantizaciones GGUF de Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada datos de benchmarks ni de contexto de las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; el NIAH 6/6 solo cubre recuperación de claves en un contexto dado, no la fidelidad general.
- Idiomas: el campo de idiomas del Hub está vacío, por lo que no hay confirmación del soporte multilingüe del bundle.
- Contexto: el presupuesto útil depende del preset; en `chat-8gb` se limita a 8K, así que conversaciones o documentos largos requieren selección previa de fragmentos.
- Restricciones de licencia: Apache 2.0, que permite uso comercial sin regalías y sin restricción de uso, pero exige mantener avisos de licencia y atribución; el modelo está etiquetado como cuantización del base Qwen/Qwen3.5-9B, cuyos términos propios no se detallan en la información disponible.
- Dependencia del runtime: el bundle es específico de HRX Loom 0.3.0 y de kernels RDNA4/RDNA3; no hay documentación de compatibilidad con otros runtimes o con GPUs NVIDIA en la información disponible.
- Madurez: publicación reciente (27 de diciembre de 2026), 425 descargas, 0 likes, y todos los datos de rendimiento provienen del propio autor; conviene replicarlos antes de usar en producción.
- No se documentan riesgos adicionales de seguridad ni limitaciones de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe interactivo de benchmarks del autor: https://lemoncream.paniclab.org/
