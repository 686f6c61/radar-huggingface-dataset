# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una cuantización en formato GGUF del modelo Raon-1-nano de KRAFTON, publicada por el usuario hletrd. Se trata de una variante "abliterated" y sin censura, es decir, con las capas de rechazo parcialmente eliminadas mediante técnicas de abliteración, pensada para generación de texto conversacional en coreano e inglés. El modelo base declara 3.130.811.440 parámetros (~3,13 mil millones), lo que lo sitúa en la categoría de modelos pequeños desplegables en hardware de consumo.

La relevancia de esta ficha reside en que combina un modelo de ~3B con cuantización GGUF lista para llama.cpp/Ollama y un ajuste que elimina los mecanismos de negativa, algo demandado en investigación y en despliegues privados donde se necesita libertad de generación. El repositorio suma 19.401 descargas y emplea cuantización con imatrix, lo que sugiere un proceso de calibración para preservar calidad en bits bajos.

Es importante señalar que el acceso está restringido (gated): se requiere aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica; derivada de KRAFTON/Raon-1-nano) |
| Parametros totales | 3.130.811.440 (~3,13B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (varios niveles de cuantización en el repo) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo es un fino-ajuste (finetune) de KRAFTON/Raon-1-nano, un transformer de aproximadamente 3,13 mil millones de parámetros. La variante Uncensored se obtiene mediante abliteración, una técnica de edición de pesos que identifica y neutraliza las direcciones de activación asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. No se proporcionan detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se empleó RLHF o DPO en el modelo base.

La cuantización se realizó con imatrix (importance matrix), un método que calibra los pesos según su importancia para reducir la pérdida de calidad en cuantizaciones de baja precisión. El repositorio contiene múltiples ficheros GGUF, lo que permite elegir el equilibrio entre tamaño y fidelidad. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo conversacional (tag "conversational") orientado a diálogo multi-turno.
- Generación sin restricciones de contenido por la abliteración (comportamiento "uncensored").
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Ejecución mediante llama.cpp y herramientas derivadas (Ollama, etc.) gracias al formato GGUF.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir cómo la abliteración afecta a la tasa de rechazo y a la calidad general, comparando respuestas con el modelo base.
- Despliegue local privado en estaciones de trabajo: al ser un GGUF de ~3B, puede ejecutarse en CPU o GPU de consumo con llama.cpp, útil para prototipos sin conexión a la nube.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido editorial donde se requiere libertad expresiva y el operador asume la responsabilidad del contenido.
- Asistentes conversacionales en coreano: el soporte nativo de coreano lo hace adecuado para chatbots de atención en ese idioma, siempre que se añadan capas de moderación propias.
- Evaluación comparativa de cuantizaciones: los distintos ficheros GGUF con imatrix permiten medir el impacto de la precisión en tareas de generación y diálogo.
- Prototipado de pipelines de inferencia: integración en servidores compatibles con la API de OpenAI mediante llama.cpp o vLLM con soporte GGUF, para validar latencia y throughput antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~3,13B, una cuantización Q4_K_M ocupa aproximadamente 2 GB de pesos; Q8_0 alrededor de 3,3 GB; FP16 en torno a 6,3 GB. El tamaño total del repo (17,7 GB) refleja la suma de todas las cuantizaciones, no la de una sola.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para ejecución holgada; A100/H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más usando cuantizaciones Q4; incluso puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (p. ej. llama-cpp-python, text-generation-webui) y vLLM con soporte GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | ~3,13B | no disponible | Apache-2.0 | Gated en HF | GGUF con imatrix, abliterated, ko/en |
| KRAFTON/Raon-1-nano (base) | ~3,13B | no disponible | Apache-2.0 | HF | Modelo original con filtros de seguridad |
| Alternativas de ~3B (p. ej. Llama-3.2-3B, Qwen2.5-3B) | ~3B | 128K (según modelo) | licencias propias | HF | No disponibles en la información proporcionada para comparación directa |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; el operador debe implementar moderación externa en producción.
- Riesgo de alucinación propio de modelos de ~3B, agravado por la ausencia de datos de entrenamiento verificables.
- Soporte limitado a coreano e inglés; otros idiomas pueden degradarse.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la abliteración pueden acarrear responsabilidades legales según la jurisdicción; conviene revisar las condiciones de acceso.
- No se documentan salvaguardas ni evaluaciones de seguridad; el uso en producción debe hacerse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
