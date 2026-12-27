# kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-imatrix-GGUF es una cuantización en 4 bits con formato ROCmFP4, calibrada con matriz de importancia (imatrix), del modelo multimodal nex-agi/Nex-N2.5-mini. La publica el usuario kingjones777 y está optimizada específicamente para chips AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S), aunque el autor ofrece un build de previsualización para RDNA 3, otras variantes de RDNA 3.5 y RDNA 4.

El modelo base es un MoE de tipo Qwen3.5 con 35.107.181.936 parámetros totales, 40 capas (30 de atención lineal Gated DeltaNet y 10 de atención completa), 256 expertos enrutados con 8 activos y una ventana de contexto de 262.144 tokens. Acepta texto e imagen (pipeline image-text-to-text) y expone un modo de razonamiento que se activa o desactiva por petición mediante chat_template_kwargs.enable_thinking.

Su relevancia práctica es que permite ejecutar un MoE multimodal de más de 35.000 millones de parámetros en un único Ryzen AI Max+ 395 con 128 GB de memoria unificada, con tres niveles de cuantización de entre 18,64 GB y 19,84 GB por fichero. El autor reporta 1.750,2 tok/s de procesamiento de prompt y 73,19 tok/s de generación en ese hardware con el motor Super Roc 0.20.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Qwen3.5: 40 capas, 30 de atención lineal Gated DeltaNet y 10 de atención completa; 256 expertos enrutados, 8 activos |
| Parametros totales | 35.107.181.936 (modelo base) |
| Parametros activos | No disponible (se indica 8 de 256 expertos activos, sin detalle por capa) |
| Longitud de contexto | 262.144 tokens en el modelo base; la configuración de ejemplo de Super Roc carga 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 a 4,25 bits/peso (una escala por cada 32 pesos) y a 4,5 bits/peso (dos escalas por cada 32 pesos); cabeza de salida y, en la variante COHERENT, embedding de entrada en Q6_K (6,56 bits); routers en FP32; proyector visual mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y motores compatibles); fichero adicional mmproj-Nex-N2.5-mini-BF16.gguf de 0,9 GB para visión |

Detalle de los tres ficheros de cuantización:

| Fichero | Bits medios por peso | Tamaño |
|---|---:|---:|
| Nex-N2.5-mini-imatrix-Q4_0-ROCmFP4-FAST.gguf | 4,3 | 18,64 GB |
| Nex-N2.5-mini-imatrix-Q4_0-ROCmFP4-STRIX_LEAN.gguf | 4,32 | 18,73 GB |
| Nex-N2.5-mini-imatrix-Q4_0-ROCmFP4-COHERENT.gguf | 4,58 | 19,84 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención completa, un reparto híbrido que reduce el coste de memoria de la atención con contexto muy largo (hasta 262.144 tokens) manteniendo 10 capas de atención completa para recuperación precisa de información. Cada capa dispone de 256 expertos enrutados de los que se activan 8, lo que da un cociente de activación bajo respecto al total de 35.107.181.936 parámetros. Los routers se conservan en FP32 en esta cuantización.

Con respecto al entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO y demás etapas de postentrenamiento), la información disponible no incluye datos. Lo que sí se documenta es el proceso de cuantización: se usó una matriz de importancia calculada sobre el GGUF BF16 con el texto de calibración bartowski calibration_datav3.txt, en 129 fragmentos de 512 tokens, ejecutado en CPU, cargando 510 entradas de los registros de cuantización de N3 y generando el fichero Nex-N2.5-mini.imatrix (SHA-256 7e5afffc822c64a7b43a1223d0094fb60895a521f6c89b912409d25091bd17f8).

La innovación técnica de esta variante es el camino de cuantización ponderado por importancia de ROCmFP4: con --imatrix, la escala de cada bloque se elige mediante una búsqueda exhaustiva que minimiza el error ponderado por la intensidad con que las activaciones de calibración usan cada peso, en lugar del criterio sin ponderar por defecto. Cambia qué escalas se seleccionan con el mismo ancho de bits y los mismos tipos de tensor, por lo que afecta a la calidad y no al tamaño, y el coste de cómputo por token es idéntico. No incluye cabeza MTP en ninguno de los dos repositorios (ni en esta variante ni en el build estándar).

## Capacidades

- Generación de texto en modo multimodal image-text-to-text: acepta imágenes junto con texto en el prompt.
- Modo de razonamiento opcional, configurable por petición con chat_template_kwargs.enable_thinking; la orden de ejemplo lo desactiva con --think off.
- Soporte de tool calling / function calling: el autor reporta 7 de 8 aciertos tanto en modo required como en modo auto en sus pruebas medidas.
- Razonamiento multiturno con contexto largo: la ventana del modelo base es de 262.144 tokens y la configuración de ejemplo carga 131.072 tokens, con caché de prompt efectiva (6.962 de 6.986 tokens cacheados en el segundo turno).
- Capacidad de visión validada ("Vision | pass" en las métricas publicadas).
- Descodificación especulativa disponible en el motor (campo "Drafter | off" en las mediciones), aunque no se usó en las cifras reportadas.
- Idiomas específicamente soportados: no disponible.

## Casos de uso

- Análisis de documentos e imágenes en local sobre hardware de escritorio: el modelo acepta pares de imagen y texto con contexto de hasta 262.144 tokens, lo que permite procesar capturas de pantalla, diagramas o páginas escaneadas junto con instrucciones largas en una única máquina Ryzen AI Max+ 395 sin GPU discreta con VRAM dedicada.
- Asistente de código en estación de trabajo: con 73,6 tok/s de generación en prompts de código (media de dos prompts) en Strix Halo, es viable usar el modelo como autocompletado y generación de funciones dentro de un IDE o de un flujo local sin enviar el código a servicios externos.
- Agentes con llamadas a herramientas: el soporte de tool calling medido (7 de 8 en modos required y auto) permite construir flujos de varios pasos que consulte APIs o ejecute acciones estructuradas, con la caché de prompt reduciendo el coste de los turnos repetidos.
- Procesamiento por lotes de conversaciones largas en un servidor interno: el motor Super Roc expone un servidor HTTP (superroc serve --host 127.0.0.1 --port 8080) que puede servir un endpoint compatible con clientes de chat locales, integrable mediante el gestor Lemonade (lemonade pull y lemonade chat).
- Razonamiento con activación selectiva: el interruptor de modo think por petición permite respuestas rápidas con el razonamiento desactivado para tareas simples y activación del mismo solo cuando el flujo lo requiere, ajustando la latencia por petición.
- Evaluación e investigación de cuantizaciones de 4 bits en GPUs AMD: al ser una cuantización calibrada con imatrix, sirve para comparar el efecto de la calibración frente al build estándar (kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF) manteniendo tipos de tensor y ancho de bits.
- Inferencia híbrida con desbordamiento a memoria de sistema: el autor indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema a menor velocidad, útil para experimentar con arquitecturas RDNA 3, RDNA 3.5 o RDNA 4 distintas de Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor menciona una evaluación de calidad frente al GGUF BF16 sobre wikitext-2 (partición test, -c 2048, 40 fragmentos de 1.023 tokens puntuados cada uno, la segunda mitad de cada ventana), pero el texto disponible se corta antes de ofrecer las cifras de perplejidad o deltas.

Las mediciones disponibles son de rendimiento del motor Super Roc 0.20.0 en un Ryzen AI Max+ 395 con 128 GB, una petición a la vez, tomadas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Procesamiento de prompt, p1k (tok/s) | 1.750,2 |
| Procesamiento de prompt, p8k (tok/s) | 1.863,7 |
| Generacion, p1k (tok/s) | 73,19 |
| Generacion, p8k (tok/s) | 67,18 |
| Generacion de codigo (tok/s) | 73,6 (media de 2 prompts de codigo) |
| Llamadas a herramientas (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheados / prompt) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

## Requisitos de hardware

- VRAM o memoria unificada: entre 18,64 GB (FAST) y 19,84 GB (COHERENT) solo para los pesos; hay que sumar 0,9 GB del proyector visual mmproj en BF16 y el espacio para la caché KV correspondiente al contexto elegido (la configuración de ejemplo usa 131.072 tokens).
- Hardware objetivo declarado: AMD Strix Halo, en concreto Ryzen AI Max+ 395 con gráficos Radeon 8060S (gfx1151) y 128 GB de memoria.
- Otros chips compatibles (previsualización): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras variantes de RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estos chips.
- GPU de consumo: no se documenta soporte en GPUs NVIDIA ni en tarjetas AMD discretas de consumo; el rango de memoria necesario (más de 19 GB solo en pesos) queda fuera de tarjetas con 16 GB o menos. Existe la opción de desbordar capas a memoria del sistema, con penalización de velocidad.
- Opciones de despliegue: Super Roc (motor propio para Strix Halo, con subcomandos serve y llm), integración con Lemonade mediante lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade y lemonade pull; el formato es GGUF, por lo que depende de llama.cpp y ggml.
- Latencia y rendimiento: 1.750,2 tok/s de prompt a 1k y 73,19 tok/s de generación a 1k con una petición concurrente; a contexto de 8k el prompt sube a 1.863,7 tok/s y la generación baja a 67,18 tok/s. Carga inicial de 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-imatrix (esta ficha) | 35.107.181.936 | 262.144 | GGUF 4 bits ROCmFP4 calibrado con imatrix, multimodal | Apache-2.0 | Optimizado para gfx1151; 18,64 a 19,84 GB |
| nex-agi/Nex-N2.5-mini (modelo base) | 35.107.181.936 | 262.144 | Pesos sin cuantizar del modelo original | No disponible en esta ficha | Referencia BF16 usada para la calibración |
| kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF (build estándar) | 35.107.181.936 | 262.144 | GGUF 4 bits ROCmFP4 sin imatrix | Apache-2.0 | Mismos tres niveles, mismo proyector visual; difiere solo en la elección de escalas |
| Alternativas de otros MoE con contexto largo | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada para una comparación con modelos de otros fabricantes |

## Limitaciones y advertencias

- El repositorio de Hugging Face no reconoce todavía los tipos de tensor ROCmFP4, de modo que la etiqueta de precisión que muestra la plataforma puede indicar un número distinto del real; las cifras de bits por peso de esta ficha se leen directamente de las cabeceras de los ficheros.
- El rendimiento medido corresponde únicamente a Strix Halo (gfx1151) con Super Roc 0.20.0; para RDNA 3, 3.5 y 4 el soporte es de previsualización y no hay velocidades publicadas, con riesgo de fallos.
- No incluye cabeza MTP, por lo que no hay decodificación especulativa dentro del modelo; el motor permite habilitar un dráfter, pero las cifras publicadas se tomaron con el dráfter desactivado.
- Las llamadas a herramientas no son perfectas: 7 aciertos de 8 tanto en modo required como en auto, el equivalente a una tasa de éxito del 87,5 % que exige validación y reintentos en flujos de producción.
- La evaluación de calidad frente al BF16 aparece truncada en la documentación disponible; no hay resultados de benchmarks estándar publicados, por lo que la degradación real de calidad respecto al modelo sin cuantizar queda sin cuantificar.
- Modelo cuantizado a 4 bits con proyector visual en BF16: cabe esperar degradación acumulada frente al BF16, especialmente en tareas sensibles a errores numéricos y en la variante de menor precisión (FAST).
- Uso comercial: la licencia del build es Apache-2.0, pero la información disponible no detalla los términos del modelo base nex-agi/Nex-N2.5-mini, que conviene revisar antes de desplegar en producción.
- Sesgos, alucinación e idiomas cubiertos: no hay datos en la información disponible sobre sesgos documentados, tasas de alucinación ni lista de idiomas soportados.
- Repositorio de 58,3 GB en total: los tres ficheros de cuantización más el proyector suman más de 57 GB, así que la descarga y el almacenamiento requieren planificación.
- El alcance del recuento de parámetros de Hugging Face está sin verificar; las cifras de 35.107.181.936 parámetros proceden de la documentación del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build estándar sin imatrix: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en otros chips: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos ROCm-FP4 y trabajo previo en llama.cpp): https://github.com/charlie12345/ROCmFPX
