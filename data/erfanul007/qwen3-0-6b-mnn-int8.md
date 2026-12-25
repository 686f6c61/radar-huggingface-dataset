# erfanul007/Qwen3-0.6B-MNN-int8

## Resumen
Qwen3-0.6B-MNN-int8 es una conversión no oficial del modelo Qwen/Qwen3-0.6B al formato MNN, cuantizada a 8 bits para ejecutarse en la CPU de un teléfono móvil. Lo publica el usuario erfanul007, y no cuenta con el aval ni el respaldo del equipo de Qwen. El objetivo es ofrecer una versión compacta (unos 639 MB) de un modelo de lenguaje de 0,6 mil millones de parámetros que pueda correr en dispositivos con recursos limitados, sin GPU.

La relevancia de esta ficha radica en que permite evaluar el coste y las limitaciones de llevar un modelo de generación de texto a inferencia local en móvil mediante MNN-LLM 3.6.2. Los archivos no son compatibles con Transformers, GGUF ni ONNX, por lo que su uso está restringido al ecosistema MNN. La model card documenta una prueba de coherencia con tinyMMLU en dos teléfonos (Google Tensor G3 y Apple A13), pero no aporta resultados de benchmarks estándar ni comparativas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-0.6B; conversión MNN) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en bloques de 64 con HQQ (`--quant_bit 8 --quant_block 64 --hqq`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `config.json`, `llm_config.json`, `tokenizer.mtok`) |

## Arquitectura y entrenamiento
El modelo es una conversión directa del checkpoint Qwen/Qwen3-0.6B (revisión c1899de289a04d12100db370d81485cdf75e47ca) realizada con `llmexport.py` de alibaba/MNN 3.6.2 (commit 7e3c6fb5225d3ccf22807ee641332669df34650d). No se realizó ningún entrenamiento adicional: todos los archivos son conversiones. Los pesos se cuantizaron a 8 bits en bloques de 64 mediante HQQ, y la capa de embedding comparte los pesos cuantizados de la capa de salida. El tokenizador y la plantilla de chat se convirtieron a los formatos propios de MNN.

Al tratarse de una conversión, la arquitectura subyacente es la del modelo base Qwen3-0.6B, que no se detalla en la información disponible. La model card solo indica que es un modelo pequeño de generación de texto y que las limitaciones del modelo original se aplican también a esta versión.

## Capacidades
- Generación de texto en modo solo texto (entrada de texto únicamente).
- Ejecución en CPU de dispositivos móviles mediante MNN-LLM 3.6.2.
- La model card menciona que las pruebas se hicieron con el modo de pensamiento desactivado ("thinking off"), lo que implica que el modelo base cuenta con etiquetas think, aunque no se detallan más capacidades.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso
- Asistentes de texto sin conexión en aplicaciones móviles: el modelo puede ejecutarse en la CPU del teléfono con MNN-LLM 3.6.2 y un tamaño de repo de 639 MB, lo que permite ofrecer completado y generación de texto sin depender de la nube.
- Autocompletado y sugerencias en teclados o editores móviles: su tamaño reducido (0,6 mil millones de parámetros cuantizados a 8 bits) lo hace apto para inferencia local en dispositivos con memoria limitada.
- Prototipado de asistentes conversacionales embebidos: la plantilla de chat se incluye en `llm_config.json`, lo que facilita integrar diálogos multiturno en entornos MNN aunque no se documenta la longitud de contexto.
- Filtrado y resumen de texto en el dispositivo: al ser un modelo de generación de texto, puede resumir o reformular contenido local sin enviar datos a servidores externos.
- Evaluación de despliegues on-device para equipos de investigación: la model card documenta pruebas de coherencia con tinyMMLU en Google Tensor G3 y Apple A13, lo que sirve como referencia para validar conversiones similares.
- Aplicaciones de privacidad en el borde: al ejecutarse en CPU local con MNN, el procesamiento de texto sensible puede mantenerse en el dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar en la información disponible. La model card incluye una prueba de coherencia con tinyMMLU (100 preguntas, CPU, greedy, modo de pensamiento desactivado):

| Modelo / dispositivo | Puntuación tinyMMLU | Coincidencia con BF16 |
|---|---|---|
| Qwen3-0.6B-MNN-int8 en Google Tensor G3 | 35 | 88/100 |
| Qwen3-0.6B-MNN-int8 en Apple A13 | 35 | 86/100 |
| Qwen/Qwen3-0.6B BF16 (referencia) | 36 | — |

El autor indica explícitamente que esta prueba verifica que la conversión conserva el comportamiento del modelo, no constituye un resultado de benchmark.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU de móvil. El peso `llm.mnn.weight` ocupa 633.751.970 bytes (unos 604 MB).
- GPU recomendadas: no disponible; las pruebas documentadas son solo en CPU (Google Tensor G3 y Apple A13).
- Cabe en consumer GPU: no disponible; no se documenta soporte ni rendimiento en GPU de consumo.
- Opciones de despliegue: MNN-LLM 3.6.2 (versión probada). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers. Otras versiones de MNN no fueron probadas.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de generación ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-MNN-int8 | 0,6 mil millones | no disponible | MNN 8 bits | Apache 2.0 | Hugging Face (repo de 0,6 GB) |
| Qwen/Qwen3-0.6B | 0,6 mil millones | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Alternativas on-device de 8 bits en formato GGUF | no disponible | no disponible | GGUF | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes sobre otros modelos comparables en la información proporcionada; la única comparación documentada es frente a su propio modelo base BF16 en la prueba tinyMMLU.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el autor advierte de que, al ser un modelo pequeño, puede afirmar hechos incorrectos con seguridad; las limitaciones del modelo base Qwen/Qwen3-0.6B se aplican igualmente.
- Limitaciones de contexto e idioma: solo entrada de texto; la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0, igual que el modelo base. La licencia se copió sin cambios del checkpoint original. El autor indica que esta conversión es no oficial y cuenta con el aval del equipo de Qwen.
- Caveats para producción: solo se probó en CPU en dos teléfonos (Google Tensor G3 y Apple A13) con MNN-LLM 3.6.2; otras versiones de MNN no se han validado. Los archivos no son compatibles con Transformers, GGUF ni ONNX. `config.json` incluye la configuración de muestreo por defecto del exportador, que conviene sobrescribir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/erfanul007/Qwen3-0.6B-MNN-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio MNN: https://github.com/alibaba/MNN
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/c1899de289a04d12100db370d81485cdf75e47ca/LICENSE
