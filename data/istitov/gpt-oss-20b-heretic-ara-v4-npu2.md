# istitov/GPT-OSS-20B-heretic-ara-v4-NPU2

## Resumen

GPT-OSS-20B-heretic-ara-v4-NPU2 es una conversión no oficial del modelo GPT-OSS-20B de OpenAI, en su variante "heretic" (abliterated/uncensored) publicada por p-e-w, al formato Q4NX de FastFlowLM para su ejecución sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores). El autor de este repositorio, istitov, no ha entrenado nada: se limita a convertir y reempaquetar los pesos del modelo base para que el runtime FastFlowLM pueda cargarlos en la NPU local de un portátil Ryzen AI, sin GPU dedicada ni servicios en la nube.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de 20.000 millones de parámetros totales (unos 3.600 millones activos por token según la arquitectura GPT-OSS), con los expertos almacenados en MXFP4, tal y como hace la conversión oficial de FastFlowLM. La modificación "heretic" de p-e-w reduce la tasa de rechazos del modelo original mediante edición de pesos, sin reentrenamiento, a costa de un pequeño deterioro de capacidades (PIQA 0,7742 frente a 0,7731 del modelo original, según cifras del autor del modelo base).

Su relevancia es doble: por un lado, demuestra que modelos MoE de 20B pueden ejecutarse en la NPU integrada de un portátil AMD Ryzen AI con un throughput de decodificación de aproximadamente 18,4 tokens/s; por otro, ilustra el ecosistema incipiente de conversiones comunitarias para FastFlowLM, que todavía carece de un comando nativo para instalar repositorios del Hub. Es un artefacto estrictamente para NPU: no es un GGUF y no carga en Transformers, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GPT-OSS), expertos en MXFP4 |
| Parametros totales | 20.000 millones (aproximado, modelo base GPT-OSS-20B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 8.192 tokens (probado, valor por defecto del registro FastFlowLM) |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM); expertos en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors estándar |
| Tamano del repositorio | 14,5 GB |
| Runtime | FastFlowLM 1.0.12 (probado), Linux, NPU AMD XDNA 2 |
| Hardware objetivo | AMD Ryzen AI 300 series y posteriores (XDNA 2) |
| Modelo base | p-e-w/gpt-oss-20b-heretic-ara-v4 (a su vez derivado de openai/gpt-oss-20b) |

## Arquitectura y entrenamiento

La arquitectura corresponde al GPT-OSS-20B original de OpenAI: un transformer con capas de mezcla de expertos (MoE) y atención estándar, del que no se detallan en la información proporcionada el número exacto de capas, cabezas de atención ni la composición del dataset de entrenamiento. Los pesos de los expertos se mantienen en MXFP4, igual que en la conversión oficial de FastFlowLM, lo que reduce el tamaño del repositorio a 14,5 GB. No se ha realizado ningún entrenamiento adicional en esta conversión: el trabajo de istitov consiste únicamente en repackaging al formato Q4NX y en el registro del modelo contra los kernels stock correspondientes de FastFlowLM.

La modificación "heretic" es obra de p-e-w y se basa en edición de pesos (weight editing) para suprimir la tendencia del modelo a rechazar peticiones, sin reentrenamiento ni RLHF adicional documentado en esta ficha. El modelo base GPT-OSS de OpenAI sí incorpora, según su model card original, un post-entrenamiento con RLHF y un modo de razonamiento con etiquetas think, aunque los detalles concretos no se recogen en la información disponible para esta conversión. La conversión conserva la plantilla de chat harmony de FastFlowLM, copiada sin cambios.

## Capacidades

- Generación de texto y conversación multi-turno en formato harmony, el formato de chat nativo de la familia GPT-OSS.
- Razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base GPT-OSS-20B.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base (no verificadas específicamente en esta conversión).
- Reducción de rechazos: la edición heretic rebaja la tasa de negativas de 98/100 a 9/100 en la medición del autor del modelo base, lo que la hace apta para dominios donde el modelo original rechaza peticiones legítimas (seguridad, medicina, derecho, ficción).
- Ejecución local en NPU AMD XDNA 2 mediante FastFlowLM, sin GPU ni conexión a la nube.
- Compatibilidad con OpenFlowLM (fork comunitario de FastFlowLM con kernels NPU abiertos), que selecciona automáticamente los kernels cerrados de GPT-OSS-20B.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada para esta conversión; debe verificarse contra la model card del modelo base.

## Casos de uso

- Asistentes locales en portátiles Ryzen AI: desplegar un chatbot de 20B parámetros que corre íntegramente en la NPU del equipo, sin GPU dedicada ni coste de API, aprovechando los 8.192 tokens de contexto para conversaciones multi-turno.
- Redacción creativa sin filtros excesivos: el modelo heretic evita los rechazos injustificados en ficción, guiones o narrativa con contenido adulto o violento, manteniendo una calidad cercana al original (PIQA 0,7742 frente a 0,7731).
- Investigación en seguridad y red teaming: analizar cómo responde un modelo abliterated a prompts adversarios y comparar su comportamiento con el GPT-OSS-20B stock, útil para estudiar mecanismos de rechazo y alineación.
- Procesamiento de documentación sensible en local: al ejecutarse en la NPU del propio portátil, los datos no salen del dispositivo, lo que encaja en flujos con requisitos de privacidad (legal, médico, auditoría interna).
- Prototipado de agentes con razonamiento: usar el modo de pensamiento del modelo base para tareas de razonamiento multi-paso en un entorno de desarrollo sin infraestructura cloud.
- Evaluación de runtimes NPU: servir como banco de pruebas para medir latencia y throughput de FastFlowLM (18,4 tokens/s en Ryzen AI 9 HX 370) frente a alternativas en GPU o CPU.
- Generación de código asistida en entornos air-gapped: un modelo de 20B con capacidades de código que funciona sin conexión en hardware de consumo.

## Benchmarks y rendimiento

Los únicos datos disponibles en la información proporcionada son los medidos por p-e-w antes de la conversión, junto con la velocidad de decodificación en NPU:

| Metrica | Heretic ARA v4 | GPT-OSS-20B stock |
|---|---|---|
| Refusals (de 100) | 9 | 98 |
| PIQA | 0,7742 | 0,7731 |
| Decode (tokens/s, Ryzen AI 9 HX 370) | 18,4 | 18,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta conversión. La cuantización Q4NX puede alterar tanto las tasas de rechazo como las métricas de capacidad respecto a las cifras del modelo base.

## Requisitos de hardware

- NPU obligatoria: AMD XDNA 2 (Ryzen AI 300 series y posteriores). El modelo no funciona en GPU, CPU ni NPU de otras generaciones.
- VRAM: no aplica; el modelo se ejecuta en la NPU y en memoria del sistema. El repositorio ocupa 14,5 GB en disco.
- GPU recomendadas: ninguna; el runtime FastFlowLM está diseñado específicamente para la NPU XDNA 2. No hay soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en portátiles con Ryzen AI 9 HX 370 (medición de referencia) y procesadores equivalentes de la familia Ryzen AI 300.
- Despliegue: FastFlowLM 1.0.12 o superior en Linux (Windows no probado), con el modelo registrado mediante la herramienta comunitaria flm-add. También funciona en OpenFlowLM con los kernels cerrados de FastFlowLM.
- Latencia y throughput: aproximadamente 18,4 tokens/s de decodificación en Ryzen AI 9 HX 370, frente a 18,7 tokens/s del GPT-OSS-20B stock en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-OSS-20B-heretic-ara-v4-NPU2 (este) | 20B (MoE) | 8.192 tokens | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | 18,4 tok/s en Ryzen AI 9 HX 370; 9/100 rechazos |
| openai/gpt-oss-20b (stock) | 20B (MoE) | 8.192 tokens (por defecto FastFlowLM) | Multiples (safetensors, GGUF, Q4NX) | Apache 2.0 | 18,7 tok/s en la misma NPU; 98/100 rechazos |
| p-e-w/gpt-oss-20b-heretic-ara-v4 | 20B (MoE) | no disponible | Safetensors (Transformers) | Apache 2.0 | Modelo base de esta conversión; mismas cifras de rechazo y PIQA |
| Qwen3.5-9B (stock FastFlowLM) | 9B | no disponible | Q4NX / FastFlowLM | no disponible | Alternativa menor del catálogo oficial de FastFlowLM, citada en la model card |

## Limitaciones y advertencias

- Contenido nocivo: el modelo ha sido editado para rechazar menos y puede generar material dañino, ofensivo o falso. La responsabilidad de moderación recae en el despliegue.
- Rechazos reducidos, no eliminados: quedan 9 de cada 100 negativas según la medición del autor del modelo base, y la cuantización puede desplazar esa cifra en cualquier dirección.
- Deterioro de capacidades: la edición heretic tiene un coste pequeño pero no nulo, variable según el modelo; en este caso PIQA baja ligeramente respecto al stock.
- Hardware exclusivo: solo funciona en NPU AMD XDNA 2 mediante FastFlowLM; no carga en Transformers, llama.cpp, Ollama ni GPU convencionales.
- Fragilidad del formato: una actualización de FastFlowLM que cambie el formato de pesos puede dejar de cargar el modelo, obligando a reconvertirlo.
- Instalación manual y frágil: no existe comando nativo para instalar desde el Hub; flm-add enlaza kernels y variables de entorno que pueden romper los modelos stock de FastFlowLM si no se enlazan también sus carpetas de kernels.
- Contexto limitado: 8.192 tokens probados, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas: no se especifican los idiomas soportados en la información disponible; debe consultarse la model card del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la conversión es no oficial, sin afiliación con OpenAI, p-e-w, AMD ni FastFlowLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/GPT-OSS-20B-heretic-ara-v4-NPU2
- Modelo base (p-e-w): https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v4
- Modelo original (OpenAI): https://huggingface.co/openai/gpt-oss-20b
- FastFlowLM (repositorio): https://github.com/ROCm/FastFlowLM
- OpenFlowLM (fork comunitario): https://github.com/Atomic-Germ/OpenFlowLM-Next
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
