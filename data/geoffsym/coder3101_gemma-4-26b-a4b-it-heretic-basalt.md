# geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt

## Resumen

Este repositorio contiene un empaquetado en formato Basalt del modelo `coder3101/gemma-4-26B-A4B-it-heretic`, un fine-tune del `google/gemma-4-26B-A4B-it` de Google. El autor del pack es geoffsym, que aplica la misma receta de conversion que el proyecto Basalt: expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, torre de vision en BF16 y un drafter de decodificacion especulativa basado en `google/gemma-4-26B-A4B-it-assistant`. El resultado es un unico fichero de 17,16 GiB (18.425.224.608 bytes) listo para servirse con el motor Basalt.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (de ahi la nomenclatura A4B). Es multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La ventana de contexto configurada en el ejemplo de servicio es de 262.144 tokens (256K), con KV cache en FP16.

La relevancia de este pack es practica: permite ejecutar un modelo MoE de 26B con vision y contexto de 256K en una GPU de consumo de 16 GB (RTX 5060 Ti) gracias a la combinacion de cuantizacion agresiva de expertos, offload a RAM y decodificacion especulativa. Es un artefacto de despliegue, no un modelo nuevo: no aporta pesos originales ni entrenamiento adicional respecto a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal image-text-to-text |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | ~4B por token (sufijo A4B) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision), KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parametros totales y unos 4B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. Incluye una torre de vision que procesa imagenes junto al texto, de ahi su pipeline image-text-to-text. El fine-tune "heretic" del autor coder3101 parte del checkpoint oficial de Google; no se dispone en la informacion proporcionada de detalles sobre el dataset de ajuste, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio es el empaquetado para Basalt: los expertos enrutados se cuantizan a NVFP4, mientras que atencion, MLP y cabeza se mantienen en FP8 y la torre de vision en BF16. Ademas se integra un drafter (`gemma-4-26B-A4B-it-assistant`) para decodificacion especulativa, lo que eleva el throughput de generacion. El pack requiere Basalt 0.6.0 o superior y hardware NVIDIA Blackwell (compute capability `sm_120`). El fichero se genero con Basalt `0.6.2.560.g9c51e137b` mediante la herramienta `tools/convert/convert.py`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 262.144 tokens).
- Procesamiento de imagenes y texto combinados (image-text-to-text), incluyendo descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Generacion de codigo y matematicas, heredadas del modelo base Gemma 4.
- Decodificacion especulativa integrada mediante drafter, con una tasa de aceptacion medida del 66,2 % en el benchmark del autor.
- Vision con gestion dinamica de memoria (`--vision dynamic`), que carga y descarga la torre de vision segun necesidad.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias a la ventana de 256K tokens, se puede ingerir un manual tecnico completo con diagramas y hacer preguntas cruzadas sobre texto y figuras en una sola pasada.
- Asistente de codigo en local: el modelo base Gemma 4 esta orientado a generacion de codigo; el pack permite desplegarlo en una estacion de trabajo con GPU Blackwell de 16 GB, sin depender de la nube.
- Procesamiento de imagenes medicas o tecnicas para extraccion estructurada: la torre de vision en BF16 conserva precision en la codificacion visual, adecuada para tareas de OCR y descripcion detallada.
- Servicio de atencion al cliente con historial extenso: la ventana de 262K permite mantener conversaciones muy largas o concatenar multiples tickets sin truncar contexto.
- Investigacion sobre alineacion y comportamiento: al ser un fine-tune "heretic" (orientado a reducir rechazos), resulta util para estudiar sesgos y comportamiento de modelos desalineados en entornos controlados.
- Despliegue edge en hardware de consumo: con 11,41 GiB de VRAM y 11,08 GiB de RAM medidos, cabe en una RTX 5060 Ti de 16 GB, lo que habilita prototipos y demos locales de un MoE de 26B con vision.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la combinacion de contexto largo y decodificacion a 111,4 t/s permite iterar sobre grandes volumes de documentos recuperados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark de serving del autor, medidos en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 y Basalt `0.7.1.327.g516d7ade4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1644,7 | 111,4 | 66,2 % | 11,41 | 11,08 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB con contexto de 262.144 tokens y KV en FP16, segun la medicion del autor.
- RAM del sistema: 11,08 GiB adicionales en el mismo escenario (offload parcial de expertos).
- GPU recomendadas: NVIDIA Blackwell con compute capability `sm_120` (por ejemplo, RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, B200). El motor Basalt 0.6.0+ exige esta arquitectura.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB con 64 GB de RAM DDR4, segun el benchmark del autor.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`). No hay pesos en safetensors, GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: prefill de 1644,7 t/s y decode de 111,4 t/s a profundidad de prompt 2.048 y contexto maximo, con 66,2 % de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt | 26B totales, ~4B activos | 262.144 | `.basalt` | Apache 2.0 | NVIDIA Blackwell `sm_120` |
| coder3101/gemma-4-26B-A4B-it-heretic (base de este pack) | 26B totales, ~4B activos | no disponible | safetensors (presumible) | Apache 2.0 | GPU generica |
| google/gemma-4-26B-A4B-it (modelo original) | 26B totales, ~4B activos | no disponible | safetensors (presumible) | Apache 2.0 | GPU generica |
| jesdga/Gemma-4-Basalt (misma receta, sin fine-tune heretic) | 26B totales, ~4B activos | no disponible | `.basalt` | Apache 2.0 | NVIDIA Blackwell `sm_120` |

La comparativa se limita a la familia Gemma 4 26B A4B porque no se dispone de datos de benchmarks de calidad que permitan contrastar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia de hardware: el pack solo funciona en GPU NVIDIA Blackwell (`sm_120`) con Basalt 0.6.0 o superior. No es portable a otras GPUs ni a otros motores de inferencia.
- Formato propietario: los pesos estan en formato `.basalt`, no en safetensors ni GGUF, lo que impide su uso con vLLM, llama.cpp, Ollama o TGI.
- Fine-tune "heretic": el ajuste esta orientado a reducir rechazos, lo que puede aumentar la probabilidad de generar contenido inapropiado o danino. Requiere filtros y evaluacion adicionales antes de cualquier uso en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se dispone de evaluaciones especificas de fidelidad para este fine-tune.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Sesgos: no se han publicado analisis de sesgo en la informacion disponible.
- Contexto: aunque la ventana configurada es de 262.144 tokens, el rendimiento a profundidades mayores puede degradarse; el benchmark solo mide prefill y decode con profundidad de prompt 2.048.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Google y del fine-tune de coder3101.
- Repositorio con muy poca traccion (31 descargas, 0 likes) y creado recientemente; no hay evidencia de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt
- Modelo base del pack: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
