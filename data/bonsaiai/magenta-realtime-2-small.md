# bonsaiai/magenta-realtime-2-small

## Resumen

Magenta RealTime 2 small es un modelo de generación de audio musical en tiempo real desarrollado originalmente por Google DeepMind, publicado bajo el identificador `google/magenta-realtime-2`. Genera audio musical estéreo a 48 kHz a partir de una descripción textual de estilo (codificada mediante MusicCoCa), produciendo 25 fotogramas por segundo, lo que lo hace apto para síntesis musical continua y de baja latencia. El modelo base tiene 230 millones de parámetros.

El repositorio `bonsaiai/magenta-realtime-2-small` es una conversión cuantizada del modelo original realizada por bonsaiai, orientada específicamente a la ejecución sobre unidades de procesamiento neuronal (NPU) en hardware de consumo. No se trata de un modelo transformers, llama.cpp u ONNX: los pesos están exportados en formatos propietarios del runtime bonsaiai para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73 y v81) y CPU (Core ML).

Su relevancia radica en que permite ejecutar generación musical por IA directamente en el silicio especializado de portátiles y equipos de sobremesa modernos, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario. El repositorio ocupa 3,6 GB e incluye exportaciones por plataforma con tamaños que van desde 0,02 GB hasta 1,26 GB por paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de audio; componentes MusicCoCa, encoder/decoder SpectroStream, según nombres de exportación) |
| Parámetros totales | 230M (modelo base small) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | lut8 (paletas de búsqueda de 8 bits) y fp16, según los nombres de los artefactos exportados |
| Idiomas soportados | no disponible (la entrada es una descripción de estilo musical, no texto conversacional) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | Exportaciones propietarias bonsaiai: AMD NPU IRON (`.amd-npu2`), Core AI (`.coreai`), Core ML (`.mlpackage`), QNN contexts para Hexagon; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza como modelo de generación de audio en tiempo real. Los nombres de los artefactos exportados revelan una estructura por componentes: un módulo MusicCoCa (tanto para música como para texto), un encoder y un decoder SpectroStream, y módulos denominados "small" (encoder, decoder, temporal y depth). Esta descomposición sugiere una arquitectura de códec neuronal de audio combinada con un modelo generativo condicionado por embeddings de estilo textual.

El modelo base fue desarrollado por Google DeepMind y entrenado para producir audio musical estéreo a 48 kHz con una tasa de 25 fotogramas por segundo. No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión de bonsaiai no reentrena el modelo: únicamente cuantiza y exporta los pesos originales (commit `010aa0dcb0dfd27b24f0ad07b4dad63e8f9521cc`) a los formatos de cada NPU, por lo que las características de entrenamiento son las del modelo de Google.

## Capacidades

- Generación de audio musical estéreo a 48 kHz en tiempo real, a 25 fotogramas por segundo.
- Condicionamiento por descripción textual de estilo musical mediante MusicCoCa.
- Ejecución sobre NPU de consumo: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI, macOS 27 o superior) y Qualcomm Hexagon (Snapdragon X y X2).
- Ejecución de reserva en CPU mediante paquetes Core ML en cualquier sistema operativo que soporte bonsaiai.
- Compilación anticipada por chip en Apple (`coreai-<chip>`: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) para evitar compilación en el primer uso.
- Paquetes QNN precompilados por arquitectura de driver (v73, v81) que evitan descargar el checkpoint y compilar en el dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión ni audio de entrada.

## Casos de uso

- Generación musical en tiempo real en portátiles: el modelo produce audio a 25 fotogramas por segundo sobre la NPU integrada, lo que permite crear música continua mientras se escribe la descripción de estilo, sin GPU dedicada.
- Herramientas creativas de composición asistida: un músico puede iterar descripciones de estilo (género, instrumentación, ambiente) y obtener fragmentos musicales estéreo a 48 kHz para usar como bocetos o capas.
- Desarrollo de aplicaciones de audio en macOS: gracias a la compilación anticipada por chip del Neural Engine (M1 a M5), se puede integrar generación musical en apps nativas con latencia baja y consumo reducido.
- Prototipado en Windows on Arm: los paquetes QNN para Snapdragon X y X2 permiten desplegar generación musical en equipos ARM sin compilación en el dispositivo, útil para demos y validación de producto.
- Investigación en códecs neuronales de audio: la estructura por componentes exportados (MusicCoCa, SpectroStream encoder/decoder) permite estudiar y medir el comportamiento de cada módulo en silicio especializado.
- Despliegue en entornos sin GPU: la ruta Core ML en CPU ofrece una alternativa funcional en cualquier sistema operativo soportado por bonsaiai, útil para servidores ligeros o entornos de CI que validen pipelines de audio.
- Instalaciones interactivas y arte generativo: la generación musical condicionada por texto en tiempo real encaja en instalaciones donde el público modifica el estilo y el audio se regenera al momento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio remite a la tarjeta del modelo original de Google para conocer su calidad y rendimiento, y no incluye métricas propias de la conversión.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB para las rutas AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon.
- Memoria en ejecución: 2,7 GB en AMD XDNA2 y Qualcomm Hexagon; 1,2 GB en Apple Neural Engine.
- Descarga por plataforma: 2,91 GB en AMD XDNA2 y Qualcomm Hexagon; 1,1 GB en Apple Neural Engine.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT no verificado todavía.
- Apple: cualquier Mac con Core AI (macOS 27 o superior), con carpetas por chip para M1 a M5 y sus variantes.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- CPU: paquetes Core ML ejecutados por el propio ejecutor de bonsaiai en cualquier sistema operativo soportado.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-audio generate -m magenta-realtime-2-small`); no compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| magenta-realtime-2-small (esta conversión) | 230M | no disponible | Audio musical estéreo 48 kHz, 25 fps | CC-BY 4.0 | Solo runtime bonsaiai sobre NPU/CPU |
| google/magenta-realtime-2 (original) | 230M (small) | no disponible | Audio musical estéreo 48 kHz | CC-BY 4.0 | Ecosistema original de Google (no detallado) |
| Alternativas de generación musical open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables de la misma categoría con datos verificables, por lo que la comparación se limita al modelo base original frente a esta conversión.

## Limitaciones y advertencias

- Los archivos solo funcionan con el runtime bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers.
- La licencia CC-BY 4.0 exige atribuir a Magenta RealTime 2 de Google DeepMind allí donde se use la música generada; la conversión cuantizada hereda la misma licencia.
- La cuantización a lut8 y fp16 puede degradar la fidelidad del audio respecto a los pesos originales; no se documentan métricas de esa pérdida.
- La ruta Windows mediante XRT para AMD XDNA2 no está verificada; solo Linux está comprobado.
- La ruta QNN depende de la versión del driver del HTP: un driver que no acepte los contextos precompilados obliga al modelo a compilarse en el dispositivo.
- En Mac sin carpeta específica de chip, la primera ejecución requiere compilar `coreai`, lo que añade latencia inicial.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- El modelo genera audio musical; no es un modelo de texto y no debe evaluarse con benchmarks de razonamiento, código o matemáticas.
- El repositorio tiene un uso muy reducido (205 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/magenta-realtime-2-small
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
