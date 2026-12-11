# amd/phi-4_rai_1.9.0_m_1.0.1_npu

## Resumen

Phi-4 es un modelo de lenguaje desarrollado por Microsoft Research, distribuido en este repositorio por AMD en una variante optimizada para su plataforma Ryzen AI (NPU). El artefacto `phi-4_rai_1.9.0_m_1.0.1_npu` es una conversión a formato ONNX del modelo Phi-4, empaquetada con la versión 1.9.0 del runtime de Ryzen AI y el perfil de modelo 1.0.1, orientada a la ejecución en la unidad de procesamiento neuronal (NPU) de los procesadores AMD Ryzen con arquitectura XDNA.

El modelo resuelve el problema de desplegar un LLM de razonamiento en hardware de PC de consumo sin depender exclusivamente de la GPU, aprovechando la NPU integrada. Esto es relevante para escenarios de inferencia local con baja latencia y bajo consumo energético, como asistentes de escritorio, procesamiento de documentos y agentes locales.

La información disponible en este repositorio es limitada: se trata de un artefacto de despliegue (ONNX + runtime), no de la model card original de Phi-4. Los datos de arquitectura, entrenamiento y benchmarks que se indican a continuación corresponden a lo publicado por Microsoft para Phi-4 y deben contrastarse con la documentación oficial de AMD para esta conversión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4, familia Phi de Microsoft); empaquetado ONNX para NPU Ryzen AI |
| Parametros totales | 14.7B (Phi-4 base, segun Microsoft); no confirmado en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 384 tokens (Phi-4 base); no confirmado para esta conversion |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo pesa 9.8 GB, compatible con pesos de precision reducida) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ONNX (runtime Ryzen AI 1.9.0, perfil m_1.0.1_npu) |

## Arquitectura y entrenamiento

Phi-4 es un transformer decoder-only de aproximadamente 14.700 millones de parametros, entrenado por Microsoft Research sobre una mezcla de datos web filtrados, datos sinteticos generados por modelos mayores y datos de razonamiento y matematicas de alta calidad. El entrenamiento combina preentrenamiento con ajuste supervisado y preferencia (DPO), con enfasis en datos sinteticos curados para razonamiento.

En este repositorio, AMD no aporta la arquitectura original sino el artefacto de despliegue: una exportacion a ONNX adaptada al runtime Ryzen AI 1.9.0 y al perfil de modelo m_1.0.1_npu, que incluye las optimizaciones especificas para la NPU XDNA de los Ryzen AI. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el proceso de cuantizacion aplicado en esta conversion concreta.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento matematico y logico, herencia de las capacidades de Phi-4.
- Generacion y comprension de codigo.
- Respuestas a preguntas y resumen de documentos.
- Inferencia local en NPU Ryzen AI, con perfil optimizado para bajo consumo.
- No se documenta en este repositorio soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles segun los tags del repositorio.

## Casos de uso

- Asistentes de escritorio locales: el modelo se ejecuta en la NPU de un Ryzen AI, permitiendo un asistente conversacional sin conexion y con bajo consumo energetico, adecuado para portatiles.
- Procesamiento de documentos en el dispositivo: resumen y extraccion de informacion de textos en ingles sin enviar datos a la nube, aprovechando la ventana de contexto de 16K tokens del modelo base.
- Generacion de codigo en entornos de desarrollo locales: autocompletado y explicacion de fragmentos de codigo integrados en IDE, con inferencia en la NPU para no competir por la GPU.
- Educacion y tutoria: respuestas razonadas a preguntas de matematicas y ciencia en ingles, con el modelo ejecutandose localmente en equipos Ryzen AI.
- Prototipado de aplicaciones ONNX: sirve como referencia para desarrolladores que quieran integrar un LLM en pipelines ONNX Runtime con el proveedor de ejecucion de Ryzen AI.
- Filtrado y clasificacion de texto en local: moderacion o etiquetado de contenido en ingles dentro de aplicaciones de escritorio, con latencia baja al ejecutarse en NPU.
- Evaluacion de hardware: banco de pruebas para medir throughput y latencia de Phi-4 en NPU frente a GPU en equipos AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de latencia, throughput ni calidad para esta conversion ONNX, y los benchmarks publicos de Phi-4 corresponden al modelo original de Microsoft, no a esta variante para NPU.

## Requisitos de hardware

- NPU AMD Ryzen AI (arquitectura XDNA) compatible con el runtime Ryzen AI 1.9.0; imprescindible para ejecutar esta conversion.
- El repositorio ocupa 9.8 GB, por lo que se requiere espacio en disco equivalente y memoria del sistema suficiente para cargar los pesos.
- No se especifica VRAM ni memoria de NPU requerida en la informacion proporcionada.
- No es un artefacto para GPU convencional ni para CPU generica: el formato ONNX y el perfil m_1.0.1_npu estan orientados al proveedor de ejecucion de Ryzen AI.
- Opciones de despliegue: ONNX Runtime con el execution provider de Ryzen AI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-4 (Microsoft, original) | 14.7B | 16K | MIT | Pesos en Hugging Face, ejecutable en GPU/CPU |
| Esta conversion (AMD Ryzen AI NPU) | 14.7B (base) | no confirmado | MIT | ONNX restringido (gated), solo NPU Ryzen AI |
| Qwen2.5-14B-Instruct | 14.7B | 32K | Apache 2.0 | Pesos en Hugging Face, amplio soporte de runtimes |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Pesos en Hugging Face, amplio soporte de runtimes |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada para esta conversion.

## Limitaciones y advertencias

- El repositorio esta sujeto a acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Solo soporta ingles segun los tags del repositorio; no se documenta capacidad multilingue.
- Al ser una conversion ONNX para NPU, no es portable a otros runtimes ni a GPU/CPU sin reconversion.
- No se documentan en este repositorio los sesgos, la tasa de alucinacion ni las limitaciones del modelo base; deben consultarse en la model card oficial de Phi-4 de Microsoft.
- La licencia MIT del repositorio se aplica al artefacto publicado; conviene verificar las condiciones de uso comercial de Phi-4 y del runtime Ryzen AI de AMD.
- El numero de descargas (1) y de likes (0) sugiere poca validacion por parte de la comunidad; conviene probar el artefacto antes de usarlo en produccion.
- No hay informacion sobre cuantizacion aplicada ni sobre degradacion de calidad respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amd/phi-4_rai_1.9.0_m_1.0.1_npu
- Model card de Phi-4 (Microsoft): https://huggingface.co/microsoft/phi-4
- Documentacion de Ryzen AI de AMD: https://www.amd.com/en/developer/resources/ryzen-ai-software.html
- ONNX Runtime: https://onnxruntime.ai/
