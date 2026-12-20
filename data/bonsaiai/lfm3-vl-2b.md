# bonsaiai/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo multimodal de tipo imagen-texto desarrollado originalmente por Liquid AI. Esta ficha corresponde a la conversión publicada por el usuario bonsaiai, que adapta el modelo base `LiquidAI/LFM3-VL-2B` para ejecutarse directamente en unidades de procesamiento neuronal (NPU) de distintos fabricantes: AMD XDNA2 (Ryzen AI), Apple Neural Engine, Qualcomm Hexagon (Snapdragon X y X2) y mediante ggml en Hexagon HTP. El modelo combina un codificador de visión con un modelo de texto cuantizado en tablas de 8 bits y procesa imágenes de 512x512 píxeles.

La relevancia de esta conversión radica en que permite ejecutar inferencia multimodal en hardware de consumo con NPU dedicada, sin necesidad de GPU discreta, con requisitos de memoria que van de 2,7 GB a 4,1 GB según la plataforma. Los pesos completos del modelo base suman 1.728.801.600 parámetros (aproximadamente 1,7 mil millones), y el repositorio ocupa 23,3 GB en total debido a que incluye exportaciones específicas para cada arquitectura de NPU.

Es importante señalar que estos archivos solo funcionan con la herramienta bonsaiai: no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` del repositorio es la lista de contenidos de bonsaiai, no una configuración de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto (codificador de visión + modelo de texto) convertido para NPU; arquitectura interna del base no detallada en la información disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los nombres de carpeta sugieren configuraciones de 64.512 y 128.000 tokens en las exportaciones AMD, pero no se confirma como contexto oficial) |
| Tipos de cuantizacion | Tablas de 8 bits para el modelo de texto; exportaciones AMD etiquetadas como q4 (q4, q4-c64512, q4-c128000); exportación Core AI con LUT de 8 bits (lut8); imágenes de 512x512 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Exportaciones propietarias de bonsaiai por NPU: IRON (amd-xdna2), Core AI (coreai), paquetes QNN (qnn-v73, qnn-v81), ggml-hexagon; tablas en safetensors (`any/tables.safetensors`) |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la conversión para NPU, no a la arquitectura interna del modelo base. Se sabe que LFM3-VL-2B combina un codificador de visión que procesa imágenes de 512x512 con un modelo de texto cuantizado en tablas de 8 bits. El modelo base fue desarrollado por Liquid AI y esta conversión se realizó sobre el commit `23387beda43c60310348e83e25f78f33c3140d3a` de `LiquidAI/LFM3-VL-2B`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo base como decodificación especulativa o atención lineal. La conversión de bonsaiai sí incorpora elementos técnicos propios: exportaciones IRON para AMD XDNA2, compilación Core AI para Apple Neural Engine (con variantes precompiladas por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d), contextos QNN precompilados por versión de HTP (v73 para Snapdragon X, v81 para Snapdragon X2) y empaquetado ggml para Hexagon.

## Capacidades

- Generación de texto a partir de imágenes (pipeline image-text-to-text), con entrada visual de 512x512 píxeles.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Inferencia en NPU sin GPU discreta en plataformas AMD Ryzen AI, Apple Silicon y Qualcomm Snapdragon.
- Ejecución en Linux (verificado en AMD) y Windows on Arm (Qualcomm); macOS 27 y posteriores para Apple Neural Engine.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del no especificado.

## Casos de uso

- Asistente visual en portátil con NPU AMD Ryzen AI: el modelo se ejecuta en la XDNA2 con 3,5 GB de memoria y descarga de 2,76 GB, permitiendo descripción de imágenes y preguntas visuales sin GPU dedicada ni conexión a la nube.
- Aplicaciones de escritorio en macOS con Apple Neural Engine: con 2,7 GB de memoria y 2,65 GB de descarga, se puede integrar en apps nativas que requieran comprensión de imágenes en local, aprovechando la compilación Core AI por chip.
- Procesamiento de documentos escaneados en Windows on Arm: los paquetes QNN para Snapdragon X y X2 (4,46 GB cada uno) permiten ejecutar el modelo en equipos Copilot+ PC sin compilación previa.
- Clasificación y etiquetado de imágenes en entornos con restricciones de privacidad: al ejecutarse íntegramente en la NPU local, los datos visuales no salen del dispositivo, lo que resulta adecuado para sectores con requisitos de confidencialidad.
- Prototipado de interfaces conversacionales multimodales: la etiqueta `conversational` y el soporte multi-turno permiten construir demos de chat con imágenes en hardware de consumo.
- Evaluación de modelos en NPU para investigación: el repositorio facilita comparar el rendimiento de LFM3-VL-2B en distintas plataformas (AMD, Apple, Qualcomm) mediante la misma herramienta bonsaiai.
- Integración en pipelines de visión por computador de bajo consumo: el tamaño de 1,7 mil millones de parámetros y las cuantizaciones de 8 bits lo hacen viable en dispositivos con 8 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 3,5 GB de memoria en ejecución, 2,76 GB de descarga; carpetas `amd-xdna2`; Linux verificado, Windows mediante XRT no verificado todavía.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): 2,7 GB de memoria, 2,65 GB de descarga; carpetas `coreai` y `coreai-<chip>`.
- Qualcomm Hexagon NPU (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2, Windows on Arm): 4,1 GB de memoria, 5,69 GB de descarga.
- Qualcomm Hexagon mediante ggml (cualquier HTP, archivo GGUF): 4,1 GB de memoria, 5,69 GB de descarga; carpeta `ggml-hexagon`.
- No cabe en GPU consumer convencional mediante estos archivos: la ejecución está restringida a NPU con la herramienta bonsaiai.
- Opciones de despliegue: exclusivamente bonsaiai (`bonsaiai-chat -m LFM3-VL-2B`); no compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B (bonsaiai, esta ficha) | 1.728.801.600 | no disponible | lfm-open-1.0 (comercial < 10 M USD) | Solo NPU vía bonsaiai |
| LiquidAI/LFM3-VL-2B (base) | 1.728.801.600 | no disponible | lfm-open-1.0 | Hugging Face, formato original |
| Otros modelos imagen-texto de ~2B | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva: comparten parámetros y licencia, pero la versión de bonsaiai está cuantizada y restringida a ejecución en NPU, mientras que el modelo base se distribuye en su formato original para uso general.

## Limitaciones y advertencias

- Los archivos solo funcionan con la herramienta bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuración de transformers.
- La licencia lfm-open-1.0 restringe el uso comercial a empresas o grupos con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere autorización.
- Al ser una conversión cuantizada derivada de los pesos originales, hereda la misma licencia.
- La resolución de entrada visual está fijada en 512x512 píxeles, lo que limita el detalle en imágenes de alta resolución.
- No se documentan idiomas soportados ni sesgos conocidos.
- No hay datos de benchmarks que permitan evaluar la calidad de la cuantización frente al modelo base.
- La ejecución en Windows mediante XRT para AMD no está verificada.
- El repositorio ocupa 23,3 GB, aunque cada máquina descarga solo la carpeta correspondiente a su NPU.
- Riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
