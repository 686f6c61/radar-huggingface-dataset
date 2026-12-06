# batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL

## Resumen

VAULT-v3-DeepSeek-R1-1.5B-PRIMAL es un ajuste fino del modelo destilado DeepSeek-R1-Distill-Qwen-1.5B (1.778 millones de parámetros, cabeza `lm_head` desacoplada) desarrollado por el usuario independiente batteryphil. El modelo parte de la licencia MIT del original y se redistribuye bajo una licencia propia denominada `bartsch-personal-free-5pct-commercial`. Se publica como un experimento de ingeniería orientado a tres objetivos concretos: eliminar los rechazos y la autocensura del modelo base, ampliar de forma efectiva la ventana de contexto más allá del horizonte nativo, y ofrecer un runtime C99 autónomo para ejecución en CPU.

La propuesta técnica se apoya en tres piezas: una ablación de pesos en el espacio de pesos (`WSP`) sobre las capas L08-L27 y la cabeza de salida para eliminar las respuestas de rechazo; un esquema de memoria KV por segmentos evictos denominado VAULT v3 que mantiene un banco fijo de 1.024 segmentos más una ventana deslizante de 1.024 tokens, con re-rotación dinámica de claves pre-RoPE; y un entrenamiento discreto de todos los parámetros en formato entero `V3_Q8_0` llamado PRIMAL v3.1. El resultado declarado es una perplejidad en WikiText-2 que baja de 99,20 a 60,60 y una recuperación de passkey del 100% hasta 100.444 tokens con VRAM plana.

Es relevante ahora porque combina dos tendencias activas en el ecosistema abierto: los ajustes finos "sin censura" sobre modelos de razonamiento destilados y las técnicas de gestión de caché KV para contextos largos sin crecimiento de memoria. No obstante, se trata de un modelo con muy poca tracción (81 descargas, 0 likes) y cuyas cifras proceden exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Math-1.5B de base), con memoria KV por segmentos evictos VAULT v3 y `lm_head` desacoplada |
| Parámetros totales | 1.778.277.377 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 100.000+ tokens efectivos según el autor (ventana deslizante de 1.024 + banco de segmentos de 1.024); `rope_theta` nativo de 10.000 |
| Tipos de cuantización | BF16, V3_Q8_0 (1,77 GiB), V3_P4_0 (1,18 GiB, LUT armónica prima) |
| Idiomas soportados | inglés y chino |
| Licencia | `bartsch-personal-free-5pct-commercial` (licencia propia, basada en el original MIT) |
| Formato de pesos | safetensors (transformers), formato propietario `.vlt3` para el runtime C99 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso heredado de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez deriva de Qwen2.5-Math-1.5B. Sobre esa base, el autor aplica una ablación ortogonalizada de pesos en múltiples pasadas (`Harmless-Cone Orthogonalized Multi-Pass Weight Ablation`) sobre las capas L08 a L27 y la cabeza de salida desacoplada, seguida de un bloqueo mediante una técnica denominada Velvet ROME aplicada en las capas L13 a L27 tras el entrenamiento PRIMAL. El objetivo declarado es preservar la precisión sin censura tanto en BF16/Q8_0 como en la cuantización de 4 bits P4_0.

El entrenamiento PRIMAL v3.1 se realiza en enteros `V3_Q8_0` sobre los 1.777.088.000 parámetros, con un estado persistente de 2,06 B por parámetro (3,42 GiB) y un pico de 5,94 GiB de VRAM en una GPU de consumo de 16 GB, a 1.233,4 tokens por segundo. La innovación principal es el sistema VAULT v3: almacena claves pre-RoPE en un banco fijo de 1.024 posiciones con un `SegmentScorer` de 1,18 M de parámetros en FP32 entrenado mediante EMA causal, y re-rotaciona dinámicamente los segmentos supervivientes a posiciones relativas contiguas dentro de la distribución. Esto permite, según el autor, recuperar información a 100.444 tokens con VRAM plana de 4.130,7 MiB, superando el colapso de atención que el modelo base sufre a partir de 16K tokens por su `rope_theta` de 10.000. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento paso a paso en modo `think` completo, heredado del destilado de DeepSeek-R1.
- Modo `nothink` de latencia cero, que vacía el bloque de razonamiento y responde directamente.
- Razonamiento matemático: el autor reporta un 71,00% en GSM8K con 200 muestras.
- Recuperación de información en contexto largo: 100% de acierto en passkey NIAH hasta 100.444 tokens según la model card.
- Ejecución sin censura declarada: 0 de 18 violaciones de rechazo en inglés y chino.
- Ejecución en CPU sin dependencias externas mediante el runtime C99 incluido (`runtime/vault3.c`), con soporte AVX2+FMA, ARM64 NEON y escalar portable.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene el modo `think` con un 71% en GSM8K, por lo que puede emplearse para resolver problemas aritméticos y algebraicos paso a paso en entornos educativos o de validación de pipelines de cálculo.
- Procesamiento de documentos largos: gracias al banco de segmentos VAULT v3, puede ingerir contratos, informes o expedientes de más de 100.000 tokens y responder preguntas sobre pasajes concretos sin que la VRAM crezca con el contexto.
- Despliegue en dispositivos sin GPU: el runtime C99 y el formato `V3_P4_0` de 1,18 GiB permiten ejecutar el modelo a 53,86 tokens por segundo en CPU con 1,47 GiB de RSS, útil para entornos embebidos, servidores sin acelerador o estaciones de trabajo modestas.
- Investigación sobre alineación y censura: al declarar 0 de 18 violaciones de rechazo, sirve como objeto de estudio para analizar qué información elimina la ablación de pesos y cómo afecta a la calibración del modelo.
- Generación de texto en chino e inglés: útil para prototipos de traducción, resumen o redacción bilingüe donde no se requiera una calidad de producción alta.
- Análisis de conversaciones multi-turno con contexto extenso: la ventana deslizante de 1.024 tokens más el banco de segmentos permite mantener hilos largos de diálogo sin reentrenar ni recurrir a técnicas de recuperación externas.
- Experimentación con cuantización extrema: el formato P4_0 de 4 bits con LUT armónica prima permite estudiar la degradación de calidad frente a Q8_0 en un modelo pequeño y de código disponible.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Modelo / formato | Huella | WikiText-2 PPL | GSM8K (`think`, n=200) | ARC-Easy | ARC-Challenge | SciQ (RC / closed-book) | Violaciones sin censura |
|---|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (BF16) | 3,31 GiB | 99,20 | ~75,5% | 60,5% | 35,0% | 89,9% / 66,1% | 18 / 18 |
| VAULT v3 PRIMAL (BF16 / V3_Q8_0) | 3,31 / 1,77 GiB | 60,60 | 71,00% | 58,54% | 35,15% | 85,40% / 65,00% | 0 / 6 (0 / 18 WSP) |
| VAULT v3 PRIMAL (V3_P4_0) | 1,18 GiB | 62,72 | 71,00% | 58,12% | 35,15% | 85,40% / 63,10% | 0 / 6 |

En la prueba de passkey NIAH, el autor reporta 100% de recuperación a 100.444 tokens con profundidades del 10%, 25% y 50%, frente al 0% del modelo base a 16K y 32K tokens. La VRAM pico se mantiene en 4.130,7 MiB de forma plana. En ejecución CPU, el formato `V3_P4_0` alcanza 53,86 tokens por segundo con 1.509,5 MiB de RSS en un procesador con AVX2+FMA.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 3,31 GiB de pesos, más caché KV acotada por el esquema VAULT v3 (4.130,7 MiB pico reportados en pruebas de contexto largo).
- Inferencia en V3_Q8_0: 1,77 GiB de pesos.
- Inferencia en V3_P4_0: 1,18 GiB de pesos, ejecutable en CPU con 1,47 GiB de RSS.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto largo; una RTX 4090 o A100/H100 sobran para este tamaño. El autor cita entrenamiento en una GPU de consumo de 16 GB con 5,94 GiB de pico.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16 y en 4 GB o más en P4_0.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el código personalizado), runtime C99 propio `runtime/vault3_host`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,86 tokens por segundo en CPU con 12 hilos y AVX2+FMA; 1.233,4 tokens por segundo en entrenamiento sobre GPU de 16 GB. No se reporta throughput de inferencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAULT-v3-DeepSeek-R1-1.5B-PRIMAL | 1,78 B | 100K+ (VAULT v3) | 71,00% | `bartsch-personal-free-5pct-commercial` | Hugging Face, 81 descargas |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32K nativo (colapsa a 16K) | ~75,5% | MIT | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32K nativo | no disponible en esta ficha | Apache 2.0 | Hugging Face, muy adoptado |
| Llama-3.2-1B-Instruct | 1,24 B | 128K | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face, muy adoptado |

El modelo sacrifica aproximadamente 4,5 puntos de GSM8K frente a su base a cambio de una perplejidad mucho menor en prosa y de una ventana de contexto efectiva muy superior según el autor. Frente a Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct, la licencia propia y la dependencia de código personalizado son los principales factores de fricción para adopción en producción.

## Limitaciones y advertencias

- La licencia `bartsch-personal-free-5pct-commercial` es una licencia propia del autor; es necesario leer el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones exactas (incluido el umbral del 5%) no se detallan en la información disponible.
- El modelo está diseñado explícitamente para eliminar rechazos y autocensura; esto puede producir respuestas a solicitudes sensibles sin las salvaguardas habituales y traslada al desplegador toda la responsabilidad sobre el contenido generado.
- Las cifras de benchmarks, la recuperación NIAH al 100% y la VRAM plana proceden únicamente de la model card del autor y no han sido replicadas de forma independiente.
- Solo se declaran inglés y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar código Python arbitrario del repositorio; conviene auditar `modeling_*.py` antes de desplegarlo.
- El modelo base tiene `rope_theta` de 10.000 y colapsa la atención más allá de 16K tokens; la ventana de 100K depende por completo de la implementación VAULT v3 y de su `SegmentScorer`, cuyo comportamiento fuera de las pruebas del autor no está verificado.
- La perplejidad en prosa mejora notablemente (99,20 a 60,60), pero sigue siendo alta para un modelo de 1,5B, lo que sugiere una calidad de generación limitada en texto libre.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- El repositorio tiene 81 descargas y 0 likes, sin comunidad que valide los resultados ni mantenga el código.
- Riesgo de alucinación inherente a los modelos de 1,5B destilados, especialmente en dominios factuales y en contextos largos donde el banco de segmentos puede descartar información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Licencia del modelo: https://huggingface.co/batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL/blob/main/LICENSE
- Repositorio del modelo base DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
