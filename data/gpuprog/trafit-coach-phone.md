# gpuprog/trafit-coach-phone

## Resumen

Trafit Coach es un modelo conversacional de 752.393.024 parámetros (aproximadamente 750 M) publicado por el usuario gpuprog en Hugging Face el 31 de diciembre de 2026, bajo la licencia propietaria `trafit-proprietary` de AwareYou LTD. Se distribuye en formato GGUF con cuantización mediante imatrix, lo que indica que está optimizado para inferencia en local con llama.cpp y variantes compatibles con el ecosistema GGUF.

El modelo está etiquetado como conversacional y compatible con endpoints, y su nombre sugiere un uso de coaching de fitness o entrenamiento personal, aunque la model card no documenta ni las tareas soportadas ni los datos de entrenamiento. El repositorio ocupa 0,6 GB, un tamaño consistente con un modelo de unos 750 M de parámetros cuantizado a baja precisión.

Su relevancia actual es limitada y se concentra en un nicho muy concreto: un asistente de conversación ligero, desplegable en hardware de consumo, con licencia propietaria y sin documentación técnica pública. No hay información publicada sobre arquitectura, idiomas, benchmarks ni contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | trafit-proprietary (propietaria, AwareYou LTD) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card ni en los metadatos del Hub. El único dato estructural disponible es el número de parámetros, 752.393.024, que situaría al modelo en la franja de los 750 M, típica de modelos de conversación ligeros.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La presencia de la etiqueta `imatrix` indica que se ha empleado una matriz de importancia para calibrar la cuantización GGUF, una técnica habitual en llama.cpp para reducir la pérdida de calidad en cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Compatibilidad con endpoints, según la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional de fitness en dispositivo local: por su tamaño de 750 M y su formato GGUF, el modelo puede ejecutarse en un portátil o en un móvil de gama alta y gestionar diálogos de coaching básico sin conexión a la nube.
- Integración en una app de entrenamiento personal: al ser compatible con endpoints, puede servirse detrás de una API HTTP y responder a consultas de usuarios sobre rutinas o hábitos dentro de una aplicación propietaria de AwareYou.
- Prototipado de chatbots de nicho: el tamaño reducido permite iterar rápidamente en un entorno de desarrollo con llama.cpp y validar flujos conversacionales antes de invertir en modelos mayores.
- Inferencia en CPU: el formato GGUF con imatrix está pensado para ejecutarse en CPU con llama.cpp, lo que lo hace adecuado para entornos sin GPU como servidores pequeños o dispositivos embebidos.
- Despliegue en el borde con Ollama o llama.cpp: el modelo puede empaquetarse como servicio local en un equipo de escritorio para asistentes personales con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: la etiqueta imatrix permite estudiar el impacto de distintas cuantizaciones GGUF sobre la calidad conversacional en un modelo de 750 M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 752.393.024 parámetros, una cuantización de 4 bits ocuparía aproximadamente 0,4 GB de pesos; a 8 bits, unos 0,8 GB; en fp16, unos 1,5 GB. Estas cifras son estimaciones a partir del número de parámetros y no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 2 GB de VRAM podría alojar el modelo en cuantizaciones bajas.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, llama-cpp-python, servidores GGUF). La etiqueta `endpoints_compatible` sugiere soporte de API compatible con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa fiable con modelos de la misma categoría. El modelo comparte franja de tamaño con modelos conversacionales de ~0,5-1 B parámetros, pero no se dispone de benchmarks ni de especificaciones de arquitectura que permitan compararlos.

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Trafit Coach | 752.393.024 | no disponible | trafit-proprietary | GGUF | no disponible |
| Alternativas de ~750 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento, idiomas ni contexto, lo que impide evaluar su calidad con rigor.
- Riesgo de alucinación: no evaluado; al no haber benchmarks públicos, no se puede estimar su fiabilidad.
- Idiomas soportados: no disponibles; no se puede asumir soporte multilingüe.
- Licencia propietaria `trafit-proprietary` de AwareYou LTD: el uso comercial, la redistribución y la modificación están sujetos al archivo LICENSE del repositorio, que no se ha detallado en la información disponible.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.
- El nombre sugiere un dominio de fitness, pero no hay evidencia documentada de que el modelo esté especializado en esa tarea.
- No se especifican los niveles de cuantización GGUF incluidos, por lo que el usuario debe inspeccionar los archivos del repositorio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpuprog/trafit-coach-phone
- Licencia: https://huggingface.co/gpuprog/trafit-coach-phone/blob/main/LICENSE
