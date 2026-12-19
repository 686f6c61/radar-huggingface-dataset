# Astera-Labs/astera-pii-redactor-eu-pro

## Resumen

Astera PII Redactor EU Pro es un modelo de clasificación de tokens (token-classification) desarrollado por Astera-Labs, construido sobre el encoder multilingüe jhu-clsp/mmBERT-base y afinado para detectar y pseudonimizar datos personales (PII) y secretos en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés. Con 85,98 millones de parámetros según los metadatos del Hub (85,4 M declarados en la model card) y un peso ONNX INT8 de 82,0 MB, está diseñado para ejecutarse localmente en CPU sin dependencias de API externas.

El modelo aborda un problema muy concreto en entornos regulados: la redacción previa de información sensible antes de que los textos entren en pipelines de procesamiento (logs, correos, tickets, documentos financieros o sanitarios). Su propuesta diferencial es una huella mínima (82 MB en INT8) combinada con cobertura multilingüe de 29 entidades PII, validadores deterministas de checksum (IBAN, Luhn) y una tasa declarada de falsos positivos del 0 % sobre código Python real, lo que lo hace apto para gateways de alto rendimiento y despliegues en el borde.

La relevancia actual radica en la presión regulatoria europea (RGPD, directrices del EDPB sobre pseudonimización) y en la necesidad de alternativas Apache-2.0 a modelos de redacción PII con licencias restrictivas como CC-BY-NC-ND.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 85.983.035 (metadatos Hub); 85,4 M declarados en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en fp32/fp16 segun repo |
| Idiomas soportados | en, de, fr, es, it, nl (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo ModernBERT (familia de encoders bidireccionales con atención optimizada para secuencias largas) inicializado desde jhu-clsp/mmBERT-base, un modelo multilingüe preentrenado sobre 6 idiomas europeos. Sobre esa base se realiza un ajuste fino para etiquetado de secuencias (NER de PII y secretos) con 29 entidades canónicas. El pipeline declarado es `token-classification` con `aggregation_strategy="simple"` en `transformers`, y se ofrece además una ruta de inferencia sin PyTorch mediante ONNX Runtime en CPU.

Los datos de entrenamiento combinan varios conjuntos sintéticos y públicos: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (este último usado como negativos de código para reducir falsos positivos). La model card declara que ningún registro de ai4privacy/pii-masking-300k se usó en entrenamiento, de modo que la evaluación sobre ese conjunto es estrictamente zero-shot. No se especifican el número exacto de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicables en un encoder de clasificación). El coste declarado de emisiones es de 42 kg CO2eq, estimado a partir de 1 GPU NVIDIA L4/A100 en la nube de EE. UU.

Como innovaciones destacables, la model card menciona validadores deterministas de checksum (IBAN, Luhn) y de secretos combinados con la detección neuronal, así como una "clean L4 exit" que reduce la latencia a ~8 ms cuando no hay entidades que redactar. También se ofrece pseudonimización reversible con mapa de restauración.

## Capacidades

- Detección de PII en 29 entidades canónicas (nombres, direcciones, correos, teléfonos, IBAN, tarjetas, identificadores fiscales, etc.) en 6 idiomas europeos.
- Detección de secretos (claves, tokens) en texto y código.
- Pseudonimización reversible: sustitución por marcadores tipados (`<PERSON_1>`, `<BANK_ACCOUNT_1>`, `<EMAIL_1>`) con mapa de restauración.
- Validación determinista de checksums (IBAN, Luhn) para reducir falsos positivos.
- Inferencia en CPU con `transformers` o con ONNX Runtime sin PyTorch (`solstrel-pii`).
- Soporte multilingüe nativo (en, de, fr, es, it, nl).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- Sin capacidades de visión ni audio.

## Casos de uso

- Redacción previa de logs y trazas: el modelo se interpone como filtro en el pipeline de logging para enmascarar correos, IBAN y nombres antes de enviar los registros a un SIEM o a un almacén centralizado; su latencia de ~19 ms en CPU y 82 MB en INT8 permiten procesar flujos continuos sin GPU.
- Cumplimiento RGPD en atención al cliente: los tickets y correos entrantes se pseudonimizan antes de pasar a un LLM o a un sistema de ticketing, de modo que el proveedor externo nunca ve datos personales en claro; el mapa de restauración se guarda bajo los mismos controles de acceso que los datos originales.
- Despliegue en el borde o gateways de alto rendimiento: la variante Pro cabe en 82 MB y la familia incluye versiones Nano (10,5 MB) y Small (34,4 MB) con latencias de 3,5 ms y 10,4 ms, adecuadas para gateways de API o entornos CI/CD.
- Procesamiento de documentos financieros y sanitarios: la combinación de NER neuronal con validadores de IBAN y Luhn reduce falsos positivos en extractos bancarios, facturas y registros clínicos, donde la precisión de los checksums aporta una capa adicional de verificación.
- Enmascaramiento de código en repositorios: la tasa declarada de 0 % de falsos positivos sobre 250 funciones Python del split de test de MBPP permite aplicar el modelo a código fuente sin destruir identificadores legítimos, útil para compartir fragmentos de código con secretos embebidos.
- Anonimización previa a análisis o entrenamiento: los textos pseudonimizados se pueden usar para construir datasets de análisis o fine-tuning sin exponer PII, manteniendo la trazabilidad mediante el mapa de restauración cuando sea legalmente necesario.
- Auditoría de cumplimiento HIPAA/PCI-DSS: el modelo puede etiquetar y clasificar entidades sensibles en corpus de auditoría para verificar que los procesos internos cumplen con los requisitos de redacción antes de compartir información con terceros.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente).

| Benchmark | astera-pii-redactor-eu-pro | iiiorg/piiranha-v1 (referencia del autor) |
|---|---|---|
| Zero-shot PII Recall (`ai4privacy/pii-masking-300k`, val, 29 entidades) | 78,07 % | no disponible |
| Zero-shot PII F2 (`ai4privacy/pii-masking-300k`, val) | 77,33 % | 64,7 % |
| Zero-shot Typed Span F1 (`ai4privacy/pii-masking-300k`, val) | 65,87 % | no disponible |
| FPR en código Python real (`mbpp` test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y de secretos | 37/37 (0/6 FP en decoys) | 25/37 (1/6 FP en decoys) |
| Recall PII en 6 idiomas (held-out) | 97,1 % (95,1 % en nivel crítico) | no disponible |
| Recall ciego nivel crítico UE (6 idiomas) | 99,4 % | no disponible |
| FPR en documentos con negativos difíciles (579 docs) | 0,17 % | no disponible |

No se han publicado resultados de benchmarks adicionales fuera de los declarados por el autor en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo INT8 ocupa ~82 MB de memoria en disco y una fracción similar en RAM durante la inferencia.
- GPU recomendadas: no es necesario; el modelo está optimizado para CPU. En caso de usar GPU, cualquier tarjeta con suficiente memoria para el encoder (por ejemplo, L4, A100) es sobrada, y el autor reporta ~8 ms en "clean L4 exit" y ~19 ms en CPU para L=64.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en CPU de portátil o servidor.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime sin PyTorch mediante el paquete `solstrel-pii`, y presumiblemente vLLM/TGI no aplican por ser un encoder de clasificación; llama.cpp/Ollama no están indicados en la información disponible.
- Latencia y throughput: ~19 ms en CPU para L=64 en la variante Pro; ~8 ms en L4 cuando no hay entidades que redactar. La familia incluye Small (10,4 ms) y Nano (3,5 ms) para mayor throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PII (F2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 85,98 M (85,4 M declarados) | no disponible | 77,33 % (zero-shot, 29 entidades) | Apache-2.0 | Hugging Face, ONNX INT8 |
| iiiorg/piiranha-v1 | no disponible en la información (tamaño de repo 1.120 MB) | no disponible | 64,7 % (referencia del autor) | CC-BY-NC-ND | Hugging Face |
| Variantes astera-pii-redactor-eu-small | 35,6 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Variantes astera-pii-redactor-eu-nano | 10,8 M | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa detallada con otros modelos de redacción PII (por ejemplo, modelos basados en Presidio o detectores NER genéricos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pseudonimización no equivale a anonimización: según las directrices del EDPB 01/2025 citadas por el autor, cuando se usa el mapa de restauración el texto resultante sigue siendo dato personal bajo el RGPD. El mapa debe tratarse con los mismos controles de acceso y retención que los datos originales.
- El modelo es una capa más en una estrategia de defensa en profundidad: el autor recomienda combinarlo con validadores deterministas de checksum (SEPA, Luhn) y no confiar únicamente en la detección neuronal.
- Riesgo de alucinación/falsos negativos: al ser un clasificador de tokens, puede omitir entidades poco representadas en los datos de entrenamiento o con formatos locales no cubiertos; no se han publicado métricas por entidad individual.
- Cobertura lingüística limitada a 6 idiomas europeos (en, de, fr, es, it, nl); otros idiomas no están soportados.
- Longitud de contexto no especificada en la información disponible; los textos muy largos pueden requerir troceado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte de que el cumplimiento normativo (RGPD, HIPAA, PCI-DSS) es responsabilidad del integrador.
- Los benchmarks declarados no están verificados de forma independiente (`verified: false` en el model-index).
- No es un modelo generativo: no puede reescribir ni resumir texto, solo etiquetar y sustituir spans.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Repositorio GitHub (citado en la model card): https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactivo (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Conjunto de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Conjunto de negativos de código: https://huggingface.co/datasets/google-research-datasets/mbpp
- Conjunto Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Conjunto Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Conjunto Gretel finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Conjunto de secretos sintéticos: https://huggingface.co/datasets/nekomimi-llc/egemma-pii-secrets-synthetic
