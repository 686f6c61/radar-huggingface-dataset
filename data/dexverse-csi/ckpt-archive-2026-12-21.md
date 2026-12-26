# Dexverse-CSI/ckpt-archive-2026-12-21

## Resumen

`Dexverse-CSI/ckpt-archive-2026-12-21` no es un modelo generativo de texto, sino un repositorio de archivo de checkpoints de investigación en robótica y aprendizaje por imitación, publicado por el usuario **Dexverse-CSI**. Agrupa 39 carpetas con un total de 297 GB de pesos, correspondientes a políticas de control robótico (no modelos de lenguaje) cuyos últimos pesos se guardaron entre el 21 y el 27 de diciembre de 2026 (hora estándar de Corea, KST).

Los checkpoints pertenecen principalmente a dos familias de arquitecturas: variantes de **pi05** y variantes de **SmolVLA**, entrenadas y evaluadas sobre el benchmark **DexJoCo-X** (tareas de manipulación robótica con una y dos manos) y sobre **DexVerse**. Las carpetas contienen gran cantidad de experimentos de ablación: espacios de acción en articulaciones o en espacio canónico de dedos, cabezas de decodificación jerárquicas o compartidas, y alineaciones por puntos de contacto, posición de almohadillas y puntos funcionales (GPO).

El interés de este repositorio ahora mismo es documental: sirve como historial semanal reproducible de resultados de políticas de manipulación diestra (porcentajes de éxito sobre 1050 o 900 episodios), no como un modelo listo para desplegar. La propia model card advierte de que los decodificadores de espacio latente (espacio de la mano) no están incluidos, por lo que estos pesos no son autosuficientes para ejecutar las tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de control robótico: pi05 y SmolVLA (sin detalles de arquitectura interna en la información disponible) |
| Parametros totales | No disponible (297 GB de pesos en 39 carpetas, tamaño por checkpoint no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: políticas de manipulación, no modelos de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Carpetas `<folder>/checkpoints/<step>/pretrained_model/`; formato de fichero no especificado en la model card |

## Arquitectura y entrenamiento

El archivo reúne políticas de imitación para robots manipuladores con mano diestra. Los backbones documentados son **pi05** (en la variante `pi05-dexjoco-x-jointw2all_tn-both-all-pi05-ft-noemb-b128-s30k` y similares) y **SmolVLA** (en las variantes `smolvla-dexjoco-x-...`). Los espacios de acción incluyen el espacio articular (valores de articulación, valores de muñeca ×2 y normalización sobre todas las columnas), el espacio canónico de articulaciones de DexFormer (`dxf18w2`, `dxf42bw2`) y un espacio jerárquico de dedos HF18s con 32 dimensiones latentes (6×5 de dedos más 2 de mano).

El entrenamiento se organiza por número de pasos (5k a 50k) y por número de "celdas" (tareas/condiciones): 42 celdas completas para Dexter-JoCo-X con una y dos manos, 21 celdas para una mano, o 18 celdas en ablaciones que excluyen `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`. Varias variantes de SmolVLA incorporan una cabeza **jerárquica compartida** con flujo separado para muñeca | mano | 5 dedos (pesos de dedos compartidos), así como características adicionales de alineación: `hf18s-pad1`, `hf18s-padsp1`, `hf18s-padsrc1000`, `hf18s-patch1000`, posición de punta `1000` y **GPO** (puntos funcionales fijos por tarea, mano y objeto, leídos de las demostraciones). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; en la información disponible no aparecen técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación con una mano y con dos manos sobre el benchmark DexJoCo-X.
- Generación de acciones en espacio articular y en espacios latentes jerárquicos de dedos.
- Variantes con cabeza compartida por flujo (muñeca, mano, dedos) que reutilizan pesos entre dedos.
- Alineaciones geométricas opcionales: almohadillas de contacto, posición de puntas y puntos funcionales GPO.
- Evaluación sistemática por pasos de entrenamiento (5k, 10k, 15k, 20k, 25k, 30k, 35k, 40k, 45k, 50k).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de imitación robótica: usar los checkpoints con su número de paso exacto (por ejemplo, `...-s40k`, paso 40k) para replicar los porcentajes de éxito publicados en la tabla de la model card.
- Estudio de escalado por pasos de entrenamiento: comparar éxito entre 10k, 20k y 30k pasos en la misma configuración (`pi05-dexjoco-x-jointw2all_tn-both-all-...`) para analizar la curva de aprendizaje.
- Ablación de espacios de acción: contrastar espacio articular frente a espacio canónico DexFormer frente a espacio jerárquico HF18s sobre las mismas 18 celdas de entrenamiento.
- Investigación sobre cabezas jerárquicas compartidas: evaluar si compartir pesos entre los cinco dedos afecta al éxito en las celdas no vistas (las tres excluidas en las ablaciones).
- Diseño de representaciones de contacto: comparar las variantes con almohadillas (`pad1`, `padsp1`, `padsrc1000`) frente a las de superficie (`patch1000`) y punta, midiendo su efecto en las celdas excluidas del entrenamiento.
- Referencia de evaluación interna: usar los recuentos éxito/total (por ejemplo, 634/1050 = 60,4% en una mano a 40k pasos) como línea base para nuevas políticas.

## Benchmarks y rendimiento

Resultados de éxito/total recalculados por el autor a partir de las carpetas de evaluación originales; se excluyen las ejecuciones de diagnóstico y se omiten los resultados de DexVerse por usar una disposición antigua.

| Checkpoint / carpeta | Backbone | Configuración | Resultado |
|---|---|---|---|
| `pi05-dexjoco-x-jointw2all_tn-both-all-pi05-ft-noemb-b128-s30k` | pi05 | Una + dos manos, 42 celdas | 10k una mano: 163/1050 (15,5%); 20k una mano: 441/1050 (42,0%); 20k dos manos: 179/1050 (17,0%); 30k una mano: 570/1050 (54,3%); 30k dos manos: 276/1050 (26,3%) |
| `pi05-dexjoco-x-jointw2all_tn-both-all-pi05-ft-noemb-b128-s40k` | pi05 | Una + dos manos, 42 celdas | 40k una mano: 533/1050 (50,8%); 40k dos manos: 312/1050 (29,7%) |
| `pi05-dexjoco-x-jointw2all_tn-both-all-pi05-ft-noemb-b128-s50k` | pi05 | Una + dos manos, 42 celdas | 50k una mano: 623/1050 (59,3%); 50k dos manos: 123/800 (15,4%) [16 celdas] |
| `pi05-dexjoco-x-jointw2all_tn-single-all-pi05-ft-noemb-b128-s30k` | pi05 | Una mano, 21 celdas | 10k: 287/1050 (27,3%); 20k: 458/1050 (43,6%); 30k: 603/1050 (57,4%) |
| `pi05-dexjoco-x-jointw2all_tn-single-all-pi05-ft-noemb-b128-s40k` | pi05 | Una mano, 21 celdas | 40k: 634/1050 (60,4%) |
| `smolvla-dexjoco-x-dxf18w2_tn-single-diag-abl1219-ft-wide7808-noemb-b128-s20k` | SmolVLA (MLP ×7808) | Una mano, 18 celdas | 545/900 (60,6%) en celdas entrenadas |
| `smolvla-dexjoco-x-dxf42bw2_tn-both-diag-base-ft-hist5-all-noemb-b128-s30k` | SmolVLA | Una + dos manos, 42 celdas | 30k una mano: 304/1050 (29,0%); 30k dos manos: 153/900 (17,0%) |
| `smolvla-dexjoco-x-hf18shw2_tn-single-diag-abl1221-ft-noemb-b128-s20k` | SmolVLA (HF18s) | Una mano, 18 celdas | Celdas entrenadas: 547/900 (60,8%); celdas excluidas: 0/150 (0,0%) |
| `smolvla-dexjoco-x-hf18spadposw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + padpos1000 + GPO, jerárquica compartida) | 18 celdas | Celdas excluidas: 94/450 (20,9%) |
| `smolvla-dexjoco-x-hf18spadspw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + padsp1 + GPO) | 18 celdas | Celdas excluidas: 119/450 (26,4%) |
| `smolvla-dexjoco-x-hf18spadsrctipw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + punta + padsrc + GPO) | 18 celdas | Celdas excluidas: 99/450 (22,0%) |
| `smolvla-dexjoco-x-hf18spadsrcw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + padsrc + GPO) | 18 celdas | Celdas excluidas: 139/450 (30,9%) |
| `smolvla-dexjoco-x-hf18spadw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + pad1 + GPO) | 18 celdas | Celdas excluidas: 131/450 (29,1%) |
| `smolvla-dexjoco-x-hf18spatchtipw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + punta + superficie + GPO) | 18 celdas | Celdas excluidas: 67/450 (14,9%) |
| `smolvla-dexjoco-x-hf18spatchw2gpo_...-mshier-shared-noemb-b128-s20k` | SmolVLA (HF18s + superficie + GPO) | 18 celdas | Celdas excluidas: 100/450 (22,2%) |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks de lenguaje: este repositorio no contiene modelos de lenguaje. La model card está truncada y podría haber más filas no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la información solo indica un volumen agregado de 297 GB distribuido en 39 carpetas).
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo?: no disponible (depende del tamaño de cada checkpoint individual, que no se documenta).
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp ni Ollama; la estructura de carpetas (`checkpoints/<step>/pretrained_model/`) sugiere carga directa desde código de entrenamiento robótico, no un servidor de inferencia estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Dexverse-CSI/ckpt-archive-2026-12-21` (pi05, 40k single) | Archivo de checkpoints (política robótica) | No disponible | No disponible | 634/1050 (60,4%) en una mano | No disponible | 0 descargas, 0 likes |
| `smolvla-dexjoco-x-dxf18w2_tn-single-diag-abl1219-...` (SmolVLA, 20k) | Checkpoint SmolVLA en el mismo repo | No disponible | No disponible | 545/900 (60,6%) en celdas entrenadas | No disponible | Incluido en el mismo archivo |
| `smolvla-dexjoco-x-hf18shw2_...` (SmolVLA HF18s, 20k) | Checkpoint SmolVLA con cabeza jerárquica | No disponible | No disponible | 547/900 (60,8%) en celdas entrenadas; 0/150 en excluidas | No disponible | Incluido en el mismo archivo |

No se dispone de información sobre otros archivos de checkpoints ni sobre modelos comparables de terceros. No disponible.

## Limitaciones y advertencias

- **No es un modelo de texto**: no sirve para generación, razonamiento, código ni conversación. Es un archivo de políticas de control robótico.
- **Decodificadores de espacio latente ausentes**: la model card indica explícitamente que los decodificadores de espacio de la mano no están en el repositorio, por lo que estos pesos no son suficientes para ejecutar la mano completa.
- **Licencia no declarada**: la licencia es "no disponible", lo que impide confirmar el uso comercial en producción.
- **Repositorio de descarga cero**: 0 descargas y 0 likes; no hay validación externa de los pesos.
- **Documentación truncada**: la model card proporcionada se corta en la fila `smolvla-dexjoco-x-hf18stip1000w2gpo_tn-single-diag`, por lo que faltan posibles entradas de la tabla.
- **Resultados parciales por configuración**: en una mano/42 celdas los porcentajes caen con los pasos al comparar la variante integrada con la específica de una sola mano; los resultados de dos manos son mucho más bajos (26,3%–29,7%) que los de una mano.
- **Generalización limitada a tareas no entrenadas**: en `hf18shw2` las celdas excluidas marcan 0/150 (0,0%), lo que indica un sobreajuste fuerte a las tareas de entrenamiento; las variantes con alineaciones GPO suben hasta el 30,9% en esas celdas, pero no a niveles de una mano entrenada.
- **Sin datos de sesgo, alucinación, idioma ni contexto**: no disponibles porque el objeto no es un modelo lingüístico.
- **Idioma de la documentación**: las etiquetas de la model card están en coreano e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-12-21
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
