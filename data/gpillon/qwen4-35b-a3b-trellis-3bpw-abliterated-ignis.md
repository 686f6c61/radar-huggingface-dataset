# gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis

## Resumen

Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis es un empaquetado en un único archivo (`qwen4_35b_a3b_abliterated.ignis`) del checkpoint abliterado `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, publicado por el usuario gpillon para su servidor de inferencia ignis, compatible con la API de OpenAI y pensado para ejecutarse en una única tarjeta NVIDIA RTX. El modelo subyacente es un transformer MoE (mixture of experts) de Qwen con 35B de parámetros totales y 3B activos por token, con capacidades de visión (pipeline `image-text-to-text`) y atención lineal en la mayoría de sus capas.

La conversión aplica codificación trellis a los expertos enrutados con una media de 3 bits por peso y mantiene el resto de las matrices en 8 bits, lo que reduce el peso en disco a 28 GB y permite cargar todos los expertos en memoria en tarjetas de 24 o 32 GB, y parte de ellos en RAM del host en tarjetas de 16 o 12 GB. El autor lo marca explícitamente como un experimento admitido tras una comprobación básica y revisión manual de unas pocas respuestas, no sobre las mediciones con las que se publicaron los demás modelos de ignis.

Su relevancia es doble: por un lado, demuestra un flujo de cuantización agresiva (3 bits en MoE) para modelos de 35B en GPU de consumo; por otro, al tratarse de una versión abliterada (se ha eliminado la dirección de rechazo), responde a peticiones que el modelo original declina, lo que exige poner las barreras de seguridad en la capa de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal en 21 capas y atención estándar en 8 capas; torre de visión y cabezal MTP con drafter DFlash2 incluidos |
| Parametros totales | 35B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en trellis de 3 bits por peso (media); resto de pesos en 8 bits; existe una variante NVFP4 para tarjetas Blackwell de 32 GB o más |
| Idiomas soportados | no disponible en la ficha; la evaluación de fidelidad cubre inglés, italiano, chino, alemán y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo propietario `.ignis` (no es safetensors ni GGUF ni checkpoint de Transformers); 28 GB en disco, 55,3 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B de parámetros totales y 3B activos. La arquitectura combina 8 capas con atención estándar y 21 con atención lineal; el checkpoint abliterado modifica 87 tensores, todos en las capas 3 a 31 y todos en proyecciones que escriben en el flujo residual (salida de atención de las 8 capas con atención estándar, salida de atención lineal de las 21 restantes, y proyección down del experto compartido y de los expertos enrutados de las 29 capas). El tokenizador y la plantilla de chat son idénticos byte a byte al original.

La cuantización se aplica sobre la revisión `ab982bc91941d8fb1404683ba9e8d3baef3ebe39` del checkpoint abliterado: expertos enrutados codificados en trellis a 3 bits por peso de media y el resto en 8 bits. Los expertos de las capas 0 a 2, la torre de visión, la tabla de n-gramas, el cabezal MTP y el drafter DFlash2 son idénticos byte a byte al archivo trellis estándar. El cabezal MTP y el drafter se tomaron del archivo estándar, construido para los pesos originales; el modelo verifica cada token propuesto por el drafter, de modo que las respuestas son propias, aunque no se midió la tasa de aceptación de borradores. Desde el 14 de diciembre de 2026 el archivo incorpora el cabezal MTP más reciente publicado por Qwen (revisión `c93e56b8`), convertido por ignis.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La abliteración se realizó aguas arriba por huihui-ai y no se usó el directorio `abliterated-patch-all/` del repositorio original.

## Capacidades

- Generación de texto conversacional en modo chat, con soporte de modo de razonamiento (thinking) desactivable; las pruebas del autor se hicieron con thinking off.
- Capacidades de visión: el pipeline es `image-text-to-text` e incluye torre de visión, por lo que acepta entradas de imagen y texto.
- Decodificación especulativa mediante cabezal MTP y drafter DFlash2, con verificación de cada token propuesto.
- Capacidades multilingües: la evaluación de fidelidad cubre inglés, italiano, chino, alemán y japonés, con divergencia KL creciente en alemán (0,177 nats) y japonés (0,232 nats).
- Al estar abliterado, responde a peticiones que el modelo original rechaza; el autor advierte de que puede seguir instrucciones dañinas.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en una RTX de 24 o 32 GB: el archivo carga todos los expertos en memoria de la tarjeta y expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`, lo que permite sustituir llamadas a un proveedor externo por inferencia local con el mismo contrato de API.
- Aplicaciones con entrada de imagen: al ser un pipeline `image-text-to-text` con torre de visión, puede usarse para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un flujo local.
- Investigación sobre cuantización extrema en MoE: el archivo sirve para estudiar el impacto de 3 bits por peso en expertos enrutados, con métricas de fidelidad publicadas (KL de 0,018 nats en chat y 0,036 en código frente a los pesos BF16 abliterados).
- Evaluación de seguridad y red teaming: al ser una versión sin dirección de rechazo, es útil para medir la eficacia de barreras de seguridad en la capa de aplicación antes de desplegar modelos abliterados en producción.
- Prototipado de decodificación especulativa: incluye cabezal MTP y drafter DFlash2, por lo que permite experimentar con decodificación especulativa verificada en un entorno de una sola GPU.
- Despliegue en tarjetas de 12 o 16 GB con descarga parcial a RAM del host: el autor indica que parte de los expertos se aloja en memoria del sistema, lo que habilita probar un modelo de 35B en GPU de gama media con latencia mayor.
- Generación de código y texto técnico en local: la fidelidad medida en código y Python es alta (93,6 % y 97,0 % de mismo token top frente a BF16), adecuada para tareas de autocompletado o generación de scripts en entornos sin conexión.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad del archivo cuantizado frente a los pesos BF16 abliterados, no benchmarks estándar del modelo base:

| Texto | Divergencia KL (nats) | Mismo token top |
|---|---:|---:|
| Chat | 0,018 | 95,7 % |
| Código | 0,036 | 93,6 % |
| Python | 0,037 | 97,0 % |
| Prosa en inglés | 0,074 | 88,6 % |
| Italiano | 0,075 | 89,6 % |
| Chino | 0,083 | 86,3 % |
| Alemán | 0,177 | 84,4 % |
| Japonés | 0,232 | 79,7 % |

En un proxy de MMLU-Pro (281 preguntas, leyendo la letra de respuesta justo después del prompt), los pesos BF16 abliterados obtienen 58,4 % y este archivo 57,3 %. El autor subraya que la tabla mide la cercanía del archivo a los pesos abliterados, no la cercanía de estos al modelo original.

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible. Tampoco se midió la tasa de aceptación de borradores del drafter DFlash2.

## Requisitos de hardware

- VRAM: todos los expertos caben en memoria de una tarjeta de 32 o 24 GB; en tarjetas de 16 o 12 GB parte de los expertos se aloja en RAM del host. El archivo ocupa 28 GB en disco.
- GPU recomendadas: el autor probó la carga como en una tarjeta de 16 GB usando una RTX 5090 limitada a 16 GB de su memoria. En tarjetas Blackwell de 32 GB o más (por ejemplo RTX 5090 sin limitar) el catálogo de ignis sirve la variante NVFP4 en lugar de este archivo.
- GPU de consumo: sí cabe en RTX 5090 (variante NVFP4) y en tarjetas de 24 GB; en 16 o 12 GB funciona con descarga parcial a RAM del host.
- Despliegue: exclusivamente mediante ignis (servidor compatible con OpenAI, versión 0.12.0 o superior para descarga desde catálogo). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ignis` solo lo lee ignis.
- Latencia y throughput: no disponibles; no se publicaron mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (trellis 3bpw abliterado) | 35B totales / 3B activos | no disponible | `.ignis` | Apache 2.0 | Solo ignis; 28 GB en disco; abliterado |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis | 35B / 3B | no disponible | `.ignis` | Apache 2.0 | Versión estándar sin abliterar; mismas métricas de conversión |
| gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis | 35B / 3B | no disponible | `.ignis` (NVFP4) | Apache 2.0 | Para Blackwell de 32 GB o más |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B / 3B | no disponible | safetensors (BF16) | Apache 2.0 | Checkpoint fuente sin cuantizar; referencia de fidelidad |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors | Apache 2.0 | Modelo original con dirección de rechazo intacta |

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado la dirección de rechazo, por lo que responde a peticiones que el original declina y puede seguir instrucciones dañinas. El autor recomienda poner las barreras de seguridad en la aplicación o en la capa de herramientas y no exponerlo directamente a usuarios no confiables.
- Es un experimento: se admitió tras una comprobación básica y la lectura manual de unas pocas respuestas, no sobre las mediciones con las que se publicaron los demás modelos de ignis.
- Formato propietario: solo lo lee ignis; no es un checkpoint de Transformers, safetensors ni GGUF, lo que impide usarlo con el resto del ecosistema de inferencia.
- Fidelidad desigual por idioma: la divergencia KL frente a BF16 es baja en chat y código (0,018 y 0,036 nats) pero sube en alemán (0,177) y japonés (0,232), con caída del mismo token top hasta el 79,7 % en japonés.
- El cabezal MTP y el drafter DFlash2 provienen del archivo estándar, construido para los pesos originales; no se midió la tasa de aceptación de borradores.
- No se documentan datos de entrenamiento, longitud de contexto ni soporte de tool calling o uso agente.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el proxy de MMLU-Pro del archivo es del 57,3 %, lo que sitúa el conocimiento factual en un nivel moderado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no exime de la responsabilidad sobre el contenido generado por un modelo sin dirección de rechazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis
- Versión estándar sin abliterar: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis
- Variante NVFP4 abliterada: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis
- Checkpoint base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor ignis: https://github.com/gpillon/ignis
- Guía para agentes: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentación completa en Markdown: https://gpillon.github.io/ignis/llms.txt
- Issue sobre el cabezal MTP: https://github.com/gpillon/ignis/issues/972
