# ayyoubsg/idara-qwen3.6-35b-a3b-GGUF

## Resumen

IDARA Qwen3.6 35B A3B (GGUF) es una cuantización y adaptación del modelo base Qwen3.6-35B-A3B de Qwen, publicada por el usuario ayyoubsg. El modelo ha sido ajustado mediante LoRA para especializarse en la selección de herramientas (tool calling) del asistente de escritorio IDARA, que dispone de 107 herramientas distintas. El ajuste cubre peticiones en árabe, darija marroquí (en grafía árabe o latina), francés e inglés.

El repositorio distribuye el modelo completo en un único archivo GGUF cuantizado UD-IQ4_XS (17,7 GB) más un archivo mmproj en F16 (0,9 GB) para el componente de visión, lo que permite ejecutarlo en Ollama y en entornos con recursos limitados. Se trata de un modelo multimodal (image-text-to-text) con 34.660.610.688 parámetros totales y licencia Apache-2.0.

La relevancia de esta ficha radica en que documenta una especialización muy concreta: enseñar al modelo a invocar por nombre las herramientas del asistente sin necesidad de mostrarle la lista completa en el prompt, un caso de uso habitual en agentes de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.6-35B-A3B; arquitectura exacta no disponible |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (el nombre "A3B" sugiere arquitectura MoE con ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (imatrix) para el modelo; F16 para el mmproj de visión |
| Idiomas soportados | arabe (ar), frances (fr), ingles (en), darija marroqui (ary) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un modelo multimodal de Qwen con capacidad de procesamiento de imagen y texto. Sobre esta base se aplicó un ajuste LoRA con Unsloth utilizando 3.748 ejemplos sintéticos generados por un modelo abierto (Gemma 4 26B-A4B, Apache-2.0). No se emplearon conversaciones ni archivos de personas reales. El adaptador resultante (idara-qwen3.6-35b-a3b-lora) se fusionó en el archivo GGUF UD-IQ4_XS de Unsloth, manteniendo sin cambios el componente de visión (mmproj F16).

El objetivo del entrenamiento fue que el modelo aprendiera a seleccionar la herramienta correcta entre las 107 disponibles sin que la lista se incluya en el contexto. Según la model card, cuando la lista de herramientas sí se muestra, el modelo base ya elegía bien (14 de 14 en una muestra), por lo que la ganancia del ajuste se concentra en el escenario sin lista. No se detalla si se usó RLHF, DPO u otra técnica de alineación adicional.

## Capacidades

- Generación de texto conversacional en árabe, darija marroquí (árabe o latino), francés e inglés.
- Tool calling y function calling: selección de la herramienta adecuada entre 107 opciones del asistente IDARA.
- Capacidad multimodal: procesamiento de imágenes mediante el archivo mmproj F16 (image-text-to-text).
- Modo de razonamiento (thinking) operativo según las pruebas en Ollama, con etiquetas think.
- Capacidad de responder sin invocar herramienta cuando la petición no la requiere.
- Integración con Ollama y endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Asistente de escritorio con invocación de herramientas: el modelo elige entre 107 herramientas de IDARA a partir de una petición en lenguaje natural, sin necesidad de incluir la lista completa en el prompt, lo que reduce el consumo de contexto.
- Atención multilingüe en el Magreb: conversaciones en darija (árabe o latino), francés y árabe estándar en un mismo hilo, útil para usuarios de Marruecos.
- Automatización de tareas de escritorio: el modelo nombra la herramienta; el programa anfitrión la ejecuta, integrándose en pipelines de agentes locales.
- Procesamiento de capturas de pantalla: gracias al mmproj F16, el modelo puede interpretar imágenes sencillas junto con texto para decidir acciones.
- Despliegue local en hardware modesto: al estar cuantizado en UD-IQ4_XS (17,7 GB), es viable en equipos con GPU de consumo o incluso en CPU, según las pruebas del autor en un procesador.
- Prototipado de agentes con function calling en entornos con restricciones de contexto: al "conocer" las herramientas de memoria, se libera espacio de ventana para el diálogo.

## Benchmarks y rendimiento

Resultados del examen propio del proyecto (107 peticiones que requieren herramienta, una por herramienta, y 8 mensajes que no requieren ninguna), sin lista de herramientas mostrada:

| Modelo | Herramienta correcta | Sin herramienta cuando no se necesita |
|---|---|---|
| Qwen3.6-35B-A3B base (muestra) | 0 / 14 | 1 / 1 |
| Con adaptador LoRA (examen completo) | 88 / 107 | 7 / 8 |
| Este archivo GGUF en Ollama (dos muestras) | 18 / 25 | 2 / 2 |

Con la lista de herramientas mostrada: 14 de 14 antes del entrenamiento (muestra) y 106 de 107 después. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 18-19 GB para el modelo UD-IQ4_XS (17,7 GB) más el mmproj F16 (0,9 GB), más overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en GPUs de 24 GB (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: sí, en modelos de 24 GB o superiores; en GPUs de 16 GB requeriría cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: Ollama (probado con la versión 0.40.26), llama.cpp por ser formato GGUF, y servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles. El autor indica que probó el modelo en un procesador con resultados funcionales (tool call, respuesta tras herramienta, conversación normal, thinking y una imagen simple), sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDARA Qwen3.6 35B A3B (GGUF) | 34,66B | no disponible | Tool calling especializado (107 herramientas IDARA), multimodal | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen3.6-35B-A3B (base) | 34,66B | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face (Qwen) |
| Gemma 4 26B-A4B | ~26B (A4B) | no disponible | Modelo generalista usado para generar datos sintéticos | Apache-2.0 | no disponible en la información |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento de alternativas en la misma tarea de selección de herramientas.

## Limitaciones y advertencias

- El modelo solo nombra la herramienta; el programa anfitrión debe ejecutarla.
- Sin la lista de herramientas visible, falla o inventa un nombre aproximadamente 1 de cada 6 veces; se recomienda mostrar la lista cuando sea posible.
- El examen se realizó con el modo thinking desactivado; no se midieron conocimiento general, redacción ni tareas largas de varios pasos.
- Riesgo de alucinación en nombres de herramientas inexistentes.
- Se recomienda pedir confirmación al usuario antes de acciones destructivas (borrar, enviar).
- Los datos de entrenamiento son sintéticos (3.748 ejemplos generados por Gemma 4 26B-A4B); no se usaron datos reales de personas.
- Cobertura lingüística limitada a árabe, darija, francés e inglés; otros idiomas no están evaluados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de producción no demostrada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ayyoubsg/idara-qwen3.6-35b-a3b-GGUF
- Adaptador LoRA: https://huggingface.co/ayyoubsg/idara-qwen3.6-35b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF de Unsloth usado como base de cuantización: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
