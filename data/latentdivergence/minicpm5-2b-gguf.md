# latentdivergence/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF, publicado por el usuario latentdivergence, es una réplica sin modificaciones del archivo cuantizado Q4_K_M del modelo MiniCPM5-2B de OpenBMB. El modelo base es un transformer de 2.000 millones de parámetros orientado a generación de texto y despliegue en dispositivo (on-device), distribuido bajo licencia Apache-2.0. La función de este repositorio concreto no es aportar mejoras técnicas, sino ofrecer una URL estable para que una aplicación pueda descargar un único archivo con integridad verificable (SHA-256 publicado).

El archivo Q4_K_M ocupa 1.561.318.368 bytes (aproximadamente 1,45 GiB), lo que lo hace apto para equipos con poca memoria o para escenarios de inferencia local en CPU y GPU de gama media. La relevancia de esta ficha radica en el empaquetado reproducible: el autor documenta la revisión exacta del modelo fuente, el tamaño y el hash del archivo, lo que facilita la trazabilidad en pipelines de despliegue.

Este repositorio no está mantenido ni respaldado por OpenBMB; todo el mérito del modelo y de la cuantización corresponde a dicho laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (detalle interno no disponible en la información proporcionada) |
| Parametros totales | 2.000 millones (2B, según nomenclatura del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-2B, es un transformer denso de 2.000 millones de parámetros orientado a generación de texto en escenarios on-device. La información disponible no detalla el número de tokens de entrenamiento, la composición del conjunto de datos ni si se utilizó RLHF o DPO. El archivo distrib uido en este repositorio es una cuantización Q4_K_M generada por OpenBMB, sin cambios posteriores por parte de latentdivergence.

La cuantización Q4_K_M es un esquema de 4 bits con cuantización mixta (algunas tensores en precisión superior), que reduce el tamaño del modelo en torno al orden de 4 veces frente a FP16 manteniendo una degradación de calidad moderada. El repositorio fija la revisión `8ad02b786ab81e33d465e1c80562640c55ab2877` del archivo original como referencia reproducible.

## Capacidades

- Generación de texto en modo autoregresivo.
- Aplicable a tareas generales de comprensión y redacción (conocimiento detallado de benchmarks no disponible).
- Despliegue en formato GGUF compatible con llama.cpp y Ollama.
- No se documentan soporte de tool calling, agentes, visión ni modo de razonamiento extendido en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en portátiles: el archivo de 1,45 GiB puede cargarse en equipos con 8 GB de RAM mediante llama.cpp u Ollama para tareas de resumen y redacción aisladas.
- Integración en aplicaciones móviles o de escritorio: al publicarse un archivo fijo con SHA-256, una app puede embeder una URL determinista y verificar la integridad de la descarga antes de ejecutar el modelo.
- Prototipado de asistentes conversacionales offline: adecuado para pruebas de concepto sin GPU dedicada ni conexión a la nube.
- Generación de borradores en un entorno de confidencialidad: al ejecutarse localmente, el contenido no sale del dispositivo.
- Pipelines de CI/CD con verificación de artefactos: la revisión y el hash publicados permiten fijar una versión concreta en scripts de descarga reproducible.
- Evaluación comparativa de cuantizaciones: útil como referencia base para medir la pérdida de calidad de Q4_K_M frente a otros formatos del mismo modelo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5 GB adicionales a la sobrecarga del runtime para cargar el archivo Q4_K_M; el total cómodo se sitúa en 2-3 GB para inferencia con contexto moderado.
- GPU recomendadas: tarjetas integradas o dedicadas con 4 GB o más de VRAM; funciona también en CPU con llama.cpp.
- Cabe en GPU de consumo: sí (RTX 3050, RTX 4060, RTX 3060, entre otras), y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime que cargue GGUF; llamando directamente al archivo via API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B (Q4_K_M, este repo) | 2B | No disponible | Apache-2.0 | Hugging Face, GGUF |
| openbmb/MiniCPM5-2B (base, sin cuantizar) | 2B | No disponible | Apache-2.0 | Hugging Face |
| Modelos Qwen2.5 de 1.5B-3B | 1,5B-3B | 32K (según versiones publicadas) | Apache-2.0 | Hugging Face |
| Llama 3.2 1B/3B | 1B-3B | 128K (según versión) | Llama 3.2 Community License | Hugging Face |

Nota: los datos de contexto y disponibles de los modelos comparativos varían según la versión y no se han verificado contra la información proporcionada; tómense como referencia orientativa.

## Limitaciones y advertencias

- Repositorio no oficial: no está mantenido ni respaldado por OpenBMB; la responsabilidad de la integridad del archivo recae en el autor del espejo.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar afirmaciones incorrectas; el propio autor advierte de no usarlo para decisiones médicas, legales o de seguridad.
- La cuantización Q4_K_M introduce degradación de calidad frente al modelo en precisión completa; no se han publicado evaluaciones comparativas.
- Idioma y contexto: no se documentan los idiomas soportados ni la longitud de ventana, lo que limita la planificación de despliegues multilingües o con contexto largo.
- Licencia Apache-2.0: permisiva y apta para uso comercial, con atribución al modelo base y cumplimiento de los términos de la licencia.
- Uso en producción: al no haber benchmarks ni métricas de rendimiento publicadas, se recomienda validar el modelo con un conjunto propio antes de integrarlo en sistemas críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/latentdivergence/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- GGUF original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
