# APLUX-Pandora/Gemma4-E4B-4B

## Resumen

Gemma4-E4B-4B es una adaptación del modelo multimodal google/gemma-4-E4B-it publicada por APLUX-Pandora, orientada específicamente a la inferencia en NPU de Qualcomm integradas en dispositivos. El repositorio no distribuye pesos en formato convencional (safetensors o GGUF) sino artefactos en formato propietario AIDEM, que se cargan mediante el SDK `pandora_gemma4_e4b` incluido en el repositorio de demostración del autor. El objetivo declarado es ejecutar un modelo de lenguaje multimodal (texto, imagen, audio y vídeo local) directamente en el hardware del dispositivo, sin depender de la nube.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras adaptaciones publicadas de la familia Gemma 4 para aceleradores NPU de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275); por otro, ilustra un patrón de distribución poco habitual en Hugging Face, donde el repositorio contiene binarios específicos por SoC y una licencia de adaptación propia que convive con la licencia original del modelo base.

El modelo hereda las capacidades multimodales del Gemma 4 E4B original, pero la información pública disponible sobre arquitectura interna, número de parámetros efectivos, longitud de contexto o datos de entrenamiento es muy limitada: la model card se centra en el proceso de descarga, instalación y ejecución, no en las características técnicas del modelo. Esta ficha refleja esa escasez de datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E4B-it; presumiblemente transformer multimodal, sin confirmar) |
| Parametros totales | No disponible (el sufijo "4B" del nombre sugiere ~4 mil millones, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefactos AIDEM precompilados por SoC; no se documentan niveles de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | `aplux-pandora-model-adaptations` (acuerdo Pandora) para las contribuciones de APLUX; los ficheros originales de modelo, tokenizer y configuración conservan Apache-2.0 |
| Formato de pesos | AIDEM (formato propietario cargado por el SDK `pandora_gemma4_e4b`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo más allá de su condición de adaptación de google/gemma-4-E4B-it, un modelo multimodal que acepta texto, imagen, audio y vídeo local como entradas. La model card no detalla si la adaptación introduce cambios en la arquitectura (por ejemplo, reemplazo de capas de atención, fusión de operadores o reescritura de grafos para la NPU), ni si se ha realizado un ajuste fino adicional sobre el modelo base. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable no está en el entrenamiento sino en el despliegue: los pesos se empaquetan en formato AIDEM y se compilan por target de SoC (QCS8550, QCS9075, QCS8625, QCS8275) con la versión QNN 2.48, de modo que la inferencia se ejecuta en la NPU Hexagon del dispositivo a través de Aidlux LMS. El SDK expone una API Python (`LanguageModel.from_pretrained`) con parámetros de muestreo estándar (`do_sample`, `temperature`, `top_p`, `top_k`) y devuelve el texto generado junto con un `finish_reason`.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto, imagen, audio y vídeo local, según la descripción del modelo base.
- Conversación multi-turno: la API acepta listas de mensajes con roles (`user`, presumiblemente `assistant` y `system`).
- Inferencia en dispositivo: ejecución sobre NPU Qualcomm sin conexión a la nube, lo que reduce latencia y mejora la privacidad de los datos.
- Muestreo configurable: soporte de `temperature`, `top_p` y `top_k` en la llamada de generación.
- Integración con Aidlux LMS: requiere que `sudo lms check` devuelva verdadero en el dispositivo; no necesita instalación separada de QNN.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes locales en dispositivos industriales: el modelo se ejecuta en la NPU de SoCs QCS8550/QCS9075, lo que permite desplegar un asistente conversacional en equipos de campo (lectores de códigos, terminales de almacén) sin enviar datos a la nube y con latencia de respuesta local.
- Procesamiento de documentación con imagen en el borde: al aceptar entradas image-text-to-text, puede extraer información de etiquetas, formularios o capturas de pantalla directamente en el dispositivo, útil en inspección de calidad o logística.
- Transcripción y análisis de audio en local: la entrada de audio permite construir aplicaciones de dictado o resumen de reuniones que no salen del dispositivo, relevante por cumplimiento de protección de datos.
- Análisis de vídeo local: la entrada de vídeo local habilita casos como vigilancia inteligente o análisis de secuencias en cámaras integradas con SoC Qualcomm, sin streaming a servidores externos.
- Prototipado de aplicaciones de IA en el borde: el SDK Python y la demo web del repositorio permiten validar rápidamente un caso de uso multimodal sobre hardware Qualcomm antes de industrializarlo.
- Educación y demostraciones de inferencia en NPU: el modelo sirve como referencia para comparar latencia y consumo entre ejecución en CPU, GPU y NPU Hexagon en el mismo dispositivo.
- Aplicaciones de privacidad por diseño: al no requerir conexión, encaja en escenarios sanitarios o financieros donde los datos no pueden salir del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- SoCs soportados: QCS8550, QCS9075, QCS8625 y QCS8275 (carpetas `targets/qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`).
- Acelerador: NPU Hexagon integrada en el SoC, mediante QNN 2.48 y Aidlux LMS.
- Requisito de software: dispositivo con Aidlux LMS operativo (`sudo lms check` debe devolver verdadero).
- VRAM: no aplica en el sentido convencional; la memoria utilizada es la RAM/NPU del SoC, y no se documenta el consumo exacto.
- GPU de escritorio (A100, H100, RTX 4090): no soportadas por este paquete, que está compilado para NPU Qualcomm.
- Opciones de despliegue: SDK `pandora_gemma4_e4b` (Python) y demo web del repositorio `APLUX-Pandora/gemma4-e4b-4b-demo`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma4-E4B-4B (APLUX-Pandora) | No disponible (~4B por el nombre) | No disponible | AIDEM (por SoC) | Acuerdo Pandora + Apache-2.0 en ficheros originales | NPU Qualcomm (QCS8550/9075/8625/8275) |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Alternativas multimodales en el borde (p. ej. Qwen2-VL pequeños, Phi-3.5-vision) | No disponible | No disponible | safetensors/GGUF | Licencias variables | CPU/GPU/NPU según runtime |

La comparación cuantitativa con alternativas no es posible con la información disponible: no se publican parámetros, contexto ni benchmarks de esta adaptación. La diferencia principal frente al modelo base es el empaquetado para NPU Qualcomm y la licencia de adaptación.

## Limitaciones y advertencias

- Información técnica muy escasa: la model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar el modelo antes de desplegarlo.
- Distribución atada al hardware: los artefactos AIDEM solo funcionan en los SoC listados; no hay pesos en safetensors ni GGUF para usar en GPU o CPU convencionales.
- Dependencia de Aidlux LMS y QNN 2.48: cambios de versión del runtime o del firmware del dispositivo pueden romper la compatibilidad.
- Licencia de adaptación propia: el acuerdo Pandora se aplica a las contribuciones de APLUX; es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` antes de un uso comercial, y los ficheros originales mantienen Apache-2.0.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de ~4B, es esperable una tasa de alucinación superior a la de modelos mayores, aunque no se aportan datos.
- Sesgos: no documentados.
- Idiomas: no especificados; no se puede garantizar un rendimiento adecuado en castellano sin pruebas.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.
- Sin benchmarks publicados: no es posible comparar su calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Gemma4-E4B-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de demostración y SDK: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo
- Instrucciones de instalación: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo#1-install
- Demo web: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo#3-run-the-web-demo
- API Python: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo/blob/main/examples/README.md
- Licencia de adaptación Pandora: https://huggingface.co/APLUX-Pandora/Gemma4-E4B-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 de los ficheros originales: https://huggingface.co/APLUX-Pandora/Gemma4-E4B-4B/blob/main/LICENSES/Apache-2.0.txt
