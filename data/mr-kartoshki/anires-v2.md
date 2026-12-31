# MR-kartoshki/AniRes-v2

## Resumen

AniRes v2 es una familia de modelos de superresolución para anime y vídeo, publicada por MR-kartoshki en Hugging Face. No es un modelo de lenguaje: es una familia de redes neuronales de reescalado (2x, 3x y 4x) que transforma vídeo de baja resolución en 4K. Emplea una arquitectura propia denominada WSR-Exp (polyphase inverted-expansion con p=2), con variantes específicas por factor de escala y un número de parámetros muy reducido: entre 625k y 2,66M parámetros plegados.

El modelo resuelve un problema concreto de la cadena de producción de vídeo: reescalar material anime comprimido (H.264 con CRF 22-28) manteniendo coherencia temporal y calidad perceptual, con un rendimiento sostenido de aproximadamente 60-69 FPS en 4K sobre una RTX 3060 Ti según el autor. Se distribuye en dos formatos: pesos nativos ASR2 en FP16 para un motor C++20/CUDA propio y pesos plegados en safetensors (FP32 y FP16) para interoperabilidad con PyTorch.

Es relevante porque combina modelos de menos de 3 MB con un motor de inferencia propio y benchmarks públicos de PSNR, LPIPS y DISTS frente a Bicubic y AnimeJaNai V3.1, además de mediciones de consistencia temporal (TempMAE) y de throughput real sobre clips de más de dos minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WSR-Exp (polyphase inverted-expansion, p=2), variantes WSR-Exp64/128-B4-NoGate (2x), WSR-Exp128/192-B3 (3x), WSR-Exp128/256-B4 (4x) |
| Parametros totales | 625k (2x), 1,52M (3x), 2,66M (4x) — pesos plegados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/superresolución, no de texto) |
| Tipos de cuantizacion | FP32 y FP16 (safetensors); FP16 (ASR2 nativo) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen/vídeo) |
| Licencia | MIT |
| Formato de pesos | ASR2 (.asr, FP16), safetensors (FP32 y FP16) |

## Arquitectura y entrenamiento

La arquitectura es WSR-Exp, una expansión polifásica invertida con p=2, con bloques y canales distintos por escala: WSR-Exp64/128-B4-NoGate para 2x, WSR-Exp128/192-B3 para 3x y WSR-Exp128/256-B4 para 4x. El entrenamiento se realizó en dos etapas (S1 + S2): 120k + 30k pasos para 2x, y 100k + 25k pasos para 3x y 4x. La etapa 2 emplea un ajuste fino disperso con pérdidas DISTS + LPIPS, orientado a calidad perceptual.

El autor indica que se usaron datos de restauración con pares reales, consistencia temporal ponderada por confianza con rampa creciente y pesos plegados (folded) para reducir el coste en inferencia. Los pesos FP32 plegados en safetensors se verificaron bit a bit contra los modelos PyTorch plegados (max_diff = 0.00e+00), y la paridad de los pesos ASR2 FP16 se midió con `anires verify`: 65,97 dB (2x), 62,50 dB (3x) y 65,07 dB (4x). No se detalla la composición exacta del dataset ni el número total de tokens o frames de entrenamiento.

## Capacidades

- Superresolución de vídeo anime con factores de escala 2x (1080p a 4K), 3x (720p a 4K) y 4x (540p a 4K).
- Restauración de material comprimido con pérdida (evaluado en H.264 CRF 22 y CRF 28).
- Consistencia temporal: métrica TempMAE medida sobre 11 secuencias controladas.
- Inferencia acelerada en GPU mediante el motor C++20/CUDA propio, con uso de tensor cores y codificación `hevc_nvenc`.
- Interoperabilidad con PyTorch mediante pesos plegados en safetensors (FP32 y FP16).
- Verificación de integridad de pesos: SHA-256 de los 9 ficheros en `SHA256SUMS.txt` y comando `anires verify`.
- No es un modelo de texto: no tiene tool calling, agentes, razonamiento ni capacidades multilingües.

## Casos de uso

- **Remasterización de anime a 4K**: aplicar la variante 2x a fuentes 1080p o la 4x a fuentes 540p para obtener 4K manteniendo coherencia temporal; la variante 2x alcanza 69,03 FPS sostenidos en RTX 3060 Ti sobre un clip de 125 s.
- **Upescalado en directo o casi en tiempo real**: con 60-69 FPS sostenidos en 4K y codificación `hevc_nvenc`, el modelo permite procesar clips de más de dos minutos sin cuello de botella en la GPU.
- **Restauración de material de archivo comprimido**: los benchmarks en CRF 22 y CRF 28 indican que el modelo está ajustado para fuentes con artefactos de compresión, útil en catálogos antiguos con H.264 de baja tasa.
- **Integración en pipelines de postproducción**: los pesos safetensors FP16 (1,2-5,1 MB) permiten cargar el modelo en scripts de PyTorch dentro de un pipeline existente sin reescribir la cadena de procesado.
- **Procesado por lotes en servidores con GPU modesta**: al requerir muy poca VRAM (modelos de menos de 11 MB en disco), es viable ejecutar varias instancias o escalar horizontalmente en GPUs consumer.
- **Distribución de vídeo con ancho de banda limitado**: reescalar a 4K en el extremo de producción permite servir material de mayor resolución manteniendo el coste de almacenamiento de la fuente original.
- **Evaluación comparativa de algoritmos de superresolución**: el repositorio incluye métricas reproducibles (PSNR, LPIPS-VGG, DISTS, TempMAE) sobre conjuntos como CelAnime V1, Berserk y 4xDBZ_Scans, útil como referencia en investigación.

## Benchmarks y rendimiento

Resultados del autor con LPIPS-VGG y DISTS oficiales (menor es mejor). Escala 2x:

| Modelo | CRF22 PSNR / LPIPSv / DISTS | CRF28 PSNR / LPIPSv / DISTS | CelAnime PSNR / LPIPSv / DISTS | Berserk PSNR / LPIPSv / DISTS | TempMAE |
|---|---|---|---|---|---|
| Bicubic | 33,935 / 0,2877 / 0,1629 | 31,594 / 0,3430 / 0,2034 | 30,512 / 0,2375 / 0,1671 | 30,995 / 0,3462 / 0,1806 | - |
| AnimeJaNai V3.1 Perf | 33,906 / 0,2743 / 0,1514 | 31,691 / 0,3320 / 0,1964 | 31,360 / 0,2368 / 0,1430 | 31,404 / 0,3317 / 0,1683 | 0,007313 |
| AnimeJaNai V3.1 Bal | 34,000 / 0,2700 / 0,1475 | 31,808 / 0,3286 / 0,1908 | 31,441 / 0,2350 / 0,1430 | 31,459 / 0,3279 / 0,1654 | 0,007294 |
| AniRes v1 2x | 35,049 / 0,2939 / 0,1800 | 32,455 / 0,3339 / 0,2122 | 31,475 / 0,1647 / 0,1085 | 31,077 / 0,3668 / 0,2134 | 0,006506 |
| AniRes v2 2x | 35,080 / 0,2731 / 0,1523 | 32,282 / 0,3145 / 0,1991 | 32,313 / 0,1662 / 0,1054 | 31,811 / 0,3298 / 0,1746 | 0,006594 |

Escala 3x:

| Modelo | CRF22 PSNR / Y-SSIM / LPIPSv / DISTS | CRF28 PSNR / LPIPSv / DISTS | TempMAE |
|---|---|---|---|
| Bicubic | 31,867 / 0,8910 / 0,3488 / 0,2130 | 29,440 / 0,3962 / 0,2599 | - |
| AniRes v1 3x | 32,870 / 0,9009 / 0,3380 / 0,2178 | 30,036 / 0,3737 / 0,2589 | 0,007303 |
| AniRes v2 3x | 33,080 / 0,9009 / 0,3130 / 0,1830 | 30,304 / 0,3520 / 0,2272 | 0,007374 |

Escala 4x:

| Modelo | CRF22 PSNR / Y-SSIM / LPIPSv / DISTS | CRF28 PSNR / LPIPSv / DISTS | 4xDBZ_Scans PSNR / LPIPSv / DISTS | TempMAE |
|---|---|---|---|---|
| Bicubic | 30,759 / 0,8602 / 0,3801 / 0,2553 | 28,124 / 0,4246 / 0,2974 | 28,597 / 0,3820 / 0,2299 | - |
| AniRes v1 4x | 31,651 / 0,8726 / 0,3597 / 0,2506 | 28,637 / 0,3932 / 0,2823 | 27,490 / 0,3883 / 0,2286 | 0,007958 |
| AniRes v2 4x | 31,798 / 0,8723 / 0,3371 / 0,2189 | 28,841 / 0,3739 / 0,2541 | 30,788 / 0,3005 / 0,1482 | 0,007985 |

Throughput sostenido en RTX 3060 Ti (sm_86, sin caché, clips reales de más de dos minutos con `hevc_nvenc p4 bf=3 cq=23`):

| Escala | Modelo | Clip A (125 s / 3.750 f) Steady / Wall | Clip B (120 s / 3.600 f) Steady / Wall | Clocks / Potencia / Temp |
|---|---|---|---|---|
| 2x | AniRes v2 2x | 69,03 / 68,71 FPS | 67,55 / 67,21 FPS | 1739-1760 MHz, 210 W, 64-69 C |
| 2x | AniRes v1 2x | 59,83 / 59,55 FPS | no disponible | 1637 MHz, 207 W, 70 C |
| 3x | AniRes v2 3x | 60,09 / 59,83 FPS | 59,90 / 59,64 FPS | 1753-1762 MHz, 210 W, 71 C |
| 4x | AniRes v2 4x | 63,76 / no disponible | no disponible | no disponible |

El autor también reporta dos comparaciones ciegas informales de muestra pequeña (10 pares aleatorizados cada una) frente a AnimeJaNai V3.1 Balanced: 6-1 (con empates) y 8-2, 14-3 combinado en pares decididos.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; los pesos ocupan entre 1,2 MB y 10,2 MB en disco, por lo que el consumo de memoria vendrá dominado por los búferes de fotogramas a 4K y no por el modelo.
- **GPU recomendadas**: el autor valida sobre RTX 3060 Ti (sm_86). El motor usa CUDA y tensor cores, por lo que se requiere GPU NVIDIA compatible; no se especifican otras GPUs probadas.
- **GPU consumer**: sí, cabe en GPUs consumer como la RTX 3060 Ti, con 60-69 FPS sostenidos en 4K.
- **Opciones de despliegue**: motor C++20/CUDA propio (`anires`, pesos ASR2) y PyTorch (pesos safetensors FP32/FP16). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 69,03 FPS (2x), 60,09 FPS (3x) y 63,76 FPS (4x) en estado estacionario sobre RTX 3060 Ti; la inicialización y el vaciado del codificador (0,25-0,30 s) se reportan por separado.
- **Codificación**: el pipeline de referencia usa `hevc_nvenc` (perfil p4, bf=3, cq=23), por lo que se recomienda GPU NVIDIA con NVENC.

## Comparativa con modelos similares

| Modelo | Parametros | Escalas | Licencia | Rendimiento (CRF22 2x, PSNR / LPIPSv / DISTS) | Disponibilidad |
|---|---|---|---|---|---|
| AniRes v2 | 625k (2x), 1,52M (3x), 2,66M (4x) | 2x, 3x, 4x | MIT | 35,080 / 0,2731 / 0,1523 | Hugging Face y GitHub |
| AniRes v1 | no disponible | 2x, 3x, 4x | no disponible en la información | 35,049 / 0,2939 / 0,1800 | Hugging Face |
| AnimeJaNai V3.1 Balanced | no disponible | 2x | no disponible en la información | 34,000 / 0,2700 / 0,1475 | no disponible en la información |
| Bicubic (línea base) | - | - | - | 33,935 / 0,2877 / 0,1629 | - |

AniRes v2 mejora a v1 en LPIPS y DISTS en todas las escalas y en PSNR en la mayoría de conjuntos, con un coste de parámetros muy bajo. Frente a AnimeJaNai V3.1 Balanced, AniRes v2 obtiene mejor PSNR y DISTS en CRF22 y mejor PSNR en CelAnime y Berserk, mientras AnimeJaNai mantiene ventaja en LPIPS en CRF22 y en Berserk.

## Limitaciones y advertencias

- **Dominio restringido**: el modelo está entrenado y evaluado para anime; no hay evidencia de su comportamiento en vídeo real, fotografía o escenas no animadas.
- **Sesgos**: no se documentan sesgos, pero al ser un modelo de restauración puede amplificar artefactos o estilos presentes en el material de entrenamiento.
- **Alucinación visual**: como todo modelo generativo de superresolución, puede inventar detalle fino (líneas, texturas) no presente en la fuente; los benchmarks perceptuales no garantizan fidelidad estructural en todos los casos.
- **Consistencia temporal**: TempMAE empeora ligeramente respecto a v1 en 3x (0,007374 frente a 0,007303) y en 4x (0,007985 frente a 0,007958); en 2x también sube ligeramente (0,006594 frente a 0,006506).
- **Licencia MIT**: permisiva para uso comercial, pero conviene revisar las dependencias del motor C++20/CUDA y de las librerías de códecs (NVENC, hevc) que puedan tener sus propias condiciones.
- **Dependencia de hardware NVIDIA**: el motor nativo requiere CUDA y tensor cores; no se documenta soporte para ROCm, Metal ni CPU.
- **Madurez del proyecto**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación registrada es 2026-12-31; se trata de un proyecto muy reciente con validación externa limitada.
- **Comparaciones ciegas**: las comparaciones subjetivas frente a AnimeJaNai se basan en muestras pequeñas (10 pares por revisor) y no constituyen una evaluación estadísticamente robusta.
- **Datos incompletos**: no se publica la composición del dataset de entrenamiento ni el número total de fotogramas utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/MR-kartoshki/AniRes-v2
- Repositorio GitHub: https://github.com/MR-kartoshki/AniRes
- Release v2.0.0: https://github.com/MR-kartoshki/AniRes/releases/tag/v2.0.0
- Versión anterior v1.0.0: https://huggingface.co/MR-kartoshki/AniRes-v1
