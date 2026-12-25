# Dedofox/stellarancia-traduzione

## Resumen

Stellarancia-traduzione es un paquete publicado por Dedofox (firmado como Stellarancia Studio) que reúne versiones ONNX cuantizadas a 8 bits de dos modelos de traducción automática neural de la familia OPUS-MT "tc-big" del grupo Language Technology Research Group de la Universidad de Helsinki: `opus-mt-tc-big-en-it` (inglés a italiano) y `opus-mt-tc-big-it-en` (italiano a inglés). El objetivo es executar traducción bidireccional italiana-inglesa completamente en el navegador, sin conexión a servidores, mediante la librería transformers.js.

La relevancia de esta versión 2 es que ambos modelos han sido reentrenados (fine-tuning) sobre unas 212.000 pares de frases procedentes de memorias de traducción institucionales (DGT-TM y Europarl v8) y de un pequeño conjunto de documentos cotidianos, lo que mejora de forma medible la calidad en formularios, contratos y cartas frente a los modelos originales. El repositorio ocupa 3,3 GB e incluye también conversiones para CTranslate2 en float16 bajo la carpeta `ct2/`.

La arquitectura subyacente es transformer encoder-decoder de tipo Marian, con pesos exportados a ONNX mediante Optimum y decodificador con caché de past keys fusionado en un único fichero cuantizado. La licencia es CC-BY-4.0, la misma que los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinámica (QUInt8) en ONNX; float16 en CTranslate2 |
| Idiomas soportados | italiano (`it`) e ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`decoder_model_merged_quantized.onnx`) y CTranslate2 (float16) |

## Arquitectura y entrenamiento

Los modelos base pertenecen a la familia OPUS-MT "tc-big" de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder). El repositorio exporta encoder y decoder con caché de past mediante Hugging Face Optimum, fusiona los decodificadores en `decoder_model_merged_quantized.onnx` y aplica cuantización dinámica de 8 bits (QUInt8) con ONNX Runtime. El tokenizador (`tokenizer.json`) se construye a partir del `vocab.json` y del `source.spm` originales.

La versión 2 del 23 de diciembre de 2026 aplica fine-tuning en ambas direcciones durante 4.000 pasos, con batch de 32 y learning rate de 2e-5, sobre aproximadamente 212.000 pares de frases: la memoria de traducción DGT-TM de la Dirección General de Traducción de la Comisión Europea, Europarl v8 y un pequeño conjunto de frases elaboradas para este proyecto (formularios, contratos de alquiler, avisos de privacidad, facturas y cartas). La versión 1, que contenía únicamente los modelos originales convertidos sin reentrenar, se conserva en revisiones específicas del repositorio. La model card no detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción automática neural bidireccional italiano-inglés (en→it e it→en) en modo offline.
- Ejecución en navegador mediante transformers.js con pesos ONNX cuantizados a 8 bits.
- Inferencia en servidor o escritorio mediante la carpeta `ct2/` con CTranslate2 (float16), indicada para entornos de mayor rendimiento.
- Buen comportamiento en documentos cotidianos: formularios, contratos de alquiler, avisos de privacidad, facturas y cartas.
- Traducción de texto institucional y parlamentario (dominios DGT-TM y Europarl).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en navegador de formularios y documentos administrativos: el modelo se ejecuta con transformers.js sin enviar datos a un servidor, lo que permite traducir formularios italianos (contratos, avisos de privacidad) en local; está específicamente ajustado sobre ese dominio con 1.630 frases de validación.
- Traducción de correos y cartas en herramientas web: integrado en un editor o gestor de correo que use transformers.js para convertir correspondencia italiana en inglesa o viceversa mientras el usuario escribe.
- Extensión de navegador para traducción de páginas: la cuantización de 8 bits reduce el tamaño de los pesos y facilita la carga en memoria del navegador para traducir contenido en tiempo real sin depender de la red.
- Traducción en lote en el servidor con CTranslate2: la carpeta `ct2/` en float16 puede cargarse en un backend con CTranslate2 para procesar lotes de documentos (facturas, contratos) a mayor throughput que la versión ONNX, aunque la documentación no ofrece cifras de rendimiento.
- Evaluación comparativa de traducción italiana-inglesa: las tablas de BLEU de la model card (por ejemplo, 70,5 en it→en y 71,7 en en→it en el conjunto de formularios y contratos tras el fine-tuning) sirven como referencia objetiva para investigaciones o benchmarks reproductibles sobre dominios institucionales.
- Prototipado educativo y de investigación: con licencia CC-BY-4.0, los ficheros pueden usarse en cursos o proyectos académicos sobre NMT y despliegue ONNX, sin necesidad de infraestructura de servidor.
- Traducción de textos parlamentarios o legales: dado el entrenamiento sobre Europarl y DGT-TM, el modelo es adecuado para traducir pasajes de texto institucional, siempre con revisión humana.

## Benchmarks y rendimiento

La model card reporta BLEU medido en 1.630 frases retenidas no vistas en entrenamiento, evaluado sobre los modelos de 8 bits:

| Conjunto de prueba | it→en antes | it→en después | en→it antes | en→it después |
|---|---|---|---|---|
| Formularios, contratos, cartas | 63,9 | 70,5 | 60,9 | 71,7 |
| DGT-TM | 43,3 | 45,8 | 42,3 | 43,5 |
| Europarl | 36,3 | 37,0 | 33,5 | 33,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; son modelos de traducción, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 3,3 GB e incluye dos direcciones con pesos ONNX de 8 bits y versiones CTranslate2 float16.
- GPU recomendadas: no disponible. Al no ser un modelo de gran tamaño ni documentarse requisitos, no se indica GPU mínima.
- Encaje en GPU de consumo: no disponible; los pesos de 8 bits están pensados para ejecutarse en CPU y navegador con transformers.js, lo que sugiere consumo de memoria reduzido, aunque no se publican cifras.
- Opciones de despliegue: transformers.js (navegador, pesos ONNX) y CTranslate2 (carpeta `ct2/`, float16). No se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamaño repo | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dedofox/stellarancia-traduzione | it, en (bidireccional) | 3,3 GB | CC-BY-4.0 | ONNX 8-bit, CTranslate2 fp16 | Reentrenado sobre DGT-TM, Europarl y documentos cotidianos |
| Helsinki-NLP/opus-mt-tc-big-en-it | en→it | no disponible | CC-BY-4.0 | safetensors/transformers | Modelo original, sin el fine-tuning de Dedofox |
| Helsinki-NLP/opus-mt-tc-big-it-en | it→en | no disponible | CC-BY-4.0 | safetensors/transformers | Modelo original, sin el fine-tuning de Dedofox |

La comparativa con otras familias (NLLB de Meta, M2M-100, modelos multilingües) no está disponible en la información proporcionada; los dos modelos originales de Helsinki son las alternativas más directas documentadas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el entrenamiento sobre textos institucionales europeos (DGT-TM, Europarl) puede reflejar el sesgo y el registro de ese dominio.
- Riesgo de alucinación y errores de traducción: la model card advierte explícitamente de que las traducciones son salida de máquina y deben revisarse por una persona antes de su uso en producción.
- Limitación de dominio: el fine-tuning se centró en formularios, contratos, avisos, facturas y cartas; los resultados en textos literarios, técnicos o coloquiales pueden ser inferiores y no se reportan métricas para esos dominios.
- Limitaciones de idioma: solo se soporta italiano e inglés; no hay cobertura de otros idiomas.
- Ausencia de datos de longitud de contexto: no se documenta la ventana máxima de tokens, lo que dificulta planificar la longitud de documentos en producción.
- Restricción de licencia: CC-BY-4.0 exige atribución, incluida la mención de los autores originales (Jörg Tiedemann y el equipo OPUS-MT, Universidad de Helsinki).
- El repositorio es reciente (creado el 21 de diciembre de 2026) y tiene 0 descargas; el mantenimiento y la estabilidad de las versiones no están confirmados por una comunidad amplia.
- La versión 1 sin fine-tuning está accesible en revisiones específicas; asegúrate de fijar la revisión correcta en producción para evitar cambios de comportamiento no previstos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dedofox/stellarancia-traduzione
- Modelo base en→it: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-it
- Modelo base it→en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-it-en
- DGT-TM: https://joint-research-centre.ec.europa.eu/language-technology-resources/dgt-translation-memory_en
- DGT-TM en OPUS: https://opus.nlpl.eu/DGT/corpus/version/DGT
- Europarl v8: https://www.statmt.org/europarl/
- Europarl en OPUS: https://opus.nlpl.eu/Europarl/corpus/version/Europarl
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Tiedemann, J. y Thottingal, S. (2020). OPUS-MT — Building open translation services for the World. EAMT 2020.
- Tiedemann, J. et al. (2023). Democratizing neural machine translation with OPUS-MT. Language Resources and Evaluation.
