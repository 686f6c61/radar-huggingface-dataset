# arnavprabhu/Qwen3.8-27B-GoMLX-V4-8bpw

## Resumen

Qwen3.8-27B-GoMLX-V4-8bpw es una cuantizacion de 8 bits por peso (8-bpw) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario arnavprabhu mediante el motor de cuantizacion GoMLX V4. El checkpoint preserva tanto la torre de vision del VLM original como la cabeza especulativa MTP (multi-token prediction), y esta disenado especificamente para ejecutarse en Apple Silicon con los kernels Metal 4 NAX de las generaciones M5 y M6. El objetivo es ofrecer una compresion practicamente sin perdida de calidad (99,55 % de coincidencia top-1 frente al profesor BF16) en un tamano de 28,39 GB, inferior al de otras alternativas de 8 bits como oQ8e-mtp (30,02 GB) o Unsloth Q8_0 (29,05 GB).

El modelo base es un transformer denso de Qwen con capacidad image-text-to-text, y esta cuantizacion mantiene esa funcionalidad completa. Frente a las alternativas GGUF o MLX Q8, GoMLX V4 reporta un prefill notablemente superior (708 tok/s frente a 398-482 tok/s) gracias al uso de transformadas de Hadamard fusionadas en registro (FWHT-128) y cuantizacion simetrica por bloques de 128 elementos sin puntos cero ni sesgos. La decodificacion, en cambio, es ligeramente mas lenta (9,8 tok/s) que en las alternativas, lo que refleja el compromiso tipico de este formato.

Es relevante ahora porque demuestra que la cuantizacion de bloques enteros simetricos con Hadamard puede igualar o superar la fidelidad de esquemas establecidos como Q8_0 o MLX Q8 en hardware Apple de ultima generacion, con un ahorro de espacio y una aceleracion clara en la fase de prefill, que es la dominante en cargas de trabajo con prompts largos y contexto multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con cabeza MTP; cuantizacion GoMLX `gomlx_sym_block_int` (W8S, GS=128, FWHT-128) |
| Parametros totales | 8.782.643.952 (segun safetensors del repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits por peso (8-bpw), simetrica por bloques de 128, con FWHT-128 fusionada; variantes V4-2bpw y V4-4bpw publicadas por el mismo autor |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx; formato GoMLX `gomlx_sym_block_int`, detectado via `config.json`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente es la del Qwen3.8-27B original: un transformer denso con torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que actua como mecanismo de decodificacion especulativa. GoMLX V4 preserva ambas componentes (vision + MTP) durante la compresion, algo que no todas las alternativas GGUF hacen (Unsloth Q8_0 y UD-Q4_K_XL son solo texto).

La innovacion tecnica del formato W8S reside en la cuantizacion simetrica por bloques de 128 elementos combinada con una transformada rapida de Walsh-Hadamard (FWHT-128) fusionada en registro durante el calculo, sin puntos cero ni sesgos adicionales. Segun la model card, esto reduce el error de reconstruccion (KL limpia de 0,00064 en la variante A16 frente a 0,00093 de MLX Q8 y 0,00046 de Unsloth Q8_0) y permite un prefill de 708 tok/s en un Apple M5 Pro de 64 GB con GPU de 20 nucleos. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en ingles, chino y otros idiomas (multilingual).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de vision preservada.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Capacidades multilingues limitadas a los idiomas declarados (en, zh, multilingual).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Inferencia multimodal local en Mac: el checkpoint esta optimizado para Apple Silicon M1-M6 y permite ejecutar un VLM de 27B con vision en un Mac de 48-64 GB de RAM sin depender de la nube, usando el servidor omlx.
- Procesamiento de documentos con imagenes: al conservar la torre de vision y un prefill de 708 tok/s, es adecuado para extraer informacion de capturas, formularios o diagramas en lotes con prompts largos.
- Servicio de API compatible con OpenAI y Anthropic: `omlx serve` expone endpoints HTTP en localhost:8000, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen esas APIs.
- Asistente conversacional de contexto largo: la ventana de contexto del modelo base (no especificada aqui) y el prefill rapido lo hacen apto para chats con historial extenso y adjuntos de imagen.
- Prototipado e investigacion en cuantizacion: sirve como referencia para comparar esquemas W8S frente a Q8_0, MLX Q8 y oQ8e-mtp en terminos de KL, tamano y velocidad.
- Despliegue en estaciones de trabajo Apple para equipos de desarrollo: con 28,39 GB en disco y 48-64 GB de RAM recomendados, cabe en un MacBook Pro o Mac Studio de gama alta para uso individual o de pequeno equipo.
- Evaluacion de fidelidad de modelos comprimidos: la alta coincidencia top-1 (99,55 %) permite usar esta variante como sustituto casi exacto del profesor BF16 en pruebas de regresion.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 Pro de 64 GB (GPU de 20 nucleos, Metal 4 NAX) frente al profesor BF16 exacto sobre 2.040 tokens estrictamente reservados:

| Modelo | Tamano | KL limpia | KL P99 | Top-1 % | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| GoMLX V4-8bpw | 28,39 GB | 0,00064 (A16) / 0,00087 | 0,0056 | 99,55 (A16) | 708 | 9,8 |
| oQ8e-mtp | 30,02 GB | 0,00062 | 0,0045 | 99,22 | 467 | 9,2 |
| MLX Q8 (gs=64) | 29,61 GB | 0,00093 | 0,0069 | 99,44 | 482 | 9,3 |
| Unsloth Q8_0 (GGUF, solo texto) | 29,05 GB | 0,00046 | 0,0041 | 99,27 | 398 | 9,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden fidelidad de cuantizacion y velocidad, no capacidad del modelo.

## Requisitos de hardware

- RAM recomendada: 48-64 GB o mas en un Mac (segun la model card).
- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de Apple Silicon. El repo ocupa 28,39 GB en disco.
- GPU recomendadas: Apple Silicon M1-M6, con ajuste especifico para M5 y M6 con Metal 4 NAX (GPU de 20 nucleos en el caso medido).
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente; no esta pensado para GPUs NVIDIA/AMD con el runtime GoMLX descrito.
- Opciones de despliegue: GoMLX con kernels Metal 4 NAX (`make install`), servidor omlx (`omlx serve`) que expone APIs OpenAI y Anthropic, y libreria mlx/mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 708 tok/s y decode de 9,8 tok/s en el M5 Pro de referencia; 1,52x mas rapido en prefill que oQ8e-mtp y 1,78x que Unsloth Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Top-1 % | Prefill | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| GoMLX V4-8bpw (este) | 8,78 B (safetensors) | no disponible | 28,39 GB | 99,55 | 708 tok/s | Apache 2.0 | Hugging Face |
| oQ8e-mtp | no disponible | no disponible | 30,02 GB | 99,22 | 467 tok/s | no disponible | Hugging Face |
| MLX Q8 (gs=64) | no disponible | no disponible | 29,61 GB | 99,44 | 482 tok/s | no disponible | Hugging Face |
| Unsloth Q8_0 (GGUF) | no disponible | no disponible | 29,05 GB | 99,27 | 398 tok/s | no disponible | Hugging Face |

La comparativa se limita a las variantes de 8 bits del mismo modelo base incluidas en la model card; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen3.8-27B original, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion introduce ademas un error de reconstruccion medible (KL limpia de 0,00064 en A16), bajo pero no nulo.
- Dependencia de hardware: el formato `gomlx_sym_block_int` y los kernels Metal 4 NAX estan pensados para Apple Silicon; no se documenta soporte para GPUs NVIDIA, AMD ni CPU generica.
- Requiere instalar GoMLX y, para los kernels nativos, Xcode completo; existe una alternativa `make install-no-kernels` sin kernels nativos.
- La decodificacion es mas lenta que en las alternativas (9,8 tok/s frente a 9,2-9,7), por lo que cargas dominadas por generacion larga no se benefician del formato.
- Idiomas declarados limitados a en, zh y multilingual; el rendimiento en castellano no esta documentado.
- El modelo base y esta cuantizacion usan licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B por separado.
- El checkpoint tiene pocas descargas (19) y ningun like en el momento de la consulta, por lo que la validacion por parte de la comunidad es escasa.
- No se especifica la longitud de contexto soportada en la informacion disponible; no debe asumirse un valor concreto.

## Enlaces

- Hugging Face: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion de cuantizacion SYM_BLOCK_INT: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor upstream oMLX: https://github.com/jundot/omlx
- Variante V4-2bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-2bpw
- Variante V4-4bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-4bpw
