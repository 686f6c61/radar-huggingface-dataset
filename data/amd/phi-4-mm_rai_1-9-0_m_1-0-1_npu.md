# amd/Phi-4-MM_rai_1.9.0_m_1.0.1_npu

## Resumen

Phi-4-MM es un modelo multimodal de la familia Phi-4 desarrollada por Microsoft, distribuido en este repositorio por AMD en formato ONNX optimizado para su plataforma Ryzen AI (NPU). El sufijo "rai_1.9.0_m_1.0.1_npu" indica que se trata de una compilación específica para el runtime Ryzen AI 1.9.0 con el modelo de ejecución 1.0.1 orientado a la NPU integrada en los procesadores AMD Ryzen AI. El repositorio pesa 5,8 GB y está pensado para inferencia local en hardware consumer con aceleración NPU, no para servidores GPU.

El modelo base Phi-4-MM combina capacidades de texto y visión (entrada de imágenes) sobre una arquitectura transformer densa, y está afinado para generación de texto, razonamiento y conversación. Esta variante concreta está empaquetada en ONNX para su despliegue mediante las herramientas de Ryzen AI, lo que la hace relevante para desarrolladores que quieren ejecutar un modelo multimodal en portátiles y mini-PC con NPU AMD sin depender de una GPU dedicada.

La ficha se basa únicamente en la información pública del repositorio de Hugging Face y en el conocimiento disponible del modelo base Phi-4-MM. Cualquier dato no confirmado se marca como "no disponible". El acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), exportado a ONNX para NPU Ryzen AI |
| Parametros totales | no disponible (el tamano del repo, 5,8 GB, sugiere una cuantizacion agresiva de un modelo de varios miles de millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX precompilado para el runtime m_1.0.1_npu) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (compilado para Ryzen AI NPU) |

## Arquitectura y entrenamiento

El modelo base Phi-4-MM es un transformer denso de la familia Phi-4 de Microsoft, con un codificador visual acoplado para procesar imágenes además de texto. La variante publicada por AMD no es un checkpoint entrenado desde cero, sino una conversión y compilación del modelo a ONNX orientada al runtime Ryzen AI 1.9.0 con el motor m_1.0.1_npu, de modo que la inferencia se ejecuta sobre la NPU integrada en los procesadores AMD Ryzen AI. Esta compilación implica típicamente cuantización y optimizaciones específicas del hardware (fusión de operadores, particionado entre NPU y CPU), aunque el repositorio no detalla la receta exacta.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones de decodificación específicas en esta variante. El peso del repositorio (5,8 GB) es coherente con una cuantización de precisión reducida pensada para caber en memoria unificada de equipos con NPU Ryzen AI.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y respuesta a preguntas sobre texto.
- Procesamiento de entrada visual (imágenes) heredado del modelo base Phi-4-MM, sujeto a que la compilación ONNX exponga dicho pipeline.
- Generación de código y tareas de matemáticas básicas, según las capacidades del modelo base.
- Ejecución local en NPU AMD Ryzen AI, sin GPU dedicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en esta variante.
- Capacidades multilingües: limitadas al inglés según los tags del repositorio.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistentes locales en portátiles con Ryzen AI: el modelo se ejecuta sobre la NPU integrada, lo que permite ofrecer un chatbot privado sin conexión a la nube y sin consumo de GPU dedicada.
- Procesamiento de documentos con imágenes en el dispositivo: al heredar capacidades multimodales del modelo base, puede extraer y resumir información de capturas, formularios o figuras en entornos de oficina.
- Automatización de atención al cliente en inglés: conversaciones multi-turno en local para empresas que requieren que los datos no salgan del equipo.
- Generación de borradores de código y explicaciones técnicas en herramientas de desarrollo para estaciones de trabajo AMD, aprovechando la NPU para no competir por la GPU.
- Prototipado rápido de aplicaciones de IA en mini-PC y equipos de borde (edge) con Ryzen AI, usando el runtime oficial de AMD.
- Análisis de contenido visual en flujos de accesibilidad: descripción de imágenes o extracción de texto de capturas en aplicaciones de escritorio.
- Evaluación de pipelines ONNX/NPU en investigación: servir como referencia para medir latencia y throughput de modelos multimodales en hardware Ryzen AI frente a alternativas en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada y runtime Ryzen AI 1.9.0 (motor m_1.0.1_npu).
- VRAM estimada: no aplica en el sentido tradicional; el modelo usa memoria unificada del sistema. El tamaño del repo (5,8 GB) orienta sobre el espacio en disco y la memoria necesaria para cargar los pesos ONNX.
- GPU dedicadas: no son necesarias; la compilación está orientada a NPU. El soporte en GPU NVIDIA/AMD discretas no está documentado en este repositorio.
- ¿Cabe en GPU consumer? No es el objetivo de esta variante; para GPUs consumer conviene usar el checkpoint original de Phi-4-MM en safetensors o GGUF.
- Opciones de despliegue: runtime Ryzen AI de AMD con los artefactos ONNX incluidos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta compilación concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| Phi-4-MM (AMD, ONNX NPU) | no disponible | no disponible | Sí (texto + visión) | MIT | Ryzen AI NPU |
| Phi-4-mini / Phi-4 (Microsoft, original) | ~3,8B / ~14B | hasta 128K en algunas variantes | Phi-4-mini-instruct es solo texto; Phi-4-MM añade visión | MIT | safetensors, GGUF, vLLM, llama.cpp |
| Qwen2.5-VL (Alibaba) | 3B, 7B, 72B | 32K–128K | Sí | Apache 2.0 (mayoría) | safetensors, vLLM, llama.cpp |
| Gemma 3 (Google) | 1B, 4B, 12B, 27B | 128K | Sí (4B en adelante) | Gemma license | safetensors, Ollama, vLLM |

La comparativa con el checkpoint original de Phi-4-MM es la más directa: esta variante de AMD sacrifica portabilidad a cambio de ejecución nativa en NPU Ryzen AI. Frente a Qwen2.5-VL o Gemma 3, la diferencia clave es el ecosistema de despliegue: aquellos están ampliamente soportados en GPU y CPU, mientras que esta compilación está atada al runtime de AMD.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Idioma: solo inglés según los tags; no se garantiza calidad en castellano ni en otros idiomas.
- Especificidad de hardware: la compilación ONNX está ligada a Ryzen AI 1.9.0 y al motor m_1.0.1_npu; no es portable a otras plataformas sin reconversión.
- Documentación escasa: no se detallan cuantización, contexto máximo ni receta de entrenamiento en el repositorio.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta familia; conviene validar salidas en producción.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Phi-4-MM de Microsoft.
- Uso comercial: la licencia MIT lo permite, pero debe verificarse que las condiciones del acceso gated y las licencias del modelo base no añadan restricciones.
- Madurez: el repositorio tiene muy pocas descargas y ningún "like", lo que sugiere poca validación por parte de la comunidad; conviene probarlo en el hardware objetivo antes de comprometerse en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Phi-4-MM_rai_1.9.0_m_1.0.1_npu
- Modelo base Phi-4-MM de Microsoft: no disponible en la información proporcionada
- Documentación de Ryzen AI: no disponible en la información proporcionada
- Paper de Phi-4: no disponible en la información proporcionada
