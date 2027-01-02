# KDJ-Lanka/KDNextWord

## Resumen

KDNextWord V5 es un modelo compacto de predicción de siguiente palabra (autocompletado) para escritura bilingüe sinhala-inglés, desarrollado en Sri Lanka por KDJ Lanka (Pvt) Ltd y KD Jayakody. Combina una LSTM con un modelo contextual de 4-gramas para ofrecer finalización de palabras en dispositivos locales (móvil, navegador, escritorio) sin enviar pulsaciones a un servidor.

El modelo destaca por su tamaño muy reducido (27,3 MB en disco, 1,37 MB en WebAssembly) con 3.596.812 parámetros entrenables y un vocabulario de 35.500 tokens. No es un checkpoint de Transformers: usa un formato binario empaquetado propio y se ejecuta mediante el runtime Rust/WASM del autor, lo que permite inferencia totalmente offline con latencias de milisegundos.

Su relevancia actual radica en cubrir un hueco poco atendido: soporte de code-switching (alternancia de idiotas entre romanización y alfabeto sinhala) en contextos de escritura cotidiana, con una licencia permisiva a la vez que restrictiva en atribución (CC BY-SA 4.0) y todos sus datos de entrenamiento documentados y trazables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM + modelo contextual de 4-gramas (híbrido) |
| Parámetros totales | 3.596.812 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (predicción a nivel de palabra basada en prefijo y contexto de hasta 4-gramas) |
| Tipos de cuantización | no disponible (formato binario empaquetado propio, 27.300.088 bytes) |
| Idiomas soportados | Sinhala (si), inglés (en), con code-switching |
| Licencia | CC BY-SA 4.0 para el modelo; MIT para el motor Rust |
| Formato de pesos | Binario empaquetado propio (`model.bin`), no compatible con Transformers; runtime Rust nativo y WASM (`kdj_nextword.wasm`, 1.370.143 bytes) |

## Arquitectura y entrenamiento

El modelo es una LSTM entrenada de forma independiente, inicializada a partir de versiones previas del propio autor (V3/V4), combinada con un modelo estadístico de 4-gramas contextual. El vocabulario es de 35.500 entradas y no se ha usado ningún modelo de terceros con licencia restrictiva.

Los datos de entrenamiento incluyen SLR52 (texto en sinhala, CC BY-SA 4.0, citado como Kjartansson et al., SLTU 2018), inglés de Tatoeba (CC BY 2.0 France), texto de Wikipedia en sinhala (dump con SHA-256 documentado), y anotaciones originales voluntarias de Cohere Labs Aya Dataset (Apache 2.0, arXiv:2402.06619), filtradas y normalizadas sin datos demográficos ni identificadores de contribuyentes. No se menciona entrenamiento con RLHF ni DPO.

La innovación técnica destacable es la API de doble prefijo ("dual-prefix"), que admite entrada híbrida cuando la aplicación suministra tanto el prefijo en bruto como el convertido, algo necesario para escribir de forma mezclada con transliteración y alfabeto sinhala. En la evaluación de humo, con 500 llamadas WASM se obtuvo un p95 de 5,95 ms, y en la versión dual-prefix 32/32 paridad nativo/WASM con p95 de 6,61 ms sobre Node en Apple Silicon, sin importaciones externas.

## Capacidades

- Predicción y autocompletado de siguiente palabra en sinhala e inglés.
- Soporte de code-switching: manejo de contextos mixtos sinhala-inglés, incluyendo texto en alfabeto y en romanización.
- Funcionamiento completamente offline en el dispositivo, sin llamadas a servidor.
- Ejecución nativa en Rust (`cargo build --release`) y en WebAssembly con `engine.mjs`.
- API de doble prefijo para aplicaciones que ya gestionan conversión de escritura.
- Capacidad de completar palabras incompletas tras tres grupos de letras Unicode, incluido vocabulario fuera del vocabulario (OOV).
- No dispone de vision, audio, tool calling, agentes ni modo "thinking".

## Casos de uso

- Teclados móviles bilingües en Sri Lanka: el modelo ofrece sugerencias de siguiente palabra offline con latencia de milisegundos, adecuado para apps Android/iOS que no quieren depender de la nube por privacidad o conectividad.
- Autocompletado en editores de texto y formularios web: integración mediante el motor WASM embebido en la página, sin importaciones externas ni código remoto, lo que evita riesgos de supply chain.
- Asistentes de escritura para sinhala en entornos con conectividad intermitente: el binario compacto (27,3 MB) cabe en recursos limitados y funciona sin red.
- Investigación sobre code-switching: el modelo sirve como referencia replicable con datasets y hashes documentados (SLR52, Wikipedia, Aya, Tatoeba) para experimentos sobre escritura mixta.
- Corrección y asistencia en transcripción de texto sinhala romanizado: las métricas de éste muestran mejoras en documentos mixtos Aya con prefijos de tres grupos Unicode.
- Sistemas empotrados en hardware modesto: el tamaño de 1,37 MB en WASM permite ejecutar en dispositivos con memoria restringida que no soportan modelos transformer.

## Benchmarks y rendimiento

El autor reporta comparativas de held-out V4 frente a V5 (top-5 exacto de siguiente palabra, 3.000 contextos por conjunto):

| Conjunto | V4 top-5 | V5 top-5 |
|---|---|---|
| Sinhala original | 15,30% | 14,80% |
| Inglés original | 43,93% | 44,30% |
| Sinhala Wikipedia | 21,80% | 21,70% |
| Aya Sinhala (anotaciones humanas) | 25,20% | 26,30% |
| Aya Sinhala-English mixed-script | 20,97% | 22,80% |

En completado mixto de Aya después de tres grupos de letras Unicode: 64,24 → 67,40% top-5 sobre todas las palabras incompletas objetivos (incluidas OOV) y 87,15 → 90% sobre objetivos conocidos incompletos. El autor aclara que no es precisión de siguiente palabra sin restricciones ni escritura o voz real. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy inferior a 1 GB en todos los formatos; el modelo pesa 27,3 MB en disco y 1,37 MB en WASM.
- GPU recomendadas: no requiere GPU; CPU es suficiente para latencia de milisegundos.
- Cabe en cualquier GPU consumer y, de hecho, en dispositivos sin GPU (con latencias de milisegundos).
- Opciones de despliegue: runtime nativo Rust (`kdj-nextword`), WebAssembly (`kdj_nextword.wasm` + `engine.mjs`) en navegador. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p95 de 5,95 ms en 500 llamadas WASM; p95 de 6,61 ms en versión dual-prefix sobre Node/Apple Silicon. El autor advierte que son pruebas de humo, no latencia de aplicación completa. Windows x64 compila pero no se ha ejecutado.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información disponible. Es un caso poco común: no es un transformer, no sigue el formato Hugging Face y no publica benchmarks estándar que permitan contrastarlo con modelos como GPT-NeoX, LLaMA reducido o modelos de autocompletado convencionales.

## Limitaciones y advertencias

- El autor indica explícitamente que es una "research preview" y no un modelo para producción; la integración en producción está bloqueada por la validación de escritura real y por mejoras de calidad pendientes.
- Los resultados exactos de siguiente palabra son bajos en Sinhala (en torno al 15% top-5); no son adecuados como predictor único de intención.
- La evaluación procede de conjuntos limitados (3.000 contextos, anotaciones de 6 contribuyentes de Aya); pueden existir sesgos derivados de la composición de los datos y del filtrado.
- No se documentan sesgos específicos, pero el uso de Wikipedia y de anotaciones voluntarias introduce el sesgo propio de esas fuentes.
- Licencia CC BY-SA 4.0 para el modelo: obliga a atribución y a compartir adaptaciones bajo la misma licencia, lo que puede restringir usos comerciales habituales. El motor Rust es MIT.
- El autor advierte que no hay garantía de derechos en todas las jurisdicciones ni aval público; los textos fuente no se incluyen.
- No es un checkpoint de Transformers: las herramientas convencionales (pipeline, transformers, vLLM) no pueden cargarlo.
- Latencia y rendimiento solo validados en macOS/Node; Windows x64 sin ejecutar.
- Riesgo de alucinación: no aplica directamente en el sentido generativo, pero las sugerencias pueden ser incorrectas dado el bajo porcentaje de acierto exacto; conviene combinarlo con heurísticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KDJ-Lanka/KDNextWord
- Demo en vivo: https://kdjayakody.github.io/KDNextWord/
- Motor Rust de código abierto: https://github.com/kdjayakody/KDNextWord
- Runtime Rust (commit referenciado): https://github.com/kdjayakody/KDNextWord/tree/4680d5b9672f547d59975a71844d3c79ececa399
- Dataset SLR52 (OpenSLR): https://openslr.org/52/
- Tatoeba English: https://tatoeba.org/en/downloads
- Wikipedia en sinhala: https://si.wikipedia.org/
- Cohere Labs Aya Dataset (arXiv): https://arxiv.org/abs/2402.06619
- Dataset Aya en Hugging Face: https://huggingface.co/datasets/CohereLabs/aya_dataset
