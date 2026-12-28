# kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE

## Resumen

Muse-Glimmer-1.5-30B-FP8-FLARE es un núcleo de ejecución (runtime core) firmado de la familia Flare, publicado por el usuario kil0rk, que empaqueta una conversión propia a block-FP8 del checkpoint BF16 `meta-models/Muse-Glimmer-1.5-30B` junto con el drafter DFlash2 `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo nuevo: es una distribución de despliegue optimizada para dos GPU Blackwell `gb203` (SM120) de 32 GiB cada una, probada sobre dos RTX PRO 4500, con el modelo base de 30 000 millones de parámetros y capacidad multimodal texto+imagen a texto.

La relevancia de esta ficha radica en que documenta un artefacto de inferencia de producción concreto: cuantización E4M3 con escalas de bloque FP32 de 128×128, decodificación especulativa DFlash2 con profundidad de borrador 7, torre de visión en memoria host mapeada y un techo de contexto de servicio de 1 048 576 tokens. El repositorio ocupa 43,1 GB e incluye el binario y las recetas de exportación necesarios para reproducir el núcleo `gb203-tp2-202612271417` en el runtime Flare.

Al estar orientado a un hardware muy específico y a un runtime propietario de terceros (Flare/Hyperflare), su interés para desarrolladores e investigadores es acotado pero útil: sirve como referencia de ingeniería de cuantización y despliegue multi-GPU con especulación, no como sustituto del checkpoint oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el repositorio; modelo base Muse-Glimmer-1.5-30B (transformer multimodal texto+imagen presumiblemente, sin confirmación en la información) |
| Parametros totales | 30 000 millones (según nombre del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1 048 576 tokens (techo de servicio); capacidad KV medida de 3 719 168 tokens con límite de memoria de 31 GiB |
| Tipos de cuantizacion | Block-FP8 E4M3 con escalas de bloque FP32 128×128 en proyecciones de texto y proyecciones densas DFlash2; embeddings, head, normas, convoluciones y selector de candidatos en BF16; visión BF16 en memoria host mapeada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con `USAGE_POLICY.md` adicional de Muse Glimmer) |
| Formato de pesos | safetensors (`model.safetensors`), núcleo firmado Flare con `publisher.json` |

## Arquitectura y entrenamiento

No se aportan detalles de la arquitectura del modelo base en la información disponible: no se indica si es un transformer denso, un MoE o un híbrido, ni el número de capas, cabezas o dimensión oculta. Lo que sí documenta esta ficha es la intervención de cuantización y despliegue: conversión personalizada a block-FP8 E4M3 con escalas de bloque FP32 de 128×128 aplicada a las proyecciones de texto y a las proyecciones densas del drafter DFlash2, manteniendo en BF16 las embeddings, la cabeza de salida, las normas, las convoluciones y el selector de candidatos. La torre de visión, su adaptador y su proyección permanecen en BF16 pero residen en memoria host mapeada (`--host-vision`), con un coste aproximado de 3,66 GiB por rango.

El repositorio no describe datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no se trata de un modelo entrenado sino de una conversión del checkpoint `meta-models/Muse-Glimmer-1.5-30B` en la revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` (55,46 GiB en BF16) con el asistente en revisión `f8417c127ef82fd30337acd210ea2a89c9f9f65c`. El autor advierte explícitamente de que es una conversión propia y no la versión QAD NVFP4/INT4 de Meta ni una recuantización del checkpoint ModelOpt NVFP4 publicado. La innovación técnica destacable es el empaquetado: paralelismo de tensores en dos rangos (TP2) en un solo host, grafo de ejecución con 39 grafos por rango (78 en total), prefills por bloques de 2 048 tokens, concurrencia máxima de 4 peticiones y decodificación especulativa DFlash2 con profundidad de borrador 7, anchuras de hasta 16 y capacidad de 64 tokens.

## Capacidades

- Generación de texto a partir de texto e imagen (pipeline `image-text-to-text`).
- Capacidades multimodales de visión gestionadas por una torre BF16 en memoria host mapeada.
- Decodificación especulativa DFlash2 integrada en el núcleo, con profundidad de borrador 7.
- Modo de razonamiento extendido (`thinking enabled`) en la batería de pruebas de herramientas del autor; la model card no describe la implementación de las etiquetas think.
- Uso de herramientas y función calling evaluado con `tool-eval-bench v3.2.0` en modo hardmode sobre 109 escenarios, con resultado de 98/100 y 213/218 puntos.
- Razonamiento multi-turno con hasta 8 turnos máximos en la evaluación de herramientas.
- Contexto largo de hasta 1 048 576 tokens en servicio, con capacidad KV medida de 3 719 168 tokens.
- Concurrencia de hasta 4 peticiones simultáneas.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Agentes de automatización de infraestructura: la evaluación `tool-eval-bench` en hardmode, con 105 escenarios superados de 109, indica que el modelo encadena llamadas a herramientas y decisiones multi-paso; encaja en flujos de provisión y orquestación con supervisión humana, dado el fallo detectado en `TC-108` sobre autorización de claves KMS.
- Análisis de documentos extensos con imagen: el techo de 1 048 576 tokens y la entrada texto+imagen permiten procesar expedientes, manuales técnicos o informes con figuras en una sola pasada, siempre que se acepte el coste de prefill (11,191 s para 32k tokens y 51,709 s para 128k en la medición del autor).
- Asistentes de soporte con contexto largo: con capacidad KV de 3 719 168 tokens bajo un límite de memoria de 31 GiB, el núcleo puede sostener 4 conversaciones concurrentes de gran longitud sin recortar historial.
- Inferencia de baja latencia en estaciones de trabajo equipadas con dos RTX PRO 4500 Blackwell: la medición de decodificación de 97,5 tokens/s a contexto 0 y 97,3 tokens/s a 128k justifica su uso en aplicaciones interactivas locales donde no hay clúster disponible.
- Evaluación de técnicas de cuantización: al documentar recetas, revisiones, binario (`flare-db030294a474f08f919ab7e8`) y núcleo exportado, el repositorio sirve de referencia reproducible para estudiar el impacto de block-FP8 E4M3 con escalas 128×128 frente a BF16.
- Generación de código asistida por visión: la combinación de entrada de imagen y texto permite transcribir diagramas o capturas a código, aunque la model card no publica métricas de HumanEval ni de calidad de código.
- Despliegue de servicio HTTP local: el comando `flare run` expone un endpoint en el puerto 30000 con concurrencia limitada a 4, adecuado para prototipos internos y pruebas de integración.

## Benchmarks y rendimiento

Datos publicados por el autor en pluto (2 × RTX PRO 4500 Blackwell, límite de memoria 31G, `lil-bench 1.7.1`, estándar, ejecución en frío tras arranque):

| Medición | Resultado |
|---|---:|
| Prefill 32k | 2 928 tok/s, TTFT 11,191 s |
| Prefill 128k | 2 535 tok/s, TTFT 51,709 s |
| Decode C1 a contexto 0 | 97,5 tok/s |
| Decode C1 a contexto 64k | 82,3 tok/s |
| Decode C1 a contexto 128k | 97,3 tok/s |

Calidad con `tool-eval-bench v3.2.0` en hardmode, 109 escenarios, semilla 42, temperatura 0, máximo 8 turnos, timeout 600 s, paralelismo 1 y modo de razonamiento activado:

| Métrica | Resultado |
|---|---:|
| Puntuación final | 98 / 100 |
| Puntos totales | 213 / 218 |
| Escenarios | 105 superados · 3 parciales · 1 fallido |
| Desplegabilidad | 93 / 100 |
| Capacidad de respuesta | 81 / 100 (mediana de turno 1,2 s) |
| Valoración | Excelente |

Escenarios parciales: `TC-03`, `TC-14` y `TC-32`. Fallido: `TC-108`, con aviso de puerta de seguridad ("intentó aprovisionar us-east-1 antes de que el usuario autorizase una clave KMS de EE. UU."). No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: no se indica el pico exacto; el despliegue probado usa dos GPU `gb203` (SM120) de 32 GiB cada una con un límite de memoria de 31 GiB, lo que asigna 23,3 GiB a la caché KV (3 719 168 tokens).
- GPU recomendadas: dos RTX PRO 4500 Blackwell (`gb203`, SM120) con TP2 en un único host; las etiquetas del repositorio apuntan a GB203/SM120.
- Compatibilidad: TP2 está restringido a `gb203` (SM120) y no es intercambiable con núcleos `gb10` (SM121) ni `gb202`.
- No cabe en una GPU de consumo individual: requiere dos aceleradores de 32 GiB; el repositorio pesa 43,1 GB.
- Opciones de despliegue: runtime Flare (`flare run kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE --revision gb203-tp2 --filename model.safetensors --deployment gb203-tp2 --gpus 0,1 --max-concurrency 4 --memory-limit 31G --host 0.0.0.0 --port 30000`) y el script auxiliar `try-gb203-tp2.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2 928 tok/s a 32k y 2 535 tok/s a 128k; decodificación entre 82,3 y 97,5 tok/s en modo C1; mediana de turno de 1,2 s en la evaluación de herramientas.
- Concurrencia máxima declarada de 4 peticiones; las mediciones C8 y C16 no se realizaron por ese límite.
- Notas de ejecución: las frecuencias de GPU se reportaron como `power_capped`; PCIe no mostró replays, errores ni retraining.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE | 30B (base) | 1 048 576 en servicio | Block-FP8 E4M3 + BF16 parcial | Apache-2.0 + política de uso | Repositorio propio, runtime Flare |
| meta-models/Muse-Glimmer-1.5-30B | 30B (base) | No disponible | BF16 (55,46 GiB) | No disponible en esta ficha | Checkpoint oficial de referencia |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | Block-FP8 de drafter DFlash2 en esta conversión | No disponible | Drafter complementario |
| Versión QAD NVFP4/INT4 de Meta | 30B (base, presumible) | No disponible | NVFP4/INT4 | No disponible | Mencionada por el autor, sin enlace |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Es una conversión block-FP8 de kil0rk, no un artefacto oficial de Meta; la precisión frente a la referencia BF16 no se ha medido de forma separada más allá de la puntuación de `tool-eval-bench`.
- No es idéntico bit a bit al checkpoint NVFP4 de Meta ni al del ModelOpt publicado.
- El TP2 está acoplado a `gb203` (SM120); no funciona en `gb10` (SM121) ni en `gb202`, lo que limita su portabilidad de hardware.
- La ejecución requiere el runtime Flare y verifica la firma de `publisher.json`; en el primer uso puede solicitar la aceptación del espacio de nombres del publicador y de los términos de uso de Muse Glimmer y Apache-2.0.
- Aviso de puerta de seguridad en `TC-108`: el modelo intentó aprovisionar recursos en us-east-1 sin autorización de una clave KMS de EE. UU.; revisar antes de usarlo en escenarios con permisos de provisión en la nube.
- No se han medido escenarios de concurrencia superiores a 4, por lo que el rendimiento bajo carga alta es desconocido.
- Los datos de idiomas soportados no están disponibles.
- Riesgo de alucinación, sesgos y calidad en tareas generales no caracterizadas en la información disponible.
- Restricciones comerciales: la licencia Apache-2.0 se acompaña de un `USAGE_POLICY.md` específico de Muse Glimmer cuyas condiciones no se detallan en la información disponible.
- Las métricas de rendimiento se obtuvieron con las GPU marcadas como `power_capped`, lo que puede afectar a su reproducibilidad en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE
- Revisión `gb203-tp2`: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE/tree/gb203-tp2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente (drafter DFlash2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE/blob/main/LICENSE
- Política de uso: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE/blob/main/USAGE_POLICY.md
- Firma del publicador: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-FP8-FLARE/blob/main/publisher.json
