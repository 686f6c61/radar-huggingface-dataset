# CCP6/DopeRef

## Resumen

DopeRef (`b25_refiner_attn`) es un checkpoint híbrido del modelo de generación de vídeo MiniMax H3, publicado por el usuario CCP6 en Hugging Face. Se construye mediante la fusión de dos variantes podadas de MiniMax H3 distribuidas por Comfy-Org: FL2VA (orientada a movimiento limpio) y Ref2VA (orientada al seguimiento de referencias múltiples `<Picture>` y `<Video>`). El objetivo declarado es obtener un único checkpoint "daily-driver" que conserve la limpieza de movimiento de FL2VA y recupere la fidelidad a referencias múltiples de Ref2VA sin arrastrar los artefactos de tipo "celofán" (bandas diagonales y transparencias fantasma) que caracterizan a esta última.

El modelo se distribuye en dos ficheros safetensors: uno en `bf16` de 40,23 GB (532 tensores, 99 modificados respecto a FL2VA) y otro cuantizado a `int8_convrot` de 20,97 GB. La fusión no es un simple promedio de pesos: aplica reglas selectivas por familia de tensores y por rango de bloques, con un rebase temporal de las proyecciones AdaLN de Ref2VA sobre la tabla `adaln_t_table` de FL2VA.

Es relevante para quienes trabajan con pipelines de image-to-video en ComfyUI y necesitan un modelo que mantenga consistencia de identidad y estructura a lo largo de timelines largos con múltiples referencias, sin el coste de artefactos de ghosting que introducen los híbridos comunitarios previos. El repositorio no incluye información sobre idiomas soportados ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax H3 (checkpoint híbrido fusionado de FL2VA + Ref2VA); detalles de arquitectura interna no disponibles |
| Parametros totales | no disponible (repo de 61,2 GB; fichero bf16 de 40,23 GB con 532 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bf16` (40,23 GB) e `int8_convrot` (20,97 GB, `int8_tensorwise` + `convrot`, `groupsize=256`) |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DopeRef no es un modelo entrenado desde cero, sino una fusión de pesos (*weight merge*) de dos checkpoints pruned de MiniMax H3: `minimax_h3_fl2va_pruned_bf16.safetensors` (padre A) y `minimax_h3_ref2va_pruned_bf16.safetensors` (padre B), ambos de Comfy-Org. La receta, reproducible mediante la herramienta `H3HybridLab`, modifica 99 tensores en cuatro componentes: el `token_refiner` (17 tensores) y `condition_proj` (2 tensores) se toman al 100 % de Ref2VA para restaurar el condicionamiento nativo por etiquetas `<Picture i>` y `<Video i>` antes del bloque 0; los bloques 0–24 y `video_patch_proj` se mantienen al 100 % de FL2VA para preservar el movimiento limpio; las `adaln_proj` de los bloques 25–49 (50 tensores) se toman de Ref2VA pero rebasadas por mínimos cuadrados sobre la `adaln_t_table` de FL2VA (las columnas 4..7 tienen signo invertido entre ambos padres), reduciendo el desajuste en los extremos `t=0.999` y `t=0.0` entre 200 y 300 veces (hasta el 0,004 %); y las `attn.qkv_proj` y `attn.out_proj` de los bloques 35–49 (30 tensores) aplican un blend podado que conserva solo el 10 % de los deltas de mayor magnitud de Ref2VA al 50 % de intensidad.

La innovación principal es el rebase temporal de AdaLN y la restricción del injerto de Ref2VA a bloques tardíos: según el autor, adelantar las AdaLN de Ref2VA más allá del bloque 25 incrementa monótonamente el ghosting de movimiento. No se documenta ningún proceso de entrenamiento adicional, RLHF, DPO ni composición de dataset, ya que el modelo hereda los pesos de sus padres.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline `image-to-video`).
- Condicionamiento multi-referencia mediante etiquetas `<Picture i>` y `<Video i>`, restaurado desde Ref2VA.
- Seguimiento de estructura y bordes en vídeos de referencia (`<Video 1>`), con una correlación de borde de 0,638 frente a 0,563 de FL2VA y 0,727 de Ref2VA.
- Mantenimiento de identidad facial en primeros planos en timelines largos con múltiples referencias (6 fotos + 3 vídeos de referencia).
- Supresión de artefactos de tipo "celofán" (bandas corrugadas en movimiento rápido) y de ghosting translúcido.
- Compatibilidad con ComfyUI y con la caché `MiniMaxH3Cache` (modo ON y OFF).
- Compatibilidad con `H3RetakeStudio` (se recomienda conservar "hybrid" en el nombre del fichero para etiquetado).
- Soporte de edición enmascarada de acción rápida (masked edits).
- No se documentan capacidades de texto, código, matemáticas, tool calling, agentes, audio ni multilingüismo.

## Casos de uso

- Producción de vídeo publicitario con personajes recurrentes: el modelo mantiene la identidad facial en primeros planos a lo largo de timelines largos con hasta 6 fotos y 3 vídeos de referencia, lo que permite generar varias tomas de un mismo personaje sin deriva de identidad.
- Edición de acción rápida con máscaras en ComfyUI: la supresión de bandas corrugadas en movimiento rápido (5/5 ejecuciones limpias frente a 5 fotogramas con crease en Ref2VA) lo hace adecuado para insertar o sustituir elementos en planos de movimiento.
- Previsualización de animáticas con referencia visual: usar `<Picture>` y `<Video>` para fijar el estilo y la estructura de un storyboard antes de pasar a producción final.
- Transferencia de movimiento desde vídeo de referencia: el seguimiento de bordes de `<Video 1>` (0,638 de correlación) permite trasladar la estructura de un vídeo guía a un personaje nuevo con menos ghosting que los híbridos comunitarios (p90 de 0,0336 frente a 0,0372 de `b20-49`).
- Iteración rápida en estaciones de trabajo con GPU de consumo: la variante `int8_convrot` ocupa 20,97 GB, un 18 GB menos que `bf16`, y es un 20 % más rápida, lo que facilita ciclos de prueba y error en ComfyUI.
- Restauración o retake de secuencias existentes: integración con `H3RetakeStudio` para regenerar fragmentos concretos de un vídeo manteniendo la coherencia con las referencias originales.
- Flujos con caché activada: validado con `MiniMaxH3Cache` ON en edición enmascarada de acción rápida, útil en pipelines que priorizan velocidad de render sobre precisión absoluta.

## Benchmarks y rendimiento

Suite de laboratorio controlada (`832×480`, 124 fotogramas, 20 pasos, `MiniMaxH3Cache` OFF, 4 casos × 2 semillas):

| Modelo | see-through (menor = menos ghosting) | p90 spikes | vs FL2VA | Similitud facial en retrato | Correlación de borde `<Video 1>` |
|---|---:|---:|---:|---:|---:|
| FL2VA (base limpia) | 0,0180 | 0,0401 | 1,00x | 0,442 | 0,563 |
| DopeRef | 0,0184 | 0,0336 | 1,03x | 0,471 | 0,638 |
| smhfacct b20-49 (reconstrucción bf16) | 0,0191 | 0,0372 | 1,07x | 0,405 | 0,592 |
| Ref2VA (base de referencia) | 0,0212 | 0,0433 | 1,20x | 0,487 | 0,727 |

Resultados declarados en verificación real con `MiniMaxH3Cache` ON:

| Comparación | Métrica | DopeRef | Referencia |
|---|---|---:|---:|
| Multi-referencia frente a `b20-49-int8` | see-through | 0,0866 | 0,1588 (reducción de ~45 %) |
| Supresión de crease frente a Ref2VA | Fotogramas con crease real | 0/5 ejecuciones | 5 fotogramas pesados en Ref2VA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 GB para la variante `bf16` (fichero de 40,23 GB) y aproximadamente 21 GB para la variante `int8_convrot` (20,97 GB, con ~18 GB menos de VRAM que `bf16`).
- GPU recomendadas: para `bf16`, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para `int8_convrot`, GPU con 24 GB o más (RTX 4090, RTX 3090, A6000).
- Cabe en GPU de consumo: la variante `int8_convrot` es viable en RTX 4090 (24 GB) y RTX 3090 (24 GB); la `bf16` no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: ComfyUI (con soporte de `MiniMaxH3Cache` y `H3RetakeStudio`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de vídeo.
- Latencia y throughput: no disponibles; el autor indica que la variante `int8_convrot` es aproximadamente un 20 % más rápida que `bf16`, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | see-through | p90 spikes | Similitud facial | Correlación `<Video 1>` | Licencia |
|---|---|---:|---:|---:|---:|---|
| DopeRef | Híbrido FL2VA+Ref2VA | 0,0184 | 0,0336 | 0,471 | 0,638 | other |
| FL2VA | Base MiniMax H3 | 0,0180 | 0,0401 | 0,442 | 0,563 | other (Comfy-Org) |
| Ref2VA | Base MiniMax H3 | 0,0212 | 0,0433 | 0,487 | 0,727 | other (Comfy-Org) |
| smhfacct b20-49 | Híbrido comunitario | 0,0191 | 0,0372 | 0,405 | 0,592 | no disponible |

DopeRef se sitúa entre FL2VA y Ref2VA: mejora la fidelidad a referencias de FL2VA con un coste mínimo en ghosting (1,03x frente a 1,20x de Ref2VA) y supera al híbrido comunitario `b20-49` en similitud facial y correlación de borde. En timelines largos con caché activada, la ventaja en ghosting frente a `b20-49-int8` se amplía al 45 %.

## Limitaciones y advertencias

- El `bf16` es la referencia verificada; el autor indica que las comprobaciones de render completas de la variante `int8_convrot` están "en curso", por lo que su calidad final no está plenamente validada.
- Riesgo de ghosting translúcido y artefactos "celofán" en movimiento rápido, aunque reducidos frente a Ref2VA; no eliminados por completo.
- La licencia es "other" y no se detallan los términos exactos; es imprescindible revisar las condiciones de los modelos padre (Comfy-Org) antes de cualquier uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento, lo que limita la evaluación de riesgos de alucinación y sesgo.
- El modelo está especializado en image-to-video; no se documentan capacidades de texto, razonamiento, código ni tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- La receta de fusión depende de la herramienta `H3HybridLab` y de los checkpoints pruned de Comfy-Org; cambios en estos últimos pueden romper la reproducibilidad.
- El rebase de AdaLN asume una correspondencia concreta de la `adaln_t_table` entre ambos padres; variantes futuras de los modelos base podrían invalidar el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/CCP6/DopeRef
- Modelos padre (referenciados en la model card, sin URL directa): `minimax_h3_fl2va_pruned_bf16.safetensors` y `minimax_h3_ref2va_pruned_bf16.safetensors` de Comfy-Org
- Herramienta de fusión referenciada: `H3HybridLab` (sin URL disponible)
- Herramienta de retake referenciada: `H3RetakeStudio` (sin URL disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
