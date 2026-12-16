# axom-ai/axom-science-llm-10m

## Resumen

axom-science-llm-10m es un modelo de lenguaje de aproximadamente 10 millones de parametros (9,97M segun la model card) desarrollado por axom-ai. Se trata de un transformer decoder-only de estilo LLaMA entrenado completamente desde cero (tokenizer BPE incluido) sobre texto cientifico y pares de pregunta-respuesta del mismo dominio, y posteriormente cuantizado a INT8 en formato ONNX y PyTorch para inferencia rapida en CPU.

Su relevancia no reside en el rendimiento bruto, sino en su caracter didactico y de despliegue ligero: todo el pipeline (tokenizador, preparacion de datos, preentrenamiento, SFT y exportacion) esta documentado y es reproducible en un equipo sin GPU. Con 9,97M de parametros y un vocabulario de 8.192 tokens, el modelo esta pensado para experimentacion educativa, pruebas de concepto y entornos con recursos muy limitados, no para tareas de produccion exigentes.

La informacion publicada es escasa: no se detallan la licencia, los idiomas soportados, la longitud de contexto de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (GQA + RoPE, SwiGLU, RMSNorm, weight tying) |
| Parametros totales | ~9,97M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de entrenamiento usa seq-len 128) |
| Tipos de cuantizacion | INT8 (ONNX y PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX y PyTorch (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un transformer decoder-only con las convenciones habituales de la familia LLaMA: atencion con 8 cabezas de query y 4 de key/value (Grouped-Query Attention) mas RoPE, MLP con activacion SwiGLU de dimension intermedia 768, normalizacion RMSNorm y weight tying entre la embedding de entrada y la cabeza LM. La dimension oculta es 256, con 10 capas y un vocabulario de 8.192 tokens generado mediante un tokenizador BPE entrenado desde cero.

El entrenamiento se organiza en dos fases: preentrenamiento sobre texto cientifico (con un ejemplo de 200 pasos y longitud de secuencia 128 en la documentacion) y posteriormente un ajuste supervisado (SFT) de 5 epocas sobre pares de pregunta-respuesta cientificas. No se indica el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional aparte de la exportacion INT8 para CPU.

## Capacidades

- Generacion de texto en dominio cientifico (explicaciones, respuestas a preguntas).
- Respuesta a preguntas cientificas basicas tras la fase de SFT (el ejemplo de la model card es la segunda ley de Newton).
- Inferencia en CPU gracias a la cuantizacion INT8 en ONNX y PyTorch.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion educativa con transformers: el pipeline completo (tokenizer, preentrenamiento, SFT, exportacion) permite estudiar de principio a fin como se construye un LLM en un portatil sin GPU.
- Prototipado de asistentes de preguntas cientificas basicas: el modelo responde a preguntas factuales sencillas del dominio de entrenamiento, util para validar interfaces y flujos antes de migrar a un modelo mayor.
- Inferencia en dispositivos de recursos minimos: con ~10M de parametros en INT8 y formato ONNX, cabe en cualquier CPU moderna y puede ejecutarse en entornos embebidos o contenedores sin acelerador.
- Pruebas de cuantizacion y despliegue: sirve como banco de pruebas para validar pipelines de exportacion a ONNX, medicion de latencia en CPU y comparativas de precision antes y despues de la cuantizacion.
- Generacion de texto cientifico de dominio acotado: util para completar o parafrasear fragmentos sobre temas presentes en el corpus de entrenamiento, siempre con revision humana.
- Docencia y talleres de IA: su tamano permite inspeccionar pesos, activaciones y curvas de entrenamiento en tiempo real durante una clase o demo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo ocupa del orden de decenas de MB en INT8 (el repositorio completo pesa 0,1 GB), por lo que puede residir en RAM de CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podria ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier consumer GPU y en la mayoria de CPUs modernas, incluidos dispositivos de baja potencia.
- Opciones de despliegue: inferencia directa con PyTorch o con ONNX Runtime en CPU, segun los scripts incluidos (infer_cpu.py, export_cpu.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la cuantizacion INT8 busca inferencia rapida en CPU, sin cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes (benchmarks, licencia, contexto) para una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, los modelos tipo GPT-2 small (~124M) o TinyLlama (~1,1B) son ordenes de magnitud mayores en parametros, mientras que este modelo se situa en la franja de ~10M propia de ejercicios didacticos. Los datos de rendimiento de las alternativas no se han verificado en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Tamano muy reducido (~10M de parametros): la capacidad de razonamiento, el conocimiento factual y la coherencia a largo plazo seran muy limitados en comparacion con modelos de cientos de millones o miles de millones de parametros.
- Riesgo alto de alucinacion: al estar entrenado sobre un corpus acotado y con un vocabulario de 8.192 tokens, es probable que genere afirmaciones incorrectas fuera del dominio visto.
- Longitud de contexto no documentada; el ejemplo de entrenamiento usa secuencias de 128 tokens, lo que sugiere un contexto efectivo corto.
- Idiomas soportados no disponibles; no hay garantia de un buen comportamiento multilingue.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad que respalde su uso en produccion.
- Documentacion orientada a Windows/PowerShell y a un flujo de entrenamiento manual; no se ofrecen pesos en formatos estandar de despliegue masivo (GGUF, safetensors) ni integracion con servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/axom-ai/axom-science-llm-10m
