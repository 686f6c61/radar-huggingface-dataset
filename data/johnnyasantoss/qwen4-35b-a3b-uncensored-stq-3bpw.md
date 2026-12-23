# johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw

## Resumen
johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw es una cuantización de 3,0 bits por peso (Sushi STQ) de los expertos enrutados del modelo benthecarman/Qwen4-35B-A3B-uncensored v2, a su vez un finetune "uncensored" de Qwen/Qwen4-35B-A3B. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con 256 expertos enrutados más un experto compartido, top-8, 40 capas, contexto nativo de 1M tokens, codificador de visión, tabla PLE de n-gramas y cabeza MTP.

La relevancia de este pack reside en reducir los pesos residentes a 15,4 GB (frente a los 36,1 GB de la tabla PLE que se conserva intacta y que hace que el directorio ocupe 54 GB), permitiendo ejecutar un MoE de 35B en Apple Silicon con presupuesto de memoria ajustado mediante streaming de expertos desde SSD. El trunk denso se cuantiza a 8 bits GPTQ con grupo 64, mientras que los expertos enrutados usan un trellis `spec1` con K=3,0 y ventana 16. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), 40 capas, 256 expertos enrutados + 1 compartido, top-8 |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M nativo (configuración de ejemplo con --ctx-size 4096) |
| Tipos de cuantizacion | STQ 3,0 bpw en expertos enrutados (codebook spec1, ventana 16); GPTQ affine 8-bit grupo 64 en trunk y lm_head; torre de visión y routers/norms en BF16; tabla PLE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 bancos layer-*.safetensors, trunk-L*.safetensors, model-trunk-*, mtp-0.safetensors) para el motor sushi |

## Arquitectura y entrenamiento
El modelo base es un MoE de 35B con 40 capas, 256 expertos enrutados más un experto compartido y selección top-8, lo que da unos 3B de parámetros activos por token. Incluye un codificador de visión, una tabla PLE de n-gramas (160.003.584 filas × 128, 11 shards, 36,1 GB) y una cabeza MTP (multi-token prediction) que se sirve por defecto y que habilita decodificación especulativa. El finetune uncensored v2 de benthecarman actualiza 100 de 1.466 tensores (proyecciones lineales de atención) en un único redondeo fp64 para eliminar rechazos y pivotes de "safe-completion" en los niveles de esfuerzo low/high/xhigh/off; los 1.366 tensores restantes, incluidos todos los expertos enrutados, routers, hyper-connections, embeddings PLE, visión y MTP, son idénticos byte a byte al modelo original y están verificados con SHA-256 en MANIFEST.json.

La cuantización STQ se aplica a los 40 bancos de expertos enrutados (256 × gate/up/down por capa) mediante un Hessian rotado LDLQ construido sobre un corpus de calibración de 64k tokens (mezcla de prosa y código), buscado sobre el trellis `spec1` a K=3,0 con ventana 16. El trunk denso (atención, hyper-connections, experto compartido, gates, embedding, lm_head) se redondea con GPTQ capa a capa a 8 bits con grupo 64 sobre la misma calibración. La cabeza MTP se incluye en el pack con sus proyecciones densas en affine 8-bit grupo 64 y sus expertos en STQ. Los metadatos de cuantización quedan registrados en config.json (`expert_quant` y `quantization`).

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso, con niveles de esfuerzo configurables (low/high/xhigh/off).
- Capacidades de visión: pipeline image-text-to-text servido desde la torre de visión incluida en BF16.
- Decodificación especulativa mediante la cabeza MTP incluida y activada por defecto.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en la información).
- Tool calling y function calling: no disponible explícitamente en la model card.
- Comportamiento "uncensored": el finetune elimina rechazos y pivotes de safe-completion en los niveles de esfuerzo mencionados.
- Contexto largo: 1M tokens nativos, aunque la configuración de ejemplo usa 4096.

## Casos de uso
- Asistente conversacional local en Apple Silicon: con 15,4 GB de pesos residentes y un presupuesto de memoria de 20 GB o inferior, el motor sushi hace streaming de los expertos enrutados desde SSD, lo que permite servir un MoE de 35B en equipos con memoria unificada limitada.
- Atención al cliente multi-turno: el contexto nativo de 1M tokens permite mantener historiales largos de conversación sin truncar, y el modo conversacional del pipeline image-text-to-text admite entradas mixtas de texto e imagen.
- Análisis de documentos e imágenes: la torre de visión incluida en el pack permite tareas image-text-to-text (descripción, extracción de información de capturas o diagramas) sin cargar un modelo adicional.
- Generación de código y prosa con calibración específica: el corpus de calibración mezcla prosa y código, y la evaluación KLD del pack se hizo sobre 2 prompts de código y 2 de prosa, lo que lo hace adecuado para tareas de código y redacción técnica.
- Investigación sobre cuantización extrema: el pack sirve como referencia reproducible de STQ a 3 bpw con GPTQ 8-bit en el trunk, útil para estudiar el impacto de la cuantización en MoE con métricas KLD y top-1 frente al profesor BF16.
- Despliegue con decodificación especulativa: la cabeza MTP incluida permite acelerar la generación en el motor sushi sin un modelo draft separado.
- Escenarios que requieren menor tasa de rechazo: el finetune uncensored reduce los pivotes de safe-completion, útil en aplicaciones de investigación donde los rechazos interfieren con la tarea.

## Benchmarks y rendimiento
La model card reporta una comparación de KLD frente al profesor BF16 (benthecarman/Qwen4-35B-A3B-uncensored v2, NLL estricto medio 0,188) con el conjunto `standard4` (2 prompts de código + 2 de prosa, 512 tokens, top-k 10), medido en Apple Silicon con sushi v1.9.2 a ctx-size 8192 y presupuesto de memoria de 20 GB, sin MTP. El autor advierte que es una comparación de cribado, no un benchmark de release.

| Pack / modelo | Rol | KV | KLD medio | KLD medio hasta EOS | Top-1 | Top-1 hasta EOS |
|---|---|---|---:|---:|---:|---:|
| Este pack (STQ 3bpw) | esta cuantización | bf16 (off) | 0,06628 | 0,09647 | 93,55% | 90,60% |
| Este pack (STQ 3bpw) | esta cuantización | affine-8 (serving) | 0,06681 | 0,09683 | 93,51% | 90,37% |
| Modelo base (BF16 v2) | base / profesor | — | 0 (referencia) | 0 | 100% | 100% |
| Pack STQ de referencia upstream (beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw, censurado) | referencia de la familia upstream, no baseline | bf16 (off) | 0,06427 | 0,07418 | 93,65% | 92,89% |

Notas del autor: la fila del pack de referencia corresponde a un release comunitario del modelo censurado con otro esquema de cuantización (`pair1` K=4 en expertos + `spec1` K=6 en trunk) evaluado contra un fixture de profesor v1 (NLL estricto medio 0,212), por lo que no es una comparación equivalente. El upstream publica evaluaciones propias en BF16, FP8 y NVFP4, que no son mediciones de este pack STQ 3bpw. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pesos residentes: 15,4 GB; directorio en disco: 54 GB (incluye la tabla PLE de 36,1 GB sin cuantizar).
- Memoria recomendada: `--memory-budget-gb 20` (o inferior) hace streaming de los expertos enrutados desde SSD cuando la memoria está limitada; es la configuración usada en las mediciones.
- Plataforma objetivo: Apple Silicon mediante el motor sushi (v1.9.2+ con arquitectura `qwen4_moe`).
- GPU recomendadas: no disponible (el pack está escrito para sushi en Apple Silicon; no se documentan GPU NVIDIA).
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (STQ 3bpw) | 35B MoE, ~3B activos | 1M nativo | STQ 3 bpw expertos + GPTQ 8-bit trunk | Apache-2.0 | Hugging Face, motor sushi |
| benthecarman/Qwen4-35B-A3B-uncensored v2 (BF16) | 35B MoE, ~3B activos | 1M nativo | BF16 | Apache-2.0 | Hugging Face |
| beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw (censurado) | 35B MoE, ~3B activos | 1M nativo | `pair1` K=4 expertos + `spec1` K=6 trunk | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (upstream) | 35B MoE, ~3B activos | 1M nativo | BF16, FP8, NVFP4 | no disponible | Hugging Face |

El pack de referencia beamster logra KLD medio 0,06427 y top-1 93,65% frente a 0,06628 y 93,55% de este pack, pero se evaluó contra un profesor v1 con distinto fixture y es el modelo censurado, por lo que no es una comparación equivalente según el autor.

## Limitaciones y advertencias
- El pack solo está soportado por el motor sushi en Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El directorio ocupa 54 GB en disco por la tabla PLE sin cuantizar; con presupuesto de memoria inferior a 15,4 GB se depende del streaming de expertos desde SSD, lo que afecta a la latencia.
- La evaluación de calidad es un cribado con 4 prompts (`standard4`), no el conjunto de release (`code8-prose8 16x512`), y no incluye benchmarks estándar.
- El finetune "uncensored" elimina rechazos y pivotes de safe-completion, lo que incrementa el riesgo de generar contenido no filtrado; requiere controles propios en producción.
- Riesgo de alucinación: no disponible (no se reportan tasas).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se declara cobertura multilingüe.
- Licencia Apache-2.0 heredada del modelo base; el pack de referencia upstream no declara licencia en la información disponible.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 35B proviene del nombre del modelo base.
- La cuantización a 3 bpw en expertos introduce deriva medible (KLD medio 0,066 frente al profesor) que puede afectar a tareas sensibles a la precisión.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw
- Modelo base (uncensored v2): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack STQ de referencia (censurado): https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Motor de inferencia sushi: https://github.com/ddalcu/mlx-serve
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
