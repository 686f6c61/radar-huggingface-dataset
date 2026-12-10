# Harsha001/Ergo-pruned-StrixSpark-v1

## Resumen

Ergo-pruned-StrixSpark-v1 es una versión podada y cuantizada del modelo Ergo de Amazon, un mixture-of-experts (MoE) de 1,1 billones de parámetros (626 GB en MXFP4). El autor, Harsha001, ha reducido el modelo a 106 GB para que quepa en una sola máquina con 128 GB de memoria unificada, como un AMD Strix Halo o un NVIDIA DGX Spark. Se trata de una versión de prueba temprana (V1) publicada para que la comunidad valide su funcionamiento en hardware de consumo de gama alta.

La poda mantiene 100 de los 256 expertos enrutados por capa (frente a los 168-192 que conservan otras podas de Ergo, que requieren 200 GB o más), mantiene el enrutamiento top-8, el experto compartido, la atención y el tokenizador sin cambios, y cuantiza los expertos conservados a aproximadamente 1,56 bits por peso. El resultado son dos ficheros GGUF de 106 GB: uno con formato propietario ROCmIQ1_S para AMD y otro con IQ1_S estándar para el resto de plataformas.

Es relevante porque demuestra que es posible ejecutar un modelo de escala trillonaria en hardware de escritorio profesional con memoria unificada, a costa de una pérdida severa de conocimiento general. El modelo está pensado específicamente para código y uso de herramientas, no para consultas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, top-8 routing con experto compartido |
| Parametros totales | 445.843.999.188 (modelo podado); el modelo base Ergo tiene 1,1 billones |
| Parametros activos | no disponible (top-8 sobre 100 expertos conservados por capa) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | Expertos en IQ1_S o ROCmIQ1_S (~1,56 bits/peso); atención y experto compartido en Q8_0; embeddings y salida en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (incluye Acceptable Use Policy) |
| Formato de pesos | GGUF (3 partes por variante) |

## Arquitectura y entrenamiento

El modelo base Ergo de Amazon es un transformer MoE de 1,1 billones de parámetros con 256 expertos enrutados por capa, enrutamiento top-8 y un experto compartido. Esta versión podada conserva 100 expertos por capa, seleccionados por su contribución acumulada (llamadas y tamaño de salida ponderado por la compuerta) sobre datos de código, tool-calling y agentes. Según la model card, seleccionar por número de llamadas en lugar de por contribución acumulada resultó ligeramente peor (KL 0,136 frente a 0,130 antes de cuantizar).

El proceso de construcción fue: conversión del checkpoint MXFP4 a GGUF, recolección de estadísticas de expertos sobre datos de código y agentes, poda a los 100 expertos con mayor contribución por capa, y cuantización con una importance matrix derivada de los mismos datos. No se realizó fine-tuning ni entrenamiento de seguridad tras la poda. La atención y el experto compartido se mantienen en Q8_0, y los embeddings y la capa de salida en Q6_K, para preservar la calidad en los componentes no podados.

## Capacidades

- Generación de texto conversacional y código, con especial énfasis en tareas de programación y tool-calling según el sesgo de los datos usados para la poda.
- Soporte de tool calling y function calling, reforzado por la selección de expertos orientada a datos de agentes.
- Razonamiento multi-paso y uso en agentes, aunque con degradación esperada frente al modelo completo.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.
- Conocimiento factual general severamente degradado (ver limitaciones).

## Casos de uso

- Asistente de código en local: el modelo mantiene un 89,6% de coincidencia en el token top y un KL de 0,20 en datos de código, por lo que es adecuado para autocompletado y generación de funciones en un equipo con 128 GB de memoria unificada, sin depender de la nube.
- Agentes de tool-calling en producción interna: la poda se optimizó sobre datos de tool-calling, de modo que puede gestionar cadenas de llamadas a funciones en pipelines de automatización donde la privacidad impide usar APIs externas.
- Entorno de desarrollo con DGX Spark: el fichero IQ1_S estándar funciona con llama.cpp stock (soporte Ergo fusionado el 2 de diciembre de 2026), lo que permite desplegar el modelo en un DGX Spark para tareas de generación de código y revisión de parches.
- Estación de trabajo AMD Strix Halo: el fichero ROCmIQ1_S_ROCMIQ, junto con la rama `ergo` de ROCmFPX, permite ejecutar el modelo en un equipo de escritorio con GPU integrada y memoria unificada, útil para prototipado de agentes sin servidor dedicado.
- Refactorización y análisis de código a gran escala: con 106 GB de pesos y contexto configurable (el ejemplo usa 16.384 tokens), puede procesar ficheros y módulos grandes en una sola pasada para tareas de revisión y transformación.
- Evaluación e investigación de poda de MoE: el repositorio sirve como referencia reproducible para estudiar el impacto de la poda de expertos y la cuantización extrema en modelos de escala trillonaria, con métricas KL y PPL publicadas.
- Generación de código en CI/CD: integrable mediante llama-server con `--jinja` para tareas de generación de tests o parches en pipelines internos, siempre que no se requiera precisión factual.

## Benchmarks y rendimiento

Métricas publicadas en la model card frente al modelo completo sin podar, sobre el mismo texto:

| Modelo | KL en código / tool-use | Mismo token top (código / tool use) | PPL en texto general (Wikipedia) |
|---|---:|---:|---:|
| Modelo completo | 0 | 100% | 2,06 |
| Ergo-E100-IQ1_S_ROCMIQ | 0,203 | 89,6% | 17,6 |
| Ergo-E100-IQ1_S | 0,200 | 89,6% | 15,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 106 GB de pesos más overhead de contexto y KV cache; se recomienda un mínimo de 128 GB de memoria unificada.
- AMD Strix Halo: requiere elevar el límite de memoria GPU por encima de los 96 GB por defecto (por ejemplo, `amdgpu.gttsize` / `ttm.pages_limit` en Linux); usar la rama `ergo` de ROCmFPX con ROCm o Vulkan.
- NVIDIA DGX Spark: usar el fichero IQ1_S estándar con llama.cpp stock con soporte Ergo.
- Apple Silicon y otras plataformas con 128 GB de memoria unificada: fichero IQ1_S estándar con llama.cpp stock.
- GPU consumer convencionales (RTX 4090, 24 GB): no cabe; el modelo requiere memoria unificada de 128 GB o agregación de varias GPU de gran capacidad.
- Despliegue: llama.cpp / llama-server con `-ngl 99 -fa on --jinja`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-pruned-StrixSpark-v1 (este) | 445,8 mil millones (100 expertos/capa) | no disponible | KL 0,20 en código; PPL 15,9-17,6 en texto general | Amazon Ergo Open-Weights | GGUF, 106 GB |
| Otras podas de Ergo (168-192 expertos) | no disponible | no disponible | mejor que esta poda según la model card | Amazon Ergo Open-Weights | requieren 200 GB o más |
| Amazon-FMR/Ergo (completo) | 1,1 billones | no disponible | referencia (KL 0, PPL 2,06) | Amazon Ergo Open-Weights | MXFP4, 626 GB |

No se dispone de datos de benchmarks estándar para comparar con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Versión de prueba temprana (V1): el propio autor advierte de que la calidad será mala en algunos casos; está pensada para validación comunitaria, no para producción crítica.
- Conocimiento general gravemente degradado: la perplejidad en Wikipedia pasa de 2,06 a 15,9-17,6, y el modelo falla en pruebas factuales simples (el ejemplo de la model card responde "Berlín, Hamburgo y Londres" como las tres ciudades más grandes de Alemania).
- Sin fine-tuning ni entrenamiento de seguridad tras la poda: no hay garantías de alineación ni de filtros de seguridad más allá de la Acceptable Use Policy de la licencia.
- Sesgos: no documentados en la información disponible, pero heredados del modelo base y del dataset de poda (sesgado a código y agentes).
- Riesgo de alucinación elevado en consultas factuales; usar exclusivamente para código y tool-calling.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse de forma desigual.
- Licencia Amazon Ergo Open-Weights con Acceptable Use Policy: revisar `LICENSE.md` antes de cualquier uso comercial; este repositorio no es una release oficial de Amazon.
- Requiere hardware específico (128 GB de memoria unificada) y, en Strix Halo, ajustes del kernel para elevar el límite de memoria GPU.
- El fichero ROCmIQ1_S_ROCMIQ depende de una rama no estándar de ROCmFPX (`ergo`), lo que añade riesgo de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- ROCmFPX (rama `ergo`): https://github.com/HarshaVardhan3002/ROCmFPX
