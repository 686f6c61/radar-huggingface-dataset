# Allinsama/JusperLee__DBS-BSRNN-DnR

## Resumen

DBS-BSRNN (DnR v2) es un modelo de separación de fuentes de audio (audio source separation) que descompone una banda sonora mono a 44,1 kHz en tres pistas: música, efectos de sonido (SFX) y voz. Lo desarrolla JusperLee (autores del paper: Bingzhe Zhang, Kai Li y Xiaolin Hu) y la versión alojada en el Hub corresponde a la cuenta Allinsama. Resuelve un problema clásico de postproducción y edición de audio: aislar voces o efectos de una mezcla cinematográfica sin disponer de las pistas originales.

La aportación técnica principal es el Dynamic Band Splitting: a diferencia de un BSRNN convencional con bandas de frecuencia fijas, las fronteras de las 128 bandas (band tokens) se predicen a partir de cada mezcla concreta, adaptándose al contenido espectral de la señal. El modelo es muy pequeño (4,7 M de parámetros) y se distribuye bajo licencia Apache 2.0 con pesos en safetensors, lo que facilita su integración en pipelines de audio sin requisitos de hardware elevados. Es relevante ahora porque demuestra que un separador de tres fuentes con calidad competitiva puede ejecutarse con recursos muy modestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BSRNN (Band-Split Recurrent Neural Network) con Dynamic Band Splitting |
| Parámetros totales | 4.713.553 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operación por ventanas de 3 s con solapamiento de 1,5 s) |
| Tipos de cuantización | no disponible en la model card; pesos en safetensors (posible cuantización manual) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch, `PyTorchModelHubMixin`) |

## Arquitectura y entrenamiento

DBS-BSRNN es una variante de BSRNN en la que las fronteras de frecuencia que definen las 128 bandas de entrada se predicen dinámicamente por mezcla en lugar de fijarse a priori. El modelo procesa señal mono a 44,1 kHz y devuelve tres salidas en el orden música, SFX y voz. Con `return_aux=True` expone además las fronteras de frecuencia predichas para cada región, lo que permite inspeccionar cómo se ha particionado el espectro. La inferencia se realiza en modo chunked con ventanas de 3 s y solapamiento (overlap-add) de 1,5 s, siguiendo la receta de entrenamiento.

Se entrenó desde cero sobre el conjunto de entrenamiento DnR v2 con la configuración `configs/dnr/dbs_bsrnn.yaml` del repositorio de código. La model card no detalla el número de tokens de audio, la composición exacta del dataset ni si se aplicó alguna etapa de ajuste fino con RLHF o DPO (no aplica habitualmente en separación de fuentes). Resultados publicados en el test de DnR v2 (973 pistas): SI-SDR de 6,48 dB en música, 15,01 dB en voz, 5,73 dB en SFX y 9,07 dB de media.

## Capacidades

- Separación de fuentes de audio en tres pistas: música, efectos de sonido y voz.
- Entrada mono a 44,1 kHz con procesado por ventanas (3 s, solapamiento 1,5 s) para pistas largas.
- Salida de las fronteras de frecuencia predichas por región (`return_aux=True`) para análisis e interpretabilidad.
- Separación específica de audio cinematográfico (cinematic audio source separation).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, modo agente ni capacidades multilingües.

## Casos de uso

- Postproducción de cine y vídeo: aislar diálogos limpios de una mezcla 5.1/estéreo ya mezclada para reedición, doblaje o creación de versiones M&E sin acceso a las pistas originales.
- Restauración de archivo audiovisual: separar música y efectos de grabaciones históricas mono para facilitar la limpieza de ruido o la reconstrucción de pistas.
- Creación de clips para redes sociales: extraer la voz de una escena para subtitulado automático o para generar versiones solo-diálogo.
- Herramientas de edición en el navegador o en local: al ser un modelo de 4,7 M de parámetros y Apache 2.0, puede integrarse en aplicaciones de escritorio o web sin GPU dedicada.
- Análisis de contenido: obtener las pistas separadas para clasificación de escenas, detección de música o estudio de la mezcla acústica.
- Investigación en separación de audio: punto de partida para experimentar con Dynamic Band Splitting y comparar frente a BSRNN estándar; las fronteras predichas sirven como señal de análisis.
- Etiquetado y curación de datasets: separar automáticamente grandes volúmenes de audio cinematográfico para generar datos etiquetados de música, voz y SFX.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de DnR v2 (973 pistas), métrica SI-SDR en dB:

| Fuente | SI-SDR (dB) |
|---|---|
| Música | 6,48 |
| Voz | 15,01 |
| SFX | 5,73 |
| Media | 9,07 |

No se han publicado en la información disponible resultados frente a MMLU, HumanEval, GSM8K ni otros benchmarks de texto (el modelo es de audio). No se incluyen comparativas numéricas con otros separadores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,7 M de parámetros en fp32 los pesos ocupan aproximadamente 19 MB, más activaciones por los chunks de 3 s a 44,1 kHz (del orden de cientos de MB en función del batch).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también GPU de datacenter (A100, H100) por exceso de capacidad.
- Cabe en GPU consumer y en CPU: la inferencia en CPU es viable para clipes cortos; para lotes grandes se recomienda GPU.
- Opciones de despliegue: PyTorch nativo mediante el paquete `dbs` del repositorio; no se documentan exportaciones a ONNX, TensorRT, llama.cpp ni Ollama (no aplica a modelo de audio).
- Latencia y throughput estimados: no disponibles en la model card. La ventana de 3 s con solapamiento de 1,5 s implica una tasa de procesado superior al tiempo real en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBS-BSRNN (DnR v2) | 4,7 M | chunks de 3 s, solap. 1,5 s | SI-SDR medio 9,07 dB en DnR v2 test | Apache 2.0 | Hugging Face + código en GitHub |
| BSRNN estándar (bandas fijas) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Demucs (separación música/voz/batería/otros) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada; la única referencia explícita es la variante BSRNN sin Dynamic Band Splitting, que el paper usa como base de comparación pero cuyos resultados no se detallan en la model card.

## Limitaciones y advertencias

- Modelo especializado en audio cinematográfico mono a 44,1 kHz; no es un modelo de texto ni multimodal y no debe esperarse razonamiento, código o visión.
- Rendimiento desigual por fuente: la voz obtiene 15,01 dB de SI-SDR, pero música (6,48 dB) y SFX (5,73 dB) quedan claramente por debajo, con riesgo de artefactos y contaminación entre pistas.
- Riesgo de alucinación en sentido figurado: en separación de fuentes puede introducir artefactos espectrales o "inventar" energía donde no la hay, especialmente en SFX.
- El repositorio del Hub indica 0 descargas y 0 likes y un tamaño de repositorio de 0,0 GB en los metadatos, lo que sugiere que los pesos pueden no estar subidos o que el repositorio acaba de crearse; conviene verificar la disponibilidad real de los safetensors antes de integrarlo.
- La model card muestra el identificador `JusperLee/DBS-BSRNN-DnR` en el ejemplo de código, mientras que el repo consultado es `Allinsama/JusperLee__DBS-BSRNN-DnR`; comprobar cuál es el identificador canónico.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones de campo de uso, pero el usuario debe cumplir las obligaciones estándar de la licencia.
- No hay información publicada sobre sesgos, idiomas de las voces soportadas ni cobertura geográfica de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/JusperLee__DBS-BSRNN-DnR
- Paper (arXiv): https://arxiv.org/abs/2610.14993
- PDF: https://arxiv.org/pdf/2610.14993
- HF Paper: https://huggingface.co/papers/2610.14993
- Código: https://github.com/JusperLee/Dynamic-Band-Splitting
- Página de proyecto: https://cslikai.cn/Dynamic-Band-Splitting/
- Demo en Spaces: https://huggingface.co/spaces/JusperLee/DBS-Demo
- Config de entrenamiento: https://github.com/JusperLee/Dynamic-Band-Splitting/blob/main/configs/dnr/dbs_bsrnn.yaml
