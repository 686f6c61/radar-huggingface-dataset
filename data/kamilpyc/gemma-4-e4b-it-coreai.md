# KamilPyc/gemma-4-E4B-it-coreai

## Resumen

Gemma 4 E4B it Core AI es una conversión comunitaria del modelo Gemma 4 E4B instruct de Google DeepMind, empaquetada como un único archivo LiteRT-LM para ejecutarse en Macs con Apple silicon. A diferencia de una conversión convencional, el decodificador de texto se despliega sobre la Apple Neural Engine (ANE) y la torre de visión sobre la GPU, aprovechando la aceleración nativa de macOS 27 en adelante.

El modelo es multimodal de entrada (texto e imagen, sin audio), con una ventana de contexto de 8.192 tokens y un peso en disco de 4,0 GB, de los cuales la ANE retiene 3,0 GB en memoria. Incluye además el pequeño *drafter* de Google para decodificación especulativa, lo que acelera la generación de texto a costa de un mayor consumo de memoria.

Su relevancia radica en que permite inferencia totalmente local y *on-device* de un modelo de razonamiento visual de la familia Gemma 4 sin depender de la nube, algo útil para aplicaciones de privacidad en escritorio. No es una publicación oficial de Google: el modelo base no se ha reentrenado, solo se ha exportado y compilado con herramientas de LiteRT y Core AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto en Apple Neural Engine, codificador visual en GPU); no se detalla si es denso o MoE en la informacion disponible |
| Parametros totales | No disponible (la nomenclatura E4B sugiere ~4B efectivos, sin confirmar en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | QAT (quantization-aware training) del modelo base; pesos del decodificador cuantizados para ANE (formato interno del `.litertlm`, no se especifica el esquema exacto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico de 4,0 GB; SHA-256 `3862afc9a59a1e826a26548f4af3bf245a054be44bf59b27b6e1c68ec3c5e3e9` |

## Arquitectura y entrenamiento

El modelo es una exportación del checkpoint `google/gemma-4-E4B-it-qat-mobile-transformers` (commit `8e3ac78f1a4a97c19f5f194ab362a2206f71d961`), un modelo multimodal de la familia Gemma 4 de Google DeepMind entrenado con QAT para despliegue móvil. La conversión se realizó con `litert-torch` y se compiló con el compilador de Core AI incluido en `ai-edge-litert` (builds nocturnos del 25–26 de diciembre de 2026). El diseño sigue el mismo layout que el archivo Core AI oficial de Google para Gemma 4 E2B.

La inferencia está particionada por dispositivo: el decodificador de texto corre sobre la Apple Neural Engine (`--backend=npu`) y la torre de visión sobre la GPU (`--vision-backend=gpu`). Se acompaña de un *drafter* (`google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant`) convertido con los scripts del directorio `recipe/`, que sugiere los siguientes tokens para que E4B los verifique mediante decodificación especulativa. No hay datos públicos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no confirmados en la model card).
- Comprensión de imágenes: descripción, razonamiento visual y lectura de texto en capturas o fotos.
- Razonamiento multi-paso y aritmética básica (evidencia en los tests propios del autor).
- Seguimiento de instrucciones y respuestas a preguntas factuales de uso cotidiano.
- Recuperación de información enterrada en prompts largos (probado con un prompt de 7.169 tokens).
- Decodificación especulativa con *drafter* integrado para acelerar la generación.
- Inferencia totalmente local sin conexión a la red.
- No incluye capacidades de audio ni de generación de imágenes.

## Casos de uso

- Asistente de escritorio privado en Mac: consultas de texto sin enviar datos a la nube, aprovechando que todo el cómputo ocurre en Apple silicon y que el modelo cabe en 4,0 GB en disco.
- Descripción y lectura de capturas de pantalla: el pipeline `image-text-to-text` permite pasar una imagen como adjunto (`--attachment=photo.jpg`) y obtener una descripción o extraer datos, útil para herramientas de accesibilidad o automatización de escritorio.
- Análisis de documentos con contexto medio: con 8.192 tokens de ventana y capacidad probada de localizar hechos enterrados al inicio, medio y final de un prompt de 7.169 tokens, es adecuado para resumir informes o buscar datos en contratos y fichas técnicas.
- Generación de código y listas en local: la decodificación especulativa acelera la salida predecible, por lo que es viable para autocompletar plantillas, configuraciones YAML o snippets en un IDE sin salir de la máquina.
- Automatización con instrucciones encadenadas: los tests de seguimiento de instrucciones (15/15) y aritmética (20/20) lo hacen apto para scripts de agentes sencillos en escritorio que combinen lectura de imágenes y generación de texto.
- Prototipado de aplicaciones on-device: desarrolladores que quieran evaluar inferencia ANE en macOS antes de invertir en infraestructura en la nube pueden probar el modelo con el CLI de `litert-lm-nightly`.
- Tareas educativas o de soporte técnico offline: cuestionarios de razonamiento y respuestas factuales sin conexión, con la advertencia de verificar resultados críticos.

## Benchmarks y rendimiento

Tests propios del autor (ejecutados una sola vez, sin detalles del protocolo):

| Test | Gemma 4 E4B Core AI | Gemma 4 E2B Core AI (oficial) |
|---|---|---|
| Razonamiento | 17/20 | 11/20 |
| Aritmética | 20/20 | 19/20 |
| Hechos cotidianos | 25/25 | 24/25 |
| Seguimiento de instrucciones | 15/15 | 15/15 |

Mediciones de inferencia en un MacBook Pro M4 Pro, 48 GB, con *drafter* activado:

| Metrica | Valor |
|---|---|
| Velocidad de escritura | 35 tokens/s |
| Velocidad de lectura (prefill) | 1.530 tokens/s |
| Primer token (prompt vacío) | 0,39 s |
| Primer token con prompt de 7.169 tokens | 4,3 s |
| Lectura de texto en imágenes | 34/36 palabras |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Las cifras anteriores son evaluaciones internas del autor, no benchmarks estándar.

## Requisitos de hardware

- Memoria en ANE: 3,0 GB aproximadamente; descarga en disco: 4,0 GB.
- Hardware mínimo: Apple silicon con macOS 27 o posterior. La única máquina de prueba reportada es un MacBook Pro M4 Pro con 48 GB de RAM unificada.
- GPU dedicadas (A100, H100, RTX 4090) no aplican: el formato `.litertlm` y el backend Core AI son específicos de Apple silicon.
- Despliegue: CLI de `litert-lm-nightly` (probado con `0.22.0.dev20261225`) y paquete `ai-edge-litert-sdk-apple-coreai-nightly` (probado con `2.6.0.dev20261225`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 35 tokens/s de generación, 1.530 tokens/s de prefill y 0,39 s hasta el primer token (4,3 s con un prompt de 7.169 tokens). La primera carga puede tardar alrededor de un minuto mientras macOS prepara el modelo; después, unos pocos segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (test interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it Core AI (este) | No disponible (E4B) | 8.192 | 17/20 | Apache 2.0 | HF, conversión comunitaria |
| Gemma 4 E2B Core AI | No disponible (E2B) | No disponible | 11/20 | Apache 2.0 | Archivo oficial de Google |
| Gemma 4 E4B it QAT mobile | No disponible (E4B) | No disponible | No disponible | Apache 2.0 | HF (`google/gemma-4-E4B-it-qat-mobile-transformers`) |

La diferencia principal frente a E2B es el mayor rendimiento en razonamiento (17/20 frente a 11/20) y en lectura de texto en imágenes (34/36 frente a 36/36 de E2B, donde E2B gana ligeramente). Frente a la versión original en transformers, la conversión gana aceleración nativa en ANE a cambio de atarse al ecosistema Core AI de Apple.

## Limitaciones y advertencias

- **Legibilidad de texto en imágenes:** falla al leer nombres; acertó 34 de 36 palabras y confundió nombres de modelo en una captura real.
- **Audio:** no incluido.
- **Plataforma única:** solo probado en un MacBook Pro M4 Pro; el rendimiento en otras configuraciones de Apple silicon no está documentado.
- **Idiomas:** no se especifican idiomas soportados; la documentación y los prompts del autor están en inglés, por lo que el uso en castellano no está verificado.
- **Alucinaciones:** como cualquier modelo de lenguaje, puede equivocarse; el autor recomienda verificar las respuestas críticas.
- **Licencia:** Apache 2.0, con la licencia de Gemma 4 de Google DeepMind asociada al modelo base. Conviene revisar ambos documentos antes de uso comercial.
- **Mantenimiento:** es una conversión comunitaria, no oficial; depende de builds nocturnos de LiteRT-LM y Core AI, por lo que puede romperse con actualizaciones.
- **Contexto:** 8.192 tokens limita tareas que requieran analizar documentos largos o historiales de conversación extensos.

## Enlaces

- Hugging Face: https://huggingface.co/KamilPyc/gemma-4-E4B-it-coreai
- Modelo base (QAT mobile): https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Modelo base (drafter q4_0): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Grafica comparativa E2B vs E4B: https://huggingface.co/KamilPyc/gemma-4-E4B-it-coreai/blob/main/images/e2b-vs-e4b.png
