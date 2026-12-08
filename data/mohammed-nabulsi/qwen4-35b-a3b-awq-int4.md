# Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-INT4

## Resumen

Qwen4-35B-A3B Local Agent (AWQ W4A16) es una compilación cuantizada a 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Mohammed-nabulsi. Se trata de una arquitectura MoE (mixture of experts) de tipo transformer híbrido con atención lineal Gated DeltaNet y atención dispersa, orientada a cargas de trabajo agénticas: generación de código, tool calling y razonamiento multi-paso. La cuantización es selectiva: solo los expertos enrutados se almacenan en INT4 con grupo de 32, mientras que atención, indexador de atención dispersa, routers, experto compartido, embeddings, lm_head y la cabeza de borrador MTP permanecen en BF16.

El modelo resuelve un problema práctico: ejecutar un MoE de gran tamaño en una sola GPU de consumo. El autor declara que cabe en una RTX 5090 de 32 GB con 45 GB de RAM, con la tabla n-gram de 41 GB transmitiéndose desde SSD NVMe o residiendo en RAM. En GPUs grandes libera unos 50 GB de VRAM respecto a los pesos en BF16, memoria que puede destinarse a contexto más largo o a más sesiones concurrentes.

Es relevante ahora porque demuestra que una cuantización bien calibrada (mitad de los datos de calibración orientados a código) puede igualar o superar al original BF16 en benchmarks de código y function calling, manteniendo la decodificación especulativa MTP con una aceptación del 48,3 % frente al 49,1 % del BF16. El repositorio declara 56.823.261.843 parámetros totales en safetensors y un tamaño de 78,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal), atención dispersa con indexador, hiperconexiones y cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ INT4 W4A16, group size 32, solo expertos enrutados; resto en BF16; formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atención híbrida: combina atención completa con Gated DeltaNet (atención lineal) y un mecanismo de atención dispersa guiado por un indexador que selecciona qué tokens previos puede ver cada paso. Incluye routers por token para seleccionar expertos, un experto compartido que se ejecuta en todos los tokens, hiperconexiones, una tabla n-gram (PLE) y una cabeza de borrador MTP (multi-token prediction) que habilita decodificación especulativa. Esta compilación no reentrena el modelo: cuantiza los expertos enrutados a INT4 con AWQ y group size 32, manteniendo en BF16 las partes sensibles a la precisión.

El autor indica que la calibración está orientada a agentes, con aproximadamente la mitad de los datos de calibración centrados en código. No se detallan el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo original y no están disponibles en la información proporcionada. La innovación destacable de esta compilación es la preservación de la cabeza MTP y de la tabla n-gram, lo que mantiene la decodificación especulativa con una tasa de aceptación del 48,3 % (frente al 49,1 % en BF16) y 217 tok/s en un solo stream sobre una RTX 5090.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) que el autor desactiva en sus evaluaciones (thinking off, temperature 0).
- Generación de código: HumanEval+ con pass@1 de 93,9 en tests base y 89,0 en tests plus; LiveCodeBench 40,7.
- Function calling y tool calling: BFCL non-live AST con precisión del 85,0 %.
- Seguimiento de instrucciones: IFEval con 80,6 % en prompt-level strict y 83,9 % en loose.
- Text-to-SQL: 77,8 % de execution match en un conjunto sintético de 500 ejemplos.
- Matemáticas: 55,1 % de acierto en NuminaMath-CoT (98 ejemplos de test) con coincidencia de respuesta boxed.
- Capacidades multimodales: el pipeline declarado es image-text-to-text y el tag incluye vision tower, aunque no se detallan tareas de visión evaluadas.
- Soporte para agentes y sesiones concurrentes, con decodificación especulativa MTP y despliegue en vLLM.

## Casos de uso

- Agente de código en local: con 217 tok/s en un solo stream sobre RTX 5090 y pass@1 de 89,0 en HumanEval+, el modelo puede integrarse en un bucle de edición-compilación-prueba dentro del IDE del desarrollador sin depender de la nube.
- Automatización de tool calling: con 85,0 % de AST accuracy en BFCL, es adecuado para orquestar APIs, consultas a bases de datos y llamadas a servicios en pipelines de agentes.
- Generación de SQL sobre esquemas corporativos: el 77,8 % de execution match en text-to-SQL permite usarlo como capa de traducción de lenguaje natural a consultas en herramientas de analítica interna.
- Asistente de atención al cliente multi-turno: el contexto largo y la atención lineal Gated DeltaNet facilitan mantener estado entre turnos y procesar historiales extensos, aunque la longitud exacta de contexto no está disponible.
- Razonamiento matemático asistido: con 55,1 % en NuminaMath-CoT, sirve para tutoría o verificación de pasos intermedios en entornos educativos, con revisión humana.
- Despliegue en una sola GPU de consumo: un equipo con RTX 5090 y 45 GB de RAM puede servir el modelo con la tabla n-gram en SSD NVMe, habilitando prototipos y demos sin infraestructura de centro de datos.
- Servicio concurrente en GPUs grandes: al liberar unos 50 GB de VRAM frente a BF16, permite atender más sesiones de agente simultáneas o ampliar la ventana de contexto en H100.

## Benchmarks y rendimiento

Datos declarados por el autor (self-reported, thinking off, temperature 0, no verificados):

| Benchmark | Metrica | Este modelo (AWQ INT4) | Referencia BF16 |
|---|---|---|---|
| HumanEval+ | pass@1 (base tests) | 93,9 | no disponible |
| HumanEval+ | pass@1 (plus tests) | 89,0 | 86,0 |
| LiveCodeBench (150 newest, release test6) | pass@1 | 40,7 | 37,3 |
| BFCL non-live AST (200) | AST accuracy | 85,0 | 79,5 |
| IFEval | prompt-level strict | 80,6 | 79,3 |
| IFEval | prompt-level loose | 83,9 | no disponible |
| synthetic_text_to_sql (test, 500) | execution match | 77,8 | no disponible |
| NuminaMath-CoT (test, 98) | boxed-answer match | 55,1 | no disponible |

Rendimiento de decodificación declarado: 217 tok/s en un solo stream sobre RTX 5090, con tasa de aceptación MTP del 48,3 % frente al 49,1 % del BF16.

## Requisitos de hardware

- VRAM estimada: los expertos cuantizados ocupan unos 22 GB; el autor indica que el modelo completo cabe en una GPU de 32 GB (probado en RTX 5090) con 45 GB de RAM del sistema.
- La tabla n-gram de 41 GB no se carga en GPU: se transmite desde SSD NVMe o reside en RAM si hay unos 56 GB libres.
- En GPUs grandes, los pesos en BF16 costarían unos 72 GB de VRAM; esta compilación libera aproximadamente 50 GB para contexto y concurrencia.
- GPUs recomendadas: RTX 5090 (32 GB) para uso local; H100 para la referencia BF16 y para servicio de alta concurrencia.
- Cabe en GPU de consumo: sí, en RTX 5090 según el autor; no se documentan pruebas en GPUs de 24 GB.
- Despliegue: vLLM es el servidor recomendado; el formato compressed-tensors y los tags indican compatibilidad con transformers y endpoints compatibles.
- Latencia y throughput: 217 tok/s en un solo stream sobre RTX 5090; no se publican cifras de throughput agregado con múltiples sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-INT4 (este) | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, 204 descargas | Cuantización selectiva W4A16, MTP preservado |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Referencia de precisión; requiere unos 72 GB de VRAM en expertos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no están verificados de forma independiente.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible; conviene validarlos antes de producción.
- La cuantización INT4 puede degradar tareas no evaluadas (visión, matemáticas complejas, idiomas distintos del inglés) aunque los ocho benchmarks declarados no muestren pérdida.
- El modelo puede alucinar en generación de código y SQL; los resultados de execution match del 77,8 % implican que una de cada cinco consultas puede fallar en ejecución.
- La dependencia de SSD NVMe para la tabla n-gram de 41 GB añade latencia y un punto de fallo en el despliegue local.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y de los datos de calibración.
- El autor reporta resultados con el modo de pensamiento desactivado; el rendimiento con etiquetas think activas no está documentado.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia BF16 citada por el autor: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16
- Dataset HumanEval+ (EvalPlus): https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
