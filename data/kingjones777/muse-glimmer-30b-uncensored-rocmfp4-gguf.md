# kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF es un paquete de cuantizaciones en formato GGUF del modelo multimodal Muse-Glimmer-30B en su variante "uncensored" (abliterated), publicada por kingjones777 partiendo de los pesos BF16 de TrevorJS/Muse-Glimmer-30B-uncensored. El modelo original es de Meta (meta-models/Muse-Glimmer-30B); este repositorio distribuye únicamente los pesos cuantizados junto con el drafter de decodificación especulativa y los archivos mmproj para entrada de imagen.

El repositorio está orientado a hardware AMD, en concreto a la APU Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, destino de compilación gfx1151) con 128 GB de memoria unificada, y emplea tipos de tensor propietarios ROCmFP4/ROCmFP5 definidos en el fork ROCmFPX. Según la model card, la cuantización FAST ocupa 16,2 GB y la COHERENT 19,0 GB, con velocidades de prefill de hasta 677 tok/s y de generación de hasta 109,2 tok/s sobre una configuración de prueba concreta (Super Roc 0.27.4, contexto de 131.072 tokens, prompt cache vacía, temperatura 0).

La relevancia práctica es doble: permite ejecutar un modelo de 30B con visión y contexto largo en memoria unificada de una APU AMD, pero exige un runtime modificado, no es compatible con llama.cpp estándar y la ablation elimina los rechazos de contenido, lo que lo convierte en un artefacto de investigación más que en un candidato para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); arquitectura GGUF `muse-glimmer`; decodificación especulativa con drafter DFlash2. Detalles internos de capas, atención y dimensiones: no disponible |
| Parametros totales | 30B según el nombre del modelo (no disponible el desglose verificado; la página advierte de que el recuento de parámetros del tag está sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo de `--context`); el servidor puede ajustar al máximo que quepa en memoria si no se indica |
| Tipos de cuantizacion | ROCmFP4 (FAST 16,2 GB, STRIX_LEAN 15,0 GB), ROCmFP5 (COHERENT 19,0 GB), Q6 (variantes 114/116), Q4_K (drafter DFlash2), kquant (mmproj) |
| Idiomas soportados | no disponible (idiomas del tag vacío/no disponibles; la evaluación "same next word" se hace sobre prosa y código en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp con tipos ROCmFP4/ROCmFP5 del fork ROCmFPX), más archivos `.recipe.json` por fichero |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-30B de Meta, multimodal (entrada de imagen y texto) y de 30B parámetros; sobre él se aplicó una ablation de peso para eliminar el comportamiento de rechazo (variante "uncensored", creada por TrevorJS). La model card afirma explícitamente que la ablation quita los rechazos de contenido y no añade capacidad. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

La parte técnica diferenciadora de este repositorio es la cuantización: los pesos BF16 originales se convierten a GGUF con `convert_hf_to_gguf.py` y se cuantifican en tipos de tensor ROCmFP4/ROCmFP5 implementados en ROCmFPX, un fork de llama.cpp con soporte HIP para gfx1151. El repositorio incluye también un drafter de decodificación especulativa (`Muse-Glimmer-30B-DFlash2-Q4_K.gguf`, derivado de Meta Muse-Glimmer-30B-assistant) y un `mmproj-kquant.gguf` para la torre de visión. Se define una proporción de concordancia con el original (misma siguiente palabra elegida frente a una copia en 8 bits de TrevorJS) de 94,1 % para FAST, 96,3 % para COHERENT y 91,4 % para el fichero previo STRIX_LEAN.

## Capacidades

- Generación de texto multirrumpida: prosa, código y conversaciones; la model card reporta mediciones separadas para prosa y código.
- Entrada de imagen (image-text-to-text) mediante el archivo mmproj; la pipeline declarada es image-text-to-text.
- Contexto largo de hasta 131.072 tokens, con rendimiento medido también a 32K tokens de contexto.
- Modo "thinking" siempre activo en las mediciones realizadas (la model card indica que "the model always thinks").
- Decodificación especulativa mediante drafter DFlash2 (`--spec-type draft-dflash`, `--spec-draft-n-max 15`), que acelera la generación.
- Servidor compatible con endpoints (`endpoints_compatible`) a través de `superroc serve`, con interfaz local en el puerto 8080 y mensaje envelope `llm`.
- Comportamiento sin rechazos a peticiones de contenido (efecto de la ablation); no documentado como mejora de capacidad.
- Extracción de características (`feature-extraction` aparece en los tags de la repo).
- Soporte nativo AMD ROCm/HIP: el modelo no carga en llama.cpp upstream porque requiere la arquitectura `muse-glimmer` y los tipos ROCmFP4 simultáneamente.

## Casos de uso

- Inferencia local en una APU Strix Halo: despliegue de un modelo de 30B con contexto de 131K usando memoria unificada de 128 GB, sin GPU discreta; los ficheros FAST (16,2 GB) y COHERENT (19,0 GB) están ajustados a ese presupuesto de memoria.
- Procesamiento de documentos largos con imagen y texto: ventana de 131K tokens y torre de visión permiten resumir informes, actas o documentación técnica con figuras en una sola pasada, con prefill de ~642 a 677 tok/s en los casos medidos.
- Asistencia sobre código en un entorno de desarrollo local: los benchmarks internos reportan hasta 109,2 tok/s de generación en tarea de código (FAST, 4K de contexto), lo que resulta adecuado para autocompletado y reescritura interactiva.
- Evaluación de seguridad y robustez: al ser un artefacto de investigación abliterado, sirve para estudiar tasas de rechazo, sesgos y deriva de alucinación en modelos sin alineamiento, sin necesidad de comprar GPU dedicada.
- Investigación sobre cuantización en baja precisión: los ficheros incluyen `.recipe.json` con los ajustes de medición y permiten comparar ROCmFP4 frente a ROCmFP5 frente a Q6 en términos de coincidencia con el original (91,4 / 94,1 / 96,3 %) y velocidad.
- Benchmarking de decodificación especulativa en hardware AMD: el repositorio empareja el modelo con drafter DFlash2 y documenta configuraciones de prueba, útil para reproducir y estudiar el impacto de la decodificación especulativa sobre gfx1151.
- Pruebas de despliegue con API compatible con endpoints: mediante `superroc serve` se expone un endpoint HTTP local que puede integrarse en scripts o clientes OpenAI-compatibles para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son medidas de rendimiento y de fidelidad de cuantización sobre un Ryzen AI Max+ 395 (gfx1151, 128 GB, perfil "performance", ~140 W bajo carga), con Super Roc 0.27.4, temperatura 0, una petición a la vez, caché de prompt vacía y 128 tokens generados:

| Prueba | Prompt / generación, tok/s |
|---|---|
| FAST, prosa 4K | 677 / 79,9 |
| FAST, código 4K | 670 / 109,2 |
| FAST, prosa 32K | 656 / 76,5 |
| FAST, código 32K | 642 / 67,2 |
| COHERENT, prosa 4K | 566 / 50,2 |
| COHERENT, código 4K | 565 / 59,8 |
| COHERENT, prosa 32K | 562 / 46,3 |
| COHERENT, código 32K | 554 / 56,4 |

| Fichero | Tamano | Prefill máximo (tok/s) | Generación máxima (tok/s) | Coincidencia con el original (misma siguiente palabra) |
|---|---:|---:|---:|---:|
| ROCmFP4-FAST-w3 | 16,2 GB | 677 | 109,2 | 94,1 % |
| ROCmFP5-COHERENT-w3 | 19,0 GB | 566 | 59,8 | 96,3 % |
| ROCmFP4-STRIX_LEAN (anterior) | 15,0 GB | no disponible | 16,72 (prosa) / 38,51 (código) | 91,4 % |

Con Super Roc 0.26.9 y el drafter dflash, las variantes FAST 103 y STRIX_LEAN 106 anteriores obtenían 15,68 / 37,44 tok/s y 16,72 / 38,51 tok/s de decodificación (prosa / código), frente a 20,31 tok/s mixto y 18,72 tok/s mixto de los ficheros alineados publicados. Los prompts de prueba provienen de Strix Benchmarks, de 3.200 a 46.000 tokens.

## Requisitos de hardware

- Tamaño en disco de los ficheros principales: 15,0 GB (STRIX_LEAN), 16,2 GB (FAST), 19,0 GB (COHERENT), además del drafter Q4_K y el mmproj kquant; el repositorio completo ocupa 118,3 GB.
- Memoria recomendada: 128 GB de memoria unificada en el equipo de referencia (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151); con menos contexto solicitado se reduce el consumo, ya que el propio aviso indica que un `--context` menor necesita menos memoria.
- GPU objetivo: iGPU Radeon 8060S (gfx1151) con ROCm 7.2.x. No hay datos de ejecución en GPU NVIDIA ni en otras AMD.
- No hay estimaciones de VRAM para GPUs discretas (A100, H100, RTX 4090) en la información disponible; el modelo no carga en llama.cpp estándar, por lo que esa ruta no está soportada.
- Runtime obligatorio: fork ROCmFPX de kingjones30 (rama main) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; y servidor Super Roc 0.27.4 (o superior para las métricas FAST/COHERENT; 0.26.9 para las mediciones anteriores).
- Opciones de despliegue: `superroc serve` con `--recipe`, `--dflash-model` y `--mmproj`; llama-quantize del mismo fork para recuantizar. Ollama, vLLM y TGI no están contemplados en la documentación disponible.
- Latencia/throughput: hasta 677 tok/s de prefill y 109,2 tok/s de decodificación (FAST) o 566 / 59,8 tok/s (COHERENT) en el equipo de referencia; el autor advierte que la velocidad depende del texto y del límite de potencia del chip.
- Compilación verificada el 2026-08-27 sobre gfx1151: 0 errores, carga correcta y generación coherente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF (este) | 30B | 131.072 | 677 / 109,2 tok/s máx. (Strix Halo, FAST) | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| TrevorJS/Muse-Glimmer-30B-uncensored | 30B | no disponible | no disponible (referencia BF16 de origen) | Apache 2.0 (según modelo base) | Hugging Face |
| meta-models/Muse-Glimmer-30B (alineado) | 30B | no disponible | 20,31 tok/s mixto (variante FAST 103, "aligned") | Apache 2.0 | Hugging Face |
| kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF | 30B | no disponible | 15,68 / 37,44 tok/s (prosa / código) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La ablation elimina los rechazos de contenido y no añade capacidad; el autor recomienda explícitamente no usar este modelo como valor predeterminado en producción y mantener el repositorio alineado como opción de servicio.
- Sesgos no documentados: no hay evaluations de sesgo ni de toxicidad en la información disponible, y al eliminar los rechazos aumenta la probabilidad de respuestas dañinas o inapropiadas.
- Riesgo de alucinación: no medido; la cuantización introduce deriva respecto al original (la coincidencia de siguiente palabra baja al 91,4 % en STRIX_LEAN y al 94,1 % en FAST), por lo que conviene validar calidad antes de usarlo en tareas sensibles.
- Dependencia de runtime no estándar: no funciona con llama.cpp upstream; requiere el fork ROCmFPX y Super Roc, ambos con compilación manual y objetivo gfx1151.
- Rendimiento dependiente del hardware y del perfil de potencia: las cifras se obtuvieron con perfil de rendimiento y ~140 W; límites de potencia menores reducen la velocidad. Son mediciones de un solo usuario y una petición a la vez, no comparables con throughput de servicio de producción.
- Idiomas: no se documentan; las mediciones son sobre inglés, por lo que el rendimiento multilingüe es desconocido.
- Licencia Apache 2.0 bajo el repo de cuantización, pero conviene revisar también la licencia del modelo base de Meta y del derivado uncensored antes de redistribuir derivados.
- El recuento de parámetros del tag está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los nombres de directivas de razonamiento del modelo original no se detallan; la model card solo indica que el modelo piensa siempre, lo que afecta al coste en tokens y latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF
- Modelo base (derivado uncensored): https://huggingface.co/TrevorJS/Muse-Glimmer-30B-uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Repositorio de cuantizaciones previo (Strix Halo DFlash): https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Fork ROCmFPX con arquitectura muse-glimmer: https://github.com/kingjones30/ROCmFPX
- Fork ROCmFPX upstream (solo tipos ROCmFP4): https://github.com/charlie12345/ROCmFPX
- Super Roc 0.27.4: https://github.com/kingjones30/superroc/releases/tag/v0.27.4
- Super Roc 0.26.9: https://github.com/kingjones30/superroc/releases/tag/v0.26.9
- Strix Benchmarks (prompts de prueba): https://github.com/JohannesBertens/strix-benchmarks
