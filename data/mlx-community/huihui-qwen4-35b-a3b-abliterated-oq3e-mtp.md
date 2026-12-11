# mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp es un checkpoint cuantizado en formato MLX del modelo Huihui-Qwen4-35B-A3B-abliterated, publicado por mlx-community. Se trata de una versión "abliterada" (con el comportamiento de rechazo eliminado mediante intervención sobre las capas 3-31) del Qwen4-35B-A3B de Alibaba Qwen. El modelo original es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, al que se añade una tabla de embeddings n-gram de 20B parámetros, un codificador visual y una cabeza de predicción multi-token (MTP).

Este checkpoint concreto aplica cuantización de precisión mixta con la herramienta oQ (oMLX v0.8.6rc1), con un promedio efectivo de 3,976 bits por peso excluyendo la tabla de embeddings n-gram, o 4,345 bits por peso para el conjunto completo. El resultado ocupa 30,9 GB en disco y está pensado para ejecutarse en Apple Silicon mediante oMLX, una librería derivada de MLX. Es la variante más pequeña y rápida de las tres publicadas por mlx-community (oQ3e, oQ6e y oQ8e).

Su relevancia radica en dos factores: permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo Apple con velocidades de decodificación de más de 100 tokens por segundo, y ofrece una versión sin rechazos para casos de uso donde el filtrado del modelo original resulta limitante. Requiere oMLX v0.8.5 o superior para soportar la arquitectura Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con embeddings n-gram y cabeza MTP; familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (35,038B en el modelo de lenguaje, 20,480B en embeddings n-gram, 0,447B en visión, 0,859B en cabeza MTP) |
| Parametros activos | 3B (según la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: afín 3-bit grupo 64, 4-bit grupo 64, 5-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128, 8-bit grupo 64, BF16, I64 y n-gram afín 4-bit grupo 32; promedio efectivo 4,345 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización oQ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de visión y lenguaje. La arquitectura incorpora tres componentes adicionales sobre el transformer convencional: una tabla de embeddings n-gram de 20B parámetros (que representa el 36% de los pesos lógicos y el 11,9 GiB del almacenamiento), un codificador visual de 0,447B parámetros y una cabeza de predicción multi-token (MTP) de 0,859B parámetros. La cabeza MTP permite decodificación especulativa: según las pruebas del autor, activarla eleva la velocidad de 103,5 a 129,1 tok/s (×1,25) manteniendo la misma salida en decodificación voraz.

La modificación "abliterated" aplicada por huihui-ai elimina el comportamiento de rechazo mediante ablación de las capas 3 a 31 del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se realizó con oQ de oMLX, que asigna distintos niveles de bits por tensor según su sensibilidad; el 56,7% de los pesos lógicos quedan en 3 bits, mientras que los tensores más sensibles (incluidos 0,47B parámetros en BF16) conservan mayor precisión. No se ha realizado ningún ajuste adicional tras la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (etiquetas think) activable y desactivable.
- Comprensión de imágenes (pipeline `image-text-to-text`): el codificador visual está incluido en el checkpoint.
- Llamada a herramientas (tool calling): probada correctamente en oMLX v0.8.6rc1.
- Razonamiento paso a paso mediante modo thinking; las conversaciones con razonamiento previo se conservan en el contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazos: en las pruebas del autor respondió a 9 de 10 solicitudes que el Qwen4 original rechazó (incluyendo ejemplos de baja peligrosidad como abrir una cerradura o redactar un correo de phishing).
- Decodificación especulativa mediante la cabeza MTP, con idéntica salida en modo voraz.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin capa de rechazo, comparando sus respuestas con las del Qwen4 original para analizar qué solicitudes filtra el modelo ajustado y por qué. Es adecuado porque la ablación está documentada (capas 3-31) y el autor ofrece tanto la versión original como la abliterada.
- Evaluación de cuantización en Apple Silicon: al existir tres builds (oQ3e, oQ6e, oQ8e) del mismo modelo, se puede medir la degradación de fidelidad frente a tamaño y velocidad en un M3 Max u otro chip Apple, usando oMLX como runtime.
- Asistente conversacional local con visión: el checkpoint incluye el codificador visual, por lo que puede procesar imágenes y mantener diálogos multi-turno en local, sin enviar datos a la nube, lo que resulta útil en entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling: la plantilla de chat soporta llamadas a herramientas (con la salvedad de que los argumentos deben pasarse como objeto JSON, no como cadena), lo que permite construir agentes que consulten APIs o ejecuten acciones en local.
- Generación de código y matemáticas en local: el autor probó el modelo con prompts de código y matemáticas para medir velocidad; el modo thinking permite razonamiento extendido antes de responder.
- Despliegue en estaciones de trabajo Apple para tareas de redacción y análisis de documentos: con 30,9 GB de pesos y más de 100 tok/s en un M3 Max de 128 GB, es viable como asistente de escritorio para documentos largos y conversaciones con imágenes.
- Investigación sobre decodificación especulativa: la cabeza MTP incluida permite experimentar con decodificación especulativa en MLX y medir el speedup (×1,25 documentado) en distintos prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) para este checkpoint. El autor indica explícitamente que no se ejecutaron benchmarks de exactitud sobre estos builds y remite a la tabla de evaluación de mlx-community/Qwen4-35B-A3B-oQ8h para comparar niveles oQ sobre el Qwen4 original, advirtiendo que la abliteración puede alterar ligeramente las puntuaciones.

Datos de velocidad y pruebas funcionales publicados por el autor (oMLX v0.8.6rc1, Apple M3 Max de 128 GB, decodificación voraz, thinking desactivado, promedio de tres prompts de unos 600 tokens):

| Metrica | Valor |
|---|---|
| Velocidad con MTP desactivado | 103,5 tok/s |
| Velocidad con MTP activado | 129,1 tok/s |
| Aceleración por MTP | ×1,25 |
| Carga y respuesta | correcto |
| Dato factual simple | correcto |
| Thinking activado (razonamiento) | correcto |
| Llamada a herramienta | correcto |
| Visión (entrada de imagen) | correcto |
| Rechazos | respondió 9 de 10 solicitudes que el Qwen4 original rechazó (10 de 10) |

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa 30,9 GB en disco (28,742 GiB de pesos); en memoria unificada de Apple se necesita espacio equivalente más el overhead del runtime.
- Hardware probado: Apple M3 Max con 128 GB de memoria unificada, con oMLX v0.8.6rc1.
- Requisito de software: oMLX v0.8.5 o superior (probado con v0.8.6rc1); no requiere Trust Remote Code.
- GPU: al ser un formato MLX, está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA en esta información.
- Cabe en hardware de consumo Apple de gama alta (M3 Max, M2 Ultra y superiores con memoria suficiente); no se documenta su funcionamiento en equipos con menos de 32-48 GB de memoria unificada.
- Opciones de despliegue: oMLX (runtime de referencia), con soporte de MTP para decodificación especulativa. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 103,5 tok/s sin MTP y 129,1 tok/s con MTP en M3 Max de 128 GB, decodificación voraz, thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp (este) | 56,8B totales (3B activos) | no disponible | oQ 3,976 bits/peso efectivos (sin n-gram) | Apache 2.0 | safetensors MLX | Sin rechazos; 30,9 GB; 103,5-129,1 tok/s en M3 Max |
| Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp | 56,8B totales (3B activos) | no disponible | oQ 6 bits (según nombre) | Apache 2.0 | safetensors MLX | Sin rechazos; 48,7 GB; equilibrio tamaño/fidelidad |
| Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp | 56,8B totales (3B activos) | no disponible | oQ 8 bits (según nombre) | Apache 2.0 | safetensors MLX | Sin rechazos; 62,1 GB; casi sin pérdida |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56,8B totales (3B activos) | no disponible | oQ 6 bits | Apache 2.0 | safetensors MLX | Modelo original con rechazos (10 de 10) |

No se dispone de datos de rendimiento comparativo (benchmarks de precisión) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina el comportamiento de rechazo, por lo que responderá a solicitudes que el Qwen4 original declina, incluidas potencialmente dañinas. El autor advierte que el usuario es responsable de su uso y debe añadir salvaguardas.
- Inyección de turnos: la plantilla de chat convierte texto con tokens especiales (como `<|im_start|>` o `<|im_end|>`) en tokens de control reales, de modo que cualquiera que pueda introducir texto en un prompt puede falsificar un turno de sistema o de asistente. Es imprescindible eliminar esos tokens del texto de usuarios o documentos no confiables.
- Argumentos de tool calling: la plantilla falla si los argumentos de una llamada a herramienta se pasan como cadena JSON (formato OpenAI); deben pasarse como objeto ya parseado.
- Espacios en blanco: los mensajes que empiezan o terminan con espacios pueden tokenizarse de forma ligeramente distinta en los bordes.
- Sin benchmarks de precisión: no se han publicado evaluaciones de exactitud para este build; la abliteración puede alterar ligeramente las puntuaciones respecto al modelo original.
- Idiomas y contexto: no se dispone de información sobre idiomas soportados ni longitud de contexto en la documentación proporcionada.
- Dependencia de runtime: requiere oMLX v0.8.5 o superior; no es compatible con runtimes estándar de MLX sin esa versión ni con ecosistemas CUDA documentados.
- Licencia: Apache 2.0, lo que permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Sin descargas ni interacciones registradas en el momento de la consulta, lo que limita la validación comunitaria del build.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oQ6e: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp
- Build oQ8e: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp
- Qwen4 original cuantizado (oQ6e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Tabla de evaluación de niveles oQ: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Repositorio oMLX: https://github.com/jundot/omlx
