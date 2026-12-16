# bonsaiai/MOSS-SoundEffect-v2.0-lut8

## Resumen

MOSS-SoundEffect-v2.0-lut8 es una conversión cuantizada del modelo de generación de efectos de sonido OpenMOSS-Team/MOSS-SoundEffect-v2.0, publicada por el usuario bonsaiai. El modelo original genera hasta 30 segundos de audio mono a 48 kHz a partir de una descripción textual (text-to-audio), y esta variante lo adapta para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm mediante el runtime propio `bonsaiai`.

La cuantización aplicada es "lut8" sobre el codificador de texto, dejando 5 de sus 28 capas en fp16, lo que reduce el peso a unos 2.800 millones de parámetros y permite ejecución en máquinas con 8 GB de memoria. El repositorio incluye exportaciones específicas por plataforma (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon vía QNN y ggml) y no es compatible con transformers, llama.cpp ni ONNX.

Es relevante porque demuestra la viabilidad de llevar modelos generativos de audio a NPUs de consumo (Ryzen AI, Apple Silicon, Snapdragon X), un nicho emergente para aplicaciones de audio en tiempo real en portátiles y dispositivos ARM sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base text-to-audio; el repo indica codificador de texto de 28 capas, DiT y DAC, sin detallar arquitectura completa) |
| Parametros totales | 2.802.747.520 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | lut8 (codificador de texto, 5 de 28 capas en fp16); fp16 en DAC; bf16 en tablas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, exportaciones Core AI, IRON (AMD) y QNN (Qualcomm) |

## Arquitectura y entrenamiento

El modelo base MOSS-SoundEffect-v2.0 es un sistema text-to-audio que, según los ficheros del repositorio, combina al menos tres componentes: un codificador de texto (28 capas, cuantizado a lut8 con 5 capas en fp16), un DiT (Diffusion Transformer) también en lut8 y un decodificador DAC (fp16). Esta estructura es coherente con un pipeline de difusión latente condicionada por texto, típico de los modelos de generación de audio modernos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio derivado remite explícitamente a la ficha del modelo original para detalles de entrenamiento y rendimiento, y no aporta datos propios. La innovación técnica destacable de esta variante es la cuantización lut8 y el empaquetado por plataforma NPU (IRON para AMD, Core AI para Apple, QNN y ggml para Qualcomm), que permite ejecutar el modelo sin conversión previa en el dispositivo.

## Capacidades

- Generación de efectos de sonido a partir de texto (text-to-audio), hasta 30 segundos de audio mono a 48 kHz.
- Ejecución en NPU de consumo: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27+) y Qualcomm Hexagon (Snapdragon X y X2).
- Empaquetado multiplataforma con carpetas específicas por NPU y detección automática por parte del runtime `bonsaiai`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Efectos de sonido para videojuegos indie: el modelo puede generar SFX (impactos, ambientes, pasos) a partir de prompts textuales en un portátil con NPU, sin GPU dedicada, integrándose en pipelines de assets procedurales.
- Prototipado de diseño sonoro en postproducción: generación rápida de hasta 30 s de audio 48 kHz mono para maquetas de escenas antes de la grabación final.
- Aplicaciones de accesibilidad en dispositivos ARM: creación de alertas y ambientes sonoros personalizados en Windows on Arm o macOS, aprovechando la NPU para no consumir batería de GPU.
- Herramientas de creación de contenido para redes: generación bajo demanda de efectos breves en aplicaciones de edición ligera que corren en equipos sin GPU.
- Sistemas de notificación contextual en vehículos o domótica: síntesis de avisos sonoros adaptados al contexto, ejecutada localmente en NPU por privacidad y latencia.
- Investigación en despliegue de modelos generativos en NPU: banco de pruebas para estudiar cuantización lut8 y exportación a IRON, Core AI y QNN en entornos académicos o de evaluación de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio derivado remite a la ficha del modelo original para evaluar su calidad, y no incluye métricas propias (FAD, MOS, etc.).

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB según la model card.
- Memoria en ejecución: 2,1 GB en Apple Neural Engine; 5 GB en AMD Ryzen AI NPU y en Qualcomm Hexagon.
- Descarga por plataforma: 5,75 GB (AMD XDNA2), 3,96 GB (Core AI), 6,91 GB (QNN v73/v81 y ggml-hexagon).
- GPUs compatibles: no aplica; el modelo está empaquetado exclusivamente para NPUs (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon). No se indica soporte para CUDA, ROCm ni Metal GPU.
- Cabe en hardware de consumo con NPU: portátiles con Ryzen AI (Strix Point y posteriores), cualquier Mac con Core AI (macOS 27+) y equipos Windows on Arm con Snapdragon X o X2.
- Despliegue: exclusivamente mediante el runtime `bonsaiai` (`bonsaiai-audio generate -m MOSS-SoundEffect-v2.0-lut8`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue NPU | Notas |
|---|---|---|---|---|---|
| MOSS-SoundEffect-v2.0-lut8 (este) | 2.802.747.520 | No disponible | Apache-2.0 | Si (AMD, Apple, Qualcomm) | Cuantizacion lut8, runtime bonsaiai |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 | No disponible | No disponible | Apache-2.0 | No documentado | Modelo base sin cuantizar |
| Alternativas de text-to-audio (p. ej. AudioLDM, Stable Audio) | No disponible | No disponible | Variable | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo funciona con el runtime `bonsaiai`; no es un modelo de transformers, llama.cpp ni ONNX, y `config.json` no sigue el formato de transformers.
- La cuantización lut8 puede degradar la fidelidad del audio respecto al modelo base; no se han publicado métricas comparativas.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio puede producir artefactos o contenidos inesperados.
- Riesgo de alucinación sonora: los prompts pueden generar efectos distintos a los descritos; no hay evaluación publicada.
- No se documentan idiomas soportados ni limitaciones de contexto del codificador de texto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo derivado hereda la licencia del original; conviene verificar los términos del modelo base.
- El soporte de Windows para AMD XDNA2 a través de XRT no está verificado según la model card.
- El repositorio tiene 330 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0-lut8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
