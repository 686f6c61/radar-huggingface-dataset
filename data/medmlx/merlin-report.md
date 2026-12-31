# MedMLX/merlin-report

## Resumen
Merlin report generation es una adaptación a MLX, para Apple Silicon, del modelo Merlin de Stanford (Blankemeier, Kumar y colaboradores), ajustado para redactar los hallazgos de un informe de tomografía computarizada (TC) abdominal, una sección por sistema orgánico. El modelo combina un codificador de imagen de 504 MB que convierte el escaneo en tokens visuales y un decodificador de lenguaje radiológico, RadLLaMA-7b, con los pesos LoRA de Stanford fusionados, que escribe cada sección.

El repositorio, publicado por MedMLX y con 132 descargas, no entrena un modelo nuevo: convierte el checkpoint de Stanford (`resnet_gpt2_best_stanford_report_generation_average_mtl.pt`) a tensores MLX y cambia el diseño de los mismos. La relevancia ahora es la ejecución local de un sistema de generación de informes radiológicos sobre hardware de consumo Apple, con un pico de memoria MLX medido de 16,0 GB para las 13 secciones de un TC de 224×224×160 en un M5 Max.

El modelo es de investigación y no dispone de idiomas declarados ni de datos de benchmarks en la información proporcionada. La licencia es doble: MIT para el codificador de imagen y el adaptador, y Llama 2 Community License para el decodificador RadLLaMA-7b y el tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de imagen convolucional (resnet) + adaptador + decodificador de lenguaje tipo transformer (RadLLaMA-7b, derivado de Llama 2) |
| Parámetros totales | No disponible de forma explícita; el decodificador RadLLaMA-7b tiene 7 mil millones de parámetros; el codificador de imagen y el adaptador suman 504 MB en FP32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se distribuyen en FP32 (codificador y adaptador) y FP16 con norma final y proyección de salida en FP32 (decodificador) |
| Idiomas soportados | No disponible |
| Licencia | Doble: MIT (codificador de imagen y adaptador) y Llama 2 Community License con Acceptable Use Policy (decodificador y tokenizador) |
| Formato de pesos | safetensors (MLX): `image.safetensors` (504 MB) y `decoder-1-of-4.safetensors` a `decoder-4-of-4.safetensors` (13,7 GB en total); tokenizer.json en formato Hugging Face Tokenizers |

## Arquitectura y entrenamiento
Merlin es un sistema multimodal de imagen a texto con dos etapas. El codificador de imagen procesa el TC volumétrico en unidades Hounsfield y genera tokens visuales que un adaptador proyecta al espacio del decodificador. El decodificador es RadLLaMA-7b, un modelo de lenguaje especializado en radiología derivado de Llama 2. Según la model card, Stanford ajustó Merlin para redactar los hallazgos de un informe de TC abdominal, una sección por sistema orgánico (por ejemplo, hígado y vía biliar, páncreas, riñones y uréteres, vasculatura o sistema musculoesquelético).

Esta conversión a MLX fusiona los pesos LoRA de Stanford dentro de RadLLaMA y reordena los tensores para MLX, sin cambiar el entrenamiento original. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La decodificación usa greedy decoding con penalización de repetición de 1,2 y un límite de 128 nuevos tokens por sección, igual que la demo de Stanford. Se espera un TC 3D en unidades Hounsfield y metadatos que declaren modalidad CT, intensidad HU y unidades espaciales en milímetros (`ct.json`).

## Capacidades
- Generación de informes radiológicos de TC abdominal: redacta 13 secciones de hallazgos, una por sistema orgánico.
- Procesamiento de imagen médica 3D: acepta volúmenes de TC en NIfTI (`.nii.gz`) en unidades Hounsfield.
- Generación de texto libre condicionada a la imagen, con referencias de imagen entre paréntesis como (3/401), tomadas de los informes de entrenamiento de Merlin.
- Selección de secciones: el parámetro `organ_systems` permite generar solo un subconjunto de secciones.
- Decodificación determinista: greedy decoding con penalización de repetición de 1,2 y tope de 128 tokens nuevos por sección.
- Ejecución local en Apple Silicon mediante MLX, sin dependencias de GPU de servidor.
- No se declara soporte de tool calling, function calling, capacidades de agente, visión general fuera de TC ni audio en la información disponible.

## Casos de uso
- Redacción de hallazgos en TC abdominal dentro de un flujo de investigación: el modelo recibe un volumen NIfTI y produce un borrador estructurado de 13 secciones, útil para comparar variantes de modelos o analizar sesgos en datasets como AMOS22.
- Prellenado de informes en estaciones de trabajo radiológicas: con `organ_systems` se pueden generar solo las secciones relevantes (por ejemplo, riñones y vía biliar) para que el radiólogo las revise y edite, reduciendo el tiempo de dictado.
- Evaluación de datasets de TC: al ejecutar el modelo sobre un conjunto de validación y comparar con informes de referencia se pueden medir métricas de similitud y detectar casos anómalos, siempre con supervisión clínica.
- Investigación sobre sesgos y reproducibilidad: la decodificación greedy y el tope de 128 tokens por sección hacen el resultado reproducible, lo que facilita estudios controlados de fiabilidad.
- Prototipos locales en entornos sanitarios con hardware Apple: un equipo con Apple Silicon (16,0 GB de pico en M5 Max) puede ejecutar el modelo completo sin infraestructura en la nube, cumpliendo requisitos de confidencialidad dentro del centro.
- Formación y demostración técnica: el modelo sirve como ejemplo trabajado de pipeline multimodal imagen-texto con MLX, incluida la documentación de metadatos `ct.json` y la comparación con el original de Stanford.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única medición facilitada es operativa: pico de memoria MLX de 16,0 GB al generar las 13 secciones de un TC de 224×224×160 en un M5 Max.

## Requisitos de hardware
- Pico de memoria MLX medido: 16,0 GB (M5 Max, 13 secciones, TC de 224×224×160). Esa cifra es la referencia para estimar el requisito de memoria unificada.
- Los dos componentes en memoria en FP16 y FP32 suman 14,2 GB de pesos, por lo que se necesita un Apple Silicon con suficiente memoria unificada; el M5 Max medido lo soporta, y el modelo no está pensado para GPU NVIDIA estándar porque los pesos son MLX.
- Opciones de despliegue: librería `mlx` con el paquete `merlin-mlx` (versión >= 0.2.2) y, opcionalmente, `medmlx[mcp]` >= 0.15.0; los pesos se descargan en el primer uso. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La configuración de generación es greedy con penalización de repetición de 1,2 y 128 tokens nuevos por sección.

## Comparativa con modelos similares
No se dispone de datos suficientes para construir una comparativa cuantitativa; no obstante, se pueden situar las alternativas de referencia en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MedMLX/merlin-report | RadLLaMA-7b + codificador de 504 MB | No disponible | MIT (codificador y adaptador) + Llama 2 (decodificador) | Conversión MLX para Apple Silicon; pico de 16,0 GB en M5 Max; 132 descargas |
| stanfordmimi/Merlin | Mismo conjunto (codificador + RadLLaMA-7b con LoRA sin fusionar) | No disponible | MIT + Llama 2 (según el paquete original) | Checkpoint original de Stanford en PyTorch (`resnet_gpt2_best_stanford_report_generation_average_mtl.pt`) |
| StanfordAIMI/RadLLaMA-7b | 7 mil millones | No disponible | Llama 2 | Decodificador radiológico base, sin filtro ni codificador de imagen |
| Otros sistemas multimodales de imagen médica a texto | No disponible | No disponible | No disponible | Buscar comparativas de informes radiológicos de TC abdominal en la literatura disponible |

Conclusiones: frente al checkpoint original de Stanford, esta versión añade ejecución nativa en MLX y la fusión de LoRA; frente a RadLLaMA-7b aislado, incorpora el codificador de imagen y el adaptador que permiten generar hallazgos a partir del TC. No hay datos de benchmarks que permitan comparar la calidad entre ellos.

## Limitaciones y advertencias
- Es un modelo de investigación, no un dispositivo médico; no debe usarse de forma autónoma en decisiones clínicas ni como sustituto del informe del radiólogo.
- Riesgo de alucinación relevante: las referencias de imagen entre paréntesis, como (3/401), provienen de los informes de entrenamiento y no apuntan a estructuras reales del escaneo, lo que puede inducir a error en quien lea el borrador.
- Requiere metadatos correctos: es obligatorio indicar modalidad CT, intensidad en HU y unidades espaciales en milímetros en `ct.json`; un volumen en NIfTI sin estas declaraciones puede producir resultados incorrectos.
- Sesgos no caracterizados: no se declara información sobre composición del dataset de entrenamiento, poblaciones, sesgos demográficos o tipos de anomalías.
- Idiomas no disponibles: no se especifica el idioma de salida; el ejemplo de la model card está en inglés.
- Restricción de licencia: el decodificador RadLLaMA-7b deriva de Llama 2 y está sujeto a Llama 2 Community License y su Acceptable Use Policy; el codificador y el adaptador tienen licencia MIT; la fusion de ambos componentes obliga a respetar ambas condiciones.
- No se dispone de resultados de benchmarks ni de evaluación clínica publicada en la información facilitada; el rendimiento en producción es desconocido.
- El repositorio tiene 0 likes y 132 descargas en la fecha de actualización (31 de diciembre de 2026), lo que indica una adopción limitada.
- Dependencia de MLX y Apple Silicon: no se documenta despliegue en GPUs NVIDIA ni en arquitecturas x86.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MedMLX/merlin-report
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-report/tree/main
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx
- Notas técnicas de la conversión: https://github.com/MedMLX/merlin-mlx/blob/main/docs/technical.md
- Paper de Merlin en Nature: https://doi.org/10.1038/s41586-026-10181-8
- Paper de MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Checkpoint original de Stanford en Hugging Face: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Modelo base decodificador RadLLaMA-7b: https://huggingface.co/StanfordAIMI/RadLLaMA-7b/tree/bf6783d7d4a845159ebb6c2cccca0001cd1336cb
- Dataset AMOS22: https://doi.org/10.5281/zenodo.7262581
- Licencia Llama 2: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/MedMLX/merlin-report/blob/main/USE_POLICY.md
- Licencia MIT del codificador: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE-MIT
