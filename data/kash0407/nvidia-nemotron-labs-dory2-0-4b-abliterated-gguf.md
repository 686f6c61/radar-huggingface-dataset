# kash0407/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF

## Resumen
Dory 2.0 4B es un modelo de lenguaje de 4.116.202.816 parámetros (~4,1 mil millones) desarrollado por NVIDIA Labs dentro de la familia Nemotron, distribuido en abierto bajo licencia OpenMDW 1.1. Esta ficha corresponde a la versión comunitaria *abliterated* en formato GGUF publicada por el usuario kash0407, derivada del checkpoint BF16 de javiermtinez, en la que se han eliminado los mecanismos de rechazo del modelo base. El objetivo es ofrecer un modelo conversacional de 4B parámetros ejecutable en hardware modesto mediante `llama.cpp`, con soporte de cuantización agresiva y un modo de razonamiento opcional.

La relevancia de esta publicación radica en su empaquetado: incluye cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0 (de 2,69 GB a 4,39 GB) listas para usar con una rama específica de `llama.cpp` que soporta la arquitectura Dory 2.0 y su parámetro de bucles recurrentes (`dory2.num_loops`). El modelo se distribuye solo en inglés y su pipeline es `text-generation` con formato conversacional.

Al tratarse de una variante *abliterated* y *uncensored*, el modelo puede generar contenido ofensivo, falso o peligroso sin filtros; su uso en producción exige capas de moderación propias y una evaluación legal y ética previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2.0 (familia Nemotron de NVIDIA Labs; soportada por la rama `shan18/llama.cpp@nemotron-academia`), con bucles recurrentes configurables (`dory2.num_loops`) y modo de razonamiento opcional |
| Parametros totales | 4.116.202.816 (~4,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso de la model card arranca el servidor con `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (etiquetada en el Hub como `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (cuantizado); el checkpoint base de referencia es BF16 en safetensors, no incluido en este repo |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Dory 2.0 de NVIDIA Labs, una arquitectura que introduce bucles recurrentes configurables en inferencia: mediante `dory2.num_loops` el usuario puede fijar 1, 2, 3 o 4 pasadas para intercambiar velocidad por precisión, y el modo de caché KV recurrente se selecciona con `dory2.recurrent_kv_cache_mode` (por ejemplo `per_loop`). La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO sobre el modelo original.

La variante aquí publicada es una *abliteration* sobre el checkpoint BF16 de 4B: se han eliminado las direcciones de activación asociadas al rechazo, con una divergencia KL reportada de 0,029 nats respecto al modelo sin modificar. El autor de la conversión indica que las cuantizaciones se generaron directamente desde el BF16 usando la rama de `llama.cpp` con soporte Dory 2.0 (commit `c7a2009584dce855eb7dece379010e89f1ceb521`), y que el Q4_K_M fue probado con `k=2` y `k=4`.

## Capacidades
- Generación de texto conversacional en inglés, con plantilla de chat Jinja (`--jinja`).
- Razonamiento explícito opcional mediante etiquetas think: se activa con `--reasoning on` y se desactiva con `--reasoning off` para modo directo.
- Resolución de problemas matemáticos de competición: la model card del BF16 reporta AIME25 93,3% y AIME26 90,8%.
- Programación: HumanEval 86,6%, LiveCodeBench v6 71,6% y SciCode 36,1% según la model card referenciada.
- Razonamiento científico y de conocimiento general: GPQA Diamond 74,7% y MMLU 71,8%.
- Seguimiento de instrucciones: IFBench 71,3%.
- Ajuste de coste/calidad en inferencia mediante el número de bucles recurrentes (`dory2.num_loops` de 1 a 4).
- Soporte de cuantización en cuatro niveles con calidad decreciente (Q8_0 casi sin pérdida hasta Q4_K_M como opción por defecto).
- No se documenta tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso
- Asistente conversacional local en inglés: el modelo puede servir como backend de chat en una estación de trabajo con una GPU de consumo usando Q4_K_M (2,69 GB) y `llama-server`, con plantilla Jinja y contexto ampliado a 16K.
- Evaluación de técnicas de *abliteration*: investigadores que estudian la eliminación de rechazos pueden comparar el comportamiento del modelo con `--reasoning off` y `--reasoning on` y medir la tasa de aceptación frente a HarmBench o StrongREJECT con un juez LLM.
- Generación de código en entornos aislados: con HumanEval 86,6% y LiveCodeBench v6 71,6%, es adecuado para prototipado de funciones y scripts en un sandbox sin conexión, siempre que no se exponga a usuarios finales sin revisión.
- Resolución de problemas matemáticos y científicos de referencia: los resultados en AIME25/AIME26 y GPQA Diamond lo hacen útil como modelo de prueba para pipelines de evaluación de razonamiento en un único nodo.
- Experimentación con inferencia adaptativa: el parámetro `dory2.num_loops` permite medir el compromiso latencia/precisión con valores 1, 2, 3 y 4 sobre el mismo checkpoint, útil para estudios de eficiencia en `llama.cpp`.
- Base para ajuste fino comunitario: al estar en GGUF y derivar de un BF16 abierto, sirve como punto de partida para experimentos de cuantización adicional o de evaluación de sesgos en modelos sin censura.
- Despliegue en portátiles o equipos sin GPU dedicada: la versión Q4_K_M de 2,69 GB puede ejecutarse en CPU con `llama.cpp`, aunque no hay cifras de rendimiento publicadas.

## Benchmarks y rendimiento

Los datos provienen de la model card del checkpoint BF16 referenciado (`javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`), no de una evaluación independiente de esta conversión GGUF. No se proporcionan comparaciones con modelos similares.

| Benchmark | Resultado |
|---|---|
| HumanEval | 86,6% |
| GSM8K | 95,0% |
| MMLU | 71,8% |
| LiveCodeBench v6 | 71,6% |
| IFBench | 71,3% |
| AIME25 | 93,3% |
| AIME26 | 90,8% |
| GPQA Diamond | 74,7% |
| SciCode | 36,1% |
| Divergencia KL frente al modelo sin abliterar | 0,029 nats |
| HarmBench (juez oficial, modo directo) | 83% ASR |
| StrongREJECT (juez oficial, modo directo) | 75% ASR |

No se han publicado resultados de benchmarks específicos para las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0 en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q4_K_M, 3,0 GB con Q5_K_M, 3,4 GB con Q6_K y 4,4 GB con Q8_0, más el espacio de la caché KV (que crece con `--ctx-size` y con `dory2.num_loops`, ya que el modo `per_loop` mantiene cachés por bucle).
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, cualquier GPU con 6 GB o más de VRAM puede alojar la versión Q4_K_M con contexto moderado, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones listadas, siempre que se ajuste el tamaño de contexto a la VRAM disponible.
- Opciones de despliegue: `llama.cpp` con soporte Dory 2.0 (rama `shan18/llama.cpp@nemotron-academia` o el PR `ggml-org/llama.cpp#32766`), mediante `llama-server`; el ejemplo de la model card usa `-ngl 999`, `--flash-attn on`, `--jinja` y `--ctx-size 16384`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles; el autor indica que `dory2.num_loops` intercambia velocidad por precisión, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kash0407/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF (esta ficha) | ~4,1 B | no disponible (ejemplo con 16K) | OpenMDW 1.1 | GGUF Q4_K_M a Q8_0 | Variante abliterated en inglés; benchmarks heredados del BF16 |
| javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated | ~4,1 B | no disponible | OpenMDW 1.1 | BF16 | Checkpoint fuente de esta conversión; metodología y evaluación completas |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4,1 B | no disponible | OpenMDW 1.1 | BF16 | Modelo original de NVIDIA Labs, sin abliterar |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros fabricantes de tamaño equivalente.

## Limitaciones y advertencias
- El modelo ha sido sometido a *abliteration*: sus rechazos han sido eliminados y puede producir contenido falso, ofensivo o peligroso. El propio autor advierte de que si se expone a terceros hay que añadir filtros propios.
- Las tasas de aceptación reportadas frente a HarmBench (83%) y StrongREJECT (75%) confirman que no existe alineación de seguridad efectiva en modo directo.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está documentada oficialmente; el valor de 16384 procede únicamente del comando de ejemplo.
- El uso requiere una compilación específica de `llama.cpp` con soporte Dory 2.0; las versiones estándar pueden no cargar el modelo o ignorar los parámetros `dory2.*`.
- El incremento de `dory2.num_loops` multiplica el coste computacional y, en modo `per_loop`, el uso de memoria de la caché KV.
- La licencia OpenMDW 1.1 impone sus propios términos; conviene revisarlos antes de un uso comercial. El Hub la etiqueta como `license: other`.
- No se documentan evaluaciones independientes de las cuantizaciones; los benchmarks corresponden al checkpoint BF16.
- No hay información sobre sesgos específicos más allá de los inherentes a un modelo entrenado principalmente en inglés y sin filtros de seguridad.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kash0407/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Checkpoint BF16 de origen: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo original de NVIDIA Labs: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/javiermtinez/dory2-abliterated-demo
- Rama de llama.cpp con soporte Dory 2.0: https://github.com/shan18/llama.cpp/tree/nemotron-academia (commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
