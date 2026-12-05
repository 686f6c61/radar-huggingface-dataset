# mwebazarick/BULaMU-3-42M-Story

## Resumen

BULaMU-3-42M-Story es la variante afinada para generación de cuentos ("story-telling") del tercer modelo de la familia BULaMU, desarrollada por mwebazarick. Se trata de un modelo de lenguaje de tipo transformer, con arquitectura derivada de llama2.c, entrenado desde cero sobre 10.000 millones de tokens que combinan texto en inglés y en seis lenguas de África Oriental (suajili, luganda, luo, amárico, somalí y kinyarwanda), que suponen cerca del 90 % del corpus. Con solo 42 millones de parámetros, su interés radica en la cobertura de lenguas de bajos recursos, un ámbito habitualmente desatendido por los modelos comerciales.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales. La model card no detalla la longitud de contexto, los tipos de cuantización ni los idiomas exactos soportados en inferencia, más allá de la mención al corpus de entrenamiento.

Su relevancia actual reside en la combinación de un tamaño muy reducido (apto para despliegue en CPU y dispositivos con recursos limitados) con una orientación específica a la generación creativa en lenguas africanas, un nicho con escasa oferta de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de llama2.c) |
| Parametros totales | 42.082.816 (42M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Entrenado en inglés y seis lenguas de África Oriental: suajili, luganda, luo, amárico, somalí y kinyarwanda (idiomas de inferencia no detallados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en scripts modificados del repositorio llama2.c de Andrej Karpathy, un proyecto de referencia para implementaciones minimalistas de LLaMA en C. Con 42 millones de parámetros, se sitúa en la categoría de modelos diminutos ("tiny language models"), diseñados para inferencia eficiente en hardware modesto.

El entrenamiento se realizó desde cero sobre 10.000 millones de tokens, con una composición en la que las lenguas de África Oriental representan aproximadamente el 90 % del corpus y el inglés el resto. La model card no especifica si se aplicaron técnicas de alineación como RLHF o DPO, ni detalla la composición exacta del dataset más allá de la distribución lingüística. Esta variante concreta ha sido afinada para la tarea de generación de cuentos a partir del modelo base BULaMU v3.

## Capacidades

- Generación de texto creativo, específicamente narración de cuentos e historias.
- Generación multilingüe en inglés y seis lenguas de África Oriental (suajili, luganda, luo, amárico, somalí y kinyarwanda).
- Soporte de instrucciones mediante plantilla de prompt con secciones `### Instruction`, `### Target Language` y `### Response`.
- Capacidad de generar texto en un idioma distinto al de la instrucción mediante el campo `### Target Language`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de cuentos infantiles en lenguas de África Oriental: el modelo puede producir narraciones en suajili, luganda o amárico a partir de una instrucción en inglés, aprovechando la plantilla de prompt con `### Target Language` para fijar el idioma de salida.
- Preservación y difusión cultural: generación de relatos y material didáctico en lenguas con escasa representación digital, como luo o kinyarwanda, para proyectos de documentación lingüística.
- Aplicaciones educativas offline: por su tamaño de 42M parámetros, puede desplegarse en dispositivos de bajos recursos o sin conexión para ejercicios de lectura y escritura en escuelas.
- Prototipado rápido de narrativa multilingüe: integración en pipelines de generación de contenido donde se requiera texto breve en varios idiomas africanos sin depender de APIs externas.
- Demostraciones interactivas de bajo coste: el modelo sirve para aplicaciones web ligeras (como la demo en Streamlit del autor) que ilustran capacidades de generación en tiempo real en CPU.
- Investigación en modelos de bajos recursos: base para experimentos de ajuste fino, tokenización multilingüe o evaluación comparativa de modelos diminutos en lenguas de África Oriental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (42M parámetros en fp32 ocupan aproximadamente 168 MB); en fp16, unos 84 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo es viable en GPUs integradas y en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos móviles o Raspberry Pi.
- Opciones de despliegue: llama.cpp (compatible con la arquitectura llama2.c), conversión a GGUF, y ejecución directa con el runner de llama2.c. No se documenta soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; por el tamaño del modelo, se espera inferencia en tiempo real en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BULaMU-3-42M-Story | 42M | No disponible | Inglés y 6 lenguas de África Oriental | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Principalmente inglés | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | Principalmente inglés | Apache 2.0 | Hugging Face |
| AfroLM | 40M–1B (varias versiones) | No disponible | 17 lenguas africanas | No disponible | Hugging Face |

La comparativa se limita a parámetros, contexto, idiomas y licencia, ya que no se han publicado benchmarks del modelo que permitan contrastar rendimiento. BULaMU-3-42M-Story destaca por su cobertura de lenguas de África Oriental frente a TinyLlama o SmolLM, orientados al inglés, y comparte nicho con AfroLM, aunque con menor número de lenguas cubiertas y mayor especialización en la tarea de narración.

## Limitaciones y advertencias

- Riesgo elevado de alucinación y de generar texto incoherente en tareas fuera de la generación de cuentos, dado su tamaño de 42M parámetros y su ajuste específico.
- Sesgos potenciales derivados del corpus de entrenamiento, con predominio de lenguas de África Oriental y posible infrarrepresentación de variantes dialectales.
- La model card no especifica la longitud de contexto, lo que limita la planificación de aplicaciones con entradas largas.
- No se documentan evaluaciones de seguridad, filtrado de contenido ni alineación, por lo que no se recomienda su uso en producción sin supervisión.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento ni sobre la calidad del texto generado.
- El soporte de herramientas de inferencia es limitado (llama2.c, llama.cpp); no se documenta compatibilidad con ecosistemas como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mwebazarick/BULaMU-3-42M-Story
- White paper: https://zenodo.org/records/17271688
- Demo interactiva: https://tinyafricanstories.streamlit.app/
- Repositorio llama2.c: https://github.com/karpathy/llama2.c
- Cuenta del autor en X: https://x.com/MwebazaRick
