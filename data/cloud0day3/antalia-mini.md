# cloud0day3/antalia-mini

## Resumen

Antalia-2 Mini es un modelo de síntesis de voz (text-to-speech) para turco, desarrollado por el usuario cloud0day3 y publicado bajo licencia Apache-2.0. Se trata de un modelo deliberadamente pequeño: 7,62 millones de parámetros en total, repartidos entre un modelo acústico (3,69 M) y un vocoder (3,93 M). Genera audio a 48 kHz y está diseñado para funcionar más rápido que el tiempo real en una CPU convencional, lo que lo hace adecuado para despliegues ligeros, entornos sin GPU y aplicaciones en el navegador.

El modelo incorpora un normalizador de texto que convierte números, fechas, horas, importes, siglas, direcciones web y palabras inglesas o marcas a su pronunciación en turco, de modo que acepta texto sin procesar. La voz es sintética y masculina (la voz de Antalia-2), sin grabaciones de hablantes reales en los datos de entrenamiento. La inferencia y los pesos son abiertos, pero el código y los datos de entrenamiento no lo son.

Es relevante ahora por su combinación de tamaño mínimo, velocidad en CPU y licencia permisiva, que facilita su integración en asistentes de voz, líneas de atención telefónica y aplicaciones web con procesamiento local, además de servir como referencia de TTS de bajo coste para una lengua con pocos recursos abiertos como el turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow matching (8 pasos por defecto, guiado libre de clasificador cfg 2.0) más vocoder; detalles internos no disponibles |
| Parámetros totales | 7,62 M (modelo acústico 3,69 M, vocoder 3,93 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el texto por fragmentos en textos largos) |
| Tipos de cuantización | fp32 por defecto; variante fp16 disponible (se convierte a fp32 al cargar) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 (código de inferencia y pesos); código y datos de entrenamiento no públicos |
| Formato de pesos | safetensors (pesos de ~31 MB); también paquete wheel de Python y ejecución en ONNX Runtime Web para el navegador |
| Frecuencia de salida | 48 kHz nativa; remuestreo a 24, 16 y 8 kHz |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico basado en flow matching con un vocoder separado. La generación de audio se controla mediante el número de pasos de flow matching (8 por defecto; con 4 pasos empeora ligeramente según la model card: WER 1,17 % frente a 0,97 % y CER 0,23 % frente a 0,19 % con 3 semillas) y el parámetro de guiado libre de clasificador (cfg, 2,0 por defecto). El modelo se ejecuta en fp32 y ofrece una variante fp16 de la mitad de tamaño que se reconvierte a fp32 al cargar.

El paquete incluye un normalizador de texto propio que transforma números, fechas, horas, importes, siglas, direcciones web y palabras inglesas o marcas en su forma hablada en turco. También aplica por defecto un ecualizador de salida (paso alto a 80 Hz, atenuación de -4 dB en graves a 200 Hz, -2,5 dB a 350 Hz, +3 dB a 3,2 kHz y +2 dB por encima de 8 kHz), un de-esser por encima de 5,5 kHz, una ganancia de compensación fija de +1,6 dB y un limitador de picos suave. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens o horas de audio utilizadas; solo indica que no contiene grabaciones de hablantes reales y que el código y los datos de entrenamiento no son públicos.

## Capacidades

- Síntesis de voz en turco a partir de texto sin procesar, con normalización integrada de números, fechas, horas, importes, siglas, direcciones web y palabras inglesas o marcas.
- Salida de audio a 48 kHz, con remuestreo configurable a 24, 16 y 8 kHz.
- Generación determinista mediante semilla: el mismo texto, semilla y ajustes producen el mismo audio.
- Control de velocidad del habla (por defecto 0,95) y del número de pasos de flow matching.
- Síntesis por lotes de varios textos a la vez (con procesamiento en GPU).
- Streaming por frases: sintetiza primero la primera frase y luego el resto por bloques, manteniendo el estado del filtro entre fragmentos.
- Ejecución en CPU, GPU CUDA y GPU de Apple Silicon (MPS).
- Ejecución en el navegador mediante ONNX Runtime Web, sin servidor y sin que el texto salga de la página.
- Interfaz de línea de comandos además de la API de Python.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Asistentes de voz y atención al cliente automatizada: el modelo convierte respuestas de texto en audio turco de forma local y rápida, lo que permite integrarlo en sistemas de respuesta interactiva de voz sin depender de servicios en la nube.
- Líneas telefónicas y sistemas IVR: la salida a 8 kHz está pensada para telefonía y pipelines de ASR, de modo que el audio generado encaja directamente en la cadena telefónica.
- Lectura de notificaciones y avisos: la normalización integrada de fechas, horas e importes permite leer citas, recordatorios y confirmaciones de pedidos sin preprocesar el texto.
- Audiolibros y contenido largo: la síntesis en streaming por frases y el troceado de textos largos permiten generar narraciones extensas de forma progresiva.
- Accesibilidad web: la ejecución en el navegador con ONNX Runtime Web permite ofrecer lectura en voz alta de contenido turco sin enviar el texto a un servidor, algo útil para privacidad y para usuarios con conexiones limitadas.
- Pruebas y prototipado de productos de voz: su tamaño reducido (31 MB de pesos) y su licencia Apache-2.0 facilitan la experimentación y la integración en prototipos y entornos de CI.
- Generación de voces para vídeos, demos y contenido educativo en turco con un coste computacional mínimo en CPU.

## Benchmarks y rendimiento

La model card menciona métricas de WER y CER para la comparación entre 4 y 8 pasos de flow matching (WER 1,17 % frente a 0,97 %; CER 0,23 % frente a 0,19 % con 3 semillas) y enlaza un conjunto de datos de evaluación para reproducirlas. No se presentan resultados comparativos con otros modelos en la información disponible.

| Configuración | WER | CER |
|---|---|---|
| 8 pasos (por defecto) | 0,97 % | 0,19 % |
| 4 pasos | 1,17 % | 0,23 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; los pesos ocupan unos 31 MB y el modelo se ejecuta en fp32, por lo que cabe en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta CUDA moderna (por ejemplo, RTX 4090, A100, H100) es sobradamente suficiente, y también es compatible con Apple Silicon mediante MPS.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el caso de uso principal es la CPU.
- Opciones de despliegue: paquete de Python `antalia-mini` (instalable con pip), línea de comandos, ejecución en navegador con ONNX Runtime Web y despliegue como Space de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card indica que funciona claramente más rápido que el tiempo real en una CPU convencional; no se proporcionan cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia interna, el propio autor mantiene el modelo predecesor Antalia-1 (cloud0day3/antalia-1), pero no se detallan sus especificaciones ni se ofrece una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antalia-2 Mini | 7,62 M | No disponible | Turco | Apache-2.0 (inferencia y pesos) | Hugging Face, pip, navegador |
| Antalia-1 | No disponible | No disponible | Turco | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta turco; no es multilingüe.
- La voz es sintética y masculina, no corresponde a una persona real; no permite cambiar de voz ni de hablante.
- El código y los datos de entrenamiento no son públicos, lo que limita la reproducibilidad del entrenamiento y la auditoría del dataset.
- La dependencia `cmudict` no está incluida en el paquete y tiene sus propias licencias (GPL-3.0-or-later en PyPI y datos del diccionario CMU con licencia tipo BSD), lo que puede afectar a la distribución comercial del conjunto.
- La model card reconoce errores de pronunciación al inicio de fragmentos que empiezan por "ö" o "ı", mitigados con un truco de prefijo que se recorta después; el propio autor indica que un pequeño test detectó errores similares antes de "ı".
- La conversión a fp16 produce un audio cercano pero no idéntico: las duraciones redondeadas pueden cambiar y, en las pruebas del autor, 5 de 50 frases resultaron con una longitud distinta.
- No se han publicado datos sobre sesgos, riesgo de alucinación (en el sentido de pronunciación incorrecta o contenido no fiable) ni evaluaciones de robustez más allá de las métricas de WER y CER mencionadas.
- La licencia Apache-2.0 cubre la inferencia y los pesos, pero no el código ni los datos de entrenamiento, por lo que el uso comercial debe revisarse también a la luz de las dependencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud0day3/antalia-mini
- Paper: https://arxiv.org/abs/2611.13811
- Página de investigación: https://spero.audio/research/antalia-2-mini
- Reproducción de WER y CER: https://huggingface.co/datasets/PatientdeskAI/freya-tr-eval-rerun#reproduce
- Demo en el navegador: https://huggingface.co/spaces/cloud0day3/antalia-mini
- Modelo predecesor: https://huggingface.co/cloud0day3/antalia-1
