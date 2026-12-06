# amd/phi-4_rai_1.9.0_npu

## Resumen

phi-4_rai_1.9.0_npu es una distribución optimizada del modelo Phi-4 de Microsoft, publicada por AMD para su despliegue sobre las unidades de procesamiento neuronal (NPU) integradas en los procesadores AMD Ryzen AI. No se trata de un modelo entrenado desde cero, sino de una conversión del Phi-4 original mediante el pipeline de cuantización Quark de AMD, seguida de la construcción con OGA Model Builder y un postprocesado específico para la NPU. El resultado es un paquete en formato ONNX listo para ejecutarse en hardware de PC con aceleración NPU.

La relevancia de esta ficha radica en que ejemplifica el patrón de distribución de modelos para inferencia local en hardware especializado: el modelo conserva la arquitectura y capacidades del Phi-4 original, pero sus pesos se han cuantizado a UINT4 con activaciones BFP16 y agrupación de 128 con esquema asimétrico (AWQ), lo que reduce drásticamente el espacio en memoria y permite ejecutar generación de texto en un portátil o mini-PC con Ryzen AI sin depender de una GPU dedicada.

El repositorio ocupa 9,7 GB y está etiquetado únicamente para inglés. La licencia es MIT, lo que facilita su uso comercial, aunque la model card remite a los términos EULA y avisos de terceros de Ryzen AI para el stack de despliegue. En el momento de la consulta el modelo acumula 91 descargas y ningún "like", lo que sugiere una adopción todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4 de Microsoft), convertido a ONNX para NPU |
| Parametros totales | no disponible en la informacion proporcionada (el repo pesa 9,7 GB en UINT4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ, grupo 128, asimetrica, activaciones BFP16, pesos UINT4 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (pipeline Quark + OGA Model Builder para NPU) |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4, un transformer decoder-only de Microsoft entrenado con un corpus centrado en datos de alta calidad, incluyendo texto sintético y datos filtrados por razonamiento. AMD no ha reentrenado el modelo: la model card indica explícitamente que se ha aplicado cuantización Quark, construcción con OGA Model Builder y postprocesado para despliegue en NPU. Por tanto, los detalles de composición del dataset, número de tokens de entrenamiento y fases de alineación (RLHF/DPO) corresponden al Phi-4 original y no se reproducen en esta ficha porque no aparecen en la información proporcionada.

La innovación técnica de esta distribución es el pipeline de cuantización: pesos UINT4 con agrupación de 128 y esquema asimétrico, junto con activaciones en BFP16, lo que busca mantener la fidelidad numérica del modelo mientras se ajusta al presupuesto de memoria y al conjunto de instrucciones de la NPU de Ryzen AI. El formato de salida es ONNX, lo que permite ejecución mediante el runtime de Ryzen AI (OGA, ONNX Runtime GenAI) en lugar de frameworks de GPU convencionales.

## Capacidades

- Generación de texto en inglés, heredada de las capacidades del Phi-4 original.
- Razonamiento y resolución de problemas de varios pasos (capacidad del modelo base, no verificada en esta conversión).
- Generación de código y matemáticas (capacidad del modelo base, no verificada en esta conversión).
- Ejecución local en NPU de Ryzen AI, sin GPU dedicada.
- Inferencia en formato ONNX mediante el stack OGA de AMD.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.
- No se documenta modo de razonamiento explícito ni etiquetas think en esta conversión.

## Casos de uso

- Asistentes de escritorio locales en portátiles con Ryzen AI: el modelo se ejecuta en la NPU integrada, liberando la CPU y la GPU para otras tareas y permitiendo asistentes de texto sin conexión a la nube.
- Procesamiento de texto en tiempo real en aplicaciones ofimáticas: resúmenes, reescritura y generación de borradores dentro de suites de productividad que necesitan baja latencia y privacidad de datos.
- Clasificación y extracción de información en pipelines documentales: al ejecutarse localmente, permite procesar documentos sensibles sin enviarlos a servicios externos.
- Prototipado de aplicaciones de IA en hardware de consumo: desarrolladores que quieran validar flujos de generación de texto sobre NPU antes de escalar a servidores.
- Chatbots de soporte en entornos con requisitos de cumplimiento: la ejecución local y la licencia MIT facilitan auditorías y despliegues controlados.
- Educación y demos técnicas: permite mostrar inferencia de un modelo tipo Phi-4 en un PC con Ryzen AI sin infraestructura de GPU, útil en talleres y ferias.
- Automatización de tareas de redacción en lotes pequeños: con cuantización UINT4 el modelo cabe en memoria de sistema moderada y puede procesar colas de textos en segundo plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las puntuaciones de evaluación no están todavía disponibles para este modelo.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada (la model card remite a la documentación de Ryzen AI para el arranque).
- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en la NPU y en memoria de sistema compartida. El repositorio pesa 9,7 GB, aunque el peso real en inferencia depende de la carga de pesos UINT4 y del runtime.
- GPU dedicadas: no son el objetivo de esta conversión; no se documenta soporte para A100, H100 o RTX 4090 en esta distribución.
- GPU de consumo: no aplica; el despliegue previsto es en NPU de Ryzen AI.
- Opciones de despliegue: runtime de Ryzen AI con OGA (ONNX Runtime GenAI), según la documentación enlazada por AMD. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/phi-4_rai_1.9.0_npu | no disponible (UINT4, repo 9,7 GB) | no disponible | ONNX para NPU | MIT | Hugging Face (AMD) |
| Phi-4 original (Microsoft) | no disponible en esta informacion | no disponible | safetensors | MIT | Hugging Face |
| Otras conversiones NPU de AMD (familia Ryzen AI) | variable | variable | ONNX | MIT | Hugging Face (AMD) |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- La cuantización UINT4 puede degradar la calidad respecto al Phi-4 original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta conversión.
- La ejecución está atada al stack de Ryzen AI y al formato ONNX; no es portable a otros runtimes sin reconversión.
- La licencia MIT cubre los archivos del modelo, pero el despliegue puede estar sujeto al EULA y avisos de terceros de Ryzen AI.
- No se documentan sesgos específicos ni evaluaciones de seguridad para esta conversión.
- El modelo base Phi-4 puede tener sus propias restricciones de uso; conviene revisar su model card original.
- Adopción muy baja (91 descargas, 0 likes) en el momento de la consulta; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/phi-4_rai_1.9.0_npu
- Documentación de Ryzen AI (quickstart híbrido OGA): https://ryzenai.docs.amd.com/en/latest/hybrid_oga.html
- Licencias de Ryzen AI (EULA y terceros): https://ryzenai.docs.amd.com/en/latest/licenses.html
