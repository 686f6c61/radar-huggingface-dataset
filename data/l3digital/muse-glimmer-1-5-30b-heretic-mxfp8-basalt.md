# L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt es un empaquetado en formato Basalt del modelo Muse-Glimmer-1.5-30B-Heretic, una edición "uncensored" (reducción de rechazos mediante técnicas de abliteration) del Muse Glimmer 1.5 30B de Meta realizada por synthetic0x. El paquete ha sido convertido y validado por L3Digital y contiene los pesos de texto en cuantización MXFP8 (E4M3 con escala UE8M0 por cada 32 valores), junto con la torre de visión original de Meta y un drafter NVFP4 DFlash 2 para decodificación especulativa, todo en un único archivo `.basalt` de 32,4 GB.

El modelo subyacente es un transformer denso de 30.000 millones de parámetros con 52 capas y capacidad de visión (pipeline `image-text-to-text`). Su contexto configurado alcanza 1.048.576 tokens, con una entrada de 1.000.314 tokens probada funcionalmente. La edición de synthetic0x modifica exactamente 104 matrices de texto (`self_attn.o_proj` y `mlp.down_proj` en cada una de las 52 capas) respecto al modelo BF16 original de Meta, dejando intactos los 1.332 tensores restantes, incluida la torre de visión.

Su relevancia es doble: por un lado, ofrece una alternativa de 8 bits más fiel al modelo BF16 (KLD medio de 0,0072) que el empaquetado NVFP4 del mismo autor, a costa de 13 GB más de tamaño y una decodificación más lenta; por otro, requiere una build de Basalt aún no publicada (PR #3752) y una GPU NVIDIA Blackwell, lo que lo convierte en un artefacto orientado a entornos de investigación y pruebas tempranas más que a producción inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de visión |
| Parametros totales | 30B (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (configuracion); entrada mas larga probada: 1.000.314 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala UE8M0 por cada 32 valores) para pesos de texto; torre de visión en BF16; drafter NVFP4 DFlash 2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico de 32,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con torre de visión, derivado de Meta Muse Glimmer 1.5 30B. La edición de synthetic0x aplica abliteration sobre exactamente 104 matrices de texto (`self_attn.o_proj` y `mlp.down_proj` en las 52 capas), dejando sin cambios el embedding, la cabeza de salida, la torre de visión y el resto de tensores (1.332 tensores idénticos byte a byte al BF16 de Meta, verificado por L3Digital). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a MXFP8 se realiza con el conversor de Basalt (commit del PR #3752): cada matriz de texto se redondea una sola vez a MXFP8 (códigos E4M3 con una escala de potencia de dos UE8M0 por cada 32 valores), sin datos de calibración, de modo que la conversión es determinista (dos conversiones produjeron archivos idénticos byte a byte). Las normas mantienen sus bytes BF16. El paquete incluye además el drafter NVFP4 DFlash 2 de Meta para decodificación especulativa, activada por defecto; la salida greedy es idéntica con drafting activado y desactivado.

## Capacidades

- Generación de texto y razonamiento.
- Capacidad de visión (pipeline `image-text-to-text`), verificada funcionalmente con imágenes sintéticas; vídeo no probado.
- Tool calling / function calling, con soporte para dos llamadas en una misma respuesta (verificado con Tool Eval Bench).
- Decodificación especulativa mediante drafter NVFP4 DFlash 2, activada por defecto.
- Reducción de rechazos (abliterated / uncensored) respecto al modelo original de Meta.
- Contexto muy largo: hasta 1.048.576 tokens configurados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original de Meta, comparando tasas de rechazo con conteo por palabras clave y con juez automático, en entornos controlados de laboratorio.
- Evaluación de cuantización MXFP8: sirve como banco de pruebas para medir la fidelidad de MXFP8 frente a BF16 (KLD medio de 0,0072) y comparar con el empaquetado NVFP4 del mismo autor en tareas de razonamiento y generación.
- Procesamiento de documentos e imágenes de gran extensión: con 1.048.576 tokens de contexto y torre de visión, puede ingerir documentos largos con figuras y hacer preguntas sobre ellos en una sola pasada, útil en análisis de informes técnicos o contractuales.
- Pruebas de decodificación especulativa: el drafter DFlash 2 incluido permite medir aceleraciones de decodificación y validar que la salida greedy coincide con y sin drafting en pipelines de inferencia propios.
- Agentes con tool calling en prototipos: el soporte verificado de dos llamadas a herramientas por respuesta permite construir prototipos de agentes multi-paso en entornos de desarrollo antes de migrar a un modelo en producción.
- Evaluación de requisitos de memoria en contexto largo: con 30,3 GiB de VRAM tras la carga a 1.048.576 tokens en una RTX PRO 6000 Blackwell, es adecuado para planificar despliegues de contexto extenso y estimar el crecimiento de caché según las conversaciones concurrentes.
- Generación de código y matemáticas en entornos no censurados: para tareas donde el filtrado de rechazos interfiere (por ejemplo, análisis de seguridad ofensiva autorizado), el modelo ofrece respuestas sin rechazos, siempre bajo la política de uso del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GPQA Diamond) en la información disponible; GPQA Diamond figura como "not run yet". Los datos de validación publicados por el autor del empaquetado son los siguientes:

| Prueba | Resultado |
|---|---|
| Fidelidad frente al BF16 parent (KLD medio) | 0,0072 (dentro de los límites) |
| Salida greedy con drafting on/off | Idéntica |
| Pase funcional | 15 de 16 comprobaciones |
| Memoria GPU tras carga (RTX PRO 6000 Blackwell, 96 GB, contexto 1.048.576, caché FP16) | 30,3 GiB |
| Memoria RAM del motor tras carga | 2,9 GiB |
| Contexto más largo probado | 1.000.314 tokens |
| Tool calling (Tool Eval Bench) | Verificado, incluidas dos llamadas en una respuesta |
| Rechazos | Medidos por conteo de palabras clave y por juez automático (resultados en la model card del autor) |

No se han facilitado cifras concretas de velocidad (llama-benchy 0.4.0) en la información disponible, aunque la model card referencia una sección de velocidad.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el paquete usa MXFP8 y NVFP4).
- VRAM medida: 30,3 GiB tras la carga con contexto de 1.048.576 tokens y caché FP16 en una RTX PRO 6000 Blackwell (96 GB); la caché crece con las conversaciones mantenidas, por lo que contextos largos y concurrencia requieren más memoria. No es un mínimo medido.
- RAM del motor: 2,9 GiB tras la carga en la configuración probada.
- No cabe en GPU de consumo actuales (RTX 4090, etc.) por el requisito de Blackwell y el tamaño del paquete (32,4 GB).
- Despliegue: exclusivamente mediante el motor Basalt, compilado desde el PR #3752 con soporte de la familia Muse Glimmer, hasta que una release incluya el loader. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en cifras concretas; el autor indica que es más lento de decodificar que el empaquetado NVFP4 del mismo modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt (este) | 30B denso | 1.048.576 | MXFP8 + torre BF16 + drafter NVFP4 | Apache 2.0 | Requiere build Basalt con PR #3752 y GPU Blackwell |
| Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt (L3Digital) | 30B denso | No disponible | NVFP4 | Apache 2.0 | Mismo requisito de Basalt y Blackwell; 13 GB más pequeño, menor fidelidad, decodificación más rápida |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic (modelo base de la edición) | 30B denso | No disponible | BF16 | No disponible | Pesos BF16 de referencia; no requiere cuantización específica |
| Meta Muse Glimmer 1.5 30B (original) | 30B denso | No disponible | BF16 | No disponible | Modelo sin edición de rechazos; referencia de comparación de fidelidad |

## Limitaciones y advertencias

- La edición abliterated reduce los rechazos de forma deliberada; puede producir contenido que el modelo original bloquearía. Debe revisarse la política de uso (`USAGE_POLICY.md`) antes de cualquier despliegue.
- Requiere una build de Basalt no publicada (PR #3752). Si el formato cambia antes de que se fusione el pull request, el archivo será reemplazado; no es apto para producción estable hasta que exista una release con el loader.
- Requiere GPU NVIDIA Blackwell; no funciona en arquitecturas anteriores.
- La torre de visión solo se ha verificado funcionalmente con imágenes sintéticas; el vídeo no se ha probado.
- La memoria de caché crece con las conversaciones concurrentes; el consumo de 30,3 GiB corresponde a la carga y no a un contexto completo en uso intensivo.
- El modelo no ha sido evaluado en GPQA Diamond ni en benchmarks estándar publicados; el rendimiento en razonamiento avanzado y matemáticas no está cuantificado.
- Idiomas soportados no disponibles; no hay garantía documentada de cobertura multilingüe.
- Conversión independiente de L3Digital, no avalada por Meta, synthetic0x ni el autor de Basalt.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo de 30B sin benchmarks publicados, conviene validar en el dominio de uso.
- La licencia Apache 2.0 del paquete no exime de cumplir las condiciones del modelo base y de la política de uso adjunta.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Modelo base (edición de synthetic0x): https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Empaquetado NVFP4 del mismo autor: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Colección de Basalt Model Packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull request #3752 (soporte MXFP8 para Muse Glimmer): https://github.com/jesdga95/basalt/pull/3752
