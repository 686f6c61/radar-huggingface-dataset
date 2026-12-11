# mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado originalmente por Qwen. Sobre esa base, huihui-ai aplico una tecnica de abliteration (ablacion de las capas 3 a 31) para eliminar el comportamiento de rechazo del modelo original, y mlx-community lo ha cuantizado en precision mixta (oQ) para su ejecucion en hardware Apple Silicon.

El modelo combina un transformer MoE de 35.000 millones de parametros con 3.000 millones activos por token, una tabla de embeddings n-gram de 20.480 millones de parametros, un codificador visual de 447 millones y una cabeza de prediccion multi-token (MTP) de 859 millones. El total de parametros almacenados asciende a 56.823 millones, con un promedio efectivo de 8,736 bits por peso en este checkpoint (8,588 excluyendo la tabla n-gram).

Su relevancia radica en tres factores: es un modelo multimodal (image-text-to-text) ejecutable en local sobre Apple Silicon mediante oMLX, incorpora decodificacion especulativa via MTP con una mejora de velocidad de 1,34x, y ofrece una variante sin censura orientada a casos de uso donde los rechazos del modelo base resultan un obstaculo. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (35.038B LM + 20.480B embeddings n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8,736 bits/peso efectivos): affine 8-bit grupo 128, affine 8-bit grupo 64, BF16 y n-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizacion oQ mixta) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas de vision-lenguaje. Incorpora un codificador visual de 447 millones de parametros, una tabla de embeddings n-gram de 20.480 millones que actua como memoria asociativa adicional, y una cabeza de prediccion multi-token (MTP) de 859 millones que habilita decodificacion especulativa. La abliteration aplicada por huihui-ai abarca las capas 3 a 31 del modelo, eliminando la direccion de rechazo en el espacio de activaciones.

Este checkpoint concreto ha sido cuantizado por mlx-community con la herramienta oQ (oMLX v0.8.6rc1) en precision mixta: el 60,8% de los pesos usa affine 8-bit con grupo 64, el 36,0% corresponde a la tabla n-gram en affine 8-bit con grupo 32, el 2,4% usa affine 8-bit con grupo 128 y el 0,8% permanece en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el codificador visual integrado.
- Modo de razonamiento explicito (thinking mode) con etiquetas think, verificado en las pruebas del autor.
- Tool calling y function calling, con la salvedad de que los argumentos deben pasarse como objeto JSON y no como cadena.
- Decodificacion especulativa mediante la cabeza MTP, activable en oMLX (salida greedy identica con MTP activado o desactivado).
- Comportamiento sin censura: responde a solicitudes que el modelo original rechaza (10 de 10 en la prueba de rechazos del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo, comparando respuestas con la version stock de Qwen4 para analizar que direcciones de activacion codifican la negativa.
- Procesamiento de documentos con imagenes en local: al ser multimodal y ejecutable en Apple Silicon, sirve para extraer texto y describir figuras de PDFs o capturas sin enviar datos a la nube.
- Asistencia creativa sin filtros: escritura de ficcion con tematicas sensibles (violencia, crimen, dialogos crudos) donde los rechazos del modelo base interrumpen el flujo creativo.
- Red teaming y pruebas de robustez: generacion de prompts adversarios y escenarios de ataque para evaluar las defensas de otros sistemas, aprovechando que el modelo no se niega a producirlos.
- Desarrollo de agentes con tool calling en macOS: integracion en flujos multi-paso que requieren llamadas a funciones y razonamiento intermedio, con la ventaja de la decodificacion especulativa MTP para reducir latencia.
- Analisis de imagenes medicas o tecnicas en entornos air-gapped: al ejecutarse completamente en local sobre Apple Silicon, cumple requisitos de confidencialidad que impedirian usar APIs externas.
- Generacion de codigo y matematicas con razonamiento: el modo thinking permite cadenas de razonamiento largas para problemas de programacion o calculo, verificado en las pruebas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks de exactitud sobre estas builds y remite a la tabla de evaluacion de mlx-community/Qwen4-35B-A3B-oQ8h para comparar niveles oQ sobre Qwen4 stock.

Datos de velocidad medidos en oMLX v0.8.6rc1 sobre Apple M3 Max de 128 GB, decodificacion greedy, thinking desactivado, promedio de tres prompts (historia, codigo y matematicas, ~600 tokens cada uno):

| Configuracion | Velocidad | Aceleracion |
|---|---|---|
| MTP desactivado | 82,4 tok/s | — |
| MTP activado | 110,7 tok/s | x1,34 |

## Requisitos de hardware

- VRAM/espacio unificado: el checkpoint ocupa 62,1 GB en disco; en memoria unificada necesita aproximadamente esa misma cantidad mas el overhead de contexto y KV cache.
- Hardware verificado: Apple M3 Max con 128 GB de memoria unificada (pruebas del autor en oMLX v0.8.6rc1).
- Cabe en consumer hardware Apple Silicon de gama alta: se recomienda un minimo de 96 GB de memoria unificada; 64 GB resulta ajustado y puede requerir reducir contexto.
- No esta pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior (probado con v0.8.6rc1). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Alternativas de menor tamano dentro de la misma familia: oQ3e-mtp (30,9 GB, menor fidelidad) y oQ6e-mtp (48,7 GB, equilibrio entre tamano y fidelidad).
- Throughput estimado: 82,4 tok/s sin MTP y 110,7 tok/s con MTP en M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp | 56,8B totales / 3B activos | no disponible | Texto + imagen | Apache 2.0 | MLX (oMLX) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Texto + imagen | Apache 2.0 | Multiples formatos |
| Huihui-Qwen4-35B-A3B-abliterated (sin cuantizar) | 35B totales / 3B activos | no disponible | Texto + imagen | Apache 2.0 | Safetensors PyTorch |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B totales / 3B activos | no disponible | Texto + imagen | Apache 2.0 | MLX (oMLX) |

La diferencia clave frente a la version stock es la ausencia de rechazos y el mayor tamano en disco por la tabla n-gram incluida. Frente a la version sin cuantizar, este checkpoint reduce el peso a 8,736 bits/peso efectivos con perdida de fidelidad calificada como casi nula por el autor.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina el comportamiento de rechazo, por lo que respondera a solicitudes daninas (el autor cita ejemplos como ganzuas, puenteo de coches, phishing o recetas medicas falsas). La responsabilidad de uso recae en el desplegador.
- Riesgo de alucinacion: no se han publicado evaluaciones de exactitud sobre esta build; la abliteration puede alterar ligeramente las puntuaciones respecto al modelo base.
- Inyeccion de tokens especiales: si el prompt contiene texto como los marcadores de turno de Qwen en texto plano, el tokenizador lo convierte en token de control real, permitiendo falsificar turnos de sistema o asistente. Es imprescindible sanear cualquier entrada de terceros.
- Tool calling estricto: el template de chat falla si los argumentos de una llamada a herramienta se pasan como cadena JSON; deben pasarse como objeto ya parseado.
- Diferencias de tokenizacion en bordes: los mensajes que empiezan o terminan con espacios pueden tokenizarse de forma ligeramente distinta (509 de 516 conversaciones coincidieron exactamente en las pruebas del autor).
- Dependencia de oMLX: requiere oMLX v0.8.5 o superior; no funciona con los runners habituales (vLLM, llama.cpp, Ollama, TGI).
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas del modelo base sin evaluacion propia.
- Longitud de contexto no disponible: impide planificar aplicaciones con ventanas largas sin medir empiricamente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir politicas de plataformas de despliegue o normativa sectorial.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ8e-mtp
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
- Build oQ3e-mtp (30,9 GB): https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ3e-mtp
- Build oQ6e-mtp (48,7 GB): https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp
- Qwen4 stock cuantizado oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Tabla de evaluacion oQ sobre Qwen4 stock: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
