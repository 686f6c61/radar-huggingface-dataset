# cortex-ai-nova/Tendo-plus-plus

## Resumen

Tendo++ es un modelo de lenguaje compacto y trilingüe (kazajo, ruso e inglés) desarrollado por cortex-ai-nova, entrenado por ajuste fino con LoRA sobre Qwen/Qwen3.5-2B. Su objetivo declarado es dar al kazajo una presencia mayor en la mezcla de entrenamiento (en torno al 35 %) que la habitual en modelos pequenos, manteniendo utilidad práctica en ruso e inglés y capacidad de ejecución en hardware modesto.

El modelo se publica en Hugging Face con licencia Apache 2.0, pesos en safetensors y una tarjeta de modelo que declara un pipeline de tipo image-text-to-text heredado de la configuración base, aunque las capacidades descritas por el autor se centran en generación de texto, traducción, resumen, matemáticas escolares, código sencillo y prototipos de atención al cliente. El repositorio ocupa 4,7 GB y la ficha declara el recuento de parámetros como no verificado.

Es relevante porque aborda una carencia concreta (cobertura del kazajo en modelos pequenos) con un presupuesto de entrenamiento muy contenido: 1.550 pasos de optimización sobre una NVIDIA T4, con 12.834 ejemplos de entrenamiento y 500 de evaluación. La transparencia del autor sobre limitaciones y ausencia de evaluación comparativa con la base es un punto destacable para quien deba decidir su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B; tags de la ficha indican custom_code y librería transformers |
| Parametros totales | El alcance del recuento de parámetros no está verificado en la ficha; no se infieren del tamaño del repo (4,7 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (la ficha no publica versiones cuantizadas; los pesos se distribuyen en safetensors) |
| Idiomas soportados | Kazajo (kk), ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

Tendo++ parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con la variante rsLoRA (r=32, alpha=32), posteriormente fusionada en el modelo base. El entrenamiento final se ejecutó durante 1.550 pasos de optimización (2 épocas × 775 pasos), con 12.834 ejemplos de entrenamiento y 500 de evaluación, empaquetados en 3.098 filas de entrenamiento. Se usó AdamW de 8 bits, tasa de aprendizaje 1e-4 con planificador coseno, weight decay 0,01, NEFTune con valor 5, parada temprana y cálculo de la pérdida únicamente sobre las respuestas del asistente (loss on assistant replies only). El hardware de entrenamiento fue una NVIDIA T4.

La mezcla de datos abarca decenas de conjuntos publicados: recursos específicos de kazajo (AmanMussa/kazakh-instruction-v2, saillab/alpaca-kazakh-cleaned, issai/kazqad, issai/kazparc), multilingües (CohereLabs/aya_dataset, aya_collection_language_split, Helsinki-NLP/opus-100), rusos (IlyaGusev/ru_turbo_saiga, saiga_scored, gazeta), conversacionales e instrucción general (smoltalk, tulu-3-sft-mixture, oasst2, no_robots, dolly-15k, Magpie, FineTome-100k, OpenHermes-2.5, magpie-ultra), matemáticas (gsm8k, OpenMathInstruct-2, NuminaMath-CoT/TIR, MetaMathQA, orca-math, MathInstruct), razonamiento y ciencias (ai2_arc, qasc, logiqa, OpenThoughts3-1.2M), código (Magicoder-OSS-Instruct-75K, OpenCodeInstruct, CodeAlpaca-20k, evol-codealpaca-v1, mbpp), dominios financiero, jurídico, ciberseguridad y sanitario, y conjuntos de resumen, QA y soporte al cliente (xlsum, dialogsum, Bitext, squad, trivia_qa). También se referencia cortex-ai-nova/tendo-bench como conjunto de evaluación. El autor advierte de que parte de los datos es traducción automática o texto generado por otros modelos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en kazajo, ruso e inglés.
- Traducción con el kazajo como idioma de origen o destino.
- Resumen de artículos y diálogos.
- Redacción de cartas, mensajes y felicitaciones.
- Matemáticas y lógica de nivel escolar.
- Programación sencilla, con Python entre los lenguajes mencionados.
- Conocimiento de dominio declarado en financiero, jurídico, médico, ciberseguridad y atención al cliente, derivado de los conjuntos de instrucción incluidos en la mezcla.
- Etiquetas de la ficha que apuntan a capacidades de razonamiento y multilingüismo.
- Pipeline declarado como image-text-to-text: no hay evidencia en la tarjeta de módulo de visión entrenado; el autor solo describe usos de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en kazajo y ruso: el modelo puede gestionar conversaciones de varios turnos y borradores de respuesta; su mezcla de instrucción incluye el conjunto Bitext de soporte, aunque la longitud de contexto no está documentada y conviene fijar un límite conservador en producción.
- Traducción kazajo-ruso-inglés en flujos internos: adecuado para traducción de mensajes, correos y resúmenes operativos donde se prioriza coste y ejecución local frente a calidad de traducción automática dedicada.
- Resumen de artículos, noticias e hilos de soporte: los conjuntos xlsum y dialogsum en el entrenamiento lo orientan a tareas de síntesis; útil para generar borradores que un humano revisa.
- Asistente educativo de matemáticas escolares: con gsm8k, NuminaMath y orca-math en la mezcla, puede resolver problemas de primaria y secundaria y explicar el desarrollo paso a paso, siempre con verificación posterior.
- Prototipado de asistentes de código en Python: genera fragmentos sencillos y explicaciones; apropiado para autocompletado o borradores en entornos de desarrollo locales, no para refactorizaciones complejas.
- Investigación sobre modelos de lenguaje en kazajo: el autor lo plantea explícitamente como base para estudios de cobertura lingüística, comparativas de razas y experimentos de ajuste fino con rsLoRA sobre Qwen3.5-2B.
- Generación de borradores administrativos y comunicaciones: cartas, avisos y felicitaciones en los tres idiomas, con revisión humana por el riesgo de errores gramaticales.
- Ejecución en entornos con GPU modesta o en local: al ser un modelo compacto derivado de una base de 2B, encaja en prototipos y demostraciones fuera de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta de modelo indica explícitamente que Tendo++ todavía no se ha comparado con el modelo base y remite a la sección de evaluación del repositorio; no se aportan cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; no debe inferirse del tamaño del repositorio (4,7 GB), que incluye pesos y artefactos auxiliares.
- GPU recomendadas: no disponible; el único dato de hardware documentado es que el entrenamiento se realizó en una NVIDIA T4.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la ficha declara librería transformers y código personalizado (custom_code), por lo que el despliegue estándar es mediante transformers con confianza remota en el código del repositorio. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tendo++ | Recuento no verificado en la ficha (base Qwen/Qwen3.5-2B) | No disponible | kk, ru, en | Apache 2.0 | Hugging Face, transformers y custom_code |
| Qwen/Qwen3.5-2B (base) | 2B según la denominación del modelo base | No disponible | Multilingüe (sin detalle en la información disponible) | No disponible en la información | Hugging Face |
| Otros modelos pequenos centrados en kazajo | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos comparativos de rendimiento entre Tendo++ y su modelo base; el propio autor indica que esa comparación está pendiente.

## Limitaciones y advertencias

- Puede afirmar hechos falsos con seguridad; el autor lo señala expresamente como limitación.
- Se esperan errores gramaticales en kazajo y mezcla de idiomas con el ruso.
- Parte de los datos de entrenamiento es traducción automática o texto generado por modelos, lo que puede introducir artefactos y sesgos de esas fuentes.
- No debe usarse como base para decisiones médicas, jurídicas o financieras, pese a incluir conjuntos de esos dominios en la mezcla.
- No se realizó ajuste ni evaluación específicos de seguridad.
- No hay comparación publicada con el modelo base, por lo que la ganancia real del ajuste no está cuantificada.
- La longitud de contexto no está documentada; no conviene asumir ventanas largas en producción.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye código personalizado (custom_code), lo que exige revisar y confiar en ese código al cargar el modelo con transformers.
- El pipeline declarado (image-text-to-text) no coincide con las capacidades descritas por el autor; conviene no asumir funcionalidad multimodal de visión sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Tendo-plus-plus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación referenciado: https://huggingface.co/datasets/cortex-ai-nova/tendo-bench
- Conjuntos de datos kazajos citados: https://huggingface.co/datasets/AmanMussa/kazakh-instruction-v2, https://huggingface.co/datasets/saillab/alpaca-kazakh-cleaned, https://huggingface.co/datasets/issai/kazqad, https://huggingface.co/datasets/issai/kazparc
- Conjuntos multilingües citados: https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Conjuntos rusos citados: https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga, https://huggingface.co/datasets/IlyaGusev/gazeta
