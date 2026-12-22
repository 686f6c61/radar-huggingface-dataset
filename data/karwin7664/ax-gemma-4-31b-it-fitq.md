# karwin7664/AX-Gemma-4-31B-it-FITQ

## Resumen
AX-Gemma-4-31B-it-FITQ es una cuantización nativa en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 bajo la librería amperexceed-dense (axd). El modelo base es un transformer denso de 30.697.345.340 parámetros (~30,7 B) con licencia Gemma, y esta ficha redistribuye pesos cuantizados mediante el esquema propietario FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4) que aplica precisión distinta según el tipo de capa: LocalFFN, Attention/GlobalFFN y Head.

Su relevancia radica en que comprime un modelo de ~31 B hasta 12,05–13,75 GiB, lo que permite ejecutarlo íntegramente en VRAM en GPUs de consumo como RTX 3060 12 GB o RTX 3090 24 GB, algo imposible con los pesos originales en bf16 (~61 GB). Además, el repositorio incluye un drafter de decodificación especulativa (DFlash, 5 capas, bloque 16, 756 MiB) que acelera la generación de forma verificada sin pérdida de calidad.

El proyecto está orientado a un runtime específico (AmpereXceed-Dense, `axd`), no a los runners GGUF convencionales, y el autor reporta benchmarks en hardware físico (V100) con verificación de integridad mediante SHA256SUMS.txt. El repositorio tiene 4 descargas y 0 likes, lo que indica un proyecto muy reciente y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); cuantización FITQ con precisión diferenciada por capa |
| Parámetros totales | 30.697.345.340 (~30,7 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque con `--ctx 32768`; el máximo del modelo base no está detallado) |
| Tipos de cuantización | FITQ_T3 (LocalFFN) + FITQ_T3P5 (Attn/GlobFFN); FITQ_T3P5 (LocalFFN) + FITQ_T4 (Attn/GlobFFN/Head); DFlash FITQ_T4 (SQNR 21,59 dB) |
| Idiomas soportados | No disponibles en los metadatos; el autor verifica generación coherente en inglés (EN) y coreano (KO) |
| Licencia | Gemma |
| Formato de pesos | GGUF (tres ficheros: dos del modelo principal y uno del drafter) |

## Arquitectura y entrenamiento
El modelo base es google/gemma-4-31B-it, un transformer denso de ~30,7 B parámetros en su versión instruction-tuned. Esta ficha no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ya que se limita a redistribuir pesos cuantizados del modelo oficial de Google.

La innovación técnica de esta publicación es el esquema de cuantización FITQ (FITQ_T3, FITQ_T3P5, FITQ_T4), que asigna niveles de precisión distintos a bloques LocalFFN, Attention/GlobalFFN y Head para equilibrar tamaño y calidad. El repositorio incluye además un drafter de decodificación especulativa DFlash de 5 capas con bloque de 16 tokens, cuantizado en FITQ_T4 con un SQNR de 21,59 dB, que permite verificación sin pérdida (lossless) de las secuencias propuestas. El autor indica que todos los artefactos se verificaron de extremo a extremo en GPU física con checksums en SHA256SUMS.txt.

## Capacidades
- Generación de texto y razonamiento heredados del modelo base Gemma 4 31B IT (instruction-tuned).
- Generación de código, avalada por el benchmark sparkDash EN Code con 151,52 tok/s en V100.
- Generación de prosa multilingüe: verificación en inglés y coreano (sparkDash-KO Prose).
- Decodificación especulativa con el drafter DFlash incluido, con factor de aceptación E[τ] medido de 9,81 en código y 2,22 en prosa coreana.
- Servicio HTTP local mediante `axd serve` con contexto configurable (32.768 tokens en el ejemplo).
- Soporte de tool calling, function calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en GPU de consumo: el fichero FITQ_T3 (12,05 GiB) cabe en una RTX 3060 12 GB mediante el modo híbrido de 3 vías o en GPUs de 16 GB con VRAM completa, permitiendo desplegar un modelo de 31 B en un equipo de escritorio.
- Generación de código asistida en estación de trabajo: con el fichero FITQ_T3P5_T4 y el drafter DFlash se obtienen 151,52 tok/s en V100 sobre el suite sparkDash EN Code con temperatura 0,0, un rendimiento adecuado para autocompletado y revisión de código interactiva.
- Servicio de API local para desarrollo: `axd serve --model ... --drafter ... --ctx 32768 --port 8080` expone un endpoint HTTP compatible con el runtime axd para integrar el modelo en herramientas internas.
- Procesamiento de prosa en coreano e inglés: el autor verifica generación coherente en ambos idiomas, útil para equipos que necesiten un modelo bilingüe EN/KO autoalojado.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash de 756 MiB se puede acoplar al modelo principal para reducir la latencia en entornos con VRAM limitada, manteniendo verificación sin pérdida.
- Investigación sobre cuantización mixta: los tres niveles FITQ (T3, T3P5, T4) permiten estudiar el compromiso entre tamaño (12,05 GiB frente a 13,75 GiB) y calidad (SQNR 21,59 dB en el drafter T4) en un modelo de 31 B.

## Benchmarks y rendimiento
El autor reporta mediciones en hardware físico (V100) con el runtime `axd`, mejor de 3 ejecuciones, temperatura 0,0:

| Configuración | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 0,0 | 151,52 | E[τ]=9,81, lossless |
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash-KO Prose | 0,0 | 33,75 | E[τ]=2,22, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 12,05 GiB para `gemma4_31b_it_fitq_t3.gguf`; 13,75 GiB para `gemma4_31b_it_fitq_t3p5_t4.gguf`; 756 MiB adicionales para el drafter `gemma4_31b_it_dflash_fitq_t4.gguf`.
- GPU recomendadas según el autor: RTX 3060 12 GB (modo híbrido de 3 vías con FITQ_T3) o GPU de 16 GB con VRAM completa; RTX 3090 24 GB o A100 para FITQ_T3P5_T4 con DFlash en VRAM completa; V100 validada en los benchmarks.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (FITQ_T3 híbrido) y en cualquier GPU de 16 GB o más con el fichero T3.
- Opciones de despliegue: runtime AmpereXceed-Dense (`axd serve`), con soporte de drafter especulativo. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 151,52 tok/s en código y 33,75 tok/s en prosa coreana sobre V100 con FITQ_T3P5_T4 + DFlash.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base google/gemma-4-31B-it en bf16 ocuparía aproximadamente 61 GB (el doble de los 30,7 B parámetros), frente a los 12,05–13,75 GiB de las versiones FITQ; no hay datos de rendimiento del base en esta ficha para comparar calidad.

## Limitaciones y advertencias
- El repositorio depende del runtime propietario AmpereXceed-Dense (`axd`); los GGUF generados no están garantizados como compatibles con llama.cpp, Ollama u otros runners estándar.
- Los benchmarks reportados son del autor, en un único tipo de GPU (V100) y con suites propias (sparkDash), sin comparación con evaluaciones estándar ni con el modelo base sin cuantizar.
- La cuantización FITQ introduce pérdida de precisión respecto al modelo original; el único dato de calidad publicado es el SQNR de 21,59 dB del drafter, no del modelo principal.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de desplegar en producción.
- El repositorio tiene 4 descargas y 0 likes, sin historial de mantenimiento ni comunidad que valide los artefactos más allá de los checksums del autor.
- No se especifican los idiomas oficialmente soportados en los metadatos; la verificación se limita a inglés y coreano.
- La longitud máxima de contexto del modelo base no está documentada en esta ficha; el valor de 32.768 tokens proviene únicamente del ejemplo de arranque.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
