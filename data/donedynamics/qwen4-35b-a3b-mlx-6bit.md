# donedynamics/Qwen4-35B-A3B-MLX-6bit

## Resumen
Qwen4-35B-A3B-MLX-6bit es una conversion cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y adaptado por el usuario donedynamics para Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, ventana de contexto de 1.048.576 tokens y atencion hibrida lineal/dispersa, orientado exclusivamente a texto.

La relevancia de esta ficha radica en que la cuantizacion a 6 bits en MLX permite ejecutar un modelo de 35B en hardware Apple Silicon con un consumo de memoria pico de 47,8 GB en contexto de 16K, manteniendo una perplejidad de 8,923 frente a los 8,913 del modelo bf16 de referencia. Ademas, incluye soporte para prediccion multi-token (MTP) que acelera la decodificacion hasta 2,72x en tareas de edicion de texto.

El modelo requiere una rama especifica de mlx-lm (pull request abierto) que anade soporte para la arquitectura qwen4_moe, ya que la version estable de mlx-lm no la reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal/dispersa y prediccion multi-token (MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso), con recetas alternativas en 4 y 8 bits |
| Idiomas soportados | no disponible (la model card no los enumera; las pruebas de cordura incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), layout de runtime oMLX con cabeza MTP |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, combinando atencion lineal y atencion dispersa (sparse attention). Incluye una cabeza de prediccion multi-token (MTP) compuesta por una capa MoE con 31 tensores, que permite decodificacion especulativa: la cabeza propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo elegido por el modelo completo; la cabeza solo decide cuantos se verifican a la vez.

La cuantizacion a 6 bits es uniforme y ya iguala al modelo bf16 en perplejidad (8,923 frente a 8,913, con un error estandar de 0,151). El autor documenta que la cuantizacion uniforme a 4 bits pierde aproximadamente un tercio de la perplejidad del modelo en esta arquitectura, por lo que la receta de 4 bits mantiene los mezcladores de hiperconexion en bf16, embeddings y lm_head en 8 bits y tamano de grupo 32 para el resto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto en modo conversacional y directo.
- Razonamiento con modo thinking activable o desactivable mediante el parametro enable_thinking del chat template.
- Codigo, matematicas y generacion de JSON (verificado en las pruebas de cordura del autor).
- Soporte multilingue parcial: las pruebas de cordura incluyen turco y ruso.
- Decodificacion especulativa mediante cabeza MTP, con aceptacion de borradores del 90% en prompt de 4K y del 100% en edicion de texto.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se detalla).
- Vision: no; el autor indica que existe un hermano VL para imagenes.

## Casos de uso
- Asistente conversacional local en Mac Studio o Mac con Apple Silicon: el modelo cabe en 47,8 GB de memoria pico a 16K de contexto y ofrece 126,6 tok/s de decodificacion, adecuado para uso interactivo sin depender de la nube.
- Edicion y correccion de texto a gran velocidad: con MTP activado alcanza 349,1 tok/s en tareas de copy edit con 100% de aceptacion de borradores, lo que lo hace apto para pipelines de revision de documentos.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar manuales, contratos o bases de codigo completas en una sola pasada sin troceado.
- Generacion de codigo y JSON en entornos locales: las pruebas de cordura confirman salida valida en codigo y JSON, util para asistentes de desarrollo que operan sin conexion.
- Servicio de inferencia compatible con OpenAI: oMLX expone el modelo como Qwen4-35B-A3B-MLX-6bit mediante API compatible, lo que facilita integrarlo en aplicaciones existentes que ya consumen ese protocolo.
- Prototipado e investigacion en Apple Silicon: la combinacion de MTP y cuantizacion a 6 bits permite experimentar con decodificacion especulativa en hardware de consumo profesional (M3 Ultra) con perplejidad practicamente identica a bf16.
- Atencion multilingue ligera: las pruebas de cordura en turco y ruso sugieren capacidad para tareas basicas en esos idiomas, aunque no hay evaluacion sistematica publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de perplejidad, velocidad y pruebas de cordura:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con MTP (M3 Ultra, oMLX, thinking off):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion |
|---|---|---|---|---|---|
| 4K | off | 126,6 tok/s | 195,9 tok/s | 1,55x | 90% |
| copy edit | off | 128,2 tok/s | 349,1 tok/s | 2,72x | 100% |

Las mediciones se realizaron en un Mac Studio con Apple M3 Ultra, 512 GB de RAM, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calculo sobre 64 muestras fijas de 512 tokens. El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como guia, no como suite de benchmarks.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 47,8 GB de memoria pico a 16K de contexto para la build de 6 bits; 45,2 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra con 512 GB es la maquina de referencia); no se mencionan GPU NVIDIA porque el formato es MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 48 GB de memoria unificada; no cabe en GPUs NVIDIA de consumo con menos de 48 GB de VRAM.
- Opciones de despliegue: mlx-lm (rama qwen4-moe con commit fijado), oMLX (con MTP activable), API compatible con OpenAI mediante omlx serve.
- Latencia y throughput: 53,4 tok/s de decodificacion en 6 bits (48,4 tok/s a 16K), 2485,2 tok/s de prefill a 16K; con MTP hasta 195,9 tok/s en 4K y 349,1 tok/s en copy edit.
- Requisito de software: mlx-lm 0.32.2 no reconoce qwen4_moe; es necesario instalar la rama del PR ml-explore/mlx-lm#2140 (commit 7b35ab57159442082a64f0a8282ea61b4940cd17) junto con tiktoken y xgrammar, y pasar trust_remote_code.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparativa interna entre builds del mismo modelo (4bit, 6bit, 8bit, bf16) se incluye en la seccion de benchmarks.

## Limitaciones y advertencias
- La version estable de mlx-lm (0.32.2) no soporta la arquitectura qwen4_moe; requiere instalar una rama especifica de un pull request abierto, lo que implica riesgo de cambios no consolidados.
- El tokenizador es codigo remoto; es obligatorio pasar trust_remote_code.
- El chat template razona por defecto: con max_tokens pequeno puede devolver solo razonamiento sin respuesta; hay que usar enable_thinking=False para respuestas directas.
- La cuantizacion uniforme a 4 bits pierde aproximadamente un tercio de la perplejidad en esta arquitectura; no usar mlx_lm.convert -q sin la receta documentada.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- No se enumeran los idiomas soportados oficialmente; las pruebas de cordura solo cubren turco y ruso de forma superficial.
- El modelo es solo texto; no procesa imagenes (existe un hermano VL).
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina, no una suite de benchmarks reproducible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo remoto del tokenizador deben verificarse por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de mlx-lm con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
