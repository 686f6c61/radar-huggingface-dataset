# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit

## Resumen

K2-Horizon-0.9B-System1-MLX-4bit es la cuantizacion de 4 bits en formato MLX de K2-Horizon-0.9B-System1, un ajuste fino "no-thinking" (System 1) del modelo base IFM/K2-Horizon-0.9B. El objetivo de este ajuste es responder de forma inmediata en lugar de generar primero un bloque de razonamiento extenso, lo que reduce la latencia y el consumo de tokens en tareas conversacionales sencillas.

El modelo tiene arquitectura tipo Llama con aproximadamente 0,9 mil millones de parametros y una ventana de contexto original de 8K tokens, ampliada mediante YaRN RoPE con factor ×16. Esta version esta pensada para ejecutarse con la libreria `mlx-lm` en hardware Apple Silicon, y el repositorio ocupa 0,6 GB. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica radica en que ofrece una alternativa ligera y de baja latencia para inferencia local en Mac, con una degradacion medida frente al modelo BF16 de referencia (KLD medio de 0,1586 y 82,5 % de coincidencia en el token mas probable) y un rendimiento de 133,4 tokens por segundo en un Apple M4 con 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (MLX, tipo `llama` en mlx-lm) |
| Parametros totales | 0,9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K original, ampliada a 128K mediante YaRN RoPE ×16 |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base dispone tambien de 8-bit MLX, GGUF y OpenVINO int8/int4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer tipo Llama de 0,9B de parametros. Sobre el modelo base IFM/K2-Horizon-0.9B se aplico un ajuste fino "System 1" (sin modo thinking) usando el dataset `Lucasgitguy-co/k2-horizon-system1-distill`, de modo que el modelo responde directamente en lugar de emitir primero un bloque de razonamiento. La ventana de contexto original de 8K tokens se extiende con YaRN RoPE ×16. El repositorio incluye la plantilla de chat del tokenizador, con la opcion `reasoning_effort="high"` para activar el modo de razonamiento completo si se desea.

Esta version concreta es una cuantizacion de 4 bits en MLX del modelo System1 en BF16. El autor verifico que las respuestas greedy a 5 prompts de prueba coinciden con el modelo BF16, con pequenas variaciones de redaccion. El proceso de calibracion y las herramientas asociadas (`lvw-calibrate`, `lvw-clone`) estan documentados en el repositorio y en GitHub. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas (modo System 1, sin bloque de razonamiento previo).
- Modo de razonamiento completo opcional mediante `reasoning_effort="high"` en la plantilla de chat.
- Aritmetica basica y preguntas factuales sencillas (el ejemplo de la model card es "What is 17*23?").
- Uso mediante `mlx-lm` en Python o por linea de comandos (`mlx_lm.generate`).
- Soporte de plantilla de chat con roles (`user`).
- Capacidades de tool calling, agentes, vision, audio y multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-lm` en Apple Silicon y responde de forma inmediata al no generar bloques de razonamiento, lo que lo hace adecuado para chat interactivo de baja latencia en un Apple M4.
- Clasificacion y respuesta rapida en pipelines de texto: al ser un modelo de 0,9B en 4 bits, puede procesar prompts cortos en local sin depender de la nube, por ejemplo para etiquetado o respuestas plantilla.
- Prototipado de aplicaciones de IA en desarrollo: permite iterar sobre prompts y plantillas de chat en un portatil Apple antes de pasar a modelos mayores, con una huella de 0,6 GB en disco.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye datos de KLD frente al modelo BF16 y scripts de calibracion, por lo que sirve como caso de estudio para comparar cuantizaciones MLX, GGUF y OpenVINO.
- Generacion de texto en entornos con recursos limitados: con 4 bits y 0,9B de parametros cabe en equipos con poca memoria unificada, util para demos o entornos educativos.
- Base para ajustes finos ligeros: al estar bajo Apache-2.0 y disponer de documentacion de entrenamiento en el repositorio, puede servir como punto de partida para fine-tuning de tareas concretas en ingles.

## Benchmarks y rendimiento

El autor publica una comparativa de cuantizaciones frente al modelo BF16 de referencia (commit `ad93c2b`), medida sobre el texto de `calibration/heldout.txt` en 32 fragmentos de 512 tokens (se puntua la segunda mitad de cada uno, 8.160 tokens). La velocidad se midio generando 128 tokens nuevos con decodificacion greedy en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD medio | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0020 | 0,012 | 98,1 % | 84,9 |
| MLX 4bit (este repo) | 0,1586 | 1,142 | 82,5 % | 133,4 |
| OpenVINO int8 (CPU) | 0,0049 | 0,027 | 96,0 % | 20,8 |
| OpenVINO int4 (CPU) | 0,0929 | 0,726 | 86,1 % | 17,4 |

Como referencia, la tabla GGUF del modelo base, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con KLD 0,0802 en modo estandar y 0,0161 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,6 GB en disco; en inferencia MLX 4-bit el modelo cabe holgadamente en memoria unificada de un Mac con 16 GB.
- GPU recomendadas: Apple Silicon (medido en Apple M4 con 16 GB). No hay datos de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPU NVIDIA de consumo.
- Despliegue: `mlx-lm` (Python y CLI). El modelo base dispone de variantes GGUF (llama.cpp) y OpenVINO, pero esta version concreta es solo MLX.
- Rendimiento: 133,4 tokens/s generando 128 tokens con decodificacion greedy en Apple M4 con 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-4bit (este) | 0,9B | 128K (YaRN ×16 sobre 8K) | MLX 4-bit | Apache-2.0 | KLD 0,1586 vs BF16; 133,4 tok/s en M4 |
| K2-Horizon-0.9B-System1-MLX-8bit | 0,9B | 128K | MLX 8-bit | Apache-2.0 | KLD 0,0020; 84,9 tok/s en M4 |
| K2-Horizon-0.9B-System1-GGUF (Q4_K_M) | 0,9B | 128K | GGUF | Apache-2.0 | KLD 0,0802 (estandar) / 0,0161 (dinamico) con llama.cpp |
| K2-Horizon-0.9B-System1 (BF16) | 0,9B | 128K | safetensors | Apache-2.0 | Referencia de calidad |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Al ser un ajuste "System 1" sin bloque de razonamiento, puede ser menos fiable en tareas que requieren razonamiento multi-paso; el modo thinking debe activarse explicitamente con `reasoning_effort="high"`.
- La cuantizacion 4-bit introduce una degradacion notable frente al BF16: KLD medio de 0,1586 y solo 82,5 % de coincidencia en el token mas probable, con un percentil 99 de 1,142.
- Riesgo de alucinacion propio de un modelo de 0,9B; no se han publicado evaluaciones de fiabilidad factual.
- El recuento de parametros de 0,9B procede del nombre del modelo y no esta verificado.
- La ventana de 128K depende de la extension YaRN RoPE ×16 sobre un contexto original de 8K; la calidad en contextos muy largos no esta documentada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset de destilacion deben verificarse por separado si se redistribuye.
- Esta version es exclusiva de MLX; para otros entornos hay que usar las variantes GGUF u OpenVINO del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit
- Modelo base System1: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original IFM/K2-Horizon-0.9B: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/Lucasgitguy-co/k2-horizon-system1-distill
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
