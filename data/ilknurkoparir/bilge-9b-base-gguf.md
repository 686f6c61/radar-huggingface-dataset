# ilknurkoparir/bilge-9b-base-gguf

## Resumen

Bilge-9B-Base GGUF es una conversión no oficial al formato GGUF del modelo BILGEM-AI/Bilge-9B-base, publicado originalmente por TÜBİTAK BİLGEM. El repositorio lo mantiene el usuario ilknurkoparir y distribuye dos variantes cuantizadas (Q4_K_M y F16) listas para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base cuenta con 9.031.693.312 parámetros y está orientado al idioma turco (etiqueta de idioma `tr`).

La relevancia de esta conversión radica en que permite ejecutar un modelo de 9B parámetros en hardware de consumo: la versión Q4_K_M ocupa 5,53 GB y cabe en una GPU con 6 GB de VRAM, con métricas medidas en una RTX 3060 (48 ms de TTFT y 19,96 tokens/s). Además, el autor reporta que la cuantización a 4 bits preserva entre el 98,8 % y el 99,6 % del rendimiento del modelo original en benchmarks en turco.

Es importante señalar que se trata de un trabajo independiente, no aprobado ni respaldado por TÜBİTAK BİLGEM, y que hereda la licencia del modelo base (TÜBİTAK Bilge Topluluk Lisansı).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3` en el repo, sin detalle en la model card) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y F16 (16 bits) |
| Idiomas soportados | turco (`tr`) |
| Licencia | TÜBİTAK Bilge Topluluk Lisansı (licencia `other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base ni los detalles de su entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El repositorio incluye la etiqueta `qwen3`, lo que sugiere que el modelo base deriva de la familia Qwen3, pero no se aporta confirmación explícita ni detalles técnicos adicionales.

Lo que sí documenta el autor es el proceso de cuantización: se han generado dos versiones GGUF a partir de BILGEM-AI/Bilge-9B-base, una en precisión F16 (18,1 GB) y otra cuantizada a 4 bits con el método Q4_K_M (5,53 GB). Las evaluaciones comparativas entre el modelo original y la versión Q4_K_M se realizaron con los mismos ajustes de evaluación.

## Capacidades

- Generación de texto en turco, único idioma declarado en el repositorio.
- Razonamiento y conocimiento general evaluado mediante benchmarks en turco (ARC-Challenge-TR, HellaSwag-TR, PIQA-TR).
- Resolución de problemas matemáticos de varios pasos, evaluado con GSM8K-TR.
- Ejecución local mediante llama.cpp y motores compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en turco en local: el modelo puede desplegarse en un portátil o PC de sobremesa con GPU de 6 GB de VRAM usando la versión Q4_K_M, generando unas 20 tokens/s, suficiente para interacción en tiempo real.
- Procesamiento de texto en turco en entornos sin conexión: al caber en hardware de consumo, resulta adecuado para aplicaciones que requieren privacidad de datos y no pueden depender de APIs en la nube.
- Evaluación comparativa de cuantizaciones: la disponibilidad de versiones F16 y Q4_K_M permite a investigadores medir el impacto de la cuantización en tareas en turco, como demuestran los benchmarks incluidos.
- Prototipado de aplicaciones NLP en turco: desarrolladores que necesitan un modelo base para fine-tuning o para construir pipelines de generación de texto en turco pueden partir de esta conversión GGUF para pruebas rápidas.
- Educación e investigación: útil para estudiar el comportamiento de modelos de 9B parámetros en un idioma de recursos medios como el turco, con métricas de rendimiento y consumo energético ya documentadas.
- Integración en herramientas de línea de comandos: mediante `llama-cli` u otras interfaces de llama.cpp, el modelo puede incorporarse a scripts y flujos de trabajo automatizados de procesamiento de texto en turco.

## Benchmarks y rendimiento

Resultados comparativos entre el modelo original (F16) y la versión Q4_K_M, según la model card:

| Benchmark | Shot | Original (F16) | Q4_K_M | Diferencia | Rendimiento conservado |
|---|---|---|---|---|---|
| ARC-Challenge-TR | 25 | 51,36 % | 50,76 % | −0,60 | 98,8 % |
| HellaSwag-TR | 10 | 67,31 % | 66,98 % | −0,33 | 99,5 % |
| PIQA-TR | 0 | 70,29 % | 70,02 % | −0,27 | 99,6 % |
| GSM8K-TR | 5 | 53,30 % | 52,69 % | −0,61 | 98,9 % |

Métricas de inferencia de la versión Q4_K_M medidas en una RTX 3060 (6 GB VRAM) con llama.cpp:

| Métrica | Valor |
|---|---|
| Tamaño del modelo | 5,53 GB |
| Tiempo hasta el primer token (TTFT) | 48 ms |
| Tokens generados por segundo | 19,96 token/s |
| Energía por token | 2,03 J/token |
| Energía total de GPU | 717,5 J (0,199 Wh) |
| Duración de la inferencia | 17,83 s |
| VRAM máxima utilizada | 5089 MB |
| RAM máxima utilizada | 1773 MB |
| Temperatura de CPU | 67,8 → 78,5 °C |
| Temperatura de GPU | 42 → 50 °C |

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 5,53 GB de pesos; pico medido de 5089 MB en GPU con llama.cpp.
- VRAM estimada para F16: 18,1 GB de pesos; el autor recomienda al menos ~24 GB de VRAM.
- GPU recomendadas: RTX 3060 (6 GB) funciona con Q4_K_M según mediciones del autor; para F16 se requiere hardware de gama alta (A100, H100, RTX 4090 o similar con 24 GB o más).
- Cabe en GPU de consumo: sí, la versión Q4_K_M cabe en GPUs con 6 GB de VRAM; la F16 no cabe en la mayoría de portátiles.
- Opciones de despliegue: llama.cpp (verificado por el autor), y por extensión otros motores compatibles con GGUF como Ollama o servidores basados en llama.cpp; no se documentan pruebas con vLLM o TGI.
- Latencia y throughput: TTFT de 48 ms y 19,96 tokens/s en RTX 3060 con Q4_K_M.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de comparación documentado es el propio modelo base BILGEM-AI/Bilge-9B-base en precisión F16 frente a la versión cuantizada Q4_K_M, con las diferencias de rendimiento recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- Conversión no oficial: el repositorio es un trabajo independiente y no está aprobado ni respaldado por TÜBİTAK BİLGEM.
- Idioma: solo se declara soporte de turco; no hay información sobre rendimiento en otros idiomas.
- Licencia: sujeta a la TÜBİTAK Bilge Topluluk Lisansı; es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial.
- Cuantización: el autor indica que, aunque los benchmarks muestran pérdidas inferiores a 1 punto, "se necesitan más pruebas" para confirmar la conservación de la precisión.
- Contexto y arquitectura: no se documenta la longitud de contexto ni detalles arquitectónicos, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Riesgo de alucinación: no se aportan datos específicos sobre tasas de alucinación; como modelo base, no se indica que haya pasado por ajuste de instrucciones o alineación.
- Rendimiento F16 en hardware modesto: el autor advierte que la versión F16 funciona muy lentamente en portátiles porque no cabe en su VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilknurkoparir/bilge-9b-base-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
