# Akatukisatuki/Qwen3-4B-abliterated-q4f16_1-MLC

## Resumen

Qwen3-4B-abliterated-q4f16_1-MLC es una conversión al formato MLC-LLM del modelo mlabonne/Qwen3-4B-abliterated, que a su vez deriva del Qwen3-4B de Alibaba. El autor de esta conversión es Akatukisatuki y su propósito es permitir la ejecución del modelo en el navegador mediante WebLLM, o en cualquier entorno compatible con MLC-LLM, usando pesos cuantizados en q4f16_1 (4 bits con activaciones en fp16). El repositorio ocupa 2,3 GB.

La particularidad del modelo base es que ha sido sometido a un proceso de "abliteration", una técnica que elimina o atenúa la dirección de rechazo en el espacio de activaciones del modelo, de modo que el modelo responde a peticiones que el original rechazaría. Esto lo hace relevante para investigación sobre alineamiento y seguridad, así como para aplicaciones donde las restricciones del modelo original resultan limitantes, aunque con implicaciones éticas y de licencia que conviene revisar.

Técnicamente, se trata de un transformer denso de 4 mil millones de parámetros con una ventana de contexto que, según la familia Qwen3, alcanza los 32 768 tokens (dato no confirmado en la información proporcionada para esta conversión concreta). La conversión reutiliza la configuración y el tokenizador de mlc-ai/Qwen3-4B-q4f16_1-MLC y solo sustituye los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4 mil millones (aproximado, segun el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (4 bits de pesos, activaciones fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que se respete la licencia del modelo original) |
| Formato de pesos | MLC-LLM (artefactos compilados para MLC/WebLLM, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 con 4 mil millones de parámetros. La conversión aquí descrita no entrena ni modifica los pesos más allá del proceso de abliteration ya aplicado por mlabonne y de la cuantización a q4f16_1 realizada con MLC-LLM. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

La innovación técnica de esta ficha no está en el entrenamiento, sino en el pipeline de despliegue: MLC-LLM compila el modelo a un formato que puede ejecutarse en WebGPU dentro del navegador (WebLLM) o en GPUs de escritorio y servidor mediante el runtime de MLC. La cuantización q4f16_1 reduce el peso de los pesos a aproximadamente 4 bits por parámetro, lo que explica el tamaño del repositorio (2,3 GB) y facilita su carga en entornos con memoria limitada.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo Qwen3-4B.
- Generación de código y resolución de problemas matemáticos, capacidades típicas de la familia Qwen3.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" (etiquetas think): la familia Qwen3 lo incorpora, pero no se confirma su presencia en esta conversión abliterated.
- Ejecución en navegador mediante WebLLM/WebGPU.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el proceso de abliteration permite estudiar cómo se comporta el modelo cuando se elimina la dirección de rechazo, comparando respuestas con el Qwen3-4B original en experimentos controlados.
- Demos interactivas en navegador: gracias a WebLLM, el modelo puede cargarse en una página web y ejecutarse en la GPU del cliente sin backend, útil para prototipos y demostraciones de bajo coste.
- Procesamiento de texto en local sin conexión: al ejecutarse con MLC-LLM en hardware de consumo, permite tareas de resumen, reescritura o extracción de información sin enviar datos a un servidor.
- Generación de código en entornos aislados: un modelo de 4B cuantizado a 4 bits puede integrarse en editores o asistentes locales donde no se desea depender de APIs externas.
- Experimentación con cuantización y despliegue: sirve como banco de pruebas para evaluar la calidad de q4f16_1 frente a otros formatos en tareas concretas.
- Filtrado y clasificación de contenido sin restricciones de rechazo: en pipelines donde el modelo original se niega a procesar ciertos textos (por ejemplo, análisis de contenido sensible con fines de moderación), la variante abliterated puede resultar más operativa, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB con la cuantización q4f16_1, dado el tamaño del repositorio de 2,3 GB más overhead de runtime y caché KV.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador; en escritorio, tarjetas con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; también en GPUs integradas recientes con WebGPU.
- Opciones de despliegue: MLC-LLM (runtime nativo), WebLLM (navegador), y cualquier frontend compatible con artefactos MLC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akatukisatuki/Qwen3-4B-abliterated-q4f16_1-MLC | 4B | no disponible | MLC (q4f16_1) | no disponible | Hugging Face |
| mlabonne/Qwen3-4B-abliterated | 4B | no disponible | safetensors | no disponible | Hugging Face |
| mlc-ai/Qwen3-4B-q4f16_1-MLC | 4B | no disponible | MLC (q4f16_1) | no disponible | Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce los mecanismos de rechazo del modelo, lo que puede producir respuestas a peticiones dañinas, ilegales o éticamente problemáticas; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantización q4f16_1 puede degradar la calidad respecto a los pesos originales en fp16 o bf16.
- La licencia no está indicada en la información disponible; se remite a la licencia del modelo original, por lo que conviene verificarla antes de cualquier uso comercial.
- El repositorio no tiene descargas ni likes y fue creado recientemente, sin validación comunitaria conocida.
- No se confirman idiomas soportados ni longitud de contexto para esta conversión concreta.
- El formato MLC-LLM limita la portabilidad: no es directamente utilizable con vLLM, llama.cpp u Ollama sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Akatukisatuki/Qwen3-4B-abliterated-q4f16_1-MLC
- Modelo base: https://huggingface.co/mlabonne/Qwen3-4B-abliterated
- Configuración y tokenizador de referencia: https://huggingface.co/mlc-ai/Qwen3-4B-q4f16_1-MLC
