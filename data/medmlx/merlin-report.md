# MedMLX/merlin-report

## Resumen

Merlin-report es una conversión a MLX para Apple Silicon del modelo Merlin, desarrollado por el equipo de Louis Blankemeier y Ashwin Kumar en Stanford (Stanford MIMI), especializado en la generación automática de hallazgos de informes radiológicos de TC abdominal. El modelo combina un codificador de imagen 3D que transforma el escaneo en tokens visuales con RadLLaMA-7b, un modelo de lenguaje radiológico derivado de Llama 2, que redacta el informe sección por sección (un apartado por sistema orgánico).

La relevancia de esta versión concreta radica en que está empaquetada en formato MLX con pesos en FP16, lo que permite ejecutar inferencia sobre Apple Silicon con un pico de memoria medido de 16,0 GB para las 13 secciones de un TC de 224×224×160. El repositorio incluye tanto el codificador de imagen y el adaptador (504 MB en FP32) como el decodificador RadLLaMA-7b con los pesos LoRA de Stanford fusionados (13,7 GB en FP16), además del tokenizador SentencePiece en formato Hugging Face Tokenizers.

Se trata de un modelo de investigación orientado a la generación de borradores de hallazgos, no a diagnóstico clínico autónomo, y su uso está sujeto a la Llama 2 Community License para el decodificador y a la licencia MIT de Stanford para el codificador de imagen y el adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de imagen 3D (tipo ResNet, según el checkpoint original `resnet_gpt2_best_stanford_report_generation_average_mtl.pt`) + adaptador + decodificador RadLLaMA-7b (transformer derivado de Llama 2) con LoRA fusionado |
| Parámetros totales | No disponible de forma explícita; el decodificador corresponde a RadLLaMA-7b (aproximadamente 7.000 millones) más el codificador de imagen y el adaptador |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados están en FP16 para el decodificador y FP32 para el codificador y el adaptador) |
| Idiomas soportados | No disponible (el modelo está orientado a informes radiológicos en inglés según los ejemplos de la model card) |
| Licencia | Llama 2 Community License para el decodificador y el tokenizador; MIT para el codificador de imagen y el adaptador |
| Formato de pesos | safetensors (MLX): `image.safetensors` (504 MB, FP32) y `decoder-1-of-4.safetensors` a `decoder-4-of-4.safetensors` (13,7 GB, FP16 con norma final y proyección de salida en FP32) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de image-to-text con dos etapas. Primero, un codificador de imagen 3D procesa el TC en unidades Hounsfield y lo convierte en tokens de imagen; a continuación, un adaptador proyecta esos tokens al espacio de entrada del decodificador de lenguaje. El decodificador es RadLLaMA-7b, un modelo de lenguaje radiológico basado en Llama 2, al que se le han fusionado los pesos LoRA entrenados por Stanford para la tarea de generación de informes. La conversión a MLX modifica la disposición de los tensores para aprovechar el backend de Apple Silicon.

El entrenamiento original procede del checkpoint de Stanford MIMI (`resnet_gpt2_best_stanford_report_generation_average_mtl.pt`), que contiene el codificador de imagen, el adaptador y los pesos LoRA. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La generación utiliza decodificación greedy con una penalización de repetición de 1,2 y un límite de 128 tokens nuevos por sección, siguiendo la configuración de la demo de Stanford. El modelo produce las 13 secciones del informe de forma independiente, una por sistema orgánico (tórax inferior, hígado y vía biliar, vesícula, bazo, páncreas, glándulas suprarrenales, riñones y uréteres, tracto gastrointestinal, cavidad peritoneal y pared abdominal, vejiga y próstata/vesículas seminales, vasculatura, ganglios linfáticos y sistema musculoesquelético).

## Capacidades

- Generación de texto radiológico estructurado a partir de imágenes de TC abdominal 3D en unidades Hounsfield.
- Redacción de hallazgos por sistema orgánico (13 secciones configurables mediante el parámetro `organ_systems`).
- Procesamiento de imágenes médicas 3D (volúmenes de TC, por ejemplo 224×224×160).
- Generación de texto en inglés orientada a terminología radiológica.
- Inferencia local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general (fuera del dominio de TC), audio ni modo de razonamiento explícito.

## Casos de uso

- Borrador de informes de TC abdominal en investigación: el modelo genera automáticamente las 13 secciones de hallazgos a partir de un volumen de TC en unidades Hounsfield, lo que permite estudiar la viabilidad de la asistencia a la redacción radiológica en entornos de investigación.
- Evaluación comparativa de generación de informes: al aceptar un volumen y metadatos (`ct.json` con `Modality`, `IntensityUnits` y `SpatialUnits`), se puede integrar en pipelines de evaluación sobre datasets públicos como AMOS22 para medir la calidad de los borradores.
- Prototipado en estaciones de trabajo Apple: con un pico de 16,0 GB de memoria MLX en un M5 Max, permite desarrollar y probar flujos de generación de informes localmente sin GPU dedicada.
- Generación parcial de secciones: el parámetro `organ_systems` permite redactar solo un subconjunto de sistemas orgánicos, útil para estudiar el comportamiento del modelo en órganos concretos o para reducir el tiempo de inferencia.
- Integración en herramientas de investigación vía MCP: el paquete `medmlx[mcp]` permite exponer el modelo como herramienta en flujos de trabajo de investigación con agentes.
- Docencia y formación en radiología: los borradores generados pueden servir como material de comparación en ejercicios de redacción de informes, siempre con supervisión experta y sin uso clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria pico MLX: 16,0 GB medidos para las 13 secciones de un TC de 224×224×160 en un Apple M5 Max.
- Hardware objetivo: Apple Silicon (el repositorio está etiquetado con `mlx` y `apple-silicon`); no se documenta soporte para GPU NVIDIA u otras plataformas.
- Tamaño en disco: repositorio de 14,2 GB (504 MB del codificador en FP32 + 13,7 GB del decodificador en FP16).
- Cabe en equipos Apple con al menos 16 GB de memoria unificada según la medición reportada; no se especifican otros modelos de chip.
- Despliegue: paquete `merlin-mlx>=0.2.0` con `medmlx[mcp]>=0.13.1` mediante `uv tool install`; también disponible como librería Python (`from merlin_mlx.report import run`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merlin-report (MedMLX) | RadLLaMA-7b + codificador de imagen 3D | No disponible | TC 3D a texto | Llama 2 Community License + MIT | Hugging Face, MLX |
| Merlin (Stanford MIMI) | Mismo checkpoint original | No disponible | TC 3D a texto | Llama 2 Community License + MIT | Hugging Face (`stanfordmimi/Merlin`) |
| RadLLaMA-7b (StanfordAIMI) | 7.000 millones | No disponible | Texto (radiología) | Llama 2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo etiqueta como `research`; no está validado para uso clínico ni diagnóstico.
- Riesgo de alucinación: el ejemplo de la model card incluye referencias de imagen como `(3/401)` que provienen de los informes de entrenamiento y no apuntan al escaneo real, lo que evidencia que el modelo puede generar referencias inexistentes.
- Sesgos y generalización: no se documentan la composición del dataset de entrenamiento ni evaluaciones de sesgo; el rendimiento fuera de la distribución de TC abdominal de entrenamiento es desconocido.
- Idioma: no se documentan idiomas soportados; los ejemplos están en inglés y el modelo está orientado a terminología radiológica en inglés.
- Restricciones de licencia: el decodificador y el tokenizador están sujetos a la Llama 2 Community License y su Acceptable Use Policy, con condiciones para uso comercial; el codificador y el adaptador usan licencia MIT.
- Requisitos de entrada: el modelo espera TC en unidades Hounsfield y metadatos que confirmen modalidad, unidades de intensidad y unidades espaciales; entradas fuera de ese formato pueden producir resultados no válidos.
- Contexto y longitud: no se documenta la longitud de contexto del decodificador; la generación está limitada a 128 tokens nuevos por sección con decodificación greedy y penalización de repetición de 1,2.
- Plataforma: la conversión está limitada a MLX y Apple Silicon; no hay pesos GGUF ni soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-report
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-report/tree/main
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx#report-generation
- Notas técnicas: https://github.com/MedMLX/merlin-mlx/blob/main/docs/technical.md#report-generation
- Guía de instalación: https://github.com/MedMLX/merlin-mlx#install
- Paper de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper de Merlin (Blankemeier et al., Nature 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- RadLLaMA-7b: https://huggingface.co/StanfordAIMI/RadLLaMA-7b/tree/bf6783d7d4a845159ebb6c2cccca0001cd1336cb
- Dataset AMOS22: https://doi.org/10.5281/zenodo.7262581
- Licencia Llama 2: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/MedMLX/merlin-report/blob/main/USE_POLICY.md
- Licencia MIT de Stanford: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE-MIT
