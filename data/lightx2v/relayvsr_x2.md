# lightx2v/RelayVSR_X2

## Resumen

RelayVSR_X2 es un modelo de superresolución de vídeo (VSR) desarrollado por el equipo de LightX2V, derivado del modelo original RelayVSR de kopper. Su función es duplicar de forma nativa la resolución espacial de un vídeo de entrada (escala fija 2×), es decir, multiplicar por dos el ancho y el alto de cada fotograma. A diferencia del RelayVSR original, que trabaja a escala fija 4×, esta variante reduce el coste computacional manteniendo la principal virtud del diseño RelayVSR: la supresión del parpadeo temporal (flicker) que los algoritmos de superresolución tienden a amplificar.

El modelo está pensado especialmente como postprocesado de vídeo generado por IA. Los generadores de vídeo como MiniMax-H3 pueden producir pequeñas inconsistencias temporales entre fotogramas que un superresolutor convencional amplifica; RelayVSR_X2 está entrenado para atenuarlas. El repositorio ocupa 11,4 GB y distribuye dos checkpoints en formato safetensors (`wan_x2.safetensors` y `flash_x2.safetensors`) que deben usarse conjuntamente.

La inferencia se realiza a través de LightX2V, el framework del mismo equipo, con soporte para offloading por bloques y ejecución multi-GPU. Según la model card, procesa 243 fotogramas en 5,348 segundos (45,44 FPS de inferencia) sobre una única NVIDIA H100 de 80 GB, lo que lo sitúa como una de las opciones más rápidas entre los superresolutores 2× comparados en su benchmark. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RelayVSR (modelo de superresolucion de video; arquitectura exacta no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotogramas, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: procesa video, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`wan_x2.safetensors`, `flash_x2.safetensors`) |
| Escala nativa | 2x fija (2W x 2H) |
| Tamano del repositorio | 11,4 GB |
| Framework de inferencia | LightX2V (Docker `lightx2v/lightx2v:26062001-cu130`) |
| Entorno probado | PyTorch 2.11.0 + CUDA 13.0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de RelayVSR_X2 más allá de indicar que se partió del diseño del RelayVSR original y se modificó para operar a escala fija 2× en lugar de 4×, continuando el entrenamiento desde ese punto. El modelo se distribuye en dos checkpoints (`wan_x2` y `flash_x2`) que deben cargarse juntos, lo que sugiere una estructura de dos componentes complementarios dentro del pipeline de restauración.

El objetivo de diseño declarado es doble: por un lado, conservar la capacidad del RelayVSR original para suprimir el flicker temporal en vídeos generados por IA; por otro, reducir el tiempo de inferencia asociado a la escala 4×. No se especifican en la información disponible el número de tokens o fotogramas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en modelos de restauración de vídeo). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Superresolución de vídeo nativa a escala fija 2×: duplica ancho y alto de cada fotograma (por ejemplo, 768 × 1344 pasa a 1536 × 2688).
- Supresión de parpadeo temporal: atenúa el flicker presente en vídeos generados por modelos de vídeo y evita amplificarlo, a diferencia de superresolutores convencionales.
- Restauración y mejora de vídeo: orientado a postprocesado de material sintético y, por extensión, de vídeo de baja resolución.
- Procesamiento por lotes de fotogramas: el benchmark reporta el procesado de 243 fotogramas en una sola ejecución.
- Ejecución con offloading por bloques y multi-GPU a través de LightX2V.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo de visión dedicado, no un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Postprocesado de vídeo generado por IA: tras generar un clip con MiniMax-H3 u otro generador, RelayVSR_X2 lo escala 2× y reduce el flicker residual, produciendo material más estable para publicación o montaje.
- Pipeline de producción audiovisual con IA: integrado en un flujo automatizado que encadena generación, superresolución y codificación final, gracias a su throughput de 45 FPS en H100.
- Restauración de metraje de archivo: vídeos antiguos o de baja resolución pueden duplicarse en resolución con menor inestabilidad temporal que con métodos por fotograma.
- Mejora de material para plataformas de streaming: escalar contenido 720p o 1080p a 1440p o 2160p antes de la transcodificación, aprovechando la coherencia temporal del modelo.
- Previsualización rápida en estudios: con 5,3 segundos para 243 fotogramas, permite iterar sobre versiones preliminares sin esperar procesos de minutos u horas como SeedVR2-3B (352 s) u Open-H3-Regenerate-2K (785 s).
- Preparación de datasets de entrenamiento: escalar clips de baja resolución para alimentar modelos de vídeo o de visión con material de mayor calidad y menos artefactos temporales.
- Restauración de vídeo de vigilancia o dron: el propio benchmark usa una entrada de dron a 1024 × 768; el modelo puede duplicar la resolución de grabaciones aéreas para análisis posterior.

## Benchmarks y rendimiento

Datos publicados en la model card. Entrada: vídeo de dron generado por MiniMax-H3, 1024 × 768, 243 fotogramas, 24 fps, 10,125 s. Todas las ejecuciones secuenciales en una NVIDIA H100 80GB HBM3 con PyTorch 2.11.0 + CUDA 13.0, tras warmup a la misma resolución.

| Modelo / implementacion | Escala | Resolucion de salida | Tiempo (s) | FPS de inferencia |
|---|---|---:|---:|---:|
| SeedVR2-3B | 2x | 2048 × 1536 | 352,820 | 0,69 |
| FlashVSR+ Turbo | 2x | 2048 × 1536 | 54,024 | 4,50 |
| Open-H3-Regenerate-2K | 2x | 2048 × 1536 | 784,954 | 0,31 |
| SwiftVR | 2x | 2048 × 1536 | 7,252 | 33,51 |
| SwiftVR (LightX2V) | 2x | 2048 × 1536 | 6,399 | 37,98 |
| RelayVSR | 4x | 4096 × 3072 | 26,332 | 9,23 |
| RelayVSR (LightX2V) | 4x | 4096 × 3072 | 19,304 | 12,59 |
| RelayVSR X2 (LightX2V) | 2x | 2048 × 1536 | 5,348 | 45,44 |

No se han publicado métricas de calidad objetiva (PSNR, SSIM, LPIPS) en la información disponible; la comparación se limita a tiempo de inferencia y a la comparación visual incluida en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El benchmark se ejecutó en una H100 de 80 GB; el repositorio pesa 11,4 GB, por lo que los pesos en FP16/BF16 requerirían del orden de esa cifra más memoria para activaciones y fotogramas en vuelo.
- GPU recomendadas: NVIDIA H100 80GB (configuración de referencia). No se documentan pruebas en A100, RTX 4090 u otras GPU.
- ¿Cabe en GPU de consumo? No confirmado. LightX2V soporta offloading por bloques, lo que podría permitir ejecución en GPU con menos VRAM, pero no hay cifras publicadas.
- Opciones de despliegue: LightX2V (imagen Docker `lightx2v/lightx2v:26062001-cu130`), con scripts `scripts/relayvsr/run_relayvsr_x2_sr.sh` y configuración `configs/relayvsr/relayvsr_x2.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 5,348 s para 243 fotogramas a 2048 × 1536 en H100 (45,44 FPS de inferencia) tras warmup.
- Multi-GPU: soportado según la documentación de LightX2V referenciada.

## Comparativa con modelos similares

| Modelo | Escala | Salida (misma entrada) | Tiempo (s) en H100 | FPS | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| RelayVSR_X2 (LightX2V) | 2x | 2048 × 1536 | 5,348 | 45,44 | Apache 2.0 | Hugging Face (lightx2v) |
| SwiftVR (LightX2V) | 2x | 2048 × 1536 | 6,399 | 37,98 | no disponible | Hugging Face (H-oliday) |
| FlashVSR+ Turbo | 2x | 2048 × 1536 | 54,024 | 4,50 | no disponible | Hugging Face (ruchangyao) |
| SeedVR2-3B | 2x | 2048 × 1536 | 352,820 | 0,69 | no disponible | Hugging Face (ByteDance-Seed) |
| RelayVSR (original) | 4x | 4096 × 3072 | 19,304 | 12,59 | no disponible | Hugging Face (kopper) |

RelayVSR_X2 es el más rápido del conjunto en la configuración probada, con ventaja clara sobre SwiftVR (un 19 % más rápido) y órdenes de magnitud sobre SeedVR2-3B y Open-H3-Regenerate-2K. La comparación de calidad visual no está cuantificada en la información disponible.

## Limitaciones y advertencias

- Escala fija 2×: no admite otros factores de ampliación; para 4× hay que usar el RelayVSR original o encadenar el modelo.
- Sin métricas de calidad publicadas: no hay PSNR, SSIM ni LPIPS, por lo que la evaluación objetiva de la fidelidad de reconstrucción no está disponible.
- Dependencia de LightX2V: la inferencia documentada requiere el framework y su imagen Docker; no se ofrecen alternativas nativas (diffusers, ComfyUI, etc.).
- Requisitos de hardware no caracterizados fuera de H100: no se documenta VRAM mínima ni comportamiento en GPU de consumo, lo que dificulta planificar despliegues en entornos pequeños.
- Riesgo de artefactos en contenido no generado por IA: el modelo está entrenado y validado principalmente sobre vídeo sintético; su comportamiento en metraje real con ruido de sensor o compresión agresiva no está documentado.
- Sesgos: no se documentan sesgos específicos; al ser un modelo de restauración, puede heredar y amplificar sesgos presentes en los datos de entrenamiento (no detallados).
- Alucinación: en restauración de vídeo el riesgo se manifiesta como generación de detalle inexistente (texturas, rostros) en zonas de baja información; no se cuantifica en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los checkpoints base (RelayVSR original, componentes Wan y Flash) antes de redistribuir.
- Fecha de creación del repositorio (2026-10-29) y actualización (2026-11-20): modelo muy reciente, con 0 descargas en el momento de la consulta y 39 likes; el ecosistema de terceros aún es reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lightx2v/RelayVSR_X2
- Modelo original RelayVSR: https://huggingface.co/kopper/RelayVSR
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Documentación RelayVSR en LightX2V: https://github.com/ModelTC/LightX2V/tree/main/scripts/relayvsr
- Script de inferencia X2: https://github.com/ModelTC/LightX2V/blob/main/scripts/relayvsr/run_relayvsr_x2_sr.sh
- Documentación SwiftVR en LightX2V: https://github.com/ModelTC/LightX2V/tree/main/scripts/swiftvr
- SeedVR2-3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- FlashVSR+ Turbo: https://huggingface.co/ruchangyao/FlashVSR_plus
- Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- SwiftVR: https://huggingface.co/H-oliday/SwiftVR
- Vídeo comparativo: https://huggingface.co/lightx2v/RelayVSR_X2/resolve/main/assets/benchmark/comparison_grid.mp4
