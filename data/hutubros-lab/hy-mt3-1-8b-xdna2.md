# hutubros-lab/Hy-MT3-1.8B-XDNA2

## Resumen

Hy-MT3-1.8B-XDNA2 es un checkpoint pre-cuantizado en formato `.xdna v2` derivado de `tencent/Hy-MT3-1.8B`, un modelo de traducción automática de 1.800 millones de parámetros publicado por Tencent bajo licencia Apache-2.0. Lo distribuye el usuario `hutubros-lab` y está específicamente empaquetado para ejecutarse sobre la NPU AMD XDNA 2 presente en los procesadores Ryzen AI, mediante el runtime TriHelix v1.0.2 o superior y la extensión de navegador TriHelix Translate.

El modelo resuelve un problema muy concreto: la traducción offline multilingüe en hardware de consumo sin depender de GPU ni de servicios en la nube. Al estar pre-cuantizado y alineado a bloques de 4096 bytes, el checkpoint se carga directamente en la NPU con un tiempo de carga en frío de 0,55 s y sin repackaging en memoria. Soporta 16 idiomas (en, fi, zh, de, ja, es, fr, sv, ko, pt, it, nl, pl, ru, uk, ar) y su tamaño final es de 1,45 GB.

Su relevancia es doble: por un lado demuestra que es viable ejecutar modelos de traducción de calidad razonable íntegramente en NPU integradas en portátiles; por otro, sirve como referencia técnica de cómo cuantizar selectivamente atención y capas feed-forward para adaptarse a la arquitectura de tiles 4-bit de XDNA 2 sin degradar la fidelidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de tencent/Hy-MT3-1.8B, 32 capas) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dual8 (Hi4 + Lo4 IRON tiles) en atención y ffn_down; WHT-128 + IRON INT4 group-32 en gate/up; Planar Q8_BF16 en embeddings y LM head |
| Idiomas soportados | en, fi, zh, de, ja, es, fr, sv, ko, pt, it, nl, pl, ru, uk, ar (16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xdna v2` (checkpoint pre-cuantizado para NPU AMD XDNA 2; derivado de un GGUF Q8_0) |

## Arquitectura y entrenamiento

El checkpoint deriva de `tencent/Hy-MT3-1.8B`, un modelo de traducción con 32 capas y un vocabulario de 120.818 tokens con tokenizer BPE estilo GPT-2 embebido en el propio fichero. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos pertenecen a la model card del modelo base, no a este checkpoint.

La innovación técnica de esta conversión está en la estrategia de cuantización, que combina varios esquemas según el tipo de tensor. Las proyecciones de atención (QKV y O) y `ffn_down` en las 32 capas se codifican como Dual8, es decir, dos tiles IRON de 4 bits (Hi4 + Lo4) que se ejecutan de forma nativa sobre los tiles 4-bit de XDNA 2 pero preservan precisión efectiva de 8 bits, con una similitud coseno declarada de 0,999988. Las capas feed-forward `gate` y `up` aplican una transformada ortonormal de Walsh-Hadamard de tamaño 128 (WHT-128) seguida de cuantización IRON INT4 con calibración MSE y grupos de 32, con similitud coseno de 0,996276. Los embeddings atados y el LM head se almacenan en Planar Q8_BF16 sin pérdida, ocupando unos 263 MB, sin pesos separados para el LM head. Los 292 tensores del fichero están alineados a bloques de 4096 bytes y verificados con checksum FNV-1a de 64 bits.

## Capacidades

- Traducción automática multilingüe entre los 16 idiomas listados, con la pipeline `translation` declarada en Hugging Face.
- Ejecución offline completa en NPU AMD XDNA 2, sin necesidad de GPU ni de conexión a red.
- Carga rápida en memoria: 0,55 s en frío sobre XDNA 2, 0,03–0,09 s con mmap en CPU.
- Prefill acelerado en NPU (91,7–98,7 tok/s en B16) y decodificación híbrida (15,7–33,0 tok/s según configuración).
- Integración con la extensión de navegador TriHelix Translate para traducción de páginas web en Chrome, Edge y Brave.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de páginas web en el navegador: la extensión TriHelix Translate carga el checkpoint en la NPU local y traduce contenido en tiempo real sin enviar texto a servidores externos, lo que resulta adecuado para documentos confidenciales o entornos sin conectividad.
- Traducción offline en portátiles Ryzen AI: al ejecutarse íntegramente en la NPU integrada, permite traducir en equipos sin GPU dedicada y con consumo energético bajo, útil para viajes o trabajo de campo.
- Procesamiento de documentos privados: la ausencia de llamadas a la nube y la licencia Apache-2.0 facilitan el cumplimiento de políticas de privacidad en sectores regulados como sanidad, legal o administración pública.
- Traducción de subtítulos y transcripciones: con un throughput de decodificación de 15,7–33,0 tok/s, el modelo puede traducir flujos de texto moderados en tiempo cuasi-real para vídeos o reuniones grabadas.
- Localización de interfaces y contenido de producto: los 16 idiomas cubren los mercados europeos más comunes (de, fr, it, nl, pl, sv, fi, uk, ru) además de zh, ja, ko, ar, pt y es, lo que permite generar variantes lingüísticas de textos cortos en pipelines locales.
- Evaluación de cuantización en NPU: investigadores que trabajen con XDNA 2 pueden usar este checkpoint como referencia reproducible para medir KL frente a FP32 (0,0165 nats de mediana, 86,9 % de acuerdo top-1) y comparar con ejecuciones en CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL mediana vs FP32 Q8_0 (222 predicciones multilingües) | 0,0165 nats |
| KL media vs FP32 Q8_0 | 0,118 nats |
| Acuerdo top-1 | 86,9 % |
| KL en CPU | 0,1179 |
| KL en NPU XDNA 2 en vivo | 0,1192 |
| Tiempo de carga en frío (NPU XDNA 2) | 0,55 s |
| Tiempo de carga en frío (CPU mmap) | 0,03–0,09 s |
| Prefill B16 en NPU XDNA 2 | 91,7–98,7 tok/s |
| Prefill B16 en CPU llama.cpp | 48,0 tok/s |
| TTFT con prefix cache | 124 ms |
| Decode en NPU pura | 15,7 tok/s |
| Decode híbrido Windows | 26,4 tok/s |
| Decode híbrido Linux | 33,0 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU/COMET) en la información disponible. Las métricas anteriores miden fidelidad de cuantización y velocidad de inferencia, no calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo NPU puro; el checkpoint ocupa 1,45 GB en disco y se carga completo en memoria de la NPU/CPU.
- GPU recomendadas: ninguna; el diseño está orientado a NPU AMD XDNA 2 (Ryzen AI 9 HX 370 verificado en la model card). Puede ejecutarse en CPU mediante mmap con menor throughput.
- Compatibilidad con GPU de consumo: no es el caso de uso previsto; el checkpoint `.xdna v2` no es un formato estándar de llama.cpp ni de vLLM.
- Opciones de despliegue: TriHelix v1.0.2+ (runtime propietario/abierto del autor) y la extensión TriHelix Translate. El modelo base `tencent/Hy-MT3-1.8B-GGUF` puede ejecutarse con llama.cpp si se necesita una alternativa fuera de la NPU.
- Latencia y throughput: TTFT de 124 ms con prefix cache; prefill 91,7–98,7 tok/s; decode 15,7–33,0 tok/s según configuración (NPU pura, híbrido Windows o híbrido Linux).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-XDNA2 | 1,8B | No disponible | Apache-2.0 | `.xdna v2`, TriHelix | Optimizado para NPU AMD XDNA 2, 16 idiomas |
| tencent/Hy-MT3-1.8B | 1,8B | No disponible | Apache-2.0 | safetensors / GGUF | Modelo base sin cuantización específica para NPU |
| tencent/Hy-MT3-1.8B-GGUF (Q8_0) | 1,8B | No disponible | Apache-2.0 | GGUF | Ejecutable en llama.cpp en CPU/GPU; referencia de fidelidad usada por el checkpoint XDNA2 |

No se dispone de datos de benchmarks de traducción (BLEU, COMET, chrF) para comparar objetivamente con alternativas como NLLB-200, M2M-100 o SeamlessM4T; por tanto, la comparativa se limita a aspectos de formato, licencia y despliegue.

## Limitaciones y advertencias

- El checkpoint está atado al runtime TriHelix y a la NPU AMD XDNA 2; no es portable a otras plataformas sin reconversión.
- El formato `.xdna v2` no es un estándar abierto ampliamente soportado; depende del proyecto TriHelix para su carga.
- No se han publicado métricas de calidad de traducción (BLEU, COMET) en la información disponible; el acuerdo top-1 del 86,9 % frente a FP32 indica fidelidad de cuantización, no calidad lingüística.
- La longitud de contexto no está documentada; para textos largos conviene verificar el comportamiento empíricamente.
- Riesgo de alucinación y sesgos lingüísticos no evaluados en la model card; al ser un modelo de traducción, el riesgo principal es la deriva semántica en idiomas con menos recursos del conjunto (por ejemplo, finés, sueco o ucraniano).
- Aunque la licencia es Apache-2.0, el uso comercial del checkpoint depende también de las condiciones del proyecto TriHelix y de la extensión TriHelix Translate, cuyas licencias deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- La fecha de creación del repositorio (2026-12-14) indica que se trata de un artefacto reciente; conviene verificar la integridad del SHA-256 antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hutubros-lab/Hy-MT3-1.8B-XDNA2
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio TriHelix: https://github.com/Mikehutu/trihelix
- Extensión TriHelix Translate: https://github.com/Mikehutu/trihelix-translate
