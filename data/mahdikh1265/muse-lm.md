# mahdikh1265/muse-lm

## Resumen

muse-lm es un modelo de lenguaje pequeno (SLM) derivado de HuggingFaceTB/SmolLM2-135M mediante fine-tuning completo, desarrollado por el usuario mahdikh1265 y publicado bajo licencia Apache-2.0. Su proposito es muy concreto: dado un conjunto de palabras clave en ingles, generar un poema breve de tres lineas que las incorpore de forma coherente. Es el modelo que impulsa la funcionalidad "stochastic muse" del sitio web mkhamseh19.com/muse.

El ajuste se realizo sobre aproximadamente 3.400 ejemplos que emparejan palabras de contenido extraidas de pasajes reales de tres lineas con el pasaje completo. Las fuentes de datos son fragmentos propios del autor y la traduccion al ingles de las *Pensees* de Pascal (dominio publico, Project Gutenberg #18269). El modelo se entrenó en la CPU de un portatil, lo que subraya su ligereza.

Su relevancia radica en dos aspectos: por un lado, demuestra que un SLM de 135 millones de parametros puede especializarse en una tarea creativa muy acotada con recursos minimos; por otro, se distribuye en formato ONNX cuantizado a int8 para ejecutarse directamente en el navegador con transformers.js, lo que lo convierte en un ejemplo practico de inferencia local en cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (export ONNX cuantizado incluido en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_quantized.onnx); el modelo base usa safetensors, pero este repo distribuye la exportacion ONNX para transformers.js |

## Arquitectura y entrenamiento

muse-lm hereda la arquitectura transformer decoder-only de SmolLM2-135M, un modelo de 135 millones de parametros. El autor realizo un fine-tuning completo (no LoRA ni adaptadores) sobre una CPU de portatil, lo que es factible dado el tamano reducido del modelo. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la tasa de aprendizaje, el numero de epocas ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El dataset de instrucciones consta de aproximadamente 3.400 ejemplos. Cada ejemplo empareja un conjunto de palabras de contenido (sustantivos, adjetivos, etc.) extraidas de un pasaje real de tres lineas con el pasaje completo. Las fuentes son fragmentos propios del autor, repetidos para evitar que quedaran diluidos, y la traduccion de W. F. Trotter de las *Pensees* de Blaise Pascal (dominio publico, Project Gutenberg #18269). El formato de prompt que se muestra en la model card es `words: <palabras>` seguido de `---` y las tres lineas generadas.

Una innovacion destacable no esta en la arquitectura, sino en el pipeline de generacion: en el sitio web, el modelo produce cuatro borradores y un juez independiente (basado en legibilidad de n-gramas, sentido con vectores de palabras y sonoridad) selecciona el mejor. Este esquema de muestreo multiple con seleccion externa compensa las limitaciones de un modelo tan pequeno.

## Capacidades

- Generacion de texto creativo en ingles: poemas breves de tres lineas a partir de palabras clave.
- Especializacion en formato prompt `words: <lista>` → tres lineas.
- Inferencia en navegador mediante transformers.js y ONNX cuantizado a int8.
- Ejecucion en CPU con requisitos de memoria muy bajos.
- Capacidad multilingue: solo ingles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Generacion de poesia en el navegador: el modelo se carga con transformers.js y produce tres lineas a partir de palabras introducidas por el usuario, sin enviar datos a un servidor. Adecuado por su tamano de 135M y su exportacion ONNX int8.
- Widget creativo en sitios web: integrar un generador de micro-poemas como elemento interactivo en paginas personales o portfolios, aprovechando que la inferencia ocurre en el cliente.
- Aplicaciones educativas de escritura: proponer composiciones breves a partir de vocabulario seleccionado para ejercicios de creatividad o aprendizaje de ingles.
- Generacion de subtitulos poeticos o pies de foto: producir tres lineas tematicas a partir de etiquetas de contenido para redes sociales o galerias.
- Prototipado de pipelines de generacion con seleccion por juez: usar el modelo como generador de candidatos y combinar con un juez n-grama/vectorial, replicando el esquema del sitio original.
- Demostracion de fine-tuning de SLM en hardware modesto: servir como referencia reproducible de como especializar SmolLM2-135M en CPU con un dataset de unos pocos miles de ejemplos.
- Filtrado o sugerencia de vocabulario: generar variaciones de tres lineas a partir de palabras semilla para inspirar al usuario en herramientas de escritura creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la exportacion ONNX int8 (el repositorio completo ocupa 0,1 GB); en fp32 el modelo base de 135M ronda los 0,5-0,6 GB de pesos.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos moviles y navegadores.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime, llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo), y transformers de Python con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en CPU de portatil, lo que sugiere inferencia en decenas o centenas de milisegundos por generacion en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| muse-lm | 135M | no disponible | en | Apache-2.0 | ONNX int8 | Poesia de tres lineas a partir de palabras clave |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | en | Apache-2.0 | safetensors | Modelo generalista de generacion de texto |
| SmolLM2-360M | 360M | no disponible en esta ficha | en | Apache-2.0 | safetensors | Modelo generalista, mayor capacidad |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | multilingue | Apache-2.0 | safetensors | Modelo generalista con soporte multilingue |

muse-lm se diferencia de los modelos generalistas por su especializacion extrema en una tarea creativa concreta y por su distribucion en ONNX int8 lista para navegador. Frente a SmolLM2-135M base, muse-lm sacrifica generalidad a cambio de adherencia al formato `words: ... --- <tres lineas>`.

## Limitaciones y advertencias

- Modelo muy especializado: fuera de la tarea de generar tres lineas a partir de palabras clave, su calidad como generador generalista sera inferior a la del SmolLM2-135M base.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion y de incoherencia gramatical inherente a un modelo de 135M parametros; el pipeline original lo mitiga generando cuatro borradores y filtrando con un juez externo.
- Dataset pequeno (unos 3.400 ejemplos) y sesgado hacia fragmentos propios del autor y las *Pensees* de Pascal, lo que puede sesgar el estilo y el vocabulario hacia registros filosoficos o literarios.
- No se documentan evaluaciones cuantitativas ni benchmarks publicos.
- No se especifica la longitud de contexto soportada; el prompt debe mantenerse muy corto.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar el cumplimiento de la licencia del modelo base SmolLM2-135M (tambien Apache-2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- La exportacion ONNX int8 puede degradar ligeramente la calidad respecto al modelo en fp32.

## Enlaces

- Hugging Face: https://huggingface.co/mahdikh1265/muse-lm
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Demostracion en el sitio del autor: https://mkhamseh19.com/muse
- Fuente de datos (*Pensees*, Project Gutenberg #18269): https://www.gutenberg.org/ebooks/18269
- Codigo: directorio `lm/` en el repositorio stochastic-muse del autor (no se proporciona URL directa en la informacion disponible)
