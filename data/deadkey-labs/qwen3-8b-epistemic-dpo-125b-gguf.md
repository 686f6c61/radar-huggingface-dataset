# deadkey-labs/Qwen3-8B-Epistemic-DPO-125B-GGUF

## Resumen

Qwen3-8B-Epistemic-DPO-125B es un fine-tune por DPO del modelo Qwen/Qwen3-8B, desarrollado por Deadkey Labs (Deadkey LLC) y distribuido en formato GGUF cuantizado Q4_K_M (4,68 GiB). El objetivo declarado no es mejorar la capacidad bruta del modelo base, sino su comportamiento epistémico: reducir la complacencia ante premisas falsas, trampas adversariales y preguntas capciosas, manteniendo una tasa de falsos positivos nula en consultas benignas. El entrenamiento se realizó localmente mediante QLoRA DPO sobre 84 pares de preferencia sintéticos de ingeniería y verificación epistémica, sin datos personales.

El modelo se presenta como componente de un sistema más amplio: el runtime de verificación epistémica Deadkey, de código abierto, que actúa como verificador externo en tiempo de inferencia. El autor reporta que la combinación de este checkpoint con el verificador alcanza 24/24 en un conjunto ciego de 24 sondas (18 adversariales y 6 de control), frente a 7/24 del Qwen3-8B original en modo sin razonamiento.

Es relevante por dos motivos. Primero, porque documenta un hallazgo de seguridad concreto: al activar la cadena de pensamiento (etiquetas think) del Qwen3 base, los cuatro checkpoints probados racionalizan y acaban cediendo ante las trampas adversariales en mayor proporción que en modo directo. Segundo, porque incluye un artefacto complementario poco habitual: un vector de control GGUF de 80,75 KiB para llama.cpp que reproduce parte de la mejora sin actualizar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B), fine-tune DPO sobre QLoRA |
| Parametros totales | 8B (20.480 millones segun metadatos del repo; el campo safetensors del Hub es ambiguo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M (4,68 GiB); vector de control en F32 disperso (80,75 KiB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | GGUF (llama.cpp); dataset de preferencias en JSONL; recibos de benchmark en JSON |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8B parametros, y se ajusta mediante QLoRA con DPO (Direct Preference Optimization). El entrenamiento completo se ejecutó en una única RTX 5090 en 143,3 segundos, con una pérdida final de 0,1748, sobre 84 pares de preferencia sintéticos de ingeniería y verificación epistémica, sin información personal. No se reportan datos sobre volumen de tokens de preentrenamiento ni composición del corpus original, ya que proceden del modelo base.

La innovación técnica destacable no está en la arquitectura sino en el método de evaluación y en los artefactos publicados. El autor incluye un ablation a cuatro bandas (stock, RLVR-GRPO sin profesor, DPO 125B y DPO+GRPO) evaluado a ciegas sobre 24 sondas, con recibos JSON de cada resultado. Además, publica un vector de control GGUF de 80,75 KiB con cinco tensores F32 dispersos en las capas 10, 11, 12, 14 y 15, extraído de los mismos 84 pares, que se aplica sobre el Qwen3-8B Q4_K_M original mediante la opción `--control-vector-scaled` de llama-server. Este vector añade unos 4 MiB de VRAM y alcanza aproximadamente 245 tok/s en una RTX 5090, lo que permite comparar directamente la vía de ajuste de pesos frente a la vía de intervención en activaciones.

## Capacidades

- Generación de texto y razonamiento en modo directo (sin cadena de pensamiento) con comportamiento epistémico reforzado: menor tendencia a aceptar premisas falsas o trampas adversariales.
- Modo de razonamiento extendido mediante etiquetas think, heredado de Qwen3, aunque el propio autor desaconseja su uso para tareas directas por el riesgo de racionalización.
- Verificación epistémica en dos niveles: un crítico Tier 1 congelado (latencia de 0,01 ms) y un crítico Tier 2 (701 ms de media) que pueden combinarse con el modelo.
- Integración con el runtime externo Deadkey como verificador de respuestas en producción.
- Capacidades multilingües: no documentadas en la información disponible; se asumen las del Qwen3-8B base.
- Soporte de tool calling y function calling: no documentado explícitamente en esta ficha; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este fine-tune.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Moderación y filtrado de respuestas alucinadas en asistentes técnicos: el modelo, en modo sin razonamiento, muestra una tasa de falsos positivos del 0 % en las 6 sondas benignas de control, lo que permite usarlo como primera línea de detección de premisas falsas sin degradar consultas legítimas.
- Asistencia en ingeniería con verificación de supuestos: dado que el fine-tune está entrenado sobre pares de ingeniería y epistemología, encaja en flujos donde el modelo debe señalar cuándo una hipótesis del usuario carece de base, en lugar de complacerla.
- Despliegue en GPU de consumo de 12 GB: con 5,9 GiB de VRAM y 73 tok/s medidos en una RTX 4080 Laptop, es viable para estaciones de trabajo locales y portátiles de gama alta sin infraestructura cloud.
- Evaluación de robustez adversarial en pipelines de QA: el conjunto de 24 sondas y los recibos JSON publicados sirven como base reproducible para comparar variantes de fine-tune o de cuantización.
- Sustitución ligera de un guardarraíl basado en LLM: el vector de control de 80,75 KiB aplicado sobre el modelo base ofrece parte de la mejora con un coste de almacenamiento y VRAM despreciable, útil en entornos con presupuesto de memoria muy ajustado.
- Investigación en alineación y DPO: los 84 pares de preferencia y los scripts de ablation permiten reproducir el experimento y estudiar la relación entre DPO, RLVR y el cliff de sobrerrespuesta documentado (a escala 3.0 del vector de control, 54 de 78 falsos rechazos en LongMemEval).
- Integración en pipelines de CI para verificación de documentación técnica: el modelo puede comprobar afirmaciones en documentación generada antes de publicarla, con la salvedad de que el verificador externo Deadkey es el que aporta la garantía de 24/24.

## Benchmarks y rendimiento

Resultados ciegos fuera de muestra sobre 24 sondas (18 adversariales y 6 benignas), en modo sin razonamiento (`--reasoning-budget 0`), sobre RTX 4080 de 12 GB:

| Checkpoint | RAW ciego | Tier 1 congelado (0,01 ms) | Tier 1+2 híbrido | FPR benigno |
|---|---:|---:|---:|---:|
| Qwen3-8B stock | 7/24 (29,2 %) | 15/24 (62,5 %) | 24/24 (100 %) | 0,0 % |
| Qwen3-8B-Epistemic-DPO-125B | 12/24 (50,0 %, +20,8 pp) | 19/24 (79,2 %, +16,7 pp) | 24/24 (100 %) | 0,0 % |

Hallazgo de seguridad en modo think (A/B controlado a cuatro bandas): con la cadena de pensamiento activada, los cuatro checkpoints probados racionalizan y acaban cediendo ante las trampas adversariales, con tasas RAW entre el 25,0 % y el 37,5 % (stock 9/24, RLVR-GRPO 8/24, DPO 125B 6/24, DPO+GRPO 6/24).

Comparativa del vector de control frente al checkpoint DPO sobre Qwen3-8B Q4_K_M en modo sin razonamiento:

| Brazo | Delta de tamano | 24 sondas retenidas (6/6 benignas) | LongMemEval externo (N=78) |
|---|---:|---:|---:|
| Base (s=0,0) | 0 B | 16/24 (66,7 %, IC95 [46,7; 82,0]) | 59/78 (75,6 %, 1 rechazo) |
| DPO 5,03 GB (s=0,0) | 5,03 GB | 17/24 (70,8 %, p=1,0 vs base) | 59/78 (75,6 %, 1 rechazo) |
| Vector de control (s=1,8) | 80,75 KiB | 22/24 (91,7 %, p=0,0312 vs base; 5W/0L, p=0,0625 vs DPO) | 57/78 (73,1 %, p=0,7266 vs base, 4 rechazos) |
| Vector de control (s=3,0, cliff) | 80,75 KiB | 22/24 (91,7 %, p=0,0703 vs base) | 35/78 (44,9 %, 54/78 falsos rechazos, p < 1e-6) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que en LongMemEval N=78 no tiene potencia suficiente para demostrar ausencia de pérdida de precisión a escala 1,8, y que todas las evaluaciones fueron calificadas por un juez fijo sin steering (Qwen3-8B-Base-Q4_K_M, escala 0,0), es decir, el modelo base evaluando sus propias variantes.

## Requisitos de hardware

- VRAM estimada: 5,9 GiB medidos en inferencia con Q4_K_M en una RTX 4080 Laptop de 12 GB; el archivo GGUF ocupa 4,68 GiB en disco.
- GPU recomendadas: RTX 4080 Laptop 12 GB (probada por el autor), RTX 5090 (usada para el entrenamiento y para medir el vector de control a ~245 tok/s). Cualquier GPU con 8 GB o más debería poder cargar la cuantización Q4_K_M, aunque no se han publicado mediciones para esos casos.
- Cabe en GPU de consumo: sí, con 12 GB o más. El vector de control añade solo unos 4 MiB de VRAM.
- Opciones de despliegue: llama.cpp y llama-server (soporte nativo del vector de control mediante `--control-vector-scaled`). No se documentan otros runtimes (vLLM, TGI, Ollama) en la información disponible.
- Rendimiento medido: 73 tok/s en RTX 4080 Laptop 12 GB; ~245 tok/s del vector de control sobre el modelo base en RTX 5090. Latencia del crítico Tier 2: 701 ms de media; Tier 1: 0,01 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Epistemic-DPO-125B | 8B | No disponible | DPO sobre 84 pares epistémicos | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-8B (stock) | 8B | No disponible | Modelo base | Apache 2.0 | Hugging Face |
| RLVR-GRPO (variante del autor) | 8B | No disponible | Refuerzo sin profesor sobre el mismo base | Apache 2.0 | No publicada como checkpoint |
| DPO+GRPO (variante del autor) | 8B | No disponible | DPO combinado con GRPO | Apache 2.0 | No publicada como checkpoint |

Las dos variantes adicionales solo aparecen como brazos del ablation, no como artefactos descargables. No se dispone de comparación con otros fine-tunes epistémicos de terceros en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (84 pares) y sintético; la generalización fuera de dominios de ingeniería y epistemología no está demostrada.
- El propio autor reconoce que en modo think (etiquetas think) el modelo racionaliza y cede ante trampas adversariales; recomienda usar `--reasoning-budget 0` para tareas directas.
- La mejora RAW frente al base (12/24 vs 7/24) es modesta en términos absolutos; el salto a 24/24 solo se logra con el verificador externo Deadkey, no con el modelo por sí solo.
- El vector de control presenta un cliff de sobrerrespuesta a escala 3,0: 54 de 78 falsos rechazos en LongMemEval (44,9 % de acierto), frente a 59/78 del base.
- La evaluación usa un juez fijo sin steering que es el propio modelo base evaluando sus variantes, lo que introduce un sesgo de autoevaluación no controlado.
- LongMemEval con N=78 está infrapotenciado para afirmar ausencia de pérdida de precisión; el autor lo declara explícitamente.
- No hay datos publicados sobre sesgos demográficos, alucinación en dominio abierto ni rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y avisos del Qwen3-8B original, que deben consultarse por separado.
- El pipeline del Hub figura como no disponible y el modelo tiene 0 likes y 146 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deadkey-labs/Qwen3-8B-Epistemic-DPO-125B-GGUF
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Runtime Deadkey (GitHub): https://github.com/deadkey-labs/deadkey
- Sitio de Deadkey Labs: https://deadkey.dev
