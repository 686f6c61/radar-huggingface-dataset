# MubitLabs/Mubit-Edge-DeepSeekR1-1.5B-Debugger

## Resumen

Mubit-Edge-DeepSeekR1-1.5B-Debugger es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek, desarrollado por MubitLabs mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos) a traves de la plataforma Mubit. El modelo esta especializado en depuracion de codigo Python: detecta y corrige errores en fragmentos de codigo, con un enfasis explicito en eliminar los bucles de repeticion tipicos de los modelos de razonamiento pequenos y en compactar la salida.

El modelo mantiene la arquitectura Qwen2 del modelo base, con 1.777.088.000 parametros totales (aproximadamente 1,78B) y un tamano de repositorio de 3,6 GB en safetensors. Su propuesta de valor es un checkpoint BF16 autonomo, sin necesidad de `trust_remote_code` ni de hooks externos, que segun la model card duplica la tasa de exito en tareas de depuracion con pytest (del 12,5% al 25,0%), reduce los bucles de repeticion al 0,0% y recorta la longitud media de salida un 81,1%.

Es relevante para quienes necesitan un modelo pequeno, con licencia MIT y desplegable en entornos de borde (edge), navegador via WebGPU o pipelines de CI/CD, donde el coste por token y la latencia importan mas que la calidad bruta en tareas generales. La informacion disponible sobre el modelo es limitada: procede casi exclusivamente de la model card del autor y no hay datos independientes de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun el modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); exportacion ONNX FP16 y cuantizacion Q4/Q4F16 para WebGPU via Transformers.js; huella Q4 de aproximadamente 980 MB segun la model card |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base esta orientado principalmente a ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); exportable a ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de aproximadamente 1,78B parametros. Segun la model card, el ajuste no se realizo mediante fine-tuning convencional con pares de instrucciones, sino mediante "weight-space programming" en la plataforma Mubit, una tecnica que el autor describe como compilar politicas, habilidades de dominio y guardarrailes directamente en los pesos del modelo, con una garantia declarada de "zero forgetting" matematicamente acotada. El resultado es un checkpoint autonomo sin hooks ni codigo remoto.

En cuanto a los datos, la model card indica que el modelo se construyo y evaluo exclusivamente con datos de codigo abierto permisivos (MIT), en concreto SWE-bench/SWE-smith y benchmarks de depuracion originales verificados con pytest. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La evaluacion se realizo sobre 16 tareas de depuracion Python estrictamente no vistas, ejecutadas en vivo con pytest real.

## Capacidades

- Generacion de codigo Python y correccion de errores en fragmentos de codigo, con salida orientada a parches ejecutables.
- Razonamiento compacto: genera una media de 25,8 tokens de razonamiento (etiquetas think) frente a 0,0 del modelo base, manteniendo la salida total muy corta.
- Supresion de bucles de repeticion: la model card reporta una tasa de repeticion del 0,0% frente al 6,2% del base.
- Alta validez sintactica de Python: 87,5% frente al 56,2% del modelo base en la evaluacion declarada.
- Despliegue en navegador: soporte de exportacion ONNX y cuantizacion Q4/Q4F16 para WebGPU con Transformers.js.
- Compatibilidad con text-generation-inference y vLLM segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingues mas alla de lo que herede del modelo base.

## Casos de uso

- Depuracion automatizada en pipelines de CI/CD: el modelo puede recibir un fragmento de codigo y la traza de error de pytest y devolver un parche candidato; su salida corta (71,8 tokens de media) y su baja latencia (0,667 s por bug) lo hacen viable como paso automatico en cada commit.
- Asistente de correccion en editores e IDE: integrado como servicio local, sugiere correcciones de sintaxis y logica en Python con una tasa de validez sintactica del 87,5%, reduciendo iteraciones manuales del desarrollador.
- Herramienta educativa de depuracion: al generar razonamientos breves (unas 25 etiquetas think de media) en lugar de cadenas de pensamiento largas, resulta adecuado para explicar errores a estudiantes sin saturar la interfaz.
- Despliegue en el navegador: gracias a la exportacion ONNX/WebGPU y a su huella Q4 de aproximadamente 980 MB, puede ejecutarse en una demo web de depuracion de Python sin backend, con la privacidad que ello implica.
- Agente de borde en dispositivos con poca VRAM: su tamano de 1,78B permite ejecutarlo en GPUs de consumo (por ejemplo, 8 GB) y en entornos embebidos donde un modelo mayor no cabe.
- Generacion de tests y correcciones en lote: su capacidad de producir codigo Python sintacticamente valido y sin bucles lo hace util para tareas masivas de limpieza o reparacion de fragmentos de codigo en repositorios.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia practica de "weight-space programming" frente a fine-tuning clasico, al publicar metricas estructuradas y manifiestos de checksums.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor, sobre 16 tareas de depuracion Python no vistas y ejecutadas con pytest real. No hay resultados independientes.

| Metrica | Base (DeepSeek-R1-Distill-Qwen-1.5B) | Mubit-Edge-DeepSeekR1-1.5B-Debugger | Delta |
|---|---|---|---|
| Tasa de exito en correccion de bugs (pytest real) | 12,5% | 25,0% | +12,5 pp |
| Tasa de bucles de repeticion (menor es mejor) | 6,2% | 0,0% | -6,2 pp |
| Validez sintactica de Python | 56,2% | 87,5% | +31,2 pp |
| Tokens de salida medios (compactacion) | 378,9 | 71,8 | -81,1% |
| Tokens de razonamiento medios (etiquetas think) | 0,0 | 25,8 | +25,8 tok |
| Latencia media por bug | 1,647 s | 0,667 s | -0,980 s (2,47x mas rapido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,6 GB de pesos, unos 4-5 GB con overhead de inferencia.
- VRAM estimada en Q4: aproximadamente 980 MB de pesos segun la model card, unos 1,5-2 GB con overhead, lo que permite ejecucion en GPUs integradas y en el navegador.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060/4060 en adelante); A100/H100 no son necesarias para este tamano, aunque pueden usarse para servir en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 8 GB o mas; en Q4 tambien en dispositivos de 4 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`), Transformers con `trust_remote_code=False`, text-generation-inference (segun tags), exportacion ONNX con optimum-cli y cuantizacion WebGPU con Transformers.js; llama.cpp y Ollama no se mencionan en la model card.
- Latencia y throughput: la model card reporta 0,667 s por bug de media en su entorno de evaluacion (sin especificar hardware); no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-DeepSeekR1-1.5B-Debugger | 1,78B | No disponible | Depuracion Python, anti-bucle | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible | Razonamiento general destilado | MIT | Hugging Face |
| Qwen2.5-Coder-1.5B | 1,5B | No disponible en esta ficha | Generacion de codigo | Apache 2.0 (segun su model card) | Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | No disponible en esta ficha | Generacion de codigo | Licencia propia de DeepSeek | Hugging Face |

La comparativa es orientativa: no hay benchmarks comunes publicados entre estos modelos en la informacion disponible, por lo que no es posible establecer una comparacion cuantitativa rigurosa. El principal diferenciador del modelo de MubitLabs es su especializacion en depuracion con supresion de bucles y compactacion de salida, mas que su rendimiento general.

## Limitaciones y advertencias

- Evaluacion muy reducida: los resultados se basan en 16 tareas, una muestra pequena que limita la significacion estadistica de las mejoras reportadas.
- Datos no verificados por terceros: todas las metricas proceden de la model card del autor; no hay evaluaciones independientes.
- Especializacion estrecha: el ajuste esta orientado a depuracion de Python; su rendimiento en otras tareas (razonamiento general, otros lenguajes) puede haberse degradado respecto al base, aunque el autor afirma "zero forgetting".
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede producir parches plausibles pero incorrectos; la validacion con pytest real sigue siendo imprescindible en produccion.
- Idiomas: no se declaran idiomas soportados; es probable que el rendimiento fuera del ingles sea limitado, aunque no hay datos.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar su uso en repositorios grandes o conversaciones multi-turno largas.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe conservar la atribucion al modelo base de DeepSeek y verificar las condiciones de los datos de entrenamiento citados (SWE-smith).
- Fecha de publicacion futura en los metadatos (diciembre de 2026) y cero descargas: modelo muy reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-DeepSeekR1-1.5B-Debugger
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Plataforma Mubit: https://beta.mubit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Manifiesto de checksums: https://huggingface.co/MubitLabs/Mubit-Edge-DeepSeekR1-1.5B-Debugger/blob/main/sha256_manifest.json
- Resumen de benchmarks: https://huggingface.co/MubitLabs/Mubit-Edge-DeepSeekR1-1.5B-Debugger/blob/main/benchmark_summary.json
- Configuracion ONNX WebGPU: https://huggingface.co/MubitLabs/Mubit-Edge-DeepSeekR1-1.5B-Debugger/blob/main/onnx_webgpu_config.json
