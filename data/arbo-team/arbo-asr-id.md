# arbo-team/arbo-asr-id

## Resumen

ARBO ASR ID es un modelo de reconocimiento automático del habla (ASR) especializado en indonesio, desarrollado por arbo-team como adaptación del checkpoint base Cactus-Compute/whistle. Se trata de un modelo extremadamente ligero, con 55,15 millones de parámetros, entrenado mediante ajuste fino con cuantización consciente (QAT) en formato W4A8, y empaquetado en un archivo `.cact` de solo 29,35 MB. Su objetivo es ofrecer transcripción de voz a texto offline en CPU y dispositivos de borde, sin necesidad de GPU ni conexión a red.

El modelo parte de una arquitectura base entrenada originalmente para siete idiomas europeos, a la que se le añadió una etiqueta de idioma `id` y se ajustó de extremo a extremo sobre datos indonesios. La relevancia actual radica en su eficiencia: reporta una latencia media de aproximadamente 39 ms hasta el primer token y una velocidad de decodificación de 478–490 tokens por segundo en CPU de escritorio, funcionando incluso en mini PC con procesadores Intel Celeron J4105 de cuatro núcleos.

La versión recomendada (v4-distill) se entrenó sobre 258,5k clips con aumentación de datos telefónicos, mu-law y ruido, y reporta un WER del 21,98 % en Common Voice 27 indonesio y del 21,51 % en FLEURS indonesio. Se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR de extremo a extremo (base Cactus-Compute/whistle), con cuantizacion consciente W4A8 |
| Parametros totales | 55,15 M (todos los parametros entrenados en QAT) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits), formato `.cact` |
| Idiomas soportados | Indonesio (`id`) como idioma principal; ancla de ingles en entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (archivo compilado para el runtime C++ de Cactus); tamano del repo 0,1 GB, archivo del modelo 29,35 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Cactus-Compute/whistle, un sistema ASR de extremo a extremo con 8.192 piezas de subpalabra y soporte original para siete idiomas europeos. arbo-team añadió una etiqueta de idioma `id` y realizó un ajuste fino completo de los 116 tensores (55,15 M de parámetros) con entrenamiento consciente de cuantización, de modo que el modelo se optimiza directamente para el formato W4A8 que se ejecutará en producción.

El entrenamiento se organizó en varias etapas. La etapa 1 (66,7 h) combinó 50 h de LEMAS indonesio de alta confianza (alineamiento de palabra ≥ 0,90) con 16,7 h de Common Voice 27 y FLEURS indonesio. La etapa 2 (200 h) reanudó el ajuste completo sobre 160.263 clips de LEMAS de alta confianza con batch de 16 y tasa de aprendizaje 1e-4 en NVIDIA A100. La etapa 3 (v1-polish) aplicó un pulido multidominio con 15k clips LEMAS, 7,57k de CV27/FLEURS y 1,5k de LibriSpeech en inglés como ancla. Las versiones posteriores (v2-accent, v3-scale y v4-distill) escalaron progresivamente el volumen de datos hasta 258,5k clips, incorporando aumentación de ganancia, ruido, canal telefónico y mu-law, además de pseudo-etiquetado con whisper-large-v3-turbo sobre YODAS2 id000.

## Capacidades

- Transcripción de voz a texto en indonesio de forma offline, sin GPU ni conexión a red.
- Inferencia en CPU de bajo consumo, incluidos mini PC con Intel Celeron J4105 de cuatro núcleos.
- Sesgado léxico en tiempo de ejecución mediante listas de palabras clave (`keywords=[...]`) con el algoritmo Aho-Corasick, útil para términos indonesio-ingleses del dominio UMKM.
- Postprocesamiento ITN (inverse text normalization) para convertir números hablados, moneda (`lima belas ribu lima ratus rupiah` → `Rp 15.500`), unidades (`500gr`, `250ml`, `20cm`), porcentajes (`20%`) y acrónimos (`COD`, `WA`, `PO`, `DP`).
- Manejo razonable de code-switching con préstamos del inglés cuando se proporciona sesgado léxico.
- Salida con métricas de latencia (TTFT) y velocidad de decodificación (tok/s) por invocación.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en dispositivos de borde sin conectividad: el modelo cabe en 29,35 MB y se ejecuta en CPU, por lo que puede integrarse en terminales de punto de venta, tabletas o mini PC en comercios con red intermitente.
- Dictado y notas de voz en aplicaciones móviles o de escritorio: la latencia de ~39 ms hasta el primer token y los ~478–490 tok/s permiten transcripción casi en tiempo real sin depender de la nube.
- Atención al cliente y centros de llamadas en indonesio: la aumentación con canal telefónico y mu-law del checkpoint v4-distill lo hace adecuado para audio de telefonía, con postprocesamiento ITN para cifras y moneda.
- Pipelines de caja y precios: el checkpoint `whistle-id-optB-200h.cact` está recomendado específicamente para ITN de caja registradora, con un WER del 18,27 % en el conjunto de caja y un CER del 7,09 % en locuciones promocionales.
- Subtitulado y transcripción de reuniones en indonesio: el modelo procesa audio por lotes en CPU y puede desplegarse en servidores sin GPU para reducir costes operativos.
- Investigación y evaluación ASR de bajo coste: sirve como referencia ligera para comparar técnicas de QAT y adaptación lingüística sobre un modelo base multilingüe.
- Sesgado de vocabulario de negocio: con la lista `umkm_keywords.txt` de 39 términos indonesio-ingleses se pueden mejorar las transcripciones de dominios específicos (productos, siglas comerciales) sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | CV27 dev (350) WER / CER | FLEURS val (350) WER / CER | UMKM TTS + keywords + ITN WER / CER |
|---|---|---|---|
| `whistle-id-v4-distill.cact` (recomendado) | 21,98 % / 7,43 % | 21,51 % / 7,46 % | — (EN val: 8,39 % / 3,77 %) |
| `whistle-id-v3-scale.cact` | 22,90 % / 7,70 % | 22,20 % / 7,52 % | — (EN val: 8,42 % / 3,78 %) |
| `whistle-id-v2-accent.cact` | 28,35 % / 9,14 % | 24,99 % / 8,61 % | — |
| `whistle-id-v1-polish.cact` | 29,92 % / 9,47 % | 26,09 % / 8,78 % | 27,27 % / 14,35 % (Promo VO: 21,47 %) |
| `whistle-id-optB-200h.cact` | 30,44 % / 9,35 % | 27,67 % / 10,42 % | 23,34 % / 9,99 % (Caja: 18,27 %, Promo VO CER: 7,09 %) |

Todas las métricas se midieron a través del runtime C++ compilado `.cact` en CPU con `whisper_normalizer.basic.BasicTextNormalizer`. El model-index oficial declara para la variante v1-polish un WER de 26,09 % y CER de 8,96 % en FLEURS indonesio (validation) y un WER de 29,92 % y CER de 9,47 % en Common Voice 27 indonesio (dev).

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- Huella del modelo: 29,35 MB en formato `.cact` W4A8.
- CPU mínima probada: Intel Celeron J4105 de cuatro núcleos (mini PC de bajo consumo).
- GPU: no necesaria para inferencia; el entrenamiento se realizó en NVIDIA A100.
- Despliegue: runtime `cactus-compute` (instalable con `pip install cactus-compute`), que carga el archivo `.cact` mediante la clase `Whistle`.
- Latencia y throughput reportados: ~39 ms de TTFT medio y 478–490 tokens/s de decodificación en CPU de escritorio.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER indonesio reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbo-asr-id (v4-distill) | 55,15 M | No disponible | 21,98 % CV27 / 21,51 % FLEURS | Apache 2.0 | Hugging Face (`arbo-team/arbo-asr-id`) |
| Cactus-Compute/whistle (base) | 55,15 M (aprox.) | No disponible | No disponible para indonesio (7 idiomas europeos) | No disponible en la informacion | Hugging Face (`Cactus-Compute/whistle`) |
| Whisper large-v3-turbo | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Usado como pseudo-etiquetador en el entrenamiento de arbo-asr-id |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada; la comparación con alternativas ligeras de ASR en indonesio queda pendiente de verificación independiente.

## Limitaciones y advertencias

- Modelo orientado a indonesio: para transcripción puramente en inglés debe usarse el archivo original de Cactus-Compute/whistle (16,9 MB).
- El code-switching con préstamos ingleses abundantes se beneficia del sesgado léxico; sin él, la precisión puede degradarse.
- Las métricas reportadas corresponden a conjuntos de desarrollo retenidos; los splits de test sellados y los benchmarks de producción específicos del dominio deben verificarse para cada caso de uso.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Riesgo de alucinación y errores en audio con ruido extremo, acentos no representados o vocabulario muy técnico no cubierto por los datos de entrenamiento.
- No dispone de capacidades de razonamiento, tool calling ni agentes; su uso está acotado a ASR.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base y de los datasets empleados (LEMAS, Common Voice, FLEURS) para producción.
- La longitud de contexto de audio no está documentada; debe validarse empíricamente para clips largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/arbo-asr-id
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Repositorio con codigo, scripts de entrenamiento, postprocesador ITN y demo web LAN: https://github.com/ARBO-TEAM/arbo-asr-id
- Dataset LEMAS: https://huggingface.co/datasets/LEMAS-Project/LEMAS-Dataset-train
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Runtime Cactus: `pip install cactus-compute`
