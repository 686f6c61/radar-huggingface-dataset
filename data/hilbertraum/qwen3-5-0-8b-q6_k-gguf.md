# HilbertRaum/Qwen3.5-0.8B-Q6_K-GGUF

## Resumen

Qwen3.5-0.8B-Q6_K-GGUF es una cuantización en formato GGUF (tipo Q6_K) del modelo base Qwen/Qwen3.5-0.8B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta copia concreta la publica HilbertRaum, autor de una aplicación de escritorio de código abierto que ejecuta modelos de IA de forma totalmente offline en el ordenador del usuario. HilbertRaum no ha modificado el archivo: lo redistribuye tal cual lo generó Unsloth en su repositorio unsloth/Qwen3.5-0.8B-GGUF, con el objetivo de garantizar que la versión exacta validada por la aplicación siga disponible.

El modelo es un transformer de 752.393.024 parámetros (aproximadamente 0,8 mil millones), pensado para tareas de generación de texto conversacional con el menor coste computacional posible. Su interés práctico radica en que cabe en equipos de gama baja: la propia aplicación indica que necesita unos 8 GB de RAM para funcionar y 16 GB para ir cómodo, y que puede ejecutarse íntegramente en una tarjeta gráfica con solo 3 GB de VRAM.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. Al ser un archivo GGUF, está listo para llama.cpp y herramientas compatibles, y en el benchmark interno de HilbertRaum ocupa el puesto 29 de 29 archivos evaluados, con una puntuación de calidad de 39,4 sobre 100, lo que lo sitúa como el modelo de chat más pequeño y rápido de su catálogo, seleccionable pero nunca elegido de forma automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5; detalles de atención no disponibles en la información proporcionada) |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso de la model card emplea `-c 8192`) |
| Tipos de cuantizacion | Q6_K (este repositorio); el repositorio de origen de Unsloth ofrece otras variantes GGUF |
| Idiomas soportados | No disponible oficialmente; el benchmark interno evalúa alemán e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-0.8B-Q6_K.gguf`, 0,6 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer de la familia Qwen3.5 de Alibaba con 752 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card original de Qwen/Qwen3.5-0.8B, que no se incluye en la información disponible.

La innovación técnica de este repositorio no está en el modelo en sí, sino en el proceso de cuantización: Unsloth generó el archivo GGUF en Q6_K, una cuantización de 6 bits por peso que reduce el tamaño a 0,6 GB manteniendo una fidelidad alta respecto a los pesos originales. La model card menciona el uso de una matriz de importancia (tag `imatrix`), una técnica que pondera los pesos según su relevancia para preservar la calidad durante la cuantización. El archivo es una copia sin modificar, verificable mediante el SHA-256 `8408c5c222111cec253682b49eece2a02ed641ded68490001ec4ee160e71098e`.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a chat.
- Razonamiento básico y respuesta a preguntas, limitado por su tamaño de 0,8B.
- Generación de código y matemáticas a nivel introductorio; no se documentan resultados específicos.
- Compatibilidad con el motor llama.cpp y su modo `--jinja` para plantillas de chat.
- Ejecución totalmente offline en el escritorio mediante la aplicación HilbertRaum.
- Soporte multilingüe no confirmado oficialmente; el benchmark interno lo evalúa en alemán e inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Chat offline en equipos modestos: con solo 8 GB de RAM mínimos y 3 GB de VRAM, el modelo puede ejecutar un asistente conversacional local en portátiles sin GPU dedicada o con gráficas de gama de entrada, sin enviar datos a ningún servidor.
- Clasificación y etiquetado de texto ligero: para tareas de categorización de correos, reseñas o tickets donde la latencia importa más que la profundidad de razonamiento, un modelo de 0,8B en Q6_K ofrece respuestas rápidas con un consumo de memoria mínimo.
- Generación de borradores y resúmenes cortos: adecuado para producir primeros borradores de respuestas, descripciones o resúmenes de párrafos en flujos donde un humano revisa después, gracias a su bajo coste por inferencia.
- Prototipado y pruebas de pipelines: sirve como modelo de referencia para validar integraciones con llama.cpp, plantillas Jinja o aplicaciones de escritorio antes de escalar a modelos mayores, ya que su descarga es de solo 0,6 GB.
- Asistente de escritorio integrado en aplicaciones: la propia app HilbertRaum lo ofrece como opción de chat seleccionable, útil para entornos con requisitos estrictos de privacidad o sin conexión a internet.
- Filtrado y preprocesado en lote: por su reducido tamaño, puede procesar grandes volúmenes de texto en CPU para tareas de limpieza, normalización o detección de intenciones simples antes de pasar los casos complejos a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark interno de HilbertRaum: 29 archivos de modelo evaluados con las mismas siete tareas en alemán e inglés, 5.700 peticiones por modelo, ejecución local con llama.cpp. La puntuación mide calidad de respuesta, no velocidad, y hay una sola ejecución por modelo.

| Metrica | Resultado |
|---|---|
| Calidad global (0 a 100) | 39,4 |
| Calidad en aleman | 36,2 |
| Calidad en ingles | 43,3 |
| Posicion entre 29 archivos | 29 de 29 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM mínima indicada por la aplicación: 8 GB; RAM cómoda: 16 GB.
- VRAM para ejecución completa en GPU: 3 GB (con los ajustes de inicio de la aplicación).
- GPU recomendadas: cualquier tarjeta con al menos 3 GB de VRAM; cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier gráfica dedicada moderna con 3 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3.5-0.8B-Q6_K.gguf --jinja -c 8192`), aplicación HilbertRaum (descarga y verifica el archivo por SHA-256), y otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Q6_K (este) | 752 M | No disponible | Apache 2.0 | GGUF en HF | Calidad 39,4 en benchmark HilbertRaum; puesto 29 de 29 |
| Qwen3.5-0.8B (base, safetensors) | 752 M | No disponible | Apache 2.0 | HF (Qwen) | Pesos originales sin cuantizar; mayor tamaño en disco |
| Otras variantes GGUF de Unsloth | 752 M | No disponible | Apache 2.0 | HF (unsloth/Qwen3.5-0.8B-GGUF) | Distintas cuantizaciones (Q4, Q5, Q8, etc.) del mismo modelo base |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: con 39,4 sobre 100 en el benchmark interno y el último puesto de 29, es el modelo peor valorado del catálogo evaluado; no es adecuado para tareas que exijan razonamiento complejo o precisión alta.
- Riesgo de alucinación elevado por su reducido tamaño; conviene verificar cualquier dato factual que genere.
- Idiomas soportados no confirmados oficialmente; el rendimiento en alemán (36,2) es notablemente inferior al de inglés (43,3), lo que sugiere menor calidad fuera del inglés.
- Longitud de contexto no documentada; el ejemplo de la model card usa 8.192 tokens, pero no se garantiza ese valor como máximo.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse que las tenga.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 6 de diciembre de 2026; es una copia de reserva, no la fuente principal, que es el repositorio de Unsloth.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el texto de la licencia y el reconocimiento a los creadores originales del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/Qwen3.5-0.8B-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Origen del archivo GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Aplicación HilbertRaum: https://hilbertraum.ai
- Metodología y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
