# nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF

## Resumen

NemoChonk-Nano-95B-FITQ2-GGUF es una cuantización de tercera parte del modelo Mistral 5 Nano (identificador interno `NemoChonk-Nano-95B-A7B-Preview`), publicada por el usuario nbKPS. Empaqueta los pesos originales de Mistral en un único archivo GGUF de 42,36 GiB mediante un cuantizador propio denominado FITQ2, pensado para ejecutar un modelo de mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos por token en una única máquina de escritorio con 128 GB de memoria unificada.

El interés de esta publicación no radica solo en la compresión: incluye además la torre de visión original sin modificar (3,11 GiB en safetensors), un bloque drafter de predicción multi-token reentrenado por el autor y una lista de palabras de borrador que reduce el vocabulario de 262.144 a 32.768 tokens candidatos. El conjunto está orientado a inferencia multimodal (texto e imagen) con decodificación especulativa, servido por el motor C++20 Annul del mismo autor, sin dependencias de PyTorch ni del runtime de CUDA.

Los pesos provienen del modelo base de Mistral, con una ventana de entrenamiento declarada de 1M tokens, arquitectura MoE de 512 expertos enrutados (10 por token más uno compartido) y licencia Mistral 5 Ecosystem Open-Weight License (MIT modificada).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con torre de visión y bloque de predicción multi-token |
| Parametros totales | 95,2B (44.981.165.839 según metadatos del Hub para los pesos en este repo) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1M tokens de entrenamiento; validado por el autor hasta 32k |
| Tipos de cuantizacion | FITQ2 trellis (media de 3,4732 bits en los 512 expertos enrutados) y `tight_q8_all` (8 bits) en el tronco denso; Q8 en el drafter |
| Idiomas soportados | 50 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada de Mistral) |
| Formato de pesos | GGUF (pesos principales) + safetensors (torre de visión, drafter y lista de borrador) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos: 512 expertos enrutados, de los cuales se seleccionan 10 por token, más un experto compartido, con 95,2B parámetros totales y 6,7B activos. Dispone de una torre de visión independiente para entrada de imagen y un bloque de predicción multi-token (bloque 40, el 41 y último) destinado a decodificación especulativa. El autor de la cuantización no detalla en la información disponible el número de tokens de entrenamiento original ni la composición del dataset de Mistral, ni si hubo RLHF o DPO. Sí indica que el modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y que no se ha eliminado ni debilitado ninguna capacidad de seguridad.

Lo que modifica este empaquetado es acotado y verificable: los pesos principales (1.075 tensores) se repaquetan con el cuantizador FITQ2, aplicando un tronco denso a 8 bits y un trellis FITQ2 al bloque de expertos; la torre de visión se incluye tal cual del fabricante. El drafter (18 tensores, `blk40_mtp_override_c5b.safetensors`) es la única pieza entrenada por el autor, que continuó su entrenamiento para mejorar la predicción de tokens siguientes. Además se añade `nemochonk_d2t_32k_full2500.safetensors`, un mapa que reduce el vocabulario de 262.144 a 32.768 candidatos propuestos por el drafter; según el autor, 12.595 de esas 32.768 entradas corresponden a tokens producidos efectivamente por el modelo a lo largo de 626.684 tokens de sus propias respuestas a 2.500 prompts, y las 20.173 restantes son relleno determinista.

## Capacidades

- Generación de texto conversacional y completado de chat.
- Entrada de imagen y salida de texto (pipeline `image-text-to-text`).
- Razonamiento configurable mediante el parámetro `reasoning effort` (`low`, `high`, `max`), con valor por defecto `high`; la plantilla de chat rechaza cualquier otro valor.
- Soporte de herramientas y llamadas a funciones, con tokens estructurales reservados como `[TOOL_CALLS]` en la lista de borrador.
- Trabajo agéntico y razonamiento multi-paso, con etiquetas de bloque de razonamiento (el autor las denomina `[THINK]`).
- Traducción y generación en aproximadamente 50 idiomas.
- Decodificación especulativa asistida por drafter de predicción multi-token.
- Plantilla de chat que separa mensajes `system` y `user`; acepta mensajes de sistema para fijar identidad o comportamiento.
- No dispone de entrada o salida de audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada multilingüe: la ventana de 32k validada y el soporte de decenas de idiomas permiten mantener conversaciones largas y traducirlas al vuelo sin perder el hilo.
- Copilotos de código: con 6,7B parámetros activos por token, el coste por token se mantiene bajo para autocompletado y asistencia en línea dentro de un IDE.
- Análisis de documentos largos: 32k tokens validados permiten procesar informes completos, actas o contratos en una sola pasada con resúmenes y preguntas y respuestas sobre el contenido.
- Trabajo agéntico con herramientas: el formato `[TOOL_CALLS]` y la separación de roles habilitan cadenas de planificación y ejecución de llamadas en entornos de automatización.
- Procesamiento de capturas y diagramas: la torre de visión incluida permite extraer texto de capturas, describir gráficos e interpretar diagramas técnicos.
- Traducción técnica: 50 idiomas cubiertos y 32k de contexto encajan con flujos de localización de documentación y localización de interfaces.
- Ejecución en escritorio con memoria unificada: al caber en 128 GB en una sola máquina, sirve para desarrollo local, pruebas de prototipos con imágenes o auditorías que no pueden salir a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El GGUF de pesos ocupa 42,36 GiB (45.485.242.144 bytes); añadiendo torre de visión (3,11 GiB), drafter (0,15 GiB) y lista de borrador (~131 KB), el conjunto completo ronda 45,6 GiB en disco.
- El autor declara que el modelo cabe en una única máquina de escritorio con 128 GB de memoria unificada. Mistral recomienda en su material un H100 o H200 para el modelo sin cuantizar.
- Para inferencia cuantizada a 3,47 bits medios se puede estimar un mínimo práctico en torno a 50-60 GB de VRAM o memoria unificada, sumando activaciones y caché de contexto; esta cifra no está confirmada por el autor.
- No cabe en GPUs de consumo de 24 GB como la RTX 4090 con la carga completa; sí es viable en configuraciones multi-GPU o en plataformas con memoria unificada grande.
- El motor de despliegue previsto es Annul (C++20, sin ROCm, HIP, HSA, runtime CUDA, PyTorch ni Python en tiempo de servicio), disponible en https://github.com/Kith-Precision-Services/annul. La información disponible no confirma compatibilidad de los archivos GGUF con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-FITQ2-GGUF (esta ficha) | 95,2B totales, 6,7B activos | 1M entrenamiento, 32k validado | Mistral 5 Ecosystem Open-Weight License | GGUF + safetensors en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales, 6,7B activos | 1M entrenamiento | Mistral 5 Ecosystem Open-Weight License | Pesos del fabricante en Hugging Face |
| Modelos MoE cuantizados de terceros comparables | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento frente a los pesos originales no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo no es apto para diagnóstico médico, asesoría legal ni decisiones de alto impacto sin revisión humana.
- La ventana de 1M tokens está entrenada pero solo se ha validado hasta 32.000 tokens por el autor; por encima de esa cifra no hay garantía empírica.
- El drafter de predicción multi-token está declarado como "todavía en mejora"; funciona pero no está acabado.
- La identidad del modelo varía entre ejecuciones: preguntado por su identidad, en las pruebas del autor respondió como asistente y en dos de tres casos nombró a Mistral; conviene fijar identidad mediante un mensaje `system`.
- La licencia es una MIT modificada de Mistral: exige conservar el aviso de la autoría. Si se opera como servicio gestionado o si el negocio y sus afiliados superan 1.000 millones de dólares en doce meses, se necesita una licencia comercial separada con Mistral antes de usar o derivar del modelo, salvo uso interno temporal de evaluación.
- No está hecho ni respaldado por Mistral ni por NVIDIA, pese a los nombres que puedan aparecer en los metadatos.
- Riesgos de alucinación y sesgos: no hay evaluación publicada en la información disponible; conviene aplicar filtrado y pruebas propias antes de producción.
- El cuantizador FITQ2 está diseñado específicamente para este modelo; no se documenta compatibilidad con otros motores de ejecución distintos de Annul.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Licencia: https://huggingface.co/nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF/blob/main/LICENSE.md
- Referencias arXiv citadas en las etiquetas: https://arxiv.org/abs/2406.11235 y https://arxiv.org/abs/2307.13304
