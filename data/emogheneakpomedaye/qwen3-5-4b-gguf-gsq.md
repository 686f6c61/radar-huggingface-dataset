# EmogheneAkpomedaye/Qwen3.5-4B-GGUF-GSQ

## Resumen

Qwen3.5-4B-GGUF-GSQ es una cuantizacion GGUF de 2 bits (formato Q2_K_XL) del modelo Qwen/Qwen3.5-4B, publicada por el usuario EmogheneAkpomedaye y basada en el trabajo de GSQ (Gumbel-Softmax Quantization) del IST-DASLab. El checkpoint parte de la inicializacion publica Unsloth UD-Q2_K_XL y aplica una refinacion GSQ que reaprende las asignaciones discretas de la rejilla de cuantizacion dentro de cada bloque K-Quant, manteniendo el formato binario estandar GGUF. El resultado es un fichero intercambiable con cualquier GGUF Q2_K_XL de Qwen3.5-4B que se ejecuta sin cambios en llama.cpp, Ollama o LM Studio.

El modelo resuelve un problema concreto de despliegue: obtener un LLM de 4.205.751.296 parametros en un fichero de aproximadamente 1,9 GB con una perdida de calidad mucho menor que la de una cuantizacion Q2_K convencional. Segun los datos del autor, la refinacion GSQ eleva AIME 25 de 26,67 a 60,00, GPQA Diamond de 56,06 a 67,17 y GSM8K de 79,61 a 88,48 frente al checkpoint Unsloth de partida, con una reduccion del consumo de tokens de salida en MMLU-Pro de 55,32M a 41,82M.

Es relevante ahora porque demuestra que la cuantizacion post-entrenamiento de muy baja precision (2 bits) puede acercarse al rendimiento de precisiones mayores sin cambiar el formato en disco ni el runtime, lo que habilita inferencia de un modelo de 4B en hardware con muy poca memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF K-Quant Q2_K_XL (2 bits), refinado con GSQ (Gumbel-Softmax Quantization) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (K-Quant, compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.5-4B, cuyos detalles tecnicos (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO) no se especifican en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: se parte del GGUF Unsloth UD-Q2_K_XL, se aplica una refinacion GSQ basada en muestreo Gumbel-Softmax que reaprende las asignaciones discretas de la rejilla de cuantizacion dentro de cada bloque K-Quant, y finalmente se vuelve a empaquetar en el mismo formato Q2_K.

El fichero resultante es bit a bit un GGUF Q2_K estandar: GSQ solo modifica los valores de los pesos cuantizados, no la estructura en disco ni el tamano del fichero, que coincide con el del Q2_K_XL original. La innovacion tecnica destacable es precisamente esa: mejora la calidad de una cuantizacion de 2 bits sin introducir un formato nuevo ni requerir cambios en el runtime de inferencia. El metodo esta descrito en el paper arXiv:2604.18556 y su codigo en el repositorio IST-DASLab/GSQ.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: el autor reporta resultados en AIME 25, GSM8K y MMLU-Pro, con modo de razonamiento (etiquetas think) habilitado o deshabilitado segun la tarea.
- Instrucciones y seguimiento de formato: evaluado en IFEval.
- Conocimiento cientifico: evaluado en GPQA Diamond.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Inferencia en portatil o equipo de escritorio sin GPU dedicada: un fichero de unos 1,9 GB en Q2_K_XL cabe en RAM y permite ejecutar Qwen3.5-4B con llama.cpp o Ollama en CPU, algo inviable con pesos en BF16.
- Asistente conversacional local y sin conexion: el modelo se carga en LM Studio o Ollama como sustituto directo del GGUF estandar, con el mismo consumo de memoria y mejor calidad percibida en respuestas de razonamiento.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan GSQ frente a k-quants convencionales pueden usar este checkpoint como referencia reproducible con los mismos scripts de llama.cpp.
- Despliegue en dispositivos edge o contenedores con limites estrictos de memoria: al mantener el formato Q2_K, se integra en pipelines existentes sin cambiar el runtime ni el tamano de imagen.
- Generacion de codigo y resolucion de problemas matematicos en entornos con recursos limitados: el salto reportado en GSM8K (79,61 a 88,48) y AIME 25 (26,67 a 60,00) lo hace util para tareas de razonamiento donde un Q2_K clasico degrada demasiado.
- Prototipado rapido de aplicaciones de texto: permite validar prompts y flujos conversacionales con un modelo de 4B en una maquina de desarrollo antes de escalar a un despliegue mayor.

## Benchmarks y rendimiento

Evaluaciones zeroshot reportadas por el autor, comparando el checkpoint GSQ con la inicializacion Unsloth UD-Q2_K_XL:

| Modelo | AIME 25 | GPQA Diamond | IFEval | GSM8K | MMLU-Pro |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q2_K_XL | 26,67 | 56,06 | 76,14 | 79,61 | 66,78 |
| GSQ-refined Q2_K_XL | 60,00 | 67,17 | 82,97 | 88,48 | 70,87 |

Notas de evaluacion del autor: el modelo Unsloth se evaluo con el modo de razonamiento desactivado en todas las tareas porque su modo think estaba roto y daba peores resultados. Para el modelo GSQ, AIME 25 y GPQA Diamond se evaluaron con razonamiento activado, mientras que IFEval, GSM8K y MMLU-Pro se evaluaron con razonamiento desactivado. En MMLU-Pro ambos modelos tuvieron un presupuesto maximo de 32K tokens de salida; el modelo Unsloth consumio 55,32M tokens en total y el GSQ 41,82M.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,9 GB para los pesos en Q2_K_XL, mas la memoria de contexto y el overhead del runtime; con contexto largo la huella crece de forma proporcional.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU con 4 GB o mas de VRAM puede alojar los pesos, y las GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime que consuma GGUF K-Quant; el fichero es un reemplazo directo del Q2_K_XL estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF-GSQ (Q2_K_XL) | 4,2B | no disponible | GGUF Q2_K | Apache 2.0 | Refinado con GSQ; resultados de la tabla anterior |
| Unsloth UD-Q2_K_XL (Qwen3.5-4B) | 4,2B | no disponible | GGUF Q2_K | Apache 2.0 | Inicializacion del anterior; mismo tamano de fichero |
| Qwen/Qwen3.5-4B (BF16) | 4,2B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, salvo los del Unsloth UD-Q2_K_XL incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Cuantizacion de 2 bits: aunque GSQ mejora la calidad frente al Q2_K_XL de partida, sigue siendo una precision muy baja y puede degradar tareas no evaluadas.
- Los resultados de benchmarks provienen del autor y no han sido verificados de forma independiente; ademas, las condiciones de evaluacion difieren entre modelos (razonamiento activado o desactivado segun la tarea), lo que limita la comparacion directa.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es esperable en un modelo de 4B cuantizado a 2 bits.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El README menciona la ruta de descarga ISTA-DASLab/Qwen3.5-4B-GGUF-GSQ, distinta del ID del repositorio consultado (EmogheneAkpomedaye/Qwen3.5-4B-GGUF-GSQ); conviene verificar la procedencia antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EmogheneAkpomedaye/Qwen3.5-4B-GGUF-GSQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2604.18556
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Coleccion GSQ: https://huggingface.co/collections/ISTA-DASLab/gsq
