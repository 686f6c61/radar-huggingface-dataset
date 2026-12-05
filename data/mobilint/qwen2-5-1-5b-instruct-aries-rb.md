# mobilint/Qwen2.5-1.5B-Instruct-aries-rb

## Resumen

Qwen2.5-1.5B-Instruct-aries-rb es una versión compilada y optimizada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por Mobilint para su despliegue sobre la NPU (unidad de procesamiento neuronal) de dicha compañía. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el autor empaqueta los pesos del modelo base en un formato propietario (tag `mobilint-qwen2`, `custom_code`) listo para ejecutarse en la pila de aceleración de Mobilint.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros (etiqueta del nombre), pensado para instrucciones, conversación y generación de texto en inglés. La relevancia de esta ficha radica en que documenta un caso de compilación para hardware específico: quien quiera usar este repositorio fuera de la NPU de Mobilint encontrará limitaciones importantes, mientras que quien tenga ese hardware obtiene una versión preoptimizada del modelo.

Conviene señalar una discrepancia llamativa: el recuento real de parámetros reportado en los safetensors del repositorio es de 233.373.696 (unos 233 millones), muy inferior a los 1.500 millones del nombre y del modelo base. Esto sugiere que el artefacto publicado no contiene la totalidad de los pesos del modelo original, sino una representación parcial o compilada. El tamaño del repo (15,5 GB) es, en cambio, desproporcionado para 233 millones de parámetros, lo que apunta a que buena parte del contenido son artefactos de compilación para NPU. El dato debe tratarse con cautela y verificarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); empaquetado con código propio de Mobilint para NPU |
| Parametros totales | 233.373.696 segun safetensors del repo (el modelo base declara 1.500 millones; discrepancia no aclarada por el autor) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este artefacto) |
| Tipos de cuantizacion | no disponible; el autor indica que el modelo esta compilado y optimizado para NPU de Mobilint |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `custom_code` (transformers); empaquetado para la pila de aceleracion de Mobilint |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención causal estándar, entrenado por Alibaba Qwen sobre un corpus multilingüe (con predominio de inglés y chino) y posteriormente alineado mediante instrucciones y preferencias humanas. Sin embargo, la información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni las técnicas de alineación (RLHF, DPO) empleadas en esa versión concreta.

Lo relevante de este repositorio es el proceso posterior: Mobilint compila el modelo para su NPU y lo empaqueta con código personalizado (`mobilint-qwen2`, tag `custom_code`). Esto implica que la arquitectura efectiva en tiempo de ejecución puede diferir del grafo original de PyTorch, con operadores fusionados o reemplazados por kernels propios del acelerador. El autor no publica detalles sobre el proceso de compilación, la precisión numérica resultante (FP16, INT8, INT4) ni las optimizaciones aplicadas. Tampoco se documenta ninguna innovación técnica adicional más allá del propio empaquetado para hardware.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Seguimiento de instrucciones y respuesta a preguntas de dominio general.
- Razonamiento básico y tareas de matemáticas sencillas, limitadas por el tamaño del modelo base.
- Generación de código en lenguajes comunes, con calidad propia de un modelo de 1.500 millones de parámetros.
- Soporte de conversaciones multi-turno (la ventana de contexto efectiva no está confirmada en este artefacto).
- Capacidad multilingüe limitada: el autor declara únicamente inglés, aunque el modelo base tiene cobertura multilingüe más amplia.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en este repositorio.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue en dispositivos con NPU de Mobilint: el caso de uso principal y prácticamente exclusivo es ejecutar el modelo sobre la pila de aceleración de Mobilint, donde el artefacto ya está compilado y optimizado. Fuera de ese entorno, el repositorio pierde su ventaja.
- Asistentes conversacionales embebidos en inglés: con 1.500 millones de parámetros en el modelo base, es adecuado para chatbots ligeros en dispositivos con recursos limitados, siempre que se ejecuten sobre el hardware objetivo.
- Clasificación y extracción de información en inglés: tareas de etiquetado, resumen corto o extracción de entidades en flujos por lotes, aprovechando el bajo coste computacional del modelo base.
- Generación de borradores de texto: redacción asistida de correos, descripciones o respuestas breves en inglés, con revisión humana posterior.
- Prototipado de pipelines de inferencia en NPU: útil para equipos que evalúan la pila de Mobilint antes de invertir en modelos mayores, usando este artefacto como prueba de concepto.
- Educación e investigación sobre compilación de modelos: sirve como ejemplo de cómo se empaqueta un modelo de transformers para un acelerador propietario, aunque la documentación del proceso es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en la NPU, y no se deben extrapolar los resultados del modelo base sin verificación, dado que el proceso de compilación puede alterar la precisión numérica.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint; el autor indica explícitamente que el modelo está empaquetado para su pila de aceleración y debe usarse en ese entorno.
- VRAM estimada: no disponible; al estar compilado para NPU, los requisitos de memoria dependen del acelerador y no se publican.
- GPU recomendadas: no aplica para el flujo previsto; el modelo no está pensado para inferencia estándar en GPU. Un modelo de 1.500 millones en FP16 requeriría unos 3 GB de VRAM, pero este artefacto concreto no garantiza ese comportamiento.
- Cabe en GPU de consumo: no confirmado; el repositorio no documenta ejecución en GPU (RTX 4090, etc.) y el uso de `custom_code` puede impedir la carga con transformers estándar.
- Opciones de despliegue: pila de Mobilint; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-aries-rb | 233 M segun safetensors (base de 1,5 B) | no disponible | Apache 2.0 | Hugging Face, uso previsto en NPU Mobilint | Artefacto compilado, no ejecutable en flujos estándar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun el modelo base) | Apache 2.0 | Hugging Face, ampliamente soportado | Modelo original, ejecutable en GPU/CPU con transformers, vLLM, llama.cpp |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor, licencia con restricciones |
| google/gemma-2-2b-it | 2,6 B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Algo mayor, buen rendimiento en inglés, licencia propia |

La comparación directa más justa es contra el modelo base original: este repositorio solo aporta valor si se dispone de hardware Mobilint, ya que en cualquier otro entorno el Qwen2.5-1.5B-Instruct sin compilar ofrece mayor portabilidad y soporte de herramientas.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo está compilado para la NPU de Mobilint y no se garantiza su funcionamiento en GPU, CPU u otros aceleradores.
- Discrepancia de parámetros: los safetensors declaran 233 millones de parámetros frente a los 1.500 millones del nombre y del modelo base; hay que verificar qué contiene realmente el repositorio antes de usarlo.
- Documentación mínima: el autor no publica detalles de compilación, precisión numérica, contexto efectivo ni rendimiento.
- Idioma: solo se declara inglés; el uso en castellano no está soportado oficialmente.
- Riesgo de alucinación: inherente a un modelo de 1.500 millones; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Sesgos: no documentados por el autor; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la pila de software de Mobilint, que no se detallan en la model card.
- Sin soporte comunitario: 0 likes y ausencia de issues o discusiones reducen la capacidad de resolver problemas en producción.
- No recomendado como sustituto directo del modelo base en pipelines estándar de transformers sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Sitio web de Mobilint: https://mobilint.com
- Repositorio GitHub de Mobilint (assets de marca): https://github.com/mobilint/.github
