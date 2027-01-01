# NateqApp/Nateq-7B-v1-Preview-GGUF

## Resumen

Nateq-7B-v1-Preview-GGUF es la conversión a formato GGUF (cuantización Q4_K_M) del modelo estático Nateq-7B-v1-Preview, desarrollado por NateqApp. Se trata de un modelo Llama estándar de 32 capas y 7.000.559.616 parámetros, destilado de un profesor ELR (depth-recurrent looped, k=2) construido sobre humain-ai/ALLaM-7B-Instruct-preview con un contexto extendido mediante YaRN-16 hasta 65.536 tokens.

El modelo está orientado a generación de texto conversacional en árabe e inglés, con especial énfasis en el idioma árabe, y se distribuye en un único archivo GGUF de aproximadamente 4,1 GB listo para ejecutarse en LM Studio y llama.cpp. Su relevancia radica en que ofrece una alternativa cuantizada y de baja huella de memoria para desplegar un modelo de 7B con ventana de contexto larga (65.536 tokens) en hardware de consumo.

La versión GGUF deriva de la versión MLX estática NateqApp/Nateq-7B-v1-Preview, y el modelo looped original (ELR) se distribuye por separado en NateqApp/Nateq-7B-v1-Preview-looped. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Llama estándar (32 capas) |
| Parámetros totales | 7.000.559.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (YaRN: original 4096, factor 16, beta_fast=32, beta_slow=1, mscale=1, mscale_all_dim=0) |
| Tipos de cuantización | Q4_K_M (archivo distribuido, ~4,1 GB) |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en MLX |

## Arquitectura y entrenamiento

El modelo es un transformer Llama estándar de 32 capas con 7.000.559.616 parámetros. Se obtuvo mediante destilación de un profesor ELR (depth-recurrent looped) con k=2, construido a partir de humain-ai/ALLaM-7B-Instruct-preview y con contexto extendido a 65.536 tokens mediante YaRN-16. La versión GGUF es la conversión de la versión estática (no looped) del estudiante, es decir, un modelo de inferencia estándar sin recurrencia de profundidad en tiempo de ejecución.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base (ALLaM-7B-Instruct-preview) es un modelo instruct, y la destilación se realizó desde el profesor looped hacia el estudiante estático. El modelo looped original (ELR, k=2) requiere un script específico (ask_looped.py) y se distribuye en un repositorio separado.

## Capacidades

- Generación de texto conversacional en árabe e inglés, con plantilla de chat estilo Llama-3 integrada en los metadatos GGUF y en la configuración del tokenizador.
- Razonamiento matemático básico: resuelve problemas de aritmética y matemáticas de nivel escolar (GSM8K 52,2%; MATH-500 15,6% en la versión estática).
- Generación de código: capacidad moderada en HumanEval+ (25,0%) y MBPP+ (37,3%) en la versión estática.
- Seguimiento de instrucciones: IFEval 56,0% strict / 59,0% loose; IFBench 18,0% strict / 20,7% loose.
- Contexto largo de hasta 65.536 tokens mediante YaRN-16, útil para documentos extensos y conversaciones multi-turno.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a árabe e inglés.

## Casos de uso

- Asistente conversacional en árabe: el modelo está optimizado para árabe y puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, adecuado para atención al cliente en mercados arabófonos desplegado localmente con LM Studio o llama.cpp.
- Procesamiento de documentos largos en árabe: con 65.536 tokens de contexto puede resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos sin truncar.
- Generación de código en entornos con recursos limitados: con 25,0% en HumanEval+ y 37,3% en MBPP+ (versión estática), es viable para autocompletado y generación de scripts sencillos en portátiles con GPU de consumo.
- Prototipado y experimentación en investigación: al ser un modelo destilado de un profesor ELR, sirve como referencia para estudiar los efectos de la destilación de modelos looped a modelos estáticos.
- Despliegue en edge o sin conexión: el archivo GGUF Q4_K_M de ~4,1 GB cabe en equipos con 8 GB de RAM/VRAM, permitiendo inferencia local sin conexión a internet.
- Evaluación comparativa de cuantizaciones: útil como caso de estudio para medir el impacto de Q4_K_M frente al checkpoint MLX original en tareas de matemáticas e instrucciones.
- Educación y demos interactivas: integración sencilla en LM Studio para demostraciones de modelos de 7B con contexto largo en árabe.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo base (ALLaM-7B-Instruct-preview + YaRN-16 64K), la versión estática (objeto de esta ficha) y el modelo looped ELR (k=2):

| Benchmark | Base | Static | ELR looped (k=2) |
|---|---|---|---|
| MATH-500 | 11,6% (58/500) | 15,6% (78/500) | 9,6% (48/500) |
| GSM8K | 47,1% (621/1319) | 52,2% (688/1319) | 42,3% (558/1319) |
| AIME 2025 | 0,0% (0/30) | 0,0% (0/30) | 0,0% (0/30) |
| GPQA Diamond | 14,6% (29/198) | 14,1% (28/198) | 19,2% (38/198) |
| HumanEval+ | 12,2% (20/164) | 25,0% (41/164) | 18,3% (30/164) |
| MBPP+ | 17,7% (67/378) | 37,3% (141/378) | 22,2% (84/378) |
| LiveCodeBench (test6) | 1,1% (2/175) | 3,4% (6/175) | 2,3% (4/175) |
| BigCodeBench-Hard | 0,0% (0/148) | 0,0% (0/148) | 0,7% (1/148) |
| IFEval (strict / loose) | 51,6 / 56,8 | 56,0 / 59,0 | 50,3 / 52,9 |
| IFBench (strict / loose) | 16,3 / 20,3 | 18,0 / 20,7 | 17,7 / 21,3 |
| SWE-bench Verified (12-subset) | 0/12 | 0/12 | 0/12 |
| Terminal-Bench 2 (10-subset) | 0/10 | 0/10 | 0/10 |

Notas del autor: AIME 2025 es 0/30 en todos los modelos. Los resultados de SWE-bench Verified (12 tareas) y Terminal-Bench 2 (10 tareas) son diagnósticos locales sin Docker y con un agente bash de 10 turnos, y están afectados por fallos de entorno (sed GNU sobre BSD sed en macOS, ausencia de rg, fallo de date -d); por tanto, 0/12 y 0/10 no reflejan la capacidad real en SWE/TB y requieren reejecución en entorno Linux/GNU. Además, los límites de tokens fueron bajos (512/1024) y truncaron muchas respuestas, especialmente en el modelo base (MATH-500 31%, HumanEval+ 97,6%, MBPP+ 86,5%, BigCodeBench-Hard 85,8% de respuestas truncadas); la precisión sobre respuestas no truncadas es notablemente mayor (MATH-500: base 15,7%, static 19,0%; HumanEval+: static 35,6%; MBPP+: static 48,1%). La versión estática supera al base en 7 de 12 tareas (MATH-500, GSM8K, HumanEval+, MBPP+, LiveCodeBench, IFEval, IFBench), empata en 4 (AIME 2025, BigCodeBench-Hard, SWE-bench, Terminal-Bench) y solo queda ligeramente por debajo en GPQA Diamond.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M (~4,1 GB de pesos), se necesitan aproximadamente 5-6 GB de VRAM/RAM para el modelo y la caché KV; con contexto de 65.536 tokens la caché KV incrementa notablemente el consumo (la model card recomienda 8.192 tokens de contexto en la práctica).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; para el contexto máximo de 65.536 tokens se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). En equipos con menos de 8 GB puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio (vía lms load), y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Nateq-7B-v1-Preview-GGUF | 7,0B | 65.536 (YaRN-16) | Apache 2.0 | GSM8K 52,2%; HumanEval+ 25,0% (static) | GGUF en Hugging Face |
| humain-ai/ALLaM-7B-Instruct-preview (base) | 7,0B | 64K con YaRN-16 | no disponible en la información | GSM8K 47,1%; HumanEval+ 12,2% | Hugging Face |
| Nateq-7B-v1-Preview-looped (ELR k=2) | 7,0B | 65.536 | Apache 2.0 (según repo) | GPQA Diamond 19,2%; MBPP+ 22,2% | Hugging Face (requiere script específico) |
| Nateq-7B-v1-Preview (MLX estático) | 7,0B | 65.536 | Apache 2.0 (según repo) | mismos datos que la versión estática | Hugging Face |

La versión GGUF es funcionalmente equivalente a la versión MLX estática en cuanto a capacidades y métricas; la diferencia principal es el formato y el runtime (llama.cpp/LM Studio frente a MLX en Apple Silicon).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado principalmente en árabe e inglés, puede tener un rendimiento deficiente en otros idiomas.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; los resultados en GPQA Diamond (14,1%) y tareas de razonamiento avanzado son bajos, lo que aumenta el riesgo de respuestas incorrectas en dominios especializados.
- Limitaciones de contexto: aunque soporta 65.536 tokens mediante YaRN-16, la model card recomienda usar 8.192 tokens en la práctica; el contexto máximo puede degradar la calidad y aumentar el consumo de memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (ALLaM-7B-Instruct-preview) por si impone restricciones adicionales.
- Caveats para producción: los benchmarks de SWE-bench Verified y Terminal-Bench 2 están afectados por fallos de entorno y no son fiables; los límites de tokens de evaluación (512/1024) truncaron respuestas, por lo que las métricas publicadas subestiman el rendimiento real en algunas tareas. No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo es una versión estática destilada; no reproduce la recurrencia de profundidad del modelo ELR original, por lo que su comportamiento difiere del profesor looped.

## Enlaces

- Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-GGUF
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Versión MLX estática: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview
- Versión looped ELR: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
