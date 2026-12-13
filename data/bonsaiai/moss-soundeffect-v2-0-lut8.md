# bonsaiai/MOSS-SoundEffect-v2.0-lut8

## Resumen

MOSS-SoundEffect-v2.0-lut8 es una conversión cuantizada del modelo OpenMOSS-Team/MOSS-SoundEffect-v2.0, un sistema de síntesis de efectos de sonido a partir de texto (text-to-audio) desarrollado originalmente por el equipo OpenMOSS. Esta variante, publicada por el usuario bonsaiai, no es un modelo ejecutable con transformers, llama.cpp ni ONNX: es un paquete de pesos convertidos específicamente para su ejecución en unidades de procesamiento neuronal (NPU) mediante la librería propietaria bonsaiai.

El modelo genera hasta 30 segundos de audio mono a 48 kHz a partir de una descripción textual, empleando una arquitectura de difusión con un codificador de texto (text encoder) cuantizado en formato lut8, donde 5 de sus 28 capas permanecen en fp16. El repositorio incluye exportaciones específicas para NPUs de AMD (XDNA2, presente en Ryzen AI Strix Point y posteriores), Apple Neural Engine (Core AI, macOS 27 o superior) y Qualcomm Hexagon (qnn-v73 y qnn-v81, para Windows on Arm).

La relevancia de esta ficha radica en que ilustra un patrón creciente de distribución de modelos: conversiones precompiladas para hardware de inferencia en el borde (edge), con licencia Apache-2.0 heredada del modelo base, y con un tamaño de repositorio de 22,1 GB que contiene múltiples exportaciones por plataforma. No se trata de un modelo de lenguaje sino de un modelo generativo de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de audio text-to-audio basado en difusión (DiT) con codificador de texto y decodificador DAC; pesos convertidos para NPU mediante bonsaiai |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; genera hasta 30 s de audio) |
| Tipos de cuantizacion | lut8 (lookup table de 8 bits) en el codificador de texto, con 5 de 28 capas en fp16; exportaciones fp16 para el decodificador DAC |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tablas), exportaciones propietarias bonsaiai: IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon |
| Tamano del repositorio | 22,1 GB |
| Modelo base | OpenMOSS-Team/MOSS-SoundEffect-v2.0 (commit e35df4d82fbe87fcd5d14e5d100e349c0c3c076d) |
| Pipeline | text-to-audio |
| Libreria | bonsaiai |

## Arquitectura y entrenamiento

El modelo base MOSS-SoundEffect-v2.0 emplea una arquitectura de difusión con un transformer (DiT) como generador principal, un codificador de texto para procesar la descripción de entrada y un decodificador de audio DAC (Descript Audio Codec) para convertir las representaciones latentes en forma de onda a 48 kHz. Esta variante lut8 sustituye parte de la precisión del codificador de texto por tablas de búsqueda de 8 bits (lut8), manteniendo 5 de las 28 capas en fp16 para preservar calidad, lo que reduce el peso y permite ejecución en NPUs con memoria limitada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión remite a la del modelo original. La innovación técnica destacable de esta variante no está en el entrenamiento sino en el despliegue: exportaciones precompiladas por arquitectura de NPU (IRON para AMD, Core AI para Apple, QNN para Qualcomm), con compilación anticipada (ahead-of-time) en el caso de Apple por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d), de modo que el dispositivo no necesita compilar ni descargar el checkpoint original.

## Capacidades

- Generación de efectos de sonido a partir de texto: produce hasta 30 segundos de audio mono a 48 kHz desde una descripción textual.
- Ejecución en NPU: diseñado específicamente para inferencia en unidades neuronales de AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon, no para GPU convencional ni CPU.
- Cuantización lut8: reduce el peso del codificador de texto manteniendo parte de las capas en fp16.
- Descarga selectiva por plataforma: bonsaiai descarga solo la carpeta correspondiente al NPU de la máquina (por ejemplo, `amd-xdna2/*`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de audio, no de lenguaje.
- Capacidades multilingües: no disponibles (no se documenta el soporte de idiomas en la descripción de entrada).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Diseño de sonido para videojuegos: generar efectos de sonido cortos (hasta 30 s) a partir de descripciones textuales en el propio dispositivo, sin depender de la nube, gracias a la ejecución en NPU con 5 GB de memoria en AMD y Qualcomm o 2,1 GB en Apple.
- Postproducción de audio en portátiles: integrar la generación de efectos en flujos de edición sobre Macs con Apple Neural Engine (M1 a M5), donde el modelo ocupa 2,1 GB en ejecución y se compila la primera vez.
- Prototipado rápido de efectos para podcasts: generar variaciones de sonidos ambientales o de interfaz mediante descripciones de texto, con latencia baja al ejecutarse en hardware local.
- Aplicaciones de accesibilidad: producir señales sonoras personalizadas bajo demanda en dispositivos Windows on Arm con Snapdragon X o X2, sin conexión a internet.
- Investigación en modelos generativos de audio en el borde: evaluar el impacto de la cuantización lut8 frente a fp16 en la calidad del audio generado, comparando las exportaciones por plataforma incluidas en el repositorio.
- Demostraciones y entornos con restricciones de privacidad: al ejecutarse íntegramente en local sobre NPU, los prompts y el audio generado no salen del dispositivo, lo que resulta adecuado para entornos sanitarios o industriales.
- Generación de efectos para entornos de realidad extendida (XR): crear sonidos de interacción en tiempo real en dispositivos con Snapdragon X2 (qnn-v81) o Ryzen AI, donde el consumo energético de la NPU es menor que el de una GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión remite explícitamente a la del modelo base (OpenMOSS-Team/MOSS-SoundEffect-v2.0) para conocer su rendimiento, y no incluye métricas comparativas propias.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- AMD Ryzen AI NPU (XDNA2: Strix Point y posteriores): 5 GB de memoria en ejecución, 5,75 GB de descarga; carpeta `amd-xdna2`; Linux verificado, Windows a través de XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o superior): 2,1 GB de memoria en ejecución, 3,96 GB de descarga; carpetas `coreai` y `coreai-<chip>`.
- Qualcomm Hexagon NPU (qnn-v73: Snapdragon X; qnn-v81: Snapdragon X2): 5 GB de memoria en ejecución, 5,75 GB de descarga; Windows on Arm.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el modelo no está pensado para GPU ni para CUDA.
- Opciones de despliegue: exclusivamente la librería bonsaiai (comando `bonsaiai-audio generate -m MOSS-SoundEffect-v2.0-lut8`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-SoundEffect-v2.0-lut8 (esta ficha) | Difusión text-to-audio, cuantizado lut8 para NPU | No disponible | Hasta 30 s de audio a 48 kHz | Apache-2.0 | Hugging Face, solo con bonsaiai |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 | Difusión text-to-audio original | No disponible | Hasta 30 s de audio a 48 kHz | Apache-2.0 | Hugging Face, formato transformers |
| Otros modelos text-to-audio de la familia MOSS | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales (por ejemplo, alternativas de síntesis de efectos de sonido de otros autores) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia total de la librería bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un config de transformers sino la lista de contenidos del repositorio.
- No es un modelo de lenguaje: no admite tool calling, agentes, razonamiento multi-paso ni generación de texto; su única tarea es text-to-audio.
- Idiomas soportados no documentados: se desconoce si las descripciones textuales admiten idiomas distintos del inglés.
- Riesgo de alucinación auditiva: como modelo generativo, puede producir efectos de sonido que no correspondan fielmente a la descripción, aunque no se han publicado métricas al respecto.
- Restricciones de hardware: requiere una NPU soportada (AMD XDNA2, Apple Neural Engine con Core AI en macOS 27+, o Qualcomm Hexagon v73/v81); no se ejecuta en GPU convencionales ni en CPU.
- Cobertura de plataformas incompleta: Windows a través de XRT en AMD no está verificado; los Macs sin carpeta específica de su chip deben compilar `coreai` la primera vez.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el usuario debe verificar las condiciones del modelo original y de la librería bonsaiai.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Tamaño de descarga considerable (hasta 5,75 GB en AMD y Qualcomm) para un modelo que genera audio de hasta 30 segundos.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0-lut8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: e35df4d82fbe87fcd5d14e5d100e349c0c3c076d
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
