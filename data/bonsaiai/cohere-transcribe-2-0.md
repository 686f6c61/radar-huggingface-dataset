# bonsaiai/cohere-transcribe-2.0

## Resumen

cohere-transcribe-2.0 (bonsaiai) es una conversión del modelo Cohere Transcribe 2.0 de CohereLabs, un sistema de reconocimiento automático del habla (ASR) de 2.000 millones de parámetros, publicada por el usuario bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) en lugar de GPU. El modelo base transcribe 14 idiomas y no ofrece traducción ni marcas de tiempo; esta versión empaqueta los pesos cuantizados a 8 bits en formatos específicos para hardware NPU.

La relevancia de esta ficha es doble. Por un lado, ilustra una tendencia creciente de despliegue de modelos en aceleradores de bajo consumo integrados en portátiles y equipos de sobremesa (AMD Ryzen AI XDNA2 y Apple Neural Engine). Por otro, muestra un patrón de distribución poco habitual: los ficheros no son compatibles con transformers, llama.cpp ni ONNX, sino que dependen exclusivamente del runtime bonsaiai.

Esta versión no aporta mejoras de calidad respecto al modelo original; su valor está en el empaquetado y la portabilidad a NPU. Quien busque el modelo canónico, con documentación completa de entrenamiento y benchmarks, debe consultar el repositorio de CohereLabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el repositorio no describe la arquitectura interna) |
| Parámetros totales | 2.000 millones (2B, según la model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (tablas de 8 bits, LUT8 en el export Core AI) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tablas) y exports propietarios: IRON para AMD XDNA2 y Core AI para Apple Neural Engine |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, composición del dataset o número de tokens de entrenamiento). La model card de esta conversión remite explícitamente al repositorio de CohereLabs para cualquier dato sobre funcionamiento y calidad, y solo documenta el proceso de conversión.

Lo que sí se describe es el empaquetado. Los pesos se cuantizan a 8 bits y se exportan en tres formatos: `amd-xdna2` (export IRON para NPU AMD XDNA2, 2,69 GB), `coreai` (export Core AI para Apple Neural Engine, 2,17 GB, con variantes precompiladas por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d) y `any` (tablas de embeddings y tokenizador compartidos, 0,03 GB). El repositorio ocupa 4,9 GB en total. No se documenta ningún proceso de RLHF, DPO ni innovación de decodificación.

## Capacidades

- Transcripción de voz a texto en 14 idiomas.
- Reconocimiento automático del habla sin traducción: no convierte el audio a otro idioma.
- Sin generación de marcas de tiempo (timestamps no soportados).
- Ejecución en NPU: AMD Ryzen AI XDNA2 (Strix Point y posteriores) y Apple Neural Engine en macOS 27 o superior.
- Calidad declarada: CER de 2,3 en japonés sobre el conjunto FLEURS.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo ASR puro.
- No se documentan capacidades de visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción local en portátiles con NPU: un equipo con Ryzen AI o Apple Silicon puede transcribir audio sin GPU dedicada, con un consumo de 2,4 a 3,4 GB de memoria en ejecución.
- Subtitulado de reuniones y notas de voz: al no generar timestamps, encaja en flujos donde basta el texto corrido, como actas o resúmenes posteriores.
- Dictado en aplicaciones de escritorio: la integración mediante `bonsaiai-audio transcribe` permite invocar el modelo desde línea de comandos en macOS y Linux.
- Procesamiento por lotes en equipos de sobremesa: la ventana de memoria reducida (mínimo 16 GB de máquina) permite ejecutar la transcripción junto a otras cargas en el mismo equipo.
- Transcripción multilingüe en entornos con 14 idiomas: útil para equipos distribuidos que graban en varias lenguas y necesitan texto sin traducción.
- Prototipado de ASR en hardware de bajo consumo: sirve para validar pipelines de voz antes de escalar a infraestructura con GPU, aprovechando que el modelo corre en NPU sin conversión previa.
- Investigación sobre despliegue en aceleradores: el repositorio documenta los formatos IRON y Core AI, útil para estudiar portabilidad de modelos ASR a NPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| FLEURS (japonés, CER) | 2,3 | Dato declarado en la model card de esta conversión |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros idiomas o conjuntos. No se ofrecen cifras de latencia ni de throughput.

## Requisitos de hardware

- Memoria en ejecución: 3,4 GB en AMD XDNA2 y 2,4 GB en Apple Neural Engine.
- Memoria mínima de la máquina: 16 GB en ambos casos.
- Descarga: 2,69 GB en AMD y 2,21 GB en Apple.
- NPU compatibles: AMD Ryzen AI XDNA2 (Strix Point y posteriores) y Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o superior).
- Sistemas operativos: Linux verificado en AMD; Windows mediante XRT aún no verificado. macOS 27 y posteriores en Apple.
- No está pensado para GPU: no hay soporte de vLLM, llama.cpp, Ollama ni TGI. El único runtime es bonsaiai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0 (bonsaiai) | 2B | 14 | Apache 2.0 | NPU (bonsaiai) | Conversión cuantizada a 8 bits, sin timestamps |
| CohereLabs/cohere-transcribe-2.0 | 2B | 14 | Apache 2.0 | GPU/CPU (transformers) | Modelo original, documentación completa |
| Whisper large-v3 | 1.550M | ~99 | MIT | GPU/CPU (transformers, whisper.cpp) | Referencia ASR con timestamps y traducción |
| Whisper large-v3-turbo | 809M | ~99 | MIT | GPU/CPU (transformers, whisper.cpp) | Variante reducida, mayor velocidad |

La comparación con Whisper es orientativa: la información disponible no incluye métricas comparables entre ambos modelos, por lo que no se puede establecer una superioridad objetiva. La ventaja diferencial de esta conversión es la ejecución en NPU; la de Whisper, el ecosistema y la cobertura de idiomas.

## Limitaciones y advertencias

- Dependencia total del runtime bonsaiai: los ficheros no funcionan con transformers, llama.cpp ni ONNX, y `config.json` no es un config de transformers.
- Sin traducción ni marcas de tiempo: no apta para flujos que requieran alineación temporal o traducción automática.
- Sin datos de sesgos, alucinación ni robustez acústica en la información disponible.
- La lista concreta de los 14 idiomas no se detalla; conviene verificar la cobertura antes de usarla en producción.
- Windows en AMD no está verificado (solo mediante XRT), lo que limita el despliegue corporativo en ese sistema.
- Requiere hardware NPU específico (XDNA2 o Apple Neural Engine); no hay ruta de fallback a CPU o GPU.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base en CohereLabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
