# mradermacher/Carangas-2B-i1-GGUF

## Resumen
Carangas-2B-i1-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher sobre el modelo base Carangueijo-Labs/Carangas-2B, un modelo de lenguaje de 2B de parametros orientado a portugués (especialmente portugués de Brasil) e inglés. El modelo original incluye en sus etiquetas "weight-space-programming" y "distillation", y este repositorio ofrece variantes cuantizadas con imatrix para facilitar su ejecución en hardware modesto mediante llama.cpp y derivados.

El interés de esta ficha reside en que reúne todo el catálogo de cuantizaciones i1 (imatrix) desde IQ1_S hasta Q6_K, lo que permite desplegar un modelo de 1.881.825.088 parámetros en GPUs de consumo o incluso en CPU con requisitos de memoria entre 0.9 GB y 1.7 GB por fichero. Se trata de un modelo conversacional con licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la información disponible) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | pt, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix.gguf para generar cuantizaciones propias) |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura más allá de lo indicado en las etiquetas del repositorio: el modelo base Carangas-2B de Carangueijo-Labs se asocia a "weight-space-programming" y "distillation", lo que sugiere un entrenamiento basado en destilación y posiblemente en programación en el espacio de pesos. El número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

Este repositorio en concreto no entrena el modelo, sino que publica cuantizaciones GGUF con imatrix ("weighted/imatrix quants") generadas con herramientas compatibles con llama.cpp. Incluye un fichero imatrix.gguf de 0.1 GB para que terceros puedan crear sus propias cuantizaciones.

## Capacidades
- Generación de texto conversacional en portugués (incluido pt-BR) e inglés.
- Etiquetado como "conversational" en los metadatos del Hub.
- Capacidad multilingüe limitada a portugués e inglés.
- Soporte de tool calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información.
- Capacidades de visión, audio o modo "thinking": no disponibles en la información.
- Ejecución en entornos GGUF compatibles con llama.cpp, Ollama y similares.

## Casos de uso
- Asistentes conversacionales en portugués de Brasil: el modelo puede desplegarse con una cuantización Q4_K_M (1.4 GB) en una GPU de consumo o CPU para chatbots de atención en pt-BR.
- Prototipado rápido en local: gracias a las cuantizaciones IQ2/IQ3 de ~0.9-1.2 GB, se puede probar el modelo en portátiles sin GPU dedicada.
- Investigación sobre cuantización i1/imatrix: el repositorio ofrece un abanico amplio de cuantizaciones para comparar calidad y tamaño, útil para estudios de compresión de modelos.
- Despliegue en dispositivos de borde: variantes Q4_K_S o IQ4_XS (1.3 GB) permiten inferencia en Raspberry Pi o mini-PCs con RAM limitada.
- Generación de texto en inglés y portugués en pipelines offline: el formato GGUF se integra con llama.cpp en flujos sin conexión.
- Creación de cuantizaciones personalizadas: el fichero imatrix.gguf permite a desarrolladores producir sus propias variantes ajustadas a su hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~0.9 GB (IQ1_S/IQ1_M) y ~1.7 GB (Q6_K) solo para los pesos; añadir overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para Q4_K_M/Q5_K_M con contexto amplio.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación de GGUF), servidores compatibles con GGUF; el repositorio incluye la etiqueta "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Carangas-2B-i1-GGUF (este) | 1.88B | no disponible | Apache-2.0 | GGUF i1 en HF |
| Carangas-2B-GGUF (static quants) | 1.88B | no disponible | Apache-2.0 | GGUF static en HF |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información; al estar orientado a portugués de Brasil puede tener sesgos culturales y léxicos específicos de esa variante.
- Riesgo de alucinación: inherente a modelos de 2B; se recomienda validación en producción.
- Limitaciones de contexto o idioma: solo pt y en; el contexto máximo no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos correspondientes.
- Caveats de producción: las cuantizaciones IQ1/IQ2 tienen calidad muy reducida según las notas del propio autor; para producción se recomienda Q4_K_M o superior. El tamaño del repo (26.1 GB) refleja el conjunto completo de variantes, no un único fichero.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-2B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Carangas-2B-GGUF
- Página de descargas: https://hf.tst.eu/model#Carangas-2B-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
