# Dexverse-CSI/ckpt-archive-2026-12-21

## Resumen

`Dexverse-CSI/ckpt-archive-2026-12-21` es un repositorio de archivo publicado por Dexverse-CSI en Hugging Face que agrupa 39 carpetas de checkpoints entrenados para el benchmark de robótica DexJoCo-X (variantes de una y dos manos). El repo pesa 296 GB y sus pesos están en formato safetensors. Aunque el ID del repositorio parece un identificador de modelo, no lo es: es un almacén semanal de checkpoints, no un modelo con una identidad única.

Las políticas incluidas usan dos backbones distintos: pi05 (una familia de modelos visión-lenguaje-acción) y SmolVLA (una variante compacta de VLA basada en SmolLM y un módulo de acción). Las tareas son de manipulación robótica de una o dos manos con espacio de acción en articulaciones (joint space) y variantes de espacio latente para dedos (DexFormer y espacios jerárquicos HF18s). Las evaluaciones reportadas por el autor son ratios éxito/total sobre 1050 episodios (o 900/450 según qué celdas se entrenen).

No es un modelo listo para producción ni un checkpoint único reutilizable: es un paquete de comparaciones experimentales entre arquitecturas, espacios de acción y esquemas de normalización, útil para investigadores que quieran reproducir o auditar los resultados de DexJoCo-X durante la semana 2026-12-21/2026-12-27 (KST). Su relevancia hoy es documental: consolida en un solo lugar todas las variantes y sus métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de checkpoints VLA: pi05 y SmolVLA (no disponible la arquitectura exacta de cada backbone) |
| Parametros totales | No disponible (varía por checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`<carpeta>/checkpoints/<step>/pretrained_model/`) |
| Tamano del repositorio | 296 GB, 39 carpetas |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-26 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio archiva políticas de manipulación robótica entrenadas sobre el benchmark DexJoCo-X para tareas de una mano (21 celdas) y de dos manos (42 celdas). Los backbones empleados son pi05 (checkpoints con `pi05` en el nombre y ajuste fino con `noemb`, `b128`, entre 30k y 50k steps) y SmolVLA (variantes `dxf18w2`, `dxf42bw2`, `hf18s...` con pasos de 20k y batch 128). La mayoría de los checkpoints siguen un esquema de fine-tuning sobre el backbone con normalización global o por celda y cabezas de acción en distintos espacios: articulaciones explícitas, DexFormer en espacio canónico, o espacios jerárquicos de dedos con 32 dimensiones latentes (6x5 de dedos + 2 de mano).

Las variantes SmolVLA de la familia `hf18s` combinan dicho espacio jerárquico con señales auxiliares: alineaciones de pads de contacto (padpos, padsp, padsrc, pad, patch, patchtip), posiciones de punta de dedo (tip1000), y una representación de "punto funcional fijo por tarea, mano y objeto" (GPO) tomada de las demostraciones. Algunas variantes tienen cabezas jerárquicas con pesos compartidos entre los cinco streams de dedos con MLP de ancho 7808. En todos los casos son políticas entrenadas supervisadamente sobre demostraciones (imitación), sin datos de refuerzo ni de RLHF/DPO en la información disponible.

Los resultados del autor son ratios de éxito sobre episodios de evaluación y se recalculan a partir de las carpetas crudas de evaluación, excluyendo diagnósticos y evaluaciones con la maquetación antigua.

## Capacidades

- Políticas de manipulación robótica de una mano (21 celdas) y dos manos (42 celdas) sobre DexJoCo-X.
- Acciones emitidas en espacio de articulaciones (valores de junta + valor de muñeca duplicado) o en espacios latentes de dedos (DexFormer, HF18s).
- Ajuste fino con batch 128 y pasos entre 5k y 50k según checkpoint.
- Variantes con señales auxiliares de contacto (pads) y posición de punta de dedo.
- Variantes con un punto funcional fijo (GPO) por tarea, mano y objeto, extraído de demostraciones.
- Variantes con cabeza jerárquica y pesos compartidos entre dedos.
- No hay capacidades de texto, visión, tool calling, agentes ni multilingües declaradas: son checkpoints de política robótica.

## Casos de uso

- Comparar el efecto del número de pasos de fine-tuning sobre el éxito de una mano en pi05: los checkpoints `s30k`, `s40k`, `s50k` permiten trazar la curva 15.5% (10k) → 42.0% (20k) → 54.3% (30k) → 50.8% (40k) → 59.3% (50k).
- Evaluar la degradación al pasar de una mano a dos manos en pi05: los mismos checkpoints reportan ambos regímenes (por ejemplo 54.3% una mano frente a 26.3% dos manos en 30k) para estudiar el coste de coordinación bimanual.
- Ablación de espacios de acción con SmolVLA: comparar DexFormer canónico (`dxf18w2`, 60.6% éxito en celdas entrenadas) frente a espacios jerárquicos HF18s con distintas señales (padpos, padsrc, patchtip, etc.) y medir el éxito en celdas retenidas.
- Replicar configuraciones con cabeza jerárquica compartida: usar `hf18spadpos` o `hf18spadsrctip` como base para nuevos experimentos con pads de contacto o tips.
- Auditar reproducibilidad de resultados: los ratios se recalculan desde las carpetas crudas de evaluación, lo que permite volver a procesarlas con otro criterio de agregación.
- Investigar generalización fuera de distribución: las variantes `dxf18w2` y `hf18s` entrenadas en 18 celdas dejan fuera tres (`hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`) y reportan éxito 0/150 en las retenidas, útil para cuantificar el olvido o la falta de transferencia.
- Servir como archivo de referencia semanal: 39 carpetas con checkpoints datados permiten registrar exactamente qué pesos se produjeron cada semana en el proyecto DexJoCo-X/DexVerse.

## Benchmarks y rendimiento

Los resultados publicados por el autor son ratios de éxito/total sobre 1050 episodios de evaluación (o 900/450 en configuraciones con celdas retenidas). Se muestran a continuación las cifras clave.

| Checkpoint | Configuración | Éxito una mano | Éxito dos manos |
|---|---|---|---|
| pi05-dexjoco-x jointw2all_tn-both-all s30k | pi05, 42 celdas | 570/1050 (54.3%) a 30k | 276/1050 (26.3%) a 30k |
| pi05-dexjoco-x jointw2all_tn-both-all s40k | pi05, 42 celdas | 533/1050 (50.8%) a 40k | 312/1050 (29.7%) a 40k |
| pi05-dexjoco-x jointw2all_tn-both-all s50k | pi05, 42 celdas | 623/1050 (59.3%) a 50k | 206/1050 (19.6%) a 50k (21 celdas) |
| pi05-dexjoco-x jointw2all_tn-single-all s30k | pi05, 21 celdas | 603/1050 (57.4%) a 30k | no aplica |
| pi05-dexjoco-x jointw2all_tn-single-all s40k | pi05, 21 celdas | 634/1050 (60.4%) a 40k | no aplica |
| smolvla-dexjoco-x-dxf18w2 (wide 7808) | SmolVLA, 18 celdas entrenadas | 545/900 (60.6%) | no aplica |
| smolvla-dexjoco-x-dxf42bw2 s30k | SmolVLA, 42 celdas | 304/1050 (29.0%) | 184/1050 (17.5%) |
| smolvla-dexjoco-x-hf18shw2 | SmolVLA, 18 celdas entrenadas | 547/900 (60.8%); 0/150 en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+padpos (mshier shared) | SmolVLA, 18 celdas entrenadas | 94/450 (20.9%) en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+padsp (mshier shared) | SmolVLA, 18 celdas entrenadas | 119/450 (26.4%) en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+padsrc (mshier shared) | SmolVLA, 18 celdas entrenadas | 139/450 (30.9%) en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+pad (mshier shared) | SmolVLA, 18 celdas entrenadas | 131/450 (29.1%) en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+patch (mshier shared) | SmolVLA, 18 celdas entrenadas | 100/450 (22.2%) en retenidas | no aplica |
| smolvla-dexjoco-x-hf18s+patchtip (mshier shared) | SmolVLA, 18 celdas entrenadas | 67/450 (14.9%) en retenidas | no aplica |

No hay resultados de benchmarks de texto estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada; la evaluación es exclusivamente sobre el benchmark robótico DexJoCo-X.

## Requisitos de hardware

- VRAM para inferencia: no disponible (varía por checkpoint; el repositorio pesa 296 GB en total y mezcla pi05 y SmolVLA, con fine-tunings de batch 128 y pasos hasta 50k).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos están en safetensors y siguen una estructura `<carpeta>/checkpoints/<step>/pretrained_model/`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (se trata de políticas VLA, no de modelos de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Espacio de acción | Celdas | Éxito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05 (jointw2all, s50k) | pi05 | Articulaciones explícitas | 42 (21/42) | 59.3% una mano / 19.6% dos manos | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA dxf18w2 (wide 7808) | SmolVLA | DexFormer canónico | 18 entrenadas | 60.6% en entrenadas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA hf18s+padpos | SmolVLA | HF18s jerárquico con padpos | 18 entrenadas + 3 retenidas | 20.9% en retenidas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA hf18s+padsp | SmolVLA | HF18s jerárquico con padsp | 18 entrenadas + 3 retenidas | 26.4% en retenidas | no disponible | Hugging Face (Dexverse-CSI) |

Estas comparativas son internas al propio repositorio: no se dispone de referencias externas a pesos de políticas de manipulación publicados con las mismas métricas y condiciones.

## Limitaciones y advertencias

- Licencia no disponible en la model card ni en los metadatos: no debe asumirse uso comercial permitido.
- Idiomas y pipeline no disponibles en los metadatos.
- El repositorio es un archivo semanal de checkpoints (39 carpetas), no un modelo singular; no tiene un `pipeline_tag`, ni parámetros totales declarados, ni README de uso en español.
- No incluye decodificadores en espacio latente (latent-space decoders): los repositorios hermanos que sí los contienen no están aquí.
- Las cifras de éxito son ratios sobre número fijo de episodios (1050, 900 o 450) calculados por el propio autor; no hay pruebas independientes publicadas.
- Los resultados de DexVerse con la maquetación antigua se omiten deliberadamente por el autor.
- Las variantes con 18 celdas entrenadas dejan fuera tres celdas específicas y reportan 0/150 de éxito en las retenidas: la generalización fuera de distribución está lejos de ser satisfactoria.
- Algunas variantes con 21/42 celdas reportan成功率 del orden de 15-30%, y las variantes dos manos caen por debajo del 30%, lo que limita su uso directo en robótica bimanual sin ajuste adicional.
- El repositorio no documenta el tipo de robot, el conjunto de demostraciones, ni las métricas de seguridad necesarias para despliegue en producción.
- El tamaño del repo (296 GB) hace inviable su manejo por descarga completa en la mayoría de entornos; conviene filtrar por carpeta y paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-12-21
- Página del autor: https://huggingface.co/Dexverse-CSI
- No se han encontrado enlaces adicionales relevantes (papers, blog, demos o repos) en la búsqueda web realizada. El único resultado devuelto, `https://shattered.io/across-bridge-sdk-automate-l2-transfers-2026/`, no guarda relación con este repositorio y no se incluye por no ser fuente fiable.
