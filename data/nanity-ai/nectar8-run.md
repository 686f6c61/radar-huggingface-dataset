# nanity-ai/nectar8-run

## Resumen

nectar8-run es un modelo de lenguaje distribuido por el usuario nanity-ai bajo el identificador `nanity-ai/nectar8-run`, publicado como pre-release en Hugging Face con acceso restringido (gated). El repositorio contiene pesos en formato GGUF y declara 1.432.121.344 parámetros totales según los metadatos de safetensors, lo que lo sitúa en la franja de modelos de aproximadamente 1,4 mil millones de parámetros, un tamaño manejable para inferencia en hardware de consumo.

La información pública disponible es muy limitada: no se especifican arquitectura, contexto, idiomas, pipeline ni detalles de entrenamiento en los metadatos del repositorio. La licencia es una licencia propia denominada `nanity-prerelease-license`, que no es una licencia estándar de código abierto, y el acceso requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.

Su relevancia actual es limitada y condicionada: al tratarse de una pre-release con cero descargas y cero likes, sin documentación técnica publicada ni benchmarks, debe considerarse un artefacto en evaluación y no una opción consolidada para producción. Cualquier evaluación seria requiere primero obtener acceso al repositorio y revisar la model card completa, que no está incluida en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.432.121.344 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene GGUF; no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | nanity-prerelease-license (licencia propia, acceso gated) |
| Formato de pesos | GGUF (también se referencian metadatos de safetensors) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. El tag `gguf` indica que los pesos distribuidos están pensados para motores de inferencia compatibles con GGUF, como llama.cpp u Ollama, pero no confirma la arquitectura subyacente (transformer denso, MoE, híbrido u otra). Tampoco se especifica si emplea atención estándar, atención lineal u otras variantes.

Respecto al entrenamiento, no hay datos sobre número de tokens, composición del dataset, fases de alineación (RLHF, DPO, SFT) ni innovaciones técnicas. El tamaño del repositorio, 200,5 GB, es desproporcionadamente grande para un modelo de 1,4 mil millones de parámetros en cuantizaciones habituales, lo que sugiere que el repo puede contener múltiples variantes de cuantización, pesos en precisión completa o artefactos adicionales no documentados. Esta observación debe tratarse como inferencia a partir de los metadatos, no como dato confirmado.

## Capacidades

- Generación de texto: capacidad esperable por el tipo de artefacto, pero no documentada ni verificada.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de Hugging Face, pero no detalla qué API o plantilla de chat utiliza.

## Casos de uso

Dado que no hay documentación funcional publicada, los siguientes casos son escenarios plausibles para un modelo de ~1,4 mil millones de parámetros en formato GGUF, no aplicaciones verificadas para este modelo concreto:

- Inferencia local en portátil o estación de trabajo: un modelo de 1,4 mil millones de parámetros en GGUF puede ejecutarse en CPU o en GPU de consumo con cuantización de 4 u 8 bits, lo que lo hace adecuado para prototipos offline sin conexión.
- Clasificación y extracción de información: tareas de etiquetado de texto, extracción de entidades o resumen corto donde la latencia importa más que la profundidad de razonamiento.
- Generación de texto asistida en herramientas de escritorio: autocompletado, reescritura o borradores integrados en aplicaciones locales mediante llama.cpp u Ollama.
- Filtrado y enrutamiento previo: usar el modelo como primera etapa para decidir si una consulta requiere un modelo mayor, reduciendo coste en pipelines en cascada.
- Experimentación académica: evaluación de la licencia y del comportamiento de un artefacto pre-release antes de comprometerse con él en investigación.
- Pruebas de integración con endpoints compatibles: validar pipelines de despliegue (por ejemplo, servidores compatibles con la API de OpenAI) antes de sustituir el modelo por uno documentado.

En todos los casos, la idoneidad real depende de validar primero la model card y el comportamiento del modelo tras obtener acceso, algo que no puede confirmarse con la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 1,43 mil millones de parámetros, en FP16 se requieren aproximadamente 2,9 GB solo para pesos; en cuantización de 8 bits, unos 1,5 GB; en 4 bits, alrededor de 0,8-1 GB, más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM debería bastar para cuantizaciones de 4-8 bits; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para FP16, una RTX 4090 o A100 no son necesarias por tamaño, pero pueden acelerar el throughput.
- GPU de consumo: sí, cabe en la mayoría de GPU de consumo modernas e incluso en iGPU con suficiente memoria compartida, aunque con menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` apunta a despliegue vía endpoints de Hugging Face. vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles; dependen de la cuantización, el hardware y la longitud de contexto, que no se ha publicado.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque se desconocen arquitectura, contexto, licencia efectiva y rendimiento del modelo. A modo orientativo por tamaño, se sitúa en la franja de modelos de ~1,4 mil millones de parámetros como Qwen2.5-1.5B, Llama 3.2-1B o SmolLM2-1.7B, pero no hay datos que permitan comparar parámetros efectivos, contexto, benchmarks ni licencia con rigor.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nectar8-run | 1,43 B | no disponible | nanity-prerelease-license | gated |
| Qwen2.5-1.5B | 1,5 B | 32k (según model card pública) | Apache 2.0 | abierta |
| Llama 3.2-1B | 1,2 B | 128k (según model card pública) | Llama 3.2 Community License | abierta con condiciones |
| SmolLM2-1.7B | 1,7 B | 8k (según model card pública) | Apache 2.0 | abierta |

Los datos de los modelos comparativos provienen de sus model cards públicas y deben verificarse en la fuente original; no se han contrastado con benchmarks ejecutados para esta ficha.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con arquitectura, contexto, datos de entrenamiento ni evaluación, lo que impide una evaluación rigurosa.
- Licencia no estándar: `nanity-prerelease-license` no es una licencia de código abierto reconocida; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones, lo que añade una dependencia del proveedor para obtener los pesos.
- Estado pre-release: el tag `pre-release` indica que el artefacto puede cambiar, retirarse o contener errores no corregidos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas de fidelidad, no puede asumirse un comportamiento fiable en producción.
- Idiomas y sesgos: no declarados; no hay información sobre cobertura lingüística ni sesgos conocidos.
- Tamaño del repositorio anómalo: 200,5 GB para 1,4 mil millones de parámetros merece verificación antes de descargar, por posible contenido redundante o no documentado.
- Sin señales de adopción: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanity-ai/nectar8-run
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
