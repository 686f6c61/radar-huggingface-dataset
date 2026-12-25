# FelixYuan-YF/TRACER

## Resumen

TRACER (Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models) es un método de post-entrenamiento para cuantizar modelos del mundo causales destinados a generación de vídeo. Lo desarrollan investigadores de la Universidad de Nankín, la Universidad de Zhejiang y Ant Group, y se publica bajo licencia Apache 2.0 en el repositorio `FelixYuan-YF/TRACER` de Hugging Face.

El repositorio no contiene un modelo único, sino 20 pares de checkpoints: cuatro modelos del mundo (HY-World 1.5 / HY-WorldPlay, Matrix-Game 2.0, LingBot-World 2.0 1.3B y LingBot-World 2.0 14B) cuantizados con GPTQ o TurboBoA en varias combinaciones de precisión (W3A8, W4A8 y, en dos casos, W4A6). Cada par combina los pesos enteros empaquetados (`quant_model.pt`) con unas correcciones de bajo rango para las proyecciones key y value de la caché KV (`tracer.pt`), de apenas 11,8 a 52,5 MB.

Su relevancia estriba en que la cuantización agresiva de modelos del mundo causales degrada rápidamente el detalle visual a lo largo del rollout autorregresivo; TRACER mitiga esa deriva temporal con un coste de almacenamiento mínimo y sin cambiar los pesos cuantizados, lo que permite alternar entre la línea base cuantizada y la versión corregida usando exactamente el mismo fichero de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos del mundo causales para generación de vídeo (image-to-video) con caché KV; arquitectura interna de cada modelo base no disponible |
| Parámetros totales | No disponible (los modelos base incluyen variantes de 1,3B y 14B en LingBot-World 2.0; el resto no se detalla) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GPTQ y TurboBoA; pesos de 3 y 4 bits, activaciones de 6 y 8 bits (W3A8, W4A8, W4A6) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch): `quant_model.pt` (pesos enteros empaquetados) y `tracer.pt` (correcciones de bajo rango) |

Tamaños por configuración (según la model card, redondeados y sin contar los assets del modelo original):

| Modelo | Directorio | W3A8 | W4A8 | W4A6 | TRACER |
|---|---|---:|---:|---:|---:|
| HY-World 1.5 | `HYWorld` | 1,95 GB | 2,60 GB | 2,60 GB | 23,6 MB |
| Matrix-Game 2.0 | `MatrixGame2` | 0,60 GB | 0,80 GB | — | 11,8 MB |
| LingBot-World 2.0 1.3B | `LingBotV2_1_3B` | 0,63 GB | 0,84 GB | 0,84 GB | 11,8 MB |
| LingBot-World 2.0 14B | `LingBotV2_14B` | 6,86 GB | 9,14 GB | — | 52,5 MB |

El conjunto completo de los 20 pares ocupa 54,23 GB.

## Arquitectura y entrenamiento

TRACER no modifica la arquitectura de los modelos del mundo subyacentes: actúa sobre su cuantización. El método se basa en una idea de calibración consciente de la respuesta temporal, en la que las correcciones de bajo rango se guían por cómo los fotogramas futuros leen el histórico almacenado en la caché. Dichas correcciones se aplican exclusivamente a las proyecciones key y value, que son las que alimentan la caché KV y, por tanto, las que más condicionan la consistencia del rollout autorregresivo en un modelo del mundo causal.

Cada `tracer.pt` se asocia a un modelo cuantizado concreto y el código de inferencia verifica los hashes de la fuente registrados en el fichero al cargar el par, de modo que ambos ficheros deben mantenerse juntos. El repositorio cubre dos algoritmos de cuantización (GPTQ y TurboBoA) y tres configuraciones de precisión (W3A8, W4A8 y W4A6, donde W4A6 y W4A8 comparten pesos de 4 bits con activaciones de 6 y 8 bits respectivamente). No se detallan en la información disponible el número de tokens ni la composición del dataset empleado en la calibración, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) mediante modelos del mundo causales con rollout autorregresivo.
- Cuantización post-entrenamiento con GPTQ y TurboBoA en precisiones W3A8, W4A8 y W4A6.
- Corrección de bajo rango sobre las proyecciones key y value de la caché KV para reducir la deriva de error a lo largo de la secuencia generada.
- Comparación controlada entre la línea base cuantizada (`--variant quant`) y la versión con TRACER (`--variant tracer`) compartiendo el mismo `quant_model.pt`.
- Carga verificada por hashes de los pares de checkpoints.
- Soporte multi-modelo para cuatro familias: HY-World 1.5, Matrix-Game 2.0, LingBot-World 2.0 1.3B y LingBot-World 2.0 14B.
- No se documentan capacidades de tool calling, razonamiento multilingüe ni otras modalidades distintas del vídeo.

## Casos de uso

- Generación de vídeo interactivo en motores de mundos: los modelos del mundo causales permiten generar fotogramas sucesivos condicionados por una imagen inicial y por el histórico; TRACER mantiene el detalle visual durante más tiempo en el rollout, lo que resulta crítico en sesiones largas de exploración de un entorno.
- Despliegue con memoria limitada: cuantizaciones W3A8 o W4A8 de Matrix-Game 2.0 o LingBot-World 2.0 1.3B ocupan entre 0,60 y 0,84 GB de pesos, lo que permite ejecutar la generación en GPU de consumo añadiendo únicamente 11,8 MB de corrección.
- Investigación en cuantización de modelos generativos: el repositorio permite reproducir comparativas controladas entre baseline cuantizado y TRACER a igualdad de pesos empaquetados, útil para estudiar el error acumulado en modelos causales.
- Evaluación de métodos de cuantización de bajo rango: con 20 pares que cruzan dos algoritmos y varias precisiones sobre cuatro modelos, se puede estudiar el impacto de cada combinación en la fidelidad visual del vídeo generado.
- Prototipado en pipelines de generación de vídeo: usando `benchmark.py` con configuración de GPU, topología, warmup y repeticiones, se pueden medir latencias y throughput de cada variante antes de integrarla en un pipeline mayor.
- Integración en investigación académica sobre modelos del mundo: con HY-World 1.5 o LingBot-World 2.0 14B en W4A8 se puede trabajar con modelos de mayor capacidad reduciendo el peso pesado de los checkpoints sin cambiar el esquema de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que TRACER conserva mejor el detalle visual frente a la línea base cuantizada, pero no incluye cifras numéricas (FVD, PSNR, SSIM u otras métricas) en el texto proporcionado.

## Requisitos de hardware

- VRAM de pesos (sin contar assets del modelo base ni activaciones): entre 0,60 y 0,84 GB para Matrix-Game 2.0 y LingBot-World 2.0 1.3B; 1,95 a 2,60 GB para HY-World 1.5; 6,86 a 9,14 GB para LingBot-World 2.0 14B.
- Corrección TRACER: 11,8 MB en los modelos pequeños y 52,5 MB en el de 14B; puede cargarse en la misma GPU que los pesos.
- GPU de consumo: los modelos de 1,3B y Matrix-Game 2.0 en W3A8/W4A8 caben con holgura en GPU de consumo con 8-12 GB de VRAM, siempre que el resto de activaciones y la caché KV se ajusten a la ventana; el modelo de 14B en W4A8 (9,14 GB solo de pesos) requiere una GPU con al menos 16 GB si se añaden activaciones y caché.
- GPU de datacenter: no se especifican recomendaciones concretas (A100, H100) en la información disponible; para el modelo de 14B cuantizado en W4A8 encaja en GPU de 24 GB o superiores.
- Opciones de despliegue: el repositorio se publica con código de inferencia propio (PyTorch) mediante `benchmark.py` y un script `download_checkpoints.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que por otra parte no son aplicables a modelos de generación de vídeo de este tipo.
- Latencia y throughput: no disponibles; el script de benchmark permite medir con `--warmup` y `--repeats`, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRACER (este repo) | Corrección de cuantización para modelos del mundo | Correcciones de 11,8-52,5 MB sobre modelos base de 1,3B a 14B | No disponible | Apache 2.0 | Hugging Face `FelixYuan-YF/TRACER` |
| Skywork/Matrix-Game-2.0 | Modelo del mundo para vídeo | No disponible (pesos cuantizados de referencia: 0,60-0,80 GB) | No disponible | No disponible en la información | Hugging Face |
| tencent/HY-WorldPlay | Modelo del mundo para vídeo | No disponible (pesos cuantizados de referencia: 1,95-2,60 GB) | No disponible | No disponible en la información | Hugging Face |
| robbyant/lingbot-world-v2 | Modelo del mundo para vídeo | 1,3B y 14B | No disponible | No disponible en la información | Hugging Face |

La comparativa real de este repositorio es consigo mismo: ofrece la línea base cuantizada y la versión corregida con TRACER sobre los mismos pesos empaquetados, lo que permite comparar ambos directamente sobre los cuatro modelos base.

## Limitaciones y advertencias

- TRACER no es un modelo autónomo: requiere descargar los pesos cuantizados `quant_model.pt` y el conjunto de assets del modelo base original (HY-WorldPlay, Matrix-Game 2.0 o LingBot-World 2.0), que no están incluidos en el repositorio.
- Los ficheros `tracer.pt` solo son válidos para el modelo cuantizado concreto con el que se generaron; el código comprueba los hashes de la fuente y falla si no coinciden.
- Los datos sobre calidad o rendimiento (métricas de FVD, PSNR, SSIM, latencias) no están disponibles en la información proporcionada; cualquier decisión de producción debería medirse directamente con el script de benchmark.
- No se especifican idiomas, sesgos ni datos de entrenamiento de los modelos base, por lo que estos riesgos heredados no se pueden evaluar con la información disponible.
- La cuantización a 3 o 4 bits de pesos y 6 u 8 bits de activaciones introduce errores que TRACER reduce pero no elimina; los resultados pueden degradarse en entornos o dominios alejados de los usados en calibración.
- El repositorio se actualizó por última vez el 25 de diciembre de 2026 y registra 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy reducida.
- Aunque la licencia es Apache 2.0, deben respetarse las licencias de los modelos base de los que derivan los pesos cuantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FelixYuan-YF/TRACER
- Web del proyecto: https://robbyant-research.github.io/TRACER/
- Paper (arXiv): https://arxiv.org/abs/2612.35525
- Código en GitHub: https://github.com/robbyant-research/TRACER
- Repositorio de referencia de la organización: https://huggingface.co/Robbyant-Research/TRACER
- Modelo base HY-WorldPlay: https://huggingface.co/tencent/HY-WorldPlay
- Modelo base Matrix-Game 2.0: https://huggingface.co/Skywork/Matrix-Game-2.0
- Modelo base LingBot-World 2.0 1.3B: https://huggingface.co/robbyant/lingbot-world-v2-1.3b-causal-fast
- Modelo base LingBot-World 2.0 14B: https://huggingface.co/robbyant/lingbot-world-v2-14b-causal-fast
