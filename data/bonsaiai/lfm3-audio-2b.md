# bonsaiai/LFM3-Audio-2B

## Resumen

LFM3-Audio-2B es un modelo multimodal de audio a texto desarrollado originalmente por Liquid AI. Esta ficha corresponde a la conversión publicada por bonsaiai, orientada a ejecutar el modelo en unidades de procesamiento neuronal (NPU) de distintos fabricantes en lugar de en GPU convencionales. El modelo combina un codificador de audio con un modelo de lenguaje de aproximadamente 1.730 millones de parámetros y procesa clips de audio de hasta 30 segundos, devolviendo respuestas en texto.

La versión de bonsaiai no es un modelo transformable estándar: los archivos solo funcionan con la librería bonsaiai y están empaquetados por plataforma (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon). El repositorio ocupa 15,3 GB e incluye exportaciones cuantizadas y tablas de embeddings compartidas. La licencia es lfm-open-1.0, que restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

Su relevancia radica en que permite ejecutar un modelo de audio-texto de 2B en NPUs de portátiles y equipos de escritorio con 8 GB de memoria, sin necesidad de GPU dedicada, lo que abre la inferencia local de audio en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Liquid AI; esta version es una exportacion cuantizada para NPU) |
| Parametros totales | 1.728.801.600 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (audio de hasta 30 segundos por clip) |
| Tipos de cuantizacion | Exportaciones por plataforma: AMD NPU (IRON), Core AI (Apple), QNN (Qualcomm), ggml-hexagon; tablas en 8 bits segun la model card |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Formatos propietarios de bonsaiai por plataforma (IRON, Core AI, QNN, ggml-hexagon) y safetensors para tablas compartidas; no es GGUF estandar ni ONNX |

## Arquitectura y entrenamiento

El modelo base es LFM3-Audio-2B de Liquid AI, que integra un codificador de audio con un modelo de lenguaje de aproximadamente 1.730 millones de parámetros. La model card de esta conversión no detalla la arquitectura interna del transformer ni los datos de entrenamiento, y remite a la ficha original de LiquidAI/LFM3-Audio-2B para esa información. Esta versión de bonsaiai es una conversión cuantizada de los pesos originales (commit 2d6c1f99c129b3ef07a8d168bc0ff08e2bdb93f1), con tablas en 8 bits y exportaciones específicas para cada NPU.

La innovación técnica principal de este repositorio es el empaquetado por plataforma: cada carpeta contiene el modelo compilado o exportado para un acelerador concreto (IRON para AMD XDNA2, Core AI para Apple Neural Engine, paquetes QNN para Hexagon v73 y v81, y un paquete ggml-hexagon), de modo que el dispositivo descarga solo la variante que su NPU puede ejecutar y evita compilar en tiempo de ejecución. Las tablas de embeddings y el tokenizer se comparten en la carpeta `any`.

## Capacidades

- Conversión de audio a texto: transcripción y comprensión de clips de audio de hasta 30 segundos.
- Generación de respuestas en texto a partir de entrada de audio.
- Conversación multiturno (etiqueta `conversational` en el Hub).
- Ejecución en NPU de AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine y Qualcomm Hexagon.
- Soporte de síntesis de voz mediante el módulo independiente bonsaiai-audio tts (no incluido en este repositorio).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción local en portátiles con NPU: en equipos Ryzen AI o Mac con Neural Engine se puede transcribir audio de hasta 30 segundos por clip sin GPU dedicada, usando 2,6-3,3 GB de memoria.
- Asistentes de voz en aplicaciones de escritorio: el modelo recibe audio y devuelve texto, lo que permite integrarlo en interfaces conversacionales locales junto con un módulo TTS externo.
- Procesamiento de notas de voz en Windows on Arm: mediante los paquetes QNN o ggml-hexagon se puede transcribir dictado y mensajes de voz en equipos Snapdragon X.
- Análisis de audio en entornos sin conexión: al ejecutarse íntegramente en NPU local, es adecuado para escenarios con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Clasificación y resumen de clips cortos: con clips de hasta 30 segundos, el modelo puede generar descripciones textuales de fragmentos de audio en pipelines de catalogación.
- Prototipado de aplicaciones de audio-texto en macOS: la exportación Core AI permite probar flujos de audio a texto en Mac con macOS 27 o posterior sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,6 GB en AMD XDNA2 y Apple Neural Engine; 3,3 GB en Qualcomm Hexagon (QNN y ggml-hexagon).
- Máquina mínima: 8 GB de memoria en todas las plataformas soportadas.
- Descarga: 2,79 GB en AMD XDNA2, 2,51 GB en Apple Neural Engine, 5,59 GB en Qualcomm Hexagon.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux comprobado, Windows mediante XRT no comprobado.
- Apple: Neural Engine en Mac con Core AI; macOS 27 y posteriores; carpetas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) en Windows on Arm; también vía ggml-hexagon para cualquier HTP.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-chat -m LFM3-Audio-2B`); no es compatible con vLLM, llama.cpp estándar, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/LFM3-Audio-2B (esta ficha) | 1,73 B | No disponible (audio hasta 30 s) | NPU (AMD, Apple, Qualcomm) | lfm-open-1.0 | Hugging Face, solo con bonsaiai |
| LiquidAI/LFM3-Audio-2B | 1,73 B | No disponible | GPU/CPU via transformers | lfm-open-1.0 | Hugging Face |
| Otros modelos audio-texto de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia clave frente al modelo original de Liquid AI es el destino de ejecución: la versión de bonsaiai está empaquetada para NPUs y no funciona con transformers ni llama.cpp, mientras que el modelo base está pensado para inferencia convencional.

## Limitaciones y advertencias

- Los archivos solo funcionan con la librería bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- La licencia lfm-open-1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares (grupo completo); por encima de ese umbral se requiere permiso de Liquid AI.
- El audio se limita a clips de hasta 30 segundos; no se documenta manejo de audio más largo.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación en la documentación disponible.
- El soporte en Windows para AMD XDNA2 mediante XRT no está comprobado según la model card.
- Las exportaciones Core AI requieren macOS 27 o posterior y compilan en el primer uso si no existe carpeta específica del chip.
- El repositorio ocupa 15,3 GB, aunque cada dispositivo descarga solo la variante que necesita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
