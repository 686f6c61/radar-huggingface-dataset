# muslimanim/Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K

## Resumen

Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K es un ajuste fino multimodal de tipo mixture of experts (MoE) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario muslimanim. El modelo combina 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 262.144 tokens, e incorpora un encoder de vision para entradas de imagen y texto. Sobre los pesos base se han fusionado un LoRA de codigo (Fable-5, BF16, rango 32, alpha 32), una abliteracion de la version original y un LoRA SimPO de EfficientThink (checkpoint `step_18`) orientado a reducir razonamiento repetitivo.

La particularidad de esta variante "Fast" no esta en los pesos, sino en el runtime: se ha recompilado el decodificador de un solo token con optimizaciones O3 para la NPU XH2 de 48 GB del dispositivo Tiiny Pocket, se mantiene el estado de trabajo en la NPU alternando dos buffers y, con ajustes de muestreo compatibles, la NPU envia solo los 32 candidatos principales a la CPU. Segun el autor, esto eleva la velocidad mediana de generacion de 20,73 a 24,04 tokens/s en seis conversaciones en ingles (un 16 % mas), manteniendo las 40 capas y la seleccion de ocho expertos por token.

El modelo se distribuye como paquete de importacion local para TiinyOS (imagen ARM64 `tiiny-qwen4-fable5-fast:v1`), con licencia Apache 2.0. Es relevante porque demuestra optimizacion a nivel de runtime sobre un MoE multimodal de 35B en hardware de borde con NPU dedicada, sin modelo borrador ni decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal con encoder de vision; 40 capas, 8 expertos seleccionados por token |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens (cache KV HMFP8) |
| Tipos de cuantizacion | Modelo de lenguaje en 4-bit SSFP; encoder de vision en 8-bit dinamico; tabla PLE Q4_0 de 11,52 GB mapeada en memoria |
| Idiomas soportados | no disponible (la model card solo menciona pruebas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de importacion TiinyOS con imagen ARM64 (`image.tar.zst`); repo de 32,8 GB; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activos por token, 40 capas y seleccion de 8 expertos por token. Sobre esa base se aplican tres modificaciones: fusion de un LoRA BF16 de codigo (Fable-5, rango 32, alpha 32); abliteracion mediante ortogonalizacion BF16 que contempla hiperconexiones en las capas 6 a 35; y fusion de un LoRA SimPO de EfficientThink (checkpoint `step_18`) para reducir razonamiento repetido. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica de esta variante es de inferencia: decodificador de un solo token recompilado con O3 para la NPU XH2, estado de trabajo residente en NPU con doble buffer para minimizar trabajo de CPU entre tokens y envio de los 32 candidatos principales a CPU en ajustes de muestreo compatibles, con lectura de vocabulario completo cuando se requiere (por ejemplo, en modo thinking). No usa modelo borrador ni decodificacion especulativa: genera un token cada vez. La asignacion en NPU es de 23.040 MB (48 % de un dispositivo de 48 GB).

## Capacidades

- Generacion de texto y razonamiento en modo thinking opcional (desactivado por defecto).
- Comprension de imagen y texto (pipeline `image-text-to-text`) mediante encoder de vision en 8-bit.
- Generacion de codigo, reforzada por el LoRA Fable-5 fusionado.
- Soporte de tool calling / function calling de Qwen4.
- Conversaciones multi-turno con ventana de 262.144 tokens.
- Razonamiento eficiente con reduccion de repeticiones gracias al LoRA SimPO de EfficientThink.
- Salida en streaming a traves de la API compatible con OpenAI de TiinyOS.
- Modelo "uncensored" segun las etiquetas del autor (abliteracion aplicada).
- Capacidades multilingues: no disponibles; solo se documentan pruebas en ingles.

## Casos de uso

- Asistente local de codigo en Tiiny Pocket: el LoRA Fable-5 y el soporte de tool calling permiten autocompletar, explicar y refactorizar codigo en un dispositivo de 48 GB sin conexion a la nube, con 24 tokens/s de generacion.
- Analisis de documentos e imagenes en local: el encoder de vision en 8-bit y el contexto de 262.144 tokens permiten introducir capturas, diagramas o PDFs extensos y hacer preguntas sobre ellos en una sola ventana.
- Atencion al cliente automatizada en el borde: conversaciones multi-turno con contexto largo y API compatible con OpenAI facilitan integrar el modelo en un backend local sin depender de proveedores externos.
- Agentes multi-paso con herramientas: el soporte de Qwen4 tool calls y el modo thinking opcional permiten orquestar llamadas a funciones y razonamiento intermedio en flujos automatizados.
- Procesamiento de codigo en pipelines internos: al ser Apache 2.0 y ejecutarse en local, puede usarse para revision de codigo o generacion de tests sin enviar codigo propietario a terceros.
- Prototipado de asistentes multimodales sin censura: la abliteracion y la etiqueta "uncensored" lo hacen adecuado para investigacion sobre comportamiento de modelos con menos rechazos, siempre con revision humana.
- Evaluacion de inferencia en NPU: el paquete incluye runtime ARM64 compilado, util para medir latencia y throughput de un MoE de 35B en hardware de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son de velocidad de generacion en Tiiny Pocket:

| Prueba emparejada en ingles | Mediana original | Mediana Fast | Tokens de salida coincidentes |
|---|---:|---:|---:|
| Seis conversaciones a temperatura 0,7 | 20,73 tokens/s | 24,04 tokens/s | 893 / 893 |
| Diez pruebas, incluyendo decodificacion greedy y fallback de vocabulario completo | 20,57 tokens/s | 23,97 tokens/s | 1.533 / 1.533 |

Medicion alternativa entre decodificadores en el mismo dispositivo de 48 GB, con prompts y semillas identicos, limite de 160 tokens por respuesta. Tiempo mediano hasta el primer texto: 0,62 s (original) y 0,61 s (Fast). Son mediciones de conversaciones cortas; velocidad y salidas pueden variar con el prompt y los ajustes.

## Requisitos de hardware

- VRAM/NPU: asignacion de 23.040 MB en NPU XH2 (48 % de un dispositivo de 48 GB); tabla PLE Q4_0 de 11,52 GB mapeada en memoria; repo de 32,8 GB.
- Hardware objetivo: Tiiny Pocket con NPU XH2 de 48 GB y TiinyOS; runtime ARM64 `tiiny-qwen4-fable5-fast:v1` basado en `tiiny-craft-runtime:v6`.
- GPU consumer: no disponible; el paquete esta compilado para la NPU XH2 y no se documenta despliegue en GPU NVIDIA o AMD.
- Opciones de despliegue: importacion local en TiinyOS (dashboard y API compatible con OpenAI en `http://127.0.0.1/api/v1/models/import/local`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,04 tokens/s medianos en seis conversaciones (temperatura 0,7) y 23,97 tokens/s en diez pruebas; primer token en 0,61 s de mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K | 35B totales / 3B activos | 262.144 | 24,04 tokens/s en Tiiny Pocket (sin benchmarks de calidad publicados) | Apache 2.0 | Hugging Face, paquete TiinyOS |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K | 35B totales / 3B activos | 262.144 | 20,73 tokens/s en Tiiny Pocket | Apache 2.0 | Hugging Face, paquete TiinyOS |

Frente a la version Uncensored, Fast comparte pesos, encoder de vision y tokenizer, y solo cambia el runtime; la mejora medida es del 16 % en velocidad mediana. Frente al modelo base Qwen4-35B-A3B, anade los LoRA de codigo y EfficientThink, la abliteracion y el empaquetado para NPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la abliteracion puede aumentar la probabilidad de respuestas inapropiadas y requiere filtros adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modo thinking esta desactivado por defecto y su activacion puede alterar el comportamiento.
- Limitaciones de contexto o idioma: el contexto maximo de 262.144 tokens depende de la cache KV HMFP8; las pruebas de velocidad solo cubren conversaciones cortas en ingles y no hay datos de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los LoRA fusionados pueden tener condiciones propias no detalladas en esta ficha.
- Caveats de produccion: el paquete esta compilado exclusivamente para la NPU XH2 de Tiiny Pocket (ARM64); no hay pesos en safetensors ni GGUF para otros entornos. El fallback de vocabulario completo y el modo thinking pueden reducir la ventaja de velocidad. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Uncensored: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K
- LoRA EfficientThink SimPO: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA
- Tiiny Pocket: https://tiiny.ai
- Documentacion para desarrolladores: https://dev.tiiny.ai
