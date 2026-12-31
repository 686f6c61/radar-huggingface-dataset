# LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF

## Resumen
Kimi-K3.1-Pro-E8RM13-Coder-GGUF es un recorte y cuantización del modelo base moonshotai/Kimi-K3.1-Pro (MoE de 2,8 billones de parámetros totales, 104B activos y 896 expertos) publicada por LuminaryAnalytics con licencia MIT. Su objetivo es conseguir especializaciones de código y matemáticas con recorte de dominio ("domain-carve") sin recuantización posterior, manteniendo la salida bit-exacta respecto a las variantes del propio proyecto GeoTier.

El paquete se organiza en tres cortes de expertos: 256E-Energy (187,74 GB), 336E (239,23 GB) y 560E (383,40 GB), todos derivados de una representación E8RM13 completa de 599,66 GB. El autor declara que 256E-Energy conserva el 97,66 % de la energía ponderada de expertos y presenta una perplexidad de 2,1115 ± 0,205 frente a 2,0932 ± 0,203 de 336E-v2, una diferencia de +0,018 (menos de 0,09σ) en el conjunto de retención de código y matemáticas.

Es relevante porque demuestra un enfoque de compresión extrema que permite ejecutar un MoE de 2,8T en hardware de consumo, entre ellos un tope estricto de 16 GB de VRAM y 20 GiB de RAM, o en una GPU de 96 GB con 50,34 tok/s de pico. Incluye además un adaptador LoRA universal entrenado con RLVR sobre cinco flujos (código políglota, matemáticas, visión con `mmproj` y datos SFT/DPO) y un proyector multimodal MoonViT-V2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 92 capas de MoE; formato de compresión E8RM13 (E8 lattice / GeoTier); base Kimi-K3.1-Pro de Moonshot AI |
| Parámetros totales | 2,8 billones (el alcance del recuento de parámetros de la ficha de HF no está verificado) |
| Parámetros activos | 104 mil millones |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | E8RM13 en tres recortes de expertos: 256E-Energy, 336E y 560E; draft model `DSpark-Q8_0` y `DSpark-Q4_0`; LoRA `GeoField-Kimi-v2-Universal` (112,2 MiB) y `GeoField-Kimi-v1-Universal` (238,86 MB) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (con LoRA GGUF y `mmproj-Kimi-K3.1-Pro-F16.gguf` de 903,24 MB) |

Detalles de tamaño por variante publicados por el autor:

| Variante | Tamaño en disco | bpw efectivo frente a 2,8T | Reducción frente a BF16 |
|---|---|---|---|
| 256E-Energy | 187,74 GB (174,85 GiB) | 0,54 | 29,9× |
| 336E | 239,23 GB (222,80 GiB) | 0,68 | 23,4× |
| 560E | 383,40 GB (357,07 GiB) | 1,09 | 14,6× |

## Arquitectura y entrenamiento
El modelo base es un MoE de 2,8T parámetros totales y 104B activos con 896 expertos repartidos en 92 capas, según los datos de la model card. Sobre ese base se aplica `GeoTier-DomainCarve`: un recorte de expertos guiado por la energía del stream residual por capa (`||w_e · y_e||²`), cuyos valores se publican en `256E-Energy/expert_energy_92layers.json`. El corte 256E-Energy se obtiene de 336E-v2 conservando el 97,66 % de la energía ponderada de expertos, con un mínimo de capa del 91,20 %. El corte 560E se sitúa en la rodilla Zipf del 95,21 % de cobertura ponderada por rango de código y matemáticas, con un 93,57 % de cobertura bruta top-16 en las 92 capas.

No hay datos en la información disponible sobre el número de tokens de entrenamiento del modelo base ni sobre la composición de su dataset, ni sobre si se empleó RLHF o DPO en Kimi-K3.1-Pro. La innovación declarada en esta publicación es el propio recorte bit-exacto, el uso de kernels CUDA fusionados `E8RM13` y `E8G2` (`e8g2_mmq_kernel_v13`, `e8g2_rotate_once_v13`, `e8g2_fast_v13`, contribuidos por StreamingKV LLC con licencia MIT), la decodificación especulativa con modelos `DSpark`, `GeoTier-HIVE` (reducción del 92,5 % de tokens de prompt) y el adaptador `GeoField-Kimi-v2-Universal-LoRA`, entrenado con RLVR de cinco flujos (código políglota, matemáticas, visión multimodal, y datos SFT/DPO/Endurance). Para la traza de chat y tool calling se usa la traza XTML de Kimi-K3 combinada de chat, tool calling multiturno y código; el autor indica que la traza v1, solo de completado, dejaba un 57,5 % de cobertura de routing XTML en 336E, y que la v2 eleva la cobertura entre +18 y +32 pp (78,0 %–89,3 % en 336E, 94,4 %–97,7 % en 560E).

## Capacidades
- Generación de código, con énfasis declarado en Python, Rust y JavaScript mediante el adaptador LoRA v2 (13/16 en `Polyglot-16`, 8/8 en Python, 3/4 en Rust, 2/4 en JS).
- Razonamiento matemático y álgebra multi-paso, con puertas de calidad declaradas como superadas al 100 % en las variantes 560E.
- Chat con formato XTML y tool calling multiturno, mediante la traza de routing XTML v2.
- Modo thinking: las instrucciones recomiendan habilitarlo con el pensamiento previo preservado entre turnos; la model card menciona etiquetas think.
- Capacidades multimodales de visión al usar el proyector MoonViT-V2 (`mmproj-Kimi-K3.1-Pro-F16.gguf`); con el LoRA v2 se declara 7/12 en `Vision-12` frente a 6/12 previo.
- Conversaciones multiturno y agentes de ejecución de herramientas, con decodificación especulativa `DSpark` integrada.
- Endurance en conversaciones largas: 9/14 en `Endurance-14` frente a 7/14 previo, con el LoRA v2.

## Casos de uso
- Asistencia de código en producción con streaming desde NVMe: la variante 256E-Energy cabe en un presupuesto de VRAM de 16 GB con 20 GiB de RAM y alcanza 13,76 tok/s de pico en Windows de consumo, lo que permite autocompletado y edición de ficheros en equipos sin GPU de centro de datos.
- Revisión y edición de ficheros en agentes: el autor reporta 22,99 tok/s en ediciones reales de ficheros de 128 tokens con la variante 336E y una GPU RTX PRO 6000 de 96 GB, con un 97,5 % de T2, adecuado para agentes de refactorización en bucle.
- Estación de trabajo con Mac Studio M3 Ultra de 256 GB: 336E cabe íntegramente en memoria unificada sin streaming desde SSD, útil para desarrollo local sin infraestructura de servidores.
- Atención al cliente técnica multilingüe y multiturno: con la traza XTML de chat y tool calling, aunque no hay datos de idiomas soportados en la ficha; debe validarse el idioma antes de producción.
- Automatización de operaciones sobre código en pipelines: el tool calling y la decodificación especulativa con `DSpark-Q8_0` reducen el tiempo de pared de llamadas paralelas (el autor reporta 135,6 s a 59,25 s en un flujo de tres herramientas paralelas).
- Análisis de documentos y pantallas combinados: el proyector MoonViT-V2 añade entrada de imagen a un MoE de 2,8T, utilizable para interpretar capturas de error y adjuntarlas a una petición de depuración.
- Investigación sobre compresión de MoE: los cortes 256E/336E/560E con fichero de energía por experto y el código `GeoTier` permiten reproducir el recorte y medir el efecto de la poda de expertos en perplexidad.

## Benchmarks y rendimiento
El autor publica estas métricas en la model card:

| Métrica | Valor | Comparación |
|---|---|---|
| Perplexidad en retención (código + matemáticas), 256E-Energy | 2,1115 ± 0,205 | 2,0932 ± 0,203 en 336E-v2 (+0,018, dentro de 0,09σ) |
| Energía de expertos retenida, 256E-Energy | 97,66 % ponderada; mínimo por capa 91,20 % | 336E-v2 como referencia |
| Cobertura Zipf, 560E | 95,21 % ponderada por rango; 93,57 % top-16 bruto | 92 capas MoE |
| `Polyglot-16` retenido, LoRA v2 sobre 256E-Energy | 13/16 (81,25 %) | 8/8 Python, 3/4 Rust, 2/4 JS, 0 lecturas de distractor |
| `Endurance-14`, LoRA v2 | 9/14 | 7/14 previo (+14,3 pp) |
| `Vision-12`, LoRA v2 | 7/12 | 6/12 previo (+8,3 pp) |
| Aceptación de draft especulativo, 560E | 92,7 % | — |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la información disponible. Las velocidades declaradas por el autor, con `GeoTier v14.1`, NVMe `O_DIRECT` de 8,2 GB/s, `DSpark-Q4_0`, `TargetMass 0.60` y `HotPin v2`, son:

| Tier de hardware | Pico (tok/s) | Caliente (tok/s) |
|---|---|---|
| 96 GB Blackwell | 50,34 | 43,09 |
| 32 GB RTX 5090 (28,56 GiB de VRAM) | 38,62 | 23,88 |
| GPU de consumo de 24 GB | 31,53 | 19,84 |
| 16 GB VRAM (15,54 GiB) + 20 GiB RAM | 13,76 | No disponible |

Para 336E en un RTX PRO 6000 Blackwell de 96 GB: 33,02 tok/s de pico, 29,23 tok/s en caliente, 23,01 tok/s en agregado de 6 turnos. Para 560E en el mismo equipo: 29,55 tok/s de pico, 25,92 tok/s en caliente, 18,38 tok/s de agregado de 6 turnos. En Mac Studio M3 Ultra de 256 GB, 336E-v2 con `DSpark-Q8_0` reporta 45,07 tok/s de prefill Lumi y 8,41–14,98 tok/s de decodificación.

## Requisitos de hardware
- VRAM: la variante 256E-Energy ocupa 187,74 GB en disco, pero el autor afirma ejecución bajo un tope estricto de 16 GB de VRAM y 20 GiB de RAM mediante streaming desde NVMe; la variante 336E ocupa 239,23 GB y el autor declara un 99,8 % residente en RAM en un RTX 5090 de 32 GB con 256 GB de DDR5; 560E ocupa 383,40 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB para las variantes 336E y 560E; RTX 5090 de 32 GB (con estación DDR5) para 336E; GPU de consumo de 24 GB para 256E-Energy; GPU de 16 GB para ejecución con streaming NVMe.
- Apple Silicon: un Mac Studio M3 Ultra de 256 GB ejecuta 336E íntegra en memoria unificada sin streaming desde SSD.
- Opciones de despliegue: los binarios `GeoTier v14.1` (macOS Metal, Linux CUDA 12.8, Windows CUDA 12.8 con `cublas64_12.dll` y `cublasLt64_12.dll` incluidos); el modelo está en formato GGUF, por lo que en principio es compatible con el ecosistema llama.cpp/Ollama, aunque el autor solo documenta GeoTier. Las variantes se cargan con `--lora GeoField-Kimi-v2-Universal-LoRA.gguf` y `--mmproj mmproj-Kimi-K3.1-Pro-F16.gguf`.
- Decodificación especulativa: en GPU discretas con cachés MoE de Tier-1, el autor recomienda `--spec-type draft-dspark --spec-draft-model Kimi-K3.1-Pro-DSpark-Q8_0.gguf --spec-draft-n-max 7 --spec-draft-n-min 0 --spec-draft-p-min 0.35`, y omitir `--spec-type ngram-mod` para evitar el thrashing de la caché de lotes.
- Requisito de almacenamiento: el repositorio ocupa 1438,3 GB; cualquier variante exige NVMe con ancho de banda alto (el autor cita 8,2 GB/s en local).
- Latencia y throughput: los datos de tok/s anteriores; no hay datos de latencia por token ni de throughput en batch en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-E8RM13-Coder-GGUF (256E-Energy) | 2,8T / 104B (recorte de expertos) | No disponible | PPL 2,1115 en código y matemáticas; 50,34 tok/s en 96 GB Blackwell | MIT | Hugging Face, repo de 1438,3 GB |
| Kimi-K3.1-Pro (base) | 2,8T / 104B, 896 expertos | No disponible | No disponible | No disponible | moonshotai/Kimi-K3.1-Pro |
| Variante 560E del mismo proyecto | 2,8T / 104B (recorte top-16, 93,57 %) | No disponible | PPL no disponible; 29,55 tok/s en 96 GB Blackwell | MIT | Incluida en el mismo repo |
| Variante 336E del mismo proyecto | 2,8T / 104B | No disponible | PPL 2,0932; 33,02 tok/s en 96 GB Blackwell | MIT | Incluida en el mismo repo |

No se dispone de datos de rendimiento ni de ficha de otros MoE de tamaño comparable en la información proporcionada como para establecer una comparativa externa.

## Limitaciones y advertencias
- Alcance de parámetros sin verificar: la ficha de Hugging Face advierte que el recuento de parámetros no está verificado y que no debe inferirse tamaño de pesos ni VRAM a partir de él. Los 2,8T/104B provienen de la model card del autor.
- Idiomas: no hay datos de idiomas soportados; el uso multilingüe debe validarse empíricamente.
- Contexto: no se publica la longitud de contexto del modelo base en esta información, lo que limita el diseño de aplicaciones con ventanas largas.
- Perplexidad sin recuperación: 256E-Energy empeora ligeramente la perplexidad frente a 336E-v2 (+0,018), dentro del ruido declarado, pero la métrica se reporta sin significación estadística estricta (menos de 0,09σ).
- Ollama y llama.cpp: la integración y el ajuste de kernels E8RM13 solo están documentados para `GeoTier`; el uso en el ecosistema llama.cpp estándar puede degradar el rendimiento o requerir parches, por lo que la velocidad declarada no debe extrapolarse.
- Dependencia de NVMe: las cifras de 16 GB de VRAM dependen de streaming desde SSD a 8,2 GB/s; con almacenamiento más lento, la latencia se degrada.
- Selección de expertos: el recorte conserva el 97,66 % de energía ponderada y un mínimo por capa del 91,20 % en 256E-Energy, por lo que puede haber dominios raros con mayor degradación que la media.
- Licencia MIT: permite uso comercial sin restricciones de copyleft, pero el modelo base es de Moonshot AI y esta información no incluye las condiciones de uso de Kimi-K3.1-Pro; conviene revisar la ficha del modelo base antes de un despliegue comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de tasa de alucinación ni de robustez frente a prompts adversarios en la información disponible.
- Chat y tool calling: el autor documenta que la traza v1 de routing XTML tenía una cobertura del 57,5 % en 336E; aunque la v2 lo corrige, las integraciones deben comprobar el formato XTML con el que se sirve el modelo.
- Tamaño del paquete: 1438,3 GB de repositorio; descargar y almacenar las tres variantes exige infraestructura de almacenamiento dedicada.
- Ajustes de muestreo: el autor recomienda aplicar como conjunto completo las opciones de Moonshot para Kimi (thinking habilitado conservando el pensamiento previo entre turnos, `temp=1.0`, `top_p=0.95`); desviarse de este conjunto puede degradar el tool calling multiturno.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Release `GeoTier v14.1`: https://github.com/Luminary-Analytics/GeoTier-E8G2/releases/tag/v14.1
- Repositorio GeoTier-E8G2: https://github.com/Luminary-Analytics/GeoTier-E8G2
- Guía de pruebas para Windows con 16 GB: `README_WINDOWS_16GB.md` (en el repositorio del modelo)
- Fichero de energía por experto: `256E-Energy/expert_energy_92layers.json` (en el repositorio del modelo)
- Adaptador LoRA: `GeoField-Kimi-v2-Universal-LoRA.gguf` (112,2 MiB) y `GeoField-Kimi-v1-Universal-LoRA.gguf` (238,86 MB)
- Proyector de visión: `mmproj-Kimi-K3.1-Pro-F16.gguf` (903,24 MB)
- Modelo de draft especulativo: `Kimi-K3.1-Pro-DSpark-Q8_0.gguf` (2,64 GB)
