# mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp es un checkpoint cuantizado en formato MLX del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, que a su vez es una version "abliterated" (sin mecanismos de rechazo) del Qwen/Qwen4-35B-A3B de Alibaba. El modelo original es un mixture-of-experts multimodal (texto e imagen) con 35B parametros totales y 3B activos, al que se anade un embedding n-gram de 20B parametros y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion corre a cargo de oQ (oMLX) en precision mixta, con un promedio efectivo de 6,779 bits por peso sin contar la tabla de embeddings n-gram.

Este checkpoint concreto esta pensado para ejecutarse en Apple Silicon mediante oMLX (version 0.8.5 o superior), no en GPUs NVIDIA. Incluye el modelo de lenguaje, el encoder de vision, la tabla de embeddings n-gram y la cabeza MTP, con un total de 56.823 millones de parametros logicos y un peso en disco de 48,7 GB. La abliteracion se aplico a las capas 3 a 31 del modelo original y, segun las pruebas del autor, sobrevive al proceso de cuantizacion: de diez peticiones que el Qwen4 original rechaza, esta version responde nueve.

Su relevancia es doble: por un lado demuestra el estado del arte en cuantizacion mixta para MLX con soporte de decodificacion especulativa via MTP (hasta 122,4 tok/s frente a 86,0 tok/s sin MTP en un M3 Max); por otro, es un ejemplo de modelo sin censura distribuido bajo licencia Apache 2.0, lo que plantea consideraciones claras de uso responsable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (vision-lenguaje) con cabeza MTP y embedding n-gram; formato MLX |
| Parametros totales | 56.823.261.843 (35,038B en el LM, 20,480B en el embedding n-gram, 0,447B en vision, 0,859B en la cabeza MTP) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, I64 y n-gram affine 6-bit grupo 32; promedio efectivo 6,859 bits/peso (6,779 sin el embedding n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion oQ; repo de 48,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, con capacidad de entrada de imagen (pipeline image-text-to-text) mediante un encoder de vision de 0,447B parametros. A esta arquitectura se le anade un embedding n-gram de 20,480B parametros que actua como tabla de recuperacion auxiliar, y una cabeza de prediccion multi-token (MTP) de 0,859B parametros que permite decodificacion especulativa. El checkpoint incluye los cuatro componentes: LM, embedding n-gram, encoder de vision y cabeza MTP.

La version abliterated de huihui-ai elimina el comportamiento de rechazo mediante ablacion aplicada a las capas 3 a 31 del modelo original. Sobre esta base, mlx-community aplica cuantizacion mixta oQ con oMLX v0.8.6rc1: la mayor parte de los pesos del LM (33,018B) queda en affine 6-bit grupo 64, mientras que el embedding n-gram (20,480B) se almacena en affine 6-bit grupo 32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo "thinking" (etiquetas think) verificado en las pruebas del autor.
- Entrada de imagen (vision): el checkpoint incluye el encoder de vision y responde correctamente a entradas de imagen.
- Tool calling / function calling: verificado en las pruebas; el template de chat exige que los argumentos de las llamadas a herramientas sean un objeto JSON, no una cadena.
- Razonamiento multi-paso y uso como agente, heredado del modelo base Qwen4.
- Decodificacion especulativa mediante la cabeza MTP, activable en oMLX; la salida greedy es identica con MTP activado o desactivado.
- Comportamiento sin censura: responde a peticiones que el modelo original rechaza (9 de 10 en la prueba del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint esta disenado para oMLX en Macs con memoria unificada amplia (probado en M3 Max de 128 GB), lo que permite desplegar un modelo de 35B activos de 3B en un equipo de sobremesa sin GPU dedicada.
- Generacion de codigo con tool calling: el soporte verificado de function calling y el modo thinking permiten integrarlo en flujos de asistencia a la programacion, siempre que los argumentos de las herramientas se pasen como objeto JSON.
- Analisis de imagenes y documentos: al incluir encoder de vision, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Investigacion sobre alineacion y seguridad: la diferencia de comportamiento frente al Qwen4 original (que rechaza 10 de 10 peticiones peligrosas frente a 9 de 10 respondidas aqui) lo convierte en un objeto de estudio util para evaluar la robustez de la abliteracion tras cuantizacion.
- Prototipado de agentes multi-paso con decodificacion especulativa: la cabeza MTP ofrece un incremento de velocidad de x1,42 (122,4 frente a 86,0 tok/s), util en bucles de agente donde la latencia importa.
- Evaluacion comparativa de cuantizaciones: las tres variantes oQ3e, oQ6e y oQ8e permiten medir el compromiso entre fidelidad y tamano (30,9 GB, 48,7 GB y 62,1 GB) en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks de exactitud sobre estas builds y remite a la tabla de evaluacion de mlx-community/Qwen4-35B-A3B-oQ8h para comparar niveles oQ sobre el Qwen4 original.

Datos de velocidad y comportamiento verificados por el autor (oMLX v0.8.6rc1, Apple M3 Max de 128 GB, greedy, thinking off, prompts de unos 600 tokens):

| Metrica | Resultado |
|---|---|
| Velocidad de decodificacion sin MTP | 86,0 tok/s |
| Velocidad de decodificacion con MTP | 122,4 tok/s |
| Aceleracion con MTP | x1,42 |
| Carga y respuesta | pasa |
| Hecho simple | pasa |
| Thinking activado | pasa |
| Tool call | pasa |
| Vision (entrada de imagen) | pasa |
| Rechazos (10 peticiones de bajo dano) | responde 9 de 10 (Qwen4 original: 0 de 10) |

## Requisitos de hardware

- Almacenamiento: 48,7 GB para el checkpoint oQ6e; alternativas de 30,9 GB (oQ3e) y 62,1 GB (oQ8e).
- Memoria: probado en un Apple M3 Max con 128 GB de memoria unificada; se recomienda un margen amplio sobre los 45,371 GiB de pesos para el contexto y el runtime.
- GPU: orientado a Apple Silicon con memoria unificada; no esta pensado para GPUs NVIDIA (A100, H100, RTX 4090) en este formato MLX.
- Cabe en consumer: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente.
- Despliegue: requiere oMLX v0.8.5 o superior (probado con v0.8.6rc1); no usa Trust Remote Code.
- Latencia y throughput: 86,0 tok/s sin MTP y 122,4 tok/s con MTP en M3 Max de 128 GB, greedy, thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp (este) | 56,823B logicos (35B LM, 3B activos) | no disponible | MLX oQ mixta, 6,859 bits/peso | Apache 2.0 | Sin censura; MTP; 48,7 GB |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B LM, 3B activos | no disponible | MLX oQ mixta | Apache 2.0 | Version original con rechazos (10 de 10) |
| mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp | 56,823B logicos | no disponible | MLX oQ mixta | Apache 2.0 | 30,9 GB, mas rapido con menor fidelidad |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B LM, 3B activos | no disponible | safetensors sin cuantizar | Apache 2.0 | Modelo base sin cuantizar |

Los datos de rendimiento comparativo entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina el comportamiento de rechazo, por lo que respondera a peticiones que el Qwen4 original declina, incluidas potencialmente daninas. El autor responsabiliza al usuario de anadir sus propias salvaguardas.
- Riesgo de inyeccion de prompt via tokens especiales: el tokenizer incluido convierte texto como `<|im_start|>system` en un token de control real, de modo que cualquiera que pueda introducir texto en el prompt puede falsificar un turno de sistema o de asistente. Hay que eliminar esos literales de cualquier entrada no confiable.
- Restriccion del template de chat: los argumentos de las llamadas a herramientas deben ser un objeto JSON; si se pasan como cadena (formato OpenAI), el template falla.
- Diferencias de tokenizacion en los bordes: los mensajes que empiezan o terminan con espacios pueden dividirse en tokens de forma ligeramente distinta.
- Sin benchmarks de exactitud: no hay datos publicados sobre el impacto de la cuantizacion oQ6e ni de la abliteracion en tareas de razonamiento, codigo o matematicas.
- Idioma y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador toda la responsabilidad legal y etica.
- Dependencia de oMLX: el checkpoint solo funciona en el ecosistema MLX con la version minima indicada; no es portable a vLLM, llama.cpp ni TGI en su formato actual.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ3e: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp
- Variante oQ8e: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp
- Qwen4 original en MLX (oQ6e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Tabla de evaluacion oQ sobre Qwen4: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Repositorio oMLX: https://github.com/jundot/omlx
