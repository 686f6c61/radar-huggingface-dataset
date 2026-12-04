# loom-ai-org/gemma-3-270m-it-loom

## Resumen

Gemma 3 270M IT Loom es una exportación del modelo instructivo Gemma 3 270M IT de Google al formato GGUF propietario del runtime loom.cpp, publicada por el colectivo loom-ai-org. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales de google/gemma-3-270m-it (268.098.435 parámetros, según safetensors), reempaquetados en un único fichero GGUF "autodescriptivo" que incluye las topologías de grafo, el tokenizador y el script controlador necesarios para ejecutarlo con el motor loom. La relevancia es, por tanto, de infraestructura más que de modelado: permite correr un modelo de 270M con una API Python de alto nivel (loom-py-rt) sin depender de llama.cpp, vLLM ni de la pila de Transformers.

El modelo base es un transformer decoder-only de 270M parámetros, en la línea de los modelos pequeños de la familia Gemma 3 de Google, pensado para tareas de generación de texto con instrucciones, despliegue en dispositivos con recursos limitados y prototipado rápido. La model card upstream indica entrenamiento en más de 140 idiomas, aunque no se publica una lista ISO de idiomas etiquetados.

El repositorio tiene 6,5 GB y 339 descargas en el momento de la consulta, con licencia "other" que hereda los términos de la licencia Gemma de Google. Es un artefacto de nicho: útil si ya se trabaja con el ecosistema loom, poco interesante si se busca el modelo en formato estándar (para eso conviene acudir al repo original de Google).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), exportado a GGUF para loom.cpp |
| Parametros totales | 268.098.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo contiene un unico `gemma-3-270m-it.gguf` sin variantes declaradas |
| Idiomas soportados | mas de 140 segun la model card upstream; sin lista ISO publicada |
| Licencia | other (Gemma license, heredada de google/gemma-3-270m-it) |
| Formato de pesos | GGUF autodescriptivo (topologias de grafo, tokenizador y driver embebidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 3 270M IT de Google: un transformer decoder-only de 270M parámetros, ajustado con instrucciones (IT) sobre el modelo base. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación; la model card upstream solo menciona cobertura de más de 140 idiomas.

La innovación de esta publicación no está en el modelo sino en el empaquetado: loom-exporter genera un GGUF que se describe a sí mismo, incorporando las topologías de grafo, el tokenizador (si lo hay) y el script controlador que define los argumentos aceptados por el motor. Esto permite que `model.infer(...)` pase argumentos directamente al driver embebido y que `model.driver_source` imprima ese driver con su documentación de parámetros. Es un enfoque distinto al de llama.cpp, donde el grafo está codificado en el binario del runtime y no en el fichero de pesos.

## Capacidades

- Generación de texto condicionada por instrucciones (instruction-tuned), con API de chat multi-turno mediante `model.chat([...])`.
- Generación en streaming token a token mediante `chat_stream`.
- Control explícito de la regla de decodificación (por ejemplo, `temperature=0.0` para decodificación greedy).
- Acceso de bajo nivel al driver embebido para ajustar parámetros no expuestos por la API de alto nivel.
- Cobertura multilingüe amplia según la model card upstream (más de 140 idiomas), sin lista verificable.
- Tool calling, function calling, agentes, visión, audio y modo thinking: no disponibles en la información proporcionada; el modelo base es text-only y de 270M, por lo que estas capacidades no son esperables.

## Casos de uso

- Prototipado de pipelines de chat con loom: el modelo sirve para validar la API `loom-py-rt` (instalación, carga desde el Hub, streaming) antes de pasar a modelos mayores en el mismo runtime.
- Generación de texto en dispositivos de borde: con 270M parámetros, encaja en entornos con poca memoria donde no se puede desplegar un modelo de varios miles de millones.
- Tareas de clasificación y extracción ligera vía prompting: resúmenes cortos, reescritura de frases, etiquetado de textos breves, aprovechando la naturaleza instruction-tuned del modelo.
- Pruebas de integración continua del motor loom.cpp: al ser un GGUF autodescriptivo, permite verificar que el driver embebido y el parser de grafos funcionan correctamente en cada release.
- Experimentación con decodificación controlada: útil para comparar reglas de sampling (greedy frente a temperatura) en un modelo pequeño y rápido, con bajo coste computacional.
- Generación de respuestas en asistentes embebidos con presupuesto de latencia estricto: el tamaño reducido permite respuestas en milisegundos en CPU, adecuado para autocompletado o sugerencias en línea.
- Evaluación de cobertura multilingüe: al estar entrenado en más de 140 idiomas, sirve para sondear calidad en lenguas de bajos recursos antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 268M parámetros en FP16 ocupan unos 0,54 GB de pesos; en cuantizaciones de 8 bits, aproximadamente 0,27 GB. El repo solo incluye un GGUF sin variantes declaradas, por lo que el tamaño exacto del fichero debe comprobarse al descargarlo.
- GPU recomendadas: no disponibles en la documentación del export. Por tamaño, cualquier GPU con al menos 2 GB de VRAM libre debería poder alojarlo en FP16, incluidas GTX 1650, RTX 3050 y superiores; A100 y H100 no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más; también en CPU.
- Opciones de despliegue: el runtime previsto es loom-py-rt (PyPI) sobre loom.cpp. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada; al ser un GGUF con grafo embebido, no es directamente compatible con llama.cpp sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-270m-it-loom | 268M | no disponible | Gemma license (other) | GGUF para loom.cpp | Hugging Face, 339 descargas |
| google/gemma-3-270m-it | 270M | no disponible en esta ficha | Gemma license | safetensors, Transformers | Hugging Face (repo oficial) |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF, Transformers | Hugging Face |

La comparación con SmolLM2-360M-Instruct se ofrece solo como referencia de categoría (modelos instructivos por debajo de 500M); no se dispone de benchmarks comparativos en la información proporcionada. La diferencia clave frente al repo original de Google es el formato y el runtime, no los pesos.

## Limitaciones y advertencias

- Alucinación: con 270M parámetros, la tasa de errores factuales es alta; no es adecuado para tareas que exijan precisión factual sin verificación externa.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada; los sesgos del modelo base de Google se heredan sin cambios.
- Contexto e idioma: la longitud de contexto no está disponible en esta ficha; la cobertura de más de 140 idiomas procede de la model card upstream y no se ha verificado por idioma.
- Licencia: se hereda la Gemma license, que impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de desplegar en producción.
- Dependencia de runtime: el GGUF está diseñado para loom.cpp y no es portable a otros motores sin conversión; el ecosistema loom es joven y con pocos usuarios (339 descargas, 0 likes).
- Madurez del export: el repositorio tiene 6,5 GB para un modelo de 268M parámetros, lo que sugiere posibles artefactos adicionales o versiones; conviene inspeccionar el contenido antes de asumir el tamaño efectivo.
- Sin garantías de soporte: no hay issues, discusiones ni documentación de mantenimiento más allá de los repos de loom-ai-org.

## Enlaces

- Hugging Face: https://huggingface.co/loom-ai-org/gemma-3-270m-it-loom
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Licencia Gemma: https://ai.google.dev/gemma/terms

Nota: los resultados de búsqueda web devueltos corresponden a Loom (herramienta de grabación de pantalla) y a la marca de ropa Loom, sin relación con loom-ai-org; se han descartado por no ser pertinentes.
