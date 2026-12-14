# anan19990108/qwen2.5-1.5b-aimet-w4-12k

## Resumen

El repositorio `anan19990108/qwen2.5-1.5b-aimet-w4-12k` no contiene un modelo descargable, sino notas de compilación (build notes) de un proceso de exportación del modelo Qwen2.5-1.5B-Instruct al formato AIMET W4 con una longitud de contexto de 12.288 tokens, orientado a los runtimes Genie y QAIRT de Qualcomm. Lo publica el usuario anan19990108 bajo licencia Apache 2.0 y con etiquetas que lo clasifican explícitamente como trabajo en curso e investigación.

El interés del repositorio es documental: registra la validación de contexto del modelo base y la exportación a ONNX mediante AIMET, así como el envío de trabajos de compilación a AI Hub. El estado final registrado es "subida o compilación en curso", y ni los datos ONNX intermedios, ni las codificaciones AIMET, ni el bundle Genie final están disponibles para descarga.

Se trata, por tanto, de una ficha de referencia sobre un artefacto de cuantización para despliegue en hardware Qualcomm, no de un modelo entrenado de forma independiente. El modelo subyacente es Qwen2.5-1.5B-Instruct, desarrollado por Alibaba Qwen, con 1.500 millones de parámetros y una ventana nativa de 32.768 tokens, de la que aquí se documenta una variante recortada a 12.288 tokens para el export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); export a ONNX con cuantización AIMET W4 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 12.288 tokens en el export documentado (el modelo base soporta 32.768) |
| Tipos de cuantizacion | W4 (pesos de 4 bits) mediante AIMET; detalles de activaciones no disponibles |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos descargables; el proceso documenta export ONNX + encodings AIMET + bundle Genie/QAIRT |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. La arquitectura corresponde a Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar y ventana nativa de 32.768 tokens. Sobre ese modelo base se aplicó un pipeline de cuantización: validación de contexto, exportación a ONNX y codificación de pesos en 4 bits con AIMET, con el objetivo de generar un artefacto ejecutable en los runtimes Genie y QAIRT de Qualcomm.

La innovación técnica del repositorio, en la medida en que puede inferirse de las notas, es la reducción de la ventana de contexto a 12.288 tokens para hacer viable el export y la compilación en AI Hub. No se detallan la composición del dataset de calibración, el esquema de cuantización de activaciones ni si se aplicó algún ajuste posterior al export. Tampoco se especifica si el proceso llegó a completarse.

## Capacidades

- Las capacidades funcionales son las del modelo base Qwen2.5-1.5B-Instruct: generación de texto, razonamiento básico, código y matemáticas a escala de 1.500 millones de parámetros.
- Soporte de tool calling y function calling heredado del modelo Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno dentro de la ventana de 12.288 tokens del export.
- Capacidades multilingües del modelo base (no verificadas en esta variante cuantizada).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Advertencia: al no haber artefacto descargable, ninguna de estas capacidades puede validarse en la variante AIMET W4.

## Casos de uso

- Despliegue en dispositivos edge con aceleradores Qualcomm: el export W4 a Genie/QAIRT está pensado para ejecutar el modelo en SoC con NPU Hexagon, donde la cuantización a 4 bits reduce el ancho de banda de memoria y el consumo energético.
- Asistentes locales en movilidad: con 1.500 millones de parámetros y contexto de 12.288 tokens, el modelo puede gestionar conversaciones multi-turno en aplicaciones de smartphone sin conexión.
- Generación de código asistida en IDE de escritorio: el modelo base soporta instrucciones y tool calling, adecuado para autocompletado y explicación de fragmentos en entornos con recursos limitados.
- Clasificación y extracción de información en pipelines embebidos: tareas de etiquetado, resumen y extracción de entidades sobre documentos de hasta 12.000 tokens en dispositivos sin GPU dedicada.
- Referencia para ingeniería de cuantización: las notas sirven como guía reproducible para equipos que necesiten exportar modelos Qwen a AIMET W4 y compilarlos en AI Hub.
- Evaluación de viabilidad de LLM en NPU: permite estudiar el equilibrio entre precisión y latencia de un modelo de 1.500 millones de parámetros cuantizado a 4 bits antes de comprometerse con un despliegue comercial.
- Prototipado de agentes locales: con tool calling y contexto medio, puede integrarse en flujos de automatización de escritorio o domótica que requieran privacidad total de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión tras la cuantización, ni comparaciones de perplejidad, MMLU, HumanEval o GSM8K entre el modelo base y el export W4. Tampoco se documentan latencia ni throughput medidos en hardware Qualcomm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el export AIMET, que está orientado a NPU en lugar de GPU. Como referencia, el modelo base en FP16 requiere aproximadamente 3 GB de VRAM, y en cuantización de 4 bits alrededor de 1 GB de pesos.
- GPU recomendadas: no aplicable al artefacto documentado; el destino son SoC Qualcomm con runtime Genie/QAIRT. Para el modelo base, una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: sí, el modelo base de 1.500 millones de parámetros cabe en cualquier GPU con 4 GB o más de VRAM, y en cuantización de 4 bits en GPUs con 2 GB.
- Opciones de despliegue: Genie y QAIRT (objetivo del export), AI Hub para compilación; para el modelo base, llama.cpp, Ollama, vLLM y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anan19990108/qwen2.5-1.5b-aimet-w4-12k | 1.500 M | 12.288 (export) | Apache 2.0 | Solo notas, sin pesos |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Pesos completos en HF |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Apache 2.0 (Qwen Research para algunas variantes) | Pesos completos en HF |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128.000 | Llama 3.2 Community License | Pesos completos en HF |

La comparación relevante es con el modelo base: la variante AIMET reduce el contexto a 12.288 tokens y no ofrece pesos descargables, por lo que su utilidad práctica queda limitada a la documentación del proceso. Para uso real, Qwen2.5-1.5B-Instruct es la opción directa.

## Limitaciones y advertencias

- El repositorio no contiene modelo descargable ni paquete ejecutable; es únicamente documentación de compilación.
- El estado del build es "en curso"; no hay evidencia de que la compilación en AI Hub finalizara correctamente.
- La cuantización W4 puede degradar la precisión respecto al modelo base; no se aportan métricas que lo cuantifiquen.
- La ventana de contexto se reduce de 32.768 a 12.288 tokens, lo que limita tareas de contexto largo.
- La distribución de artefactos convertidos requiere una verificación separada de los términos del modelo y del SDK de Qualcomm, según advierte el propio autor.
- Riesgo de alucinación inherente al modelo base de 1.500 millones de parámetros, especialmente en tareas de razonamiento complejo.
- Sesgos del modelo base no evaluados en esta variante; no hay información sobre idiomas soportados tras la cuantización.
- La licencia Apache 2.0 del repositorio no garantiza por sí sola derechos sobre el SDK de Qualcomm ni sobre artefactos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/qwen2.5-1.5b-aimet-w4-12k
- Notas anteriores del build: https://huggingface.co/anan19990108/qwen2.5-1.5b-aimet-w4-12k/blob/4b74fcad1b07ed13cff15a93ab9fb30f443c9715/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
