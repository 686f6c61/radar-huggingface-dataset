# Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-faf es una release cuantizada de producción del modelo bottlecapai/ThinkingCap-Qwen3.8-Flash-Next, un modelo MoE multimodal (image-text-to-text) de 125.000 millones de parámetros totales y aproximadamente 6.000 millones activos. Lo publica el usuario Cheblan en Hugging Face y está empaquetado en el formato binario `.faf` propio del motor de inferencia faf, orientado específicamente a memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533).

El modelo base combina 48 capas híbridas (36 GDN y 12 QSA) con 512 expertos enrutados con top-10 más un experto compartido, y añade una capa MTP (`mtp.layers.0`) para decodificación especulativa. Esta release aplica GPTQ con ActOrder en precisión FP64 sobre una ventana de contexto de 1.048.576 tokens (256 × 4.096) a todos los tensores por debajo de q8, sin degradaciones a Static RTN, con el objetivo de maximizar la fidelidad respecto al checkpoint BF16 de referencia.

Su relevancia ahora es doble: por un lado, demuestra un pipeline de cuantización reproducible y auditable (con corpus de calibración de licencias permisivas y evaluación KLD frente a su propio BF16); por otro, expone un empaquetado de 123,1 GB que cabe íntegro en una máquina de memoria unificada, algo inusual para un modelo de esta escala fuera de clusters de GPU. Incluye además una proyección de dirección de rechazo integrada en el servidor para desactivar censura en tiempo de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer: 48 capas híbridas (36 GDN + 12 QSA), 512 expertos enrutados con top-10 + 1 experto compartido, capa MTP (`mtp.layers.0`) |
| Parámetros totales | 125B (125.000 millones) |
| Parámetros activos | ~6B |
| Longitud de contexto | 1.048.576 tokens (256 × 4.096) en el esquema de cuantización y calibración; el modelo base no declara máximo explícito en la información disponible |
| Tipos de cuantización | GPTQ ActOrder FP64 con grupos variables: `q4g128` (expertos y GDN in), `q6g64` (shared experts, GDN out, attn_qkv, ple_kv, mtp_fc como q4g64), `q8g64` (attn_o, hc_down, hc_up, lm_head), `bf16` (embeddings); 0 tensores < q8 en Static RTN |
| Idiomas soportados | No disponible (el corpus de calibración incluye 80,5% inglés/código, 8,6% multilingüe, 7,8% ruso y 3,1% chino mandarín, pero no se declara la lista oficial de idiomas) |
| Licencia | qwen-community-license-1.0 (`license: other`) |
| Formato de pesos | `.faf` (`faf v6`, `weights.faf`, 65,55 GiB / 70.388.527.104 bytes), safetensors citado en tags, engine `faf` |
| Fingerprints | `prebuilt_fingerprint: b4836181ed96bacf`, `source_fingerprint: d1121c2771a0beb1` |
| Hardware objetivo | AMD Strix Halo (`gfx1151`, RDNA 3.5), Ryzen AI Max+ 395, 128 GB de memoria unificada |
| Tamaño del repositorio | 123,1 GB |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos híbrida con dos tipos de capa: 36 capas GDN (atención lineal/recurrente de tipo gated delta network) y 12 capas QSA (atención cuadrática estándar), repartidas en 48 capas troncales. El enrutador selecciona top-10 expertos sobre un total de 512 expertos enrutados y suma un experto compartido siempre activo, lo que explica la ratio de ~6B parámetros activos sobre 125B totales. Una capa MTP (`mtp.layers.0`) se incluye para decodificación especulativa multi-token.

Esta release no vuelve a entrenar el modelo: es una cuantización GPTQ aplicada sobre bottlecapai/ThinkingCap-Qwen3.8-Flash-Next. La cuantización usa ActOrder (ordenación basada en diagonal de Hessian) con calibración en FP64 sobre 1.048.576 tokens (256 secuencias de 4.096), con `static_groups=True`, amortiguación `damp=0.05` y `Shrink512 tau=384`. El corpus de calibración (`tools/calib/calib_1m_v31.jsonl`) tiene 2.827 registros UTF-8 (9,77 MB) con licencias AGPL-3.0-compatibles (Apache-2.0, CC-BY-4.0, ODC-By-1.0, MIT); una suite held-out de 113 registros no presenta solapamiento de 50 caracteres con el calibrador. La distribución de dominios es 80,5% inglés y código (incluyendo 44 chunks de agentic multiturn tools, 42 de code instruct, 34 de math STEM con modo thinking), 8,6% multilingüe, 7,8% ruso y 3,1% chino.

Como innovación operativa, el binario `faf-server` incorpora una proyección de dirección de rechazo (`uncensor = on`) para eliminar la dirección de rechazo en tiempo de inferencia sin ficheros sidecar externos.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado acepta entrada de imagen y texto.
- Modo de razonamiento explícito con etiquetas think, según la model card del autor (que menciona "efficient-thinking" y "token-efficient").
- Tool calling y function calling: los tags y el corpus de calibración (`agentic_multiturn_tools`) indican soporte de llamada a herramientas y conversaciones agénticas multi-turno.
- Capacidad de agente multi-paso, con contexto largo real de hasta 1M tokens según el esquema de cuantización.
- Generación de código y matemáticas STEM, reforzados por la composición del corpus de calibración.
- Decodificación especulativa mediante capa MTP para acelerar la generación.
- Funcionalidad de "uncensoring" integrada en servidor (`faf-server`) mediante proyección de dirección de rechazo.
- Multilingüe parcial: el corpus de calibración cubre inglés, ruso, chino y otros idiomas, aunque no hay lista oficial de idiomas soportados.

## Casos de uso

- Atención al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos de conversación, tickets y documentos de referencia sin truncado agresivo, y el soporte de tool calling permite consultar sistemas de CRM o bases de conocimiento.
- Agentes autónomos de automatización de tareas: la combinación de tool calling, razonamiento con etiquetas think y decodificación especulativa vía MTP hace viable ejecutar cadenas de acciones multi-paso con latencia controlada en hardware de memoria unificada.
- Asistente de programación y revisión de código: el entrenamiento y calibración incluyen 42 chunks de code instruct y 16 de raw structured; el modelo puede integrarse en pipelines de CI/CD para generar parches, explicar diffs o sugerir tests.
- Análisis de documentos técnicos y matemáticos: el corpus incluye 34 chunks de math STEM con razonamiento explícito, útil para resolución de problemas cuantitativos y verificación de derivaciones.
- Procesamiento de imágenes con descripción y extracción: al ser image-text-to-text, puede usarse para descripción de capturas, transcripción de diagramas a texto estructurado y preguntas sobre contenido visual en un flujo conversacional.
- Evaluación local en máquina de desarrollador con GPU integrada: al chatbot ejecutarse sobre AMD Strix Halo con 128 GB de memoria unificada, es apto como entorno de pruebas offline sin depender de servicios en la nube, útil para prototipado de agentes con datos sensibles.
- Investigación sobre cuantización y eficiencia: el pipeline reproducible (`tools/quantize_qwen_gptq.py`, `tools/convert_qwen4exp.cpp`, corpus calib_1m_v31) sirve como referencia para estudiar el impacto de GPTQ ActOrder en modelos MoE grandes, comparando KLD frente al BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay una evaluación de fidelidad de cuantización frente al BF16 de referencia de este mismo checkpoint, con métricas de divergencia:

| Suite | Brazo | KLD medio | p50 | p95 | Top-1 | ΔPPL | PPL BF16 |
|---|---|---|---|---|---|---|---|
| WT2-4K (4.095) | old | 0,14177 | 0,00190 | 0,85662 | 93,14% | +0,0925 | 1,4262 |
| WT2-4K (4.095) | v3.1 | 0,13075 | 0,00159 | 0,75275 | 92,89% | +0,1020 | 1,4262 |
| OOD-v3-4K (4.095) | old | 0,11383 | 0,01172 | 0,46752 | 91,50% | +0,4271 | 5,0439 |
| OOD-v3-4K (4.095) | v3.1 | 0,11282 | 0,00968 | 0,47803 | 92,23% | -0,3374 | 5,0439 |
| S4K (297) | old | 0,08773 | 0,03976 | 0,36441 | 85,52% | +0,0954 | 6,7035 |
| S4K (297) | v3.1 | 0,11618 | 0,03042 | 0,34638 | 86,20% | +0,1415 | 6,7035 |
| WT2-32K tail (4.095) | old | 0,11306 | 0,04669 | 0,43923 | 86,11% | +0,2233 | 4,4187 |
| WT2-32K tail (4.095) | v3.1 | 0,10060 | 0,03862 | 0,37902 | 87,42% | +0,1745 | 4,4187 |

Notas del autor: en S4K (n=297) un único token atípico (max=9,8640) añade +0,0332 al KLD medio. También se publica un análisis de deriva de logits centrada por fila para tokens especiales (etiquetas think, tool_call, terminadores) en WT2-4K y OOD-v3-4K, donde v3.1 reduce la deriva absoluta en las etiquetas think comparada con la versión old.

## Requisitos de hardware

- VRAM estimada: el paquete `weights.faf` ocupa 65,55 GiB (70.388.527.104 bytes); en GPU discreta haría falta al menos esa memoria más el overhead de KV cache y activaciones. El repo completo ocupa 123,1 GB en disco.
- GPU recomendadas: objetivo declarado AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada LPDDR5X-8533 (Strix Halo, `gfx1151`, RDNA 3.5). No se documentan GPUs NVIDIA recomendadas.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere al menos ~80 GB efectivos, por lo que la única ruta práctica sin cuantizar más es memoria unificada o GPUs de 80-96 GB.
- Opciones de despliegue: motor `faf` (`faf-server`) con el paquete `.faf`. Al ser un formato propietario del motor faf, no hay ruta documentada a vLLM, llama.cpp, Ollama o TGI sin reconvertir.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf | 125B / ~6B | 1.048.576 tokens (esquema de cuantización) | qwen-community-license-1.0 | Repo .faf en HF, 204 descargas, motor faf |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next (BF16 base) | 125B / ~6B | No disponible | No disponible en la información | Disponible en HF como modelo base |
| Alternativas comparables de 100B+ MoE | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estándar para establecer comparativa de rendimiento frente a otros modelos de la misma categoría; la única comparativa cuantitativa documentada es la del brazo cuantizado v3.1 frente al BF16 del propio checkpoint.

## Limitaciones y advertencias

- Licencia: qwen-community-license-1.0 (`license: other`). No es una licencia OSI estándar; revisar sus términos antes de cualquier uso comercial o redistribución derivada.
- Alucinación: no hay evaluación de tasas de alucinación ni benchmarks de verdad factual; los datos publicados se limitan a fidelidad de cuantización frente al BF16.
- Sesgos: no se documentan evaluaciones de sesgos, toxicidad ni robustez adversaria. El autor incluye una función de "uncensor" que elimina la dirección de rechazo, lo cual incrementa el riesgo de que el modelo genere contenido inseguro o inapropiado sin filtros.
- Idioma: no hay lista oficial de idiomas soportados; el corpus de calibración está dominado por inglés y código (80,5%), con menor representación de ruso (7,8%) y chino (3,1%). El rendimiento fuera de inglés no está verificado.
- Portabilidad: el formato `.faf` y el motor `faf-server` son específicos del proyecto del autor; no hay conversión documentada a GGUF o safetensors estándar, lo que limita el despliegue en otros ecosistemas.
- Hardware: el diseño asume memoria unificada AMD Strix Halo; en otras plataformas no hay soporte documentado.
- Producción: las métricas de KLD con colas p95 elevadas (hasta 0,86 en WT2-4K) indican que algunos tokens divergen notablemente del BF16, lo que puede afectar a tareas sensibles a formato o tokens especiales.
- Precisión especial: la cuantización usa `q4g128` en expertos y GDN in; aunque el autor reporta 0 tensores en Static RTN por debajo de q8, parte del modelo está en 4 bits, lo que introduce pérdida no nula.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf)
- [Modelo base bottlecapai/ThinkingCap-Qwen3.8-Flash-Next](https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next)
- [Colección de cuantizaciones faf](https://huggingface.co/collections/Cheblan/faf-quantizations)
- [Motor faf en GitHub](https://github.com/Cheblan/faf)
