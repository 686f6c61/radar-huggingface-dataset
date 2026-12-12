# munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB

## Resumen

Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB es una cuantización de precisión mixta en formato FITQ v1.0.1 (4,20 bits por peso) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario munekazu. El objetivo no es otro que comprimir un modelo de arquitectura MoE con visión hasta el punto de que dos secuencias concurrentes de 262.144 tokens (con caché KV en fp8) más un decodificador especulativo DFlash2 quepan en una única GPU Ampere de 80 GB, en concreto una CMP 170HX desbloqueada o una A100 80GB PCIe.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades image-text-to-text, y esta variante cuantizada ocupa 120,26 GB en disco pero solo 68,09 GiB en VRAM una vez cargada con TensorFold, dejando 9,1 GiB para caché KV. Incorpora además una tabla n-gram de aproximadamente 48 GiB que permanece en SSD y se accede mediante mmap, lo que reduce los requisitos de RAM del host.

Es relevante porque demuestra que es posible servir contexto largo real (2 × 262K) con visión y decodificación especulativa en hardware de una sola tarjeta, algo que las cuantizaciones de 3,90 bpw no logran sin sacrificar la segunda secuencia. La licencia es qwen-community-1.0, no estándar y con posibles restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (modelo base Qwen3.8-Flash-Next) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla el reparto) |
| Longitud de contexto | 262.144 tokens por secuencia (2 secuencias concurrentes) |
| Tipos de cuantizacion | FITQ v1.0.1 a 4,20 bits por peso (precisión mixta); activaciones `a8`; caché KV en fp8 |
| Idiomas soportados | no disponible (la model card evalúa inglés, japonés, chino, coreano, ruso, alemán y francés, pero no declara la lista oficial) |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | `model.fitq` (formato propietario FITQ, 120.264.918.464 bytes) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base, solo el proceso de cuantización. Se sabe que Qwen3.8-Flash-Next es un modelo MoE con capacidades de visión y pipeline image-text-to-text, y que esta variante aplica FITQ v1.0.1, una técnica de cuantización de precisión mixta que asigna distintos anchos de bits según la sensibilidad de cada capa. El bloque MTP (multi-token prediction) integrado se omite deliberadamente (`--mtp omit`) porque se sustituye por el decodificador especulativo independiente DFlash2, lo que ahorra espacio en disco y tiempo de conversión.

La pieza técnica más destacable es el uso de TensorFold como runtime, que permite cargar el modelo en 68,09 GiB de VRAM e incorporar la tabla n-gram de aproximadamente 48 GiB mediante mmap desde SSD (con la variable `TF_FLASHNEXT_PLE_HOLD=mapped` y el parche 0011). La caché KV en fp8 para dos secuencias de 262.144 tokens consume 8,81 GiB (4,40 GiB por secuencia). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en prosa y razonamiento, con modo de pensamiento (etiquetas think) verificado en las pruebas de humo.
- Generación de código: HumanEval 160/164 y HumanEval+ 154/164 en las pruebas del autor.
- Razonamiento matemático: GSM8K 294/300.
- Visión: pipeline image-text-to-text, con el codificador visual incluido en el footprint de VRAM.
- Tool calling y function calling: verificado en las pruebas de humo.
- Salida estructurada JSON schema: verificada en las pruebas de humo.
- Decodificación especulativa mediante el drafter DFlash2, que acelera la generación.
- Capacidades multilingües: evaluado en inglés, japonés, chino, coreano, ruso, alemán y francés, con una prueba de mezcla de idiomas de 4/41 (cuanto menor, mejor).
- Soporte de contexto largo real: dos secuencias concurrentes de 262.144 tokens.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede mantener dos conversaciones simultáneas de hasta 262.144 tokens cada una, lo que permite arrastrar historiales extensos, documentación de producto y transcripciones sin truncar, gracias a la caché KV en fp8 que ocupa solo 8,81 GiB.
- Análisis de documentos extensos con visión: al ser image-text-to-text, puede procesar PDFs escaneados, informes con gráficos o capturas de pantalla junto con el texto, en una sola GPU de 80 GB.
- Generación de código en producción: con HumanEval 160/164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con una velocidad de decodificación de 262,8 tok/s en código.
- Asistentes de agentes multi-paso: el soporte de function calling y JSON schema verificado permite encadenar llamadas a herramientas en flujos agénticos, con el drafter DFlash2 reduciendo la latencia por token.
- Razonamiento matemático asistido: GSM8K 294/300 lo hace adecuado para tutores automáticos o verificación de cálculos en entornos educativos o financieros.
- Servicio multilingüe: las evaluaciones en siete idiomas y la baja tasa de mezcla (4/41) lo hacen apto para despliegues en atención al cliente o moderación de contenido en mercados con varios idiomas.
- Procesamiento por lotes de contexto largo: dos streams de 262K permiten, por ejemplo, comparar dos versiones de un contrato o dos ramas de código en paralelo en la misma GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (1× CMP 170HX / A100 80GB):

| Metrica | EXL3 (64 GB) | FITQ 3.90 bpw | FITQ 4.20 bpw (este repo) | FITQ 4.50 bpw |
|---|---:|---:|---:|---:|
| VRAM objetivo / streams 262K con KV 8-bit | 64 GB / 1 | 80 GB / 2 | 80 GB / 2 | 80 GB / 1 |
| Prefill 16K (tok/s) | 2.813 | 5.459 | 5.004 | 4.673 |
| Decode — código (tok/s) | 120 | 274 | 262,8 | 258,7 |
| Decode — prosa (tok/s) | 96 | 194 | 176,6 | 178,4 |
| HumanEval / HumanEval+ (/164) | 155 / 150 | 158 / 155 | 160 / 154 | 160 / 156 |
| GSM8K (/300) | 293 | 293 | 294 | 294 |
| Mezcla multilingüe (/41, menor es mejor) | 6 / 41 | 5 / 41 | 4 / 41 | 4 / 41 |

Fidelidad de distribución frente a BF16 exacto (`fitq eval`, 2.048 tok/fila, todas las tokens puntuadas, activaciones `a8`):

| Dataset (filas) | KL 4.20 bpw | Top-1 4.20 bpw | PPL BF16 → 4.20 (Δ%) |
|---|---:|---:|---|
| English WikiText (100) | 0,03557 | 93,11% | 4,534 → 4,549 (+0,32%) |
| Japanese Wiki (145) | 0,03400 | 92,16% | 7,804 → 7,814 (+0,12%) |
| Python Code (99) | 0,01398 | 98,53% | 1,251 → 1,252 (+0,13%) |
| Chinese Wiki (100) | 0,04574 | 90,54% | 9,867 → 9,913 (+0,47%) |
| Korean Wiki (100) | 0,03479 | 92,50% | 5,684 → 5,689 (+0,10%) |
| Russian Wiki (100) | 0,02347 | 94,08% | 4,443 → 4,452 (+0,20%) |
| German Wiki (100) | 0,03473 | 93,99% | 3,155 → 3,160 (+0,17%) |
| French Wiki (100) | 0,02751 | 93,33% | 5,002 → 5,016 (+0,29%) |

## Requisitos de hardware

- VRAM: 68,09 GiB para el modelo en TensorFold (incluye drafter DFlash2 y visión), más 8,81 GiB de caché KV fp8 para 2 × 262.144 tokens, con 1,0 GiB de reserva. Total aproximado: 78 GiB.
- GPU: una única GPU NVIDIA Ampere de 80 GB (`sm_80`). Probado en CMP 170HX desbloqueada (80 GB, 122 SMs, 180 W); A100 80GB PCIe/SXM no probado pero misma arquitectura GA100.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en tarjetas de 48 GB; requiere 80 GB.
- Almacenamiento: ~113 GiB en SSD NVMe recomendado, más ~0,6 GiB para el drafter DFlash2. La tabla n-gram de ~48 GiB permanece en disco y se lee por mmap.
- RAM del host: 16–32 GB suficiente con el parche 0011 (`TF_FLASHNEXT_PLE_HOLD=mapped`); probado con 64 GB.
- Despliegue: Docker + NVIDIA Container Toolkit + TensorFold (runtime específico de este formato). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 5.004 tok/s de prefill a 16K, 262,8 tok/s de decodificación en código y 176,6 tok/s en prosa, con el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | HumanEval (/164) | GSM8K (/300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| FITQ 4.20 bpw (este repo) | no disponible (MoE) | 2 × 262K | 80 GB | 160 | 294 | qwen-community-1.0 | Hugging Face |
| FITQ 4.50 bpw (munekazu) | no disponible (MoE) | 1 × 262K | 80 GB | 160 | 294 | qwen-community-1.0 | Hugging Face |
| FITQ 3.90 bpw (Morrowmake) | no disponible (MoE) | 2 × 262K | 80 GB | 158 | 293 | qwen-community-1.0 | Hugging Face |
| EXL3 64 GB (munekazu) | no disponible (MoE) | 1 × 262K | 64 GB | 155 | 293 | qwen-community-1.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos competidores de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: no es una licencia de código abierto estándar; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo solo se ha probado en una CMP 170HX desbloqueada; el soporte en A100 80GB PCIe/SXM está sin verificar aunque comparta arquitectura `sm_80`.
- Depende de un runtime específico (TensorFold) y de un formato propietario (`model.fitq`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram de ~48 GiB debe residir en SSD y accederse por mmap; un almacenamiento lento degradará el rendimiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- La cuantización a 4,20 bpw introduce una degradación medible frente a BF16 (ΔPPL entre +0,10% y +0,47% según idioma), mayor en chino e inglés.
- La model card no declara la lista oficial de idiomas soportados ni los parámetros totales/activos del modelo base.
- El bloque MTP integrado se omite; sin el drafter DFlash2 el rendimiento de decodificación será inferior.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante 4.50 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB
- Variante 3.90 bpw: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Variante EXL3 64 GB: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-exl3-CMP170HX-64GB
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Runtime TensorFold: https://github.com/ashhart/TensorFold
