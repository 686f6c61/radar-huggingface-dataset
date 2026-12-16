# mkhfring/lm-xccd

## Resumen

lm-xccd es un repositorio de modelos ajustados (fine-tuned) para la deteccion de clones de codigo entre lenguajes (cross-language code clone detection, X-CCD), desarrollado por el autor mkhfring en el marco del articulo *Standing on the Shoulder of Giants* del laboratorio FARD-Lab. El repositorio no contiene un unico modelo, sino un conjunto de checkpoints derivados de dos modelos base distintos: microsoft/Phi-3-mini-128k-instruct (3.8B parametros, licencia MIT) y Qwen/Qwen2.5-Coder-3B-Instruct (3B parametros, licencia Qwen Research no comercial).

El problema que resuelve es la deteccion de fragmentos de codigo equivalentes funcionalmente escritos en lenguajes distintos (en concreto, pares Java-Python de Project CodeNet). Para ello se aplican tecnicas de destilacion de conocimiento (knowledge distillation) y ajuste supervisado (SFT) sobre salidas de un profesor DeepSeek-R1, con variantes que aprenden solo la respuesta o la respuesta mas el razonamiento del profesor. Los modelos resultantes son LoRA fusionados en bf16 y se acompanan de cabezas de clasificacion (clone heads) para la tarea binaria de deteccion de clones.

Es relevante porque propone una metodologia reproducible de destilacion de razonamiento aplicada a un dominio concreto de ingenieria de software, y porque publica tanto los modelos como el codigo y los datos en abierto (con restricciones de licencia derivadas de los modelos base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-3-mini y Qwen2.5-Coder-3B) |
| Parametros totales | 3.8B (variantes Phi-3-mini) / 3B (variantes Qwen2.5-Coder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K en Phi-3-mini; 32K en Qwen2.5-Coder-3B (segun modelos base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (foco en codigo Java y Python) |
| Licencia | Mixta: MIT (variantes Phi-3) y Qwen Research License, no comercial (variantes Qwen) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son ajustes LoRA fusionados en bf16 sobre dos arquitecturas transformer decoder-only: Phi-3-mini-128k-instruct (3.8B parametros, contexto de 128K) y Qwen2.5-Coder-3B-Instruct (3B parametros, especializado en codigo). El ajuste se realiza sobre pares Java-Python extraidos de Project CodeNet, con salidas generadas por un profesor DeepSeek-R1.

Se distinguen dos regimenes de entrenamiento. Los modelos KD-pj aprenden a partir del razonamiento y la respuesta del profesor (destilacion de conocimiento completa), mientras que los modelos SFT-r aprenden unicamente de la respuesta del profesor sobre los mismos pares. Ademas, las variantes Qwen se subdividen segun la funcion de perdida: full-sequence loss (se supervisa toda la secuencia) o answer-only loss (solo la respuesta). El repositorio incluye tambien cabezas de clasificacion (clone heads) en versiones binaria, contrastiva y fine-tuned, necesarias para convertir las representaciones del modelo en una prediccion de clone/no clone.

## Capacidades

- Deteccion de clones de codigo entre lenguajes (Java-Python) mediante clasificacion binaria.
- Generacion de representaciones (embeddings) de fragmentos de codigo para tareas de similitud, gracias a las cabezas contrastivas.
- Razonamiento guiado por destilacion: las variantes KD-pj incorporan el estilo de razonamiento del profesor DeepSeek-R1.
- Ajuste sobre codigo fuente real de Project CodeNet, con vocabulario y sintaxis de Java y Python.
- Capacidades generales de generacion de texto y codigo heredadas de los modelos base (Phi-3-mini y Qwen2.5-Coder-3B).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Deteccion de plagio academico entre entregas en Java y Python: el modelo compara fragmentos de codigo y devuelve una puntuacion de similitud semantica, util para tribunales y plataformas de evaluacion.
- Auditoria de licencias en repositorios: integrado en un pipeline de CI/CD, permite detectar codigo portado de un lenguaje a otro sin atribucion, comparando contra un corpus de referencia.
- Refactorizacion y migracion de codigo: dado un fragmento Java y su traduccion candidata a Python, el modelo verifica equivalencia funcional antes de aceptar la migracion automatica.
- Analisis de seguridad de la cadena de suministro: deteccion de codigo malicioso reutilizado entre proyectos en distintos lenguajes, mediante las cabezas contrastivas para agrupar fragmentos sospechosos.
- Investigacion en destilacion de conocimiento: los checkpoints KD-pj y SFT-r permiten reproducir y comparar experimentalmente el efecto de destilar razonamiento frente a solo respuestas.
- Construccion de datasets etiquetados de clones: el modelo puede pre-etiquetar pares de fragmentos a gran escala antes de una revision humana, reduciendo el coste de anotacion.
- Educacion en programacion: retroalimentacion sobre ejercicios donde el estudiante traduce un algoritmo entre lenguajes, senalando equivalencias y divergencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio hace referencia al articulo *Standing on the Shoulder of Giants* y al codigo en GitHub, pero los numeros de evaluacion no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB para los modelos de 3B-3.8B (pesos mas overhead de activaciones y KV cache).
- En cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2.5-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o incluso RTX 3060 12 GB para inferencia en cuantizacion reducida.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: al ser pesos safetensors de arquitecturas estandar (Phi-3 y Qwen2), son compatibles con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 105.1 GB en total porque agrupa multiples checkpoints y cabezas; cada modelo individual es mucho mas pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm-xccd (variantes Phi-3) | 3.8B | 128K | X-CCD (Java-Python) | MIT | Hugging Face |
| lm-xccd (variantes Qwen) | 3B | 32K | X-CCD (Java-Python) | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | 32K | Generacion de codigo general | Qwen Research | Hugging Face |
| Phi-3-mini-128k-instruct | 3.8B | 128K | Generacion de texto y codigo | MIT | Hugging Face |
| CodeBERT / GraphCodeBERT | 125M | 512 | Similitud de codigo | MIT | Hugging Face |

La comparativa con modelos especificos de deteccion de clones entre lenguajes no esta disponible en la informacion proporcionada. Frente a los modelos base, lm-xccd anade la especializacion en la tarea X-CCD y las cabezas de clasificacion; frente a modelos tipo CodeBERT, ofrece mayor capacidad de razonamiento y contexto, a costa de un tamano mucho mayor.

## Limitaciones y advertencias

- Licencia no comercial en las variantes Qwen: la Qwen Research License restringe el uso a investigacion y evaluacion, por lo que no pueden emplearse en produccion comercial sin autorizacion.
- Licencia mixta: el repositorio no tiene una licencia unica; cada carpeta hereda la de su modelo base, lo que complica el cumplimiento legal si se mezclan checkpoints.
- Dominio limitado: el ajuste se realiza exclusivamente sobre pares Java-Python de Project CodeNet; el rendimiento en otros lenguajes o dominios no esta documentado.
- Riesgo de alucinacion: como modelo generativo, las variantes que producen razonamiento pueden generar justificaciones plausibles pero incorrectas sobre la equivalencia de fragmentos.
- Sesgos del corpus: Project CodeNet refleja los sesgos de estilo y calidad de los programas de competicion y ejercicios que lo componen.
- Idiomas naturales: no hay informacion sobre soporte multilingue; el foco es codigo, no texto.
- Checkpoints no usados en el paper: varias carpetas corresponden a versiones anteriores y no deben emplearse como referencia de resultados.
- Sin benchmarks publicados en la model card: no es posible verificar el rendimiento frente a alternativas sin consultar el articulo o el repositorio de codigo.
- Repositorio muy pesado (105.1 GB): requiere descarga selectiva de carpetas para evitar consumir almacenamiento innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkhfring/lm-xccd
- Codigo y datos: https://github.com/FARD-Lab/lm-xccd
- Modelo base Phi-3-mini-128k-instruct: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
