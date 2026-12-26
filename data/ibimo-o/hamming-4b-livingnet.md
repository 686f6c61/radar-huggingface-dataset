# iBimo-o/Hamming-4B-LivingNet

## Resumen

Hamming-4B-LivingNet (Constitutional v2) es un modelo multimodal de 4.400 millones de parámetros publicado por el usuario iBimo-o sobre la base de Qwen/Qwen3-VL-4B-Instruct. Se distribuye como un ajuste quirúrgico del transformer original al que se añaden mecanismos de memoria episódica interna, un gate metacognitivo de enrutado y un esquema de aprendizaje continuo sin olvido.

El problema que aborda es la dependencia exclusiva de RAG externo para incorporar conocimiento: el autor integra la memoria episódica mediante cross-attention en las capas 17, 26 y 35 del decodificador, y un cabezal en la capa 35 que decide entre responder directamente, buscar documentación oficial o ejecutar código Python de verificación antes de generar.

Es relevante porque propone una arquitectura híbrida (vision-language con memoria latente y enrutado metacognitivo) sobre un backbone estándar de 36 capas con ViT DeepStack de 24 capas, manteniendo el contexto nativo de 256K y publicando resultados en benchmarks de visión, código, function calling y needle-in-a-haystack. El repositorio tiene 51 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal Qwen3-VL (36 capas decoder + ViT DeepStack de 24 capas, d=2560) con cross-attention episódica añadida en capas [17, 26, 35] y cabezal metabólico en capa 35 |
| Parametros totales | 4.437.815.808 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K (contexto nativo de Qwen3-VL-4B-Instruct, preservado según la model card) |
| Tipos de cuantizacion | no disponible (el release se publica en BF16; no se documentan cuantizaciones GGUF/INT4/INT8) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9.0 GB; incluye `hamming_4b_surgical_final.safetensors`) |

## Arquitectura y entrenamiento

El backbone es Qwen3-VL-4B-Instruct: 36 capas de decodificador con Interleaved-MRoPE, contexto nativo de 256K y un ViT DeepStack de 24 capas con dimensión 2560 para entrada de imagen de alta resolución y OCR. Sobre él se injertan tres componentes: cross-attention residual sobre bancos de memoria latente en las capas 17, 26 y 35 (`HammingMemoryDecoderLayer`, con `o_proj` inicializado a cero para lograr una deriva de logits de 0.000000 en el paso 0); un cabezal `HammingMetacogHead` en la capa 35 que predice `DIRECT_ANSWER`, `SEARCH_OFFICIAL_DOCS` o `RUN_PYTHON_VERIFY` con confianza calibrada; y un sistema de memoria viva dual (`d=2560`, IDF centrado, router denso y delta de KV-cache en streaming, con `strength=50.0`) orientado a retención de hechos en un solo disparo.

El entrenamiento se dividió en fases: cirugía arquitectónica sin pérdida, prealineamiento quirúrgico del cabezal metacognitivo y de las capas [17, 26, 35] sobre nvidia/OpenCodeInstruct, Salesforce/APIGen-MT-5k, rajpurkar/squad y 16 corpus de documentación oficial de Python y Rust; coadaptación conjunta con LoRA (`r=16, alpha=32`) en las 36 capas y un 20 % de bancos de memoria contaminados como distractores; SFT constitucional y de código sobre OpenCodeInstruct, HuggingFaceTB/smol-smoltalk, APIGen-MT-5k y trazas de recuperación de errores; y una fase final de DPO con `toggle-reference DPO` sobre nvidia/HelpSteer3 (`|overall_preference| >= 2`), argilla/distilabel-intel-orca-dpo-pairs y pares anti-alucinación y anti-exceso de rechazo. No se especifica el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`).
- Razonamiento de opción múltiple (MMLU 69,00 % con n=200, ARC-Challenge 66,00 %, HellaSwag 71,00 %).
- Generación de código en Python con verificación por pruebas unitarias (HumanEval completo, n=164, pass@1 de 70,12 %; 90,2 % de sintaxis válida).
- Function calling / tool calling: soporte de JSON válido y selección exacta de herramienta (96,7 % / 95,0 % en un conjunto *held-out* de Hermes, n=60).
- Comprensión de documentos escaneados y OCR (DocVQA ANLS 87,35 % con n=50).
- Comprensión de gráficos y figuras científicas (ChartQA 68,00 % con n=50, AI2D 86,00 % con n=50).
- Recuperación de información en contextos largos (needle-in-a-haystack a 32K: 5/5 a profundidades del 10 % al 90 %).
- Memoria episódica de una sola pasada: 100 % de recuerdo exacto y por paráfrasis en 100 episodios con 80 distractores.
- Enrutado metacognitivo que decide entre responder directo, invocar búsqueda en documentación oficial o ejecutar Python para verificar.
- Aceptación de entradas de vídeo según la arquitectura del backbone Qwen3-VL, aunque sin benchmarks propios de vídeo en la model card.

## Casos de uso

- Agentes de depuración de código: el enrutado `RUN_PYTHON_VERIFY` permite que el modelo ejecute un script antes de devolver una solución, reduciendo alucinaciones en tareas de programación; combinado con el 70 % de pass@1 en HumanEval, resulta adecuado para asistentes de revisión en IDE.
- Atención a usuarios técnicos con documentación oficial: el enrutado `SEARCH_OFFICIAL_DOCS` y las 16 fuentes de documentación oficial de Python y Rust durante el entrenamiento lo orientan a consultar referencias oficiales en lugar de inventar APIs.
- Extracción de datos de documentos empresariales escaneados: el 87,35 % de ANLS en DocVQA con el ViT DeepStack de 24 capas lo hace útil en pipelines de digitalización de facturas, contratos o informes.
- Automatización de análisis de gráficos y figuras científicas: el 68 % en ChartQA y 86 % en AI2D permiten extraer valores y conclusiones de figuras en flujos de revisión de artículos.
- Asistentes conversacionales con memoria persistente a largo plazo: la memoria viva de episodios (100 % de recuerdo exacto en 100 episodios, con deriva de perplejidad de +0,0000 %) permite recordar hechos de sesiones anteriores sin perder calidad en el resto de tareas.
- Procesamiento de expedientes o expedientes legales con contexto largo: con 256K de ventana y needle-in-a-haystack al 100 % a 32K, puede analizar contratos extensos, comparar cláusulas y citar secciones concretas.
- Integración en pipelines de CI/CD para revisión de código: el soporte de function calling y la salida estructurada (96,7 % de JSON válido) permiten conectarlo a herramientas de build o linters para informes automáticos de pull requests.

## Benchmarks y rendimiento

Resultados publicados por el autor en `benchmark_results_4b.json` (el propio autor indica que MMLU, ARC-Challenge, HellaSwag, ChartQA, DocVQA y AI2D son evaluaciones estratificadas o streaming, no barridos completos; HumanEval sí es completo):

| Benchmark | Métrica / protocolo | Hamming-124M v2 | Hamming-4B-LivingNet |
|---|---|---:|---:|
| MMLU (n=200, 0-shot) | A/B/C/D Chat MC | 31,50 % | 69,00 % |
| ARC-Challenge (n=200, 0-shot) | acc_norm | 24,50 % | 66,00 % |
| HellaSwag (n=200, 0-shot) | acc_norm | 30,00 % | 71,00 % |
| HumanEval (n=164, sandbox) | pass@1 con pruebas en vivo | 0,61 % | 70,12 % |
| Function Calling AST (n=60, Hermes held-out) | JSON válido / herramienta exacta | 71,7 % / 63,3 % | 96,7 % / 95,0 % |
| ChartQA (n=50) | exactitud relajada (±5 %) | 18,00 % | 68,00 % |
| DocVQA (n=50) | ANLS oficial | 7,03 % | 87,35 % |
| AI2D (n=50) | 4-way MC logit | 12,00 % | 86,00 % |
| 32K Needle-in-a-Haystack (profundidades 10 %-90 %) | exacto autoregresivo | 0/5 (0,0 %) | 5/5 (100,0 %) |
| LivingNet v3 (100 episodios, 20 core + 80 distractores) | recuerdo exacto / paráfrasis | 100,0 % / 100,0 % | 100,0 % / 100,0 % |
| LivingNet v3 held-out (Cosmopedia PPL) | deriva de olvido | +0,0000 % | +0,0000 % (1,6129 -> 1,6129) |

No se han publicado comparativas del modelo frente a Qwen3-VL-4B-Instruct u otros modelos de 4B en su variante Instruct original en la información disponible.

## Requisitos de hardware

- VRAM estimada: el release se distribuye en BF16 y ocupa 9,0 GB en el repositorio; la inferencia en bf16 debería requerir aproximadamente 10-12 GB de VRAM para los pesos más activaciones moderadas, aunque el autor no publica una estimación oficial.
- GPU recomendadas: A100, H100, L40S o RTX A6000 para uso en producción; también cualquier GPU con al menos 16 GB de VRAM en BF16.
- GPU de consumo: encaja en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en tarjetas de 12 GB (RTX 3060) es probable que requiera cuantización, cuyo soporte no se documenta en el repo.
- Opciones de despliegue: `transformers` con `Qwen3VLForConditionalGeneration` y `device_map="auto"` (ejemplo incluido en la model card); para la memoria viva y el gate metacognitivo completos hay que usar los scripts `modeling_hamming_4b.py` e `inference_demo.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: las entradas de visión se limitaron a 1024 px de lado mayor durante la evaluación; procesar imágenes de más resolución aumentará el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Foco principal |
|---|---|---|---|---|
| Hamming-4B-LivingNet | 4.437.815.808 | 256K | Apache 2.0 | Visión + memoria episódica + enrutado metacognitivo |
| Qwen/Qwen3-VL-4B-Instruct | no disponible en la información | no disponible en la información | Apache 2.0 | Visión-lenguaje multimodal generalista (modelo base) |
| Alternativas de 4B vision-language | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la ficha (`language: en`); no se garantiza uso multilingüe, ni siquiera en castellano, pese a que el backbone Qwen3-VL tenga cobertura multilingüe.
- Los benchmarks de MMLU, ARC-Challenge, HellaSwag, ChartQA, DocVQA y AI2D se ejecutaron sobre subconjuntos de n=200 y n=50; los márgenes de error pueden ser apreciables y no equivalen a resultados de benchmark completo.
- La memoria viva y el gate metacognitivo dependen de scripts propios (`modeling_hamming_4b.py`, `inference_demo.py`); el uso vía `transformers` estándar puede no activar estas capacidades.
- Los resultados de LivingNet v3 se midieron con el esquema experimental del propio autor; la generalización a flujos de producción no está validada externamente.
- Riesgo de alucinación: aunque se entrenó con pares anti-alucinación y el gate propone verificar código, no hay garantía cuantificada de tasa de alucinación en dominios no cubiertos por el entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones especiales, heredada de Qwen3-VL-4B-Instruct, pero conviene revisar los términos de la licencia del modelo base.
- No se publican estimaciones oficiales de VRAM, latencia ni rendimiento en producción, por lo que cualquier despliegue requerirá una validación empírica previa.
- La actividad del repositorio es muy baja (51 descargas, 1 like, sin actualizaciones más allá del 23 de diciembre de 2026), lo que indica un proyecto experimental sin respaldo comunitario amplio.

## Enlaces

- Hugging Face: https://huggingface.co/iBimo-o/Hamming-4B-LivingNet
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- nvidia/OpenCodeInstruct: no disponible (no se aporta URL exacta en la información)
- Salesforce/APIGen-MT-5k: no disponible (no se aporta URL exacta en la información)
- HuggingFaceTB/smol-smoltalk: no disponible (no se aporta URL exacta en la información)
- nvidia/HelpSteer3: no disponible (no se aporta URL exacta en la información)
- argilla/distilabel-intel-orca-dpo-pairs: no disponible (no se aporta URL exacta en la información)
- rajupurkar/squad: no disponible (no se aporta URL exacta en la información)
- Artículos, blogs, demos o papers adicionales: no disponibles en la información proporcionada.
