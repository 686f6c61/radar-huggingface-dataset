# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 es una versión compactada y cuantizada del modelo Qwen3.6-35B-A3B de Alibaba, publicada por el desarrollador independiente mr-andrey-isachenko bajo el paraguas del proyecto tenet-lab. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 35.950 millones de parámetros totales y unos 3.000 millones activos por token; esta variante reduce el total a 16.920 millones mediante poda de expertos enrutados (de 256 a 112 en las 40 capas del backbone) y destilación forward-KL desde el modelo profesor.

El resultado es un MoE con aproximadamente 3.000 millones de parámetros activos por token que se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, con cuantizaciones calibradas mediante una importance matrix multidisciplinar (prosa, matemáticas, código Python y diffs unificados). El autor declara una retención del 96,5 % de la precisión del modelo original en tareas de código y matemáticas con la cuantización Q4_K_M, que ocupa 9,74 GiB en disco.

La relevancia actual del modelo radica en su orientación a hardware de consumo: cabe en GPUs de 12 a 16 GB y en Macs con Apple Silicon de 16 GB sin offload por PCIe, mantiene el proyector de visión multimodal y soporta decodificación especulativa mediante el módulo NextN MTP. Está etiquetado para casos de uso de coding, AppSec/DevSecOps y despliegue en entornos aislados (air-gapped), con una calibración explícita para reducir rechazos falsos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con NextN MTP; modelo base Qwen3.6-35B-A3B |
| Parámetros totales | 16.920.781.952 (16,92 B) |
| Parámetros activos | Aproximadamente 3 B por token (variante A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | CKA-Q4_K_M (9,74 GiB), CKA-IQ3_M (7,23 GiB); proyector de visión en F16 |
| Idiomas soportados | Inglés, chino y ruso (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-model-f16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con 40 capas de backbone y 256 expertos enrutados por capa, más un módulo NextN MTP (multi-token prediction) en el bloque 40 que actúa como drafter para decodificación especulativa. La compactación aplica REAP (activation-calibrated expert pruning) guiado por un perfil empírico de activaciones de 41 bloques, reduciendo los expertos enrutados de 256 a 112 en todas las capas del backbone. Posteriormente se aplica destilación forward-KL desde el profesor original con top-64, y finalmente una cuantización CKA-GGUF calibrada con una importance matrix multidisciplinar (`imatrix.dat`, 172 MB) que combina prosa, matemáticas, código Python y diffs unificados.

Los routers de expertos (`ffn_gate_inp`) se mantienen en F32 y las proyecciones del experto compartido (`ffn_{gate,up,down}_shexp.weight`) se fijan en Q8_0 para preservar la calidad. El repositorio incluye artefactos de reproducibilidad: `reap_activation_profile.json` (perfil de activaciones de 41 bloques) y `compact_report.json` (índices por capa, puntuaciones REAP y barrido de Pareto). El ajuste fino "Terse-Unslop" busca respuestas concisas y una calibración de rechazos falsos orientada a reducir sobre-rechazos en dominios técnicos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas tipo GSM8K.
- Generación de código (HumanEval) y tareas de AppSec/DevSecOps.
- Visión multimodal mediante el proyector `mmproj-model-f16.gguf` (pipeline image-text-to-text).
- Decodificación especulativa con el drafter NextN MTP integrado.
- Modo "terse" orientado a respuestas concisas y baja verbosidad.
- Calibración de rechazos falsos (low-overrefusal / false-refusal calibration).
- Compatible con endpoints y con las pilas llama.cpp, Ollama y LM Studio.
- Etiquetas think del modelo base (según la model card del proyecto).

## Casos de uso

- Asistencia de código en estación de trabajo local: con 9,74 GiB en Q4_K_M cabe en una GPU de 12-16 GB y permite autocompletado y refactorización sin enviar código a la nube, relevante para entornos con requisitos de confidencialidad.
- Revisión de seguridad de aplicaciones (AppSec): el ajuste Terse-Unslop y las etiquetas de DevSecOps lo orientan a análisis de diffs, revisión de parches y triaje de hallazgos en pipelines CI/CD.
- Despliegue air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, puede operar en redes aisladas sin dependencias externas, escenario habitual en defensa o banca.
- Asistente multimodal en portátil: con el proyector de visión F16 (858 MiB) puede procesar capturas de pantalla, diagramas o documentos escaneados en un Mac de 16 GB.
- Atención al cliente técnica: la ventana de contexto no está documentada, pero el formato conversacional y el ajuste contra rechazos falsos lo hacen adecuado para diálogos multi-turno en soporte de producto.
- Generación de pruebas y documentación: con retención declarada del 96,5 % en código, puede generar tests unitarios y docstrings en pipelines de integración.
- Prototipado en GPUs de consumo: útil para investigadores que necesitan un MoE de ~3 B activos en una RTX 4090 o similar sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor | Cuantización |
|---|---|---|---|
| GSM8K | Accuracy (0-shot) | 91,67 | CKA-Q4_K_M |
| HumanEval | Pass@1 | 91,67 | CKA-Q4_K_M |

El autor declara una retención del 96,5 % de la precisión del modelo base Qwen3.6-35B-A3B en código y matemáticas con Q4_K_M, y del 93,9 % con IQ3_M. No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, MATH, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,74 GiB para CKA-Q4_K_M y 7,23 GiB para CKA-IQ3_M; añadir 858 MiB si se usa el proyector de visión.
- GPUs recomendadas: 12-16 GB para Q4_K_M (RTX 4070 Ti Super, RTX 4080, RTX 4090, A4000/A5000); 10-12 GB para IQ3_M.
- Apple Silicon: Macs de 16 GB pueden ejecutar Q4_K_M sin offload.
- Cabe en GPU de consumo: sí, en la gama RTX 40 y en Macs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el autor publica un notebook de Colab para T4 y un paquete PyPI (`tenet-lab`) con utilidades `tenet fit`, `tenet inspect` y `tenet compact`.
- Latencia y throughput: no disponibles de forma numérica; el soporte de decodificación especulativa NextN MTP debería reducir la latencia de generación respecto a un MoE sin drafter, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B (este) | 16,92 B | ~3 B | No disponible | Apache 2.0 | GGUF |
| Qwen3.6-35B-A3B (base) | 35,95 B | ~3 B | No disponible | Apache 2.0 | Safetensors, GGUF |
| Tenet-Qwen4-16B-A3B v4 | No disponible | ~3 B | No disponible | Apache 2.0 | GGUF (10,1 GiB) |
| Tenet-Gemma-4-14B-A4B v4 | No disponible | ~4 B | No disponible | Apache 2.0 | GGUF (9,7 GiB) |

La comparativa se limita a los modelos de la propia familia Tenet v4 y al modelo base, ya que no se han proporcionado datos de benchmarks de alternativas externas en la información disponible.

## Limitaciones y advertencias

- Los benchmarks publicados (GSM8K y HumanEval) están marcados como no verificados y proceden del propio autor; conviene tratarlos con cautela.
- La poda de expertos y la destilación pueden degradar capacidades no evaluadas (razonamiento largo, matemáticas avanzadas, tareas multilingües distintas del inglés, chino y ruso).
- El idioma castellano no figura entre los idiomas declarados; el rendimiento en español no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con ventanas largas.
- El ajuste "Terse-Unslop" y la calibración contra rechazos falsos pueden aumentar la probabilidad de respuestas inseguras o de alucinación en dominios sensibles; requiere validación adicional en producción.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.6-35B-A3B impone sus propios términos; conviene revisar la licencia del modelo original antes de uso comercial.
- El repositorio incluye enlaces promocionales y de venta (Pro Pack, créditos GPU); no deben interpretarse como parte técnica del modelo.
- El tamaño del repositorio (35,5 GB) incluye múltiples cuantizaciones y artefactos; la descarga completa no es necesaria para un solo despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Variante Qwen4-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
