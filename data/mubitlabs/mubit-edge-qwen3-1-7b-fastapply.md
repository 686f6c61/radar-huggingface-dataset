# MubitLabs/Mubit-Edge-Qwen3-1.7B-FastApply

## Resumen

Mubit-Edge-Qwen3-1.7B-FastApply es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por MubitLabs mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos). El modelo esta especializado en una tarea muy concreta: aplicar diferencias de codigo (diff-apply) sobre ficheros completos, es decir, recibir un fichero y un parche y devolver el fichero editado de forma correcta y sintacticamente valida. Esta pensado para despliegue local en el borde (edge), con una huella de aproximadamente 1.080 MB en cuantizacion Q4.

La relevancia del modelo radica en su enfoque de compilacion de habilidades directamente en los pesos, sin necesidad de adaptadores externos ni de codigo remoto (`trust_remote_code=False`, cero hooks). Segun la model card, parte del modelo base Qwen3-1.7B y mejora el porcentaje de coincidencia exacta normalizada en tareas de edicion de codigo retenidas del 25,0 % al 39,6 %, y la validez sintactica del 77,1 % al 93,8 %.

El modelo conserva la compatibilidad con transformers, vLLM y exportacion ONNX/WebGPU, lo que lo hace apto tanto para servidores como para navegador. Su licencia Apache-2.0 y el uso exclusivo de datos permisivos en su construccion facilitan su adopcion comercial. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 / Q4F16 para WebGPU (via Transformers.js); bfloat16 y fp16 en transformers/vLLM; ONNX fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportacion ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1,72 mil millones de parametros. Sobre esa base, MubitLabs aplica su tecnica de "weight-space programming", que segun el autor compila habilidades de dominio directamente en los pesos del modelo con una cota matematica de olvido nulo ("zero forgetting"). No se trata de un LoRA ni de un adaptador: los pesos resultantes son pesos completos cargables con transformers estandar sin codigo remoto.

El entrenamiento y la evaluacion se realizaron exclusivamente sobre datos de licencia permisiva: el split `test` de `Kortix/FastApply-dataset-v1.0` (Apache-2.0) y ediciones filtradas por permisividad de `nuprl/EditPackFT` (MIT). La evaluacion retenida se hizo sobre 48 tareas estrictamente fuera de entrenamiento (24 del test de FastApply y 24 de EditPackFT disjuntas). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el propio metodo de compilacion de pesos, que preserva la compatibilidad con el ecosistema estandar (vLLM, ONNX, WebGPU) y elimina la necesidad de adaptadores en tiempo de inferencia.

## Capacidades

- Edicion de codigo por diff-apply: recibe un fichero y un parche y devuelve el fichero editado, con cumplimiento del envoltorio `<updated_code>` (etiqueta de codigo actualizado) en el 93,8 % de los casos.
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B.
- Razonamiento y generacion de codigo general, aunque el ajuste esta orientado a la tarea de aplicacion de diffs.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este ajuste concreto.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo esta disenado para un unico paso de aplicacion de parche.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: salida estructurada con envoltorio `<updated_code>` y validacion sintactica medida con `ast.parse`.
- Compatibilidad de despliegue: transformers, vLLM, ONNX y WebGPU (navegador).

## Casos de uso

- Aplicacion automatica de parches en pipelines de CI/CD: el modelo toma el diff generado por un agente o por un LLM mayor y produce el fichero final editado, reduciendo la tasa de parches que rompen la sintaxis gracias a su 93,8 % de validez sintactica.
- Edicion de codigo en el navegador: mediante exportacion ONNX y cuantizacion Q4/Q4F16 con Transformers.js, permite aplicar diffs localmente en una aplicacion web sin enviar el codigo a un servidor, con una huella de ~1.080 MB.
- Asistente de codigo en el borde (edge): integrado en un IDE o editor ligero que corre en local, aplica las sugerencias de un modelo mayor sin depender de la nube, preservando la privacidad del codigo.
- Herramienta de refactorizacion por lotes: dado un conjunto de parches generados por otro modelo, este ajuste los materializa sobre los ficheros de forma consistente y verificable, con una similitud media de secuencia de 0,8972 frente al fichero de referencia.
- Componente de un pipeline de agentes: un agente de razonamiento propone el diff y este modelo, mas pequeno y especializado, lo aplica; la separacion de responsabilidades reduce el coste y la latencia del paso de aplicacion.
- Validacion y reparacion de parches: dado que mide la coincidencia exacta y la validez sintactica, puede usarse como paso de verificacion que detecta y corrige diffs mal formados antes de integrarlos en el repositorio.
- Despliegue en hardware modesto: con 1,72 B de parametros y cuantizacion Q4, cabe en GPUs de consumo y en entornos con poca VRAM, lo que facilita su uso en estaciones de trabajo de desarrolladores.

## Benchmarks y rendimiento

Evaluacion retenida sobre N=48 tareas de edicion de codigo (24 del test de FastApply + 24 de EditPackFT):

| Metrica | Base Qwen3-1.7B | Mubit-Edge-FastApply | Delta |
|---|---|---|---|
| Coincidencia exacta normalizada de fichero | 25,0 % | 39,6 % | +14,6 pp |
| Coincidencia exacta estricta | 25,0 % | 37,5 % | +12,5 pp |
| Similitud media de secuencia vs. fichero de referencia | 0,8761 | 0,8972 | +0,0211 |
| Validez sintactica (ast.parse / delimitadores) | 77,1 % | 93,8 % | +16,7 pp |
| Cumplimiento del envoltorio `<updated_code>` | 95,8 % | 93,8 % | -2,1 pp |
| Throughput por lotes (tok/s) | 109,9 | 99,6 | -10,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 3,4 GB para los pesos mas overhead de activaciones (el repo pesa 3,5 GB); en cuantizacion Q4, alrededor de 1.080 MB de huella.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; para Q4 basta con ~1,5 GB. Funciona en A100, H100, RTX 4090 y GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, incluso en modelos con 4-6 GB de VRAM en cuantizacion Q4.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`), transformers, exportacion ONNX con `optimum-cli` y despliegue WebGPU en navegador con Transformers.js.
- Latencia y throughput: el autor reporta 99,6 tok/s en inferencia por lotes (frente a 109,9 tok/s del base), una ligera perdida de velocidad del orden del 9 % respecto al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-Qwen3-1.7B-FastApply | 1,72 B | no disponible | Diff-apply / edicion de codigo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Kortix/FastApply (familia) | no disponible | no disponible | Diff-apply | no disponible | Hugging Face |

La comparacion directa con el modelo base muestra la mejora especifica en la tarea de aplicacion de diffs (+14,6 pp en coincidencia exacta normalizada) a costa de una ligera perdida de throughput (-10,3 tok/s). No se dispone de datos de otros modelos especializados en diff-apply para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta optimizado para diff-apply; su rendimiento en tareas generales de generacion o razonamiento puede degradarse respecto al modelo base.
- El cumplimiento del envoltorio `<updated_code>` baja ligeramente (de 95,8 % a 93,8 %), por lo que en produccion conviene validar el formato de salida.
- La evaluacion se realizo sobre solo 48 tareas, una muestra pequena que limita la significancia estadistica de las mejoras reportadas.
- Riesgo de alucinacion inherente a los modelos de 1,7 B: puede inventar lineas o modificar codigo no previsto por el parche.
- No se documentan los idiomas soportados ni el contexto maximo; no se recomienda asumir capacidades multilingues sin verificacion.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3-1.7B hereda los sesgos de su modelo base y de sus datos de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios fuera de los datos de entrenamiento.
- Las metricas de rendimiento y throughput provienen del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-Qwen3-1.7B-FastApply
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Plataforma Mubit: https://beta.mubit.ai
- Dataset FastApply: https://huggingface.co/datasets/Kortix/FastApply-dataset-v1.0
- Dataset EditPackFT: https://huggingface.co/datasets/nuprl/EditPackFT
- Transformers.js: https://github.com/huggingface/transformers.js
- Metricas estructuradas: `benchmark_summary.json` (en el repo del modelo)
- Configuracion WebGPU: `onnx_webgpu_config.json` (en el repo del modelo)
- Checksums SHA-256: `sha256_manifest.json` (en el repo del modelo)
