# Dexverse-CSI/ckpt-archive-2026-12-14

## Resumen

`Dexverse-CSI/ckpt-archive-2026-12-14` no es un modelo único, sino un repositorio de archivo publicado por Dexverse-CSI que agrupa checkpoints de políticas robóticas y modelos base del ecosistema DexJoCo-X y DexVerse, cuyos últimos pesos se guardaron entre el 14 y el 20 de diciembre de 2026 (huso horario KST). La model card indica 93 carpetas y 132 GB de pesos en el conjunto del archivo, de los cuales este repositorio en Hugging Face ocupa 6,6 GB.

Las entradas documentadas corresponden a políticas de manipulación con una sola mano (benchmark DexJoCo-X, variante de un brazo) construidas sobre dos backbones: pi05 y SmolVLA. Las variantes SmolVLA se entrenaron 20.000 pasos con tamaño de lote 128 sobre 18 de las 21 celdas del benchmark, y exploran distintas representaciones del espacio de acción de la mano (celdas canónicas de articulación de DexFormer, espacios jerárquicos HF18s, tokens de muñeca y puntos de agarre fijos), con tasas de éxito que van del 46,9% al 71,8% en las celdas entrenadas.

Su relevancia es de trazabilidad experimental: permite reproducir y comparar ablaciones de representación del espacio de acción en políticas VLA robóticas. No es un modelo de lenguaje, de visión ni de propósito general, y no incluye decodificadores de espacio latente ni información de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas VLA robóticas sobre backbones pi05 y SmolVLA (arquitectura interna de cada backbone no disponible) |
| Parametros totales | No disponible (la model card solo cita 298K parámetros para el espacio latente XL-VLA de 21 celdas) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto; la model card está en coreano e inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors; estructura `<carpeta>/checkpoints/<step>/pretrained_model/` (los modelos base, directamente en la carpeta) |

## Arquitectura y entrenamiento

El archivo reúne checkpoints semanales de políticas de control robótico. Cada carpeta equivale a un checkpoint. Las variantes sobre SmolVLA comparten configuración de entrenamiento: 20.000 pasos, lote de 128, sin embeddings (`noemb`) y con 18 celdas de entrenamiento, dejando fuera tres celdas (`hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`; en la variante b3 se cambian por `hammer_nail:linkerhand_l20`, `pick_bucket:xhand`, `single_hand_hanoi:sharpa_wave`).

La innovación destacable es la definición del espacio de acción de la mano: celdas canónicas de articulación de DexFormer (4 celdas por dedo, sin espacio latente aprendido), espacio jerárquico HF18s (tokens de articulaciones actuadas y mimic, latente de 32 = 6x5 dedos + 2 de mano), tokens de muñeca (x2, con variante `hz` de entrada cero), y puntos de agarre fijos por mano (A1, `wrist2gp`) o por tarea y mano (GPC). Las cabezas se organizan en un flujo único o en una jerarquía compartida (flujos de muñeca, mano y 5 dedos, con pesos de dedo compartidos) con variantes `fhand` y `fself`. La variante sobre pi05 usa el espacio latente XL-VLA (tabla principal, 21 celdas, 298K parámetros) más valores de muñeca x2, a 30.000 pasos. No consta información sobre volumen de datos, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones motrices para manipulación robótica de una sola mano en el benchmark DexJoCo-X.
- Políticas condicionadas por observación (VLA), no generación de texto ni de código.
- Soporte de espacio de acción jerárquico con flujos separados para muñeca, mano y dedos y pesos compartidos entre dedos.
- Variantes con puntos de agarre fijos (A1 por mano, GPC por tarea y mano) para generalización a celdas no entrenadas.
- Resultados por celda de benchmark con recuento éxito/total reconstruido desde las carpetas de evaluación originales.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio o modo de razonamiento.

## Casos de uso

- Reproducción de ablaciones de representación del espacio de acción: el archivo ofrece pares controlados (mismo backbone, mismo número de pasos, distinta cabeza o distinta normalización) para medir el efecto de cada decisión de diseño.
- Selección de punto de partida para entrenar una política de mano: los resultados permiten elegir la configuración de mayor tasa de éxito en celdas entrenadas (71,8% con `mshier-shared-hz`, 20k pasos) frente a configuraciones más simples (46,9% con flujo único).
- Evaluación de generalización a celdas no vistas: las variantes con A1 y GPC reportan tasas del 11,1% al 12,2% en las celdas excluidas del entrenamiento, útiles para estudiar transferencia a manos y tareas nuevas.
- Auditoría de resultados: las cifras se recalculan desde las carpetas de evaluación originales, con exclusión de evaluaciones diagnósticas y criterio documentado ante evaluaciones repetidas, lo que facilita comprobar afirmaciones de la tabla.
- Fine-tuning de políticas SmolVLA sobre un subconjunto de tareas: los checkpoints de 20k pasos sirven como inicialización para adaptar la política a una tarea concreta del benchmark.
- Integración en un banco de pruebas de manipulación con una mano: los pesos safetensors se cargan bajo la ruta `<carpeta>/checkpoints/<step>/pretrained_model/` para evaluar en el entorno DexJoCo-X.
- Trazabilidad de versiones: el archivo semanal permite fijar por fecha (14–20 de diciembre de 2026) qué pesos se usaron en cada experimento.

## Benchmarks y rendimiento

Resultados publicados en la model card (éxito/total; los valores de DexVerse se omiten por corresponder al diseño de evaluaciones antiguo; los decodificadores de espacio latente no están incluidos en el repositorio):

| Checkpoint | Backbone | Pasos | Resultado |
|---|---|---|---|
| `pi05-...-xlvlac21w2_tn-single-all-...-b128-s30k` | pi05 | 30k | 541/1050 (51,5%) |
| `smolvla-...-dxf18w2_tn-single-...-mshier-shared-...-s20k` | SmolVLA | 20k | 1774/2700 (65,7%); celdas excluidas 0/450 |
| `smolvla-...-dxf18w2_tn-single-...-noemb-...-s20k` | SmolVLA | 20k | 1595/2700 (59,1%); celdas excluidas 0/450 |
| `smolvla-...-dxfw2_...-msfhand-shared-hz-...-s20k` | SmolVLA | 20k | 1774/2700 (65,7%) |
| `smolvla-...-dxfw2_...-msfself-shared-hz-...-s20k` | SmolVLA | 20k | 1831/2700 (67,8%) |
| `smolvla-...-dxfw2_...-mshier-shared-hz-...-s20k` | SmolVLA | 20k | 1939/2700 (71,8%); celdas excluidas 0/450 |
| `smolvla-...-dxfw2_...-mshier-shared-hz-sd43-...-s20k` | SmolVLA | 20k | 1812/2700 (67,1%); celdas excluidas 0/450 |
| `smolvla-...-dxfw2_...-mshier-shared-hz-sd44-...-s20k` | SmolVLA | 20k | 1728/2700 (64,0%); celdas excluidas 0/450 |
| `smolvla-...-dxfw2_...-noemb-...-s20k` | SmolVLA | 20k | 1265/2700 (46,9%); celdas excluidas 0/450 |
| `smolvla-...-dxfw2gp_...-msfhand-shared-hz-...-s20k` | SmolVLA | 20k | 1807/2700 (66,9%); celdas excluidas 124/450 (27,6%) |
| `smolvla-...-dxfw2gp_...-msfself-shared-hz-...-s20k` | SmolVLA | 20k | 1920/2700 (71,1%); celdas excluidas 53/450 (11,8%) |
| `smolvla-...-dxfw2gp_...-mshier-shared-hz-...-s20k` | SmolVLA | 20k | celdas excluidas 55/450 (12,2%) |
| `smolvla-...-hf18saw2_...-mshier-shared-...-s20k` | SmolVLA | 20k | 1747/2700 (64,7%) |
| `smolvla-...-hf18sb3w2_...-mshier-shared-...-s20k` | SmolVLA | 20k | 1583/2700 (58,6%); celdas excluidas 0/450 |
| `smolvla-...-hf18sb3w2gpc_...-mshier-shared-...-s20k` | SmolVLA | 20k | 1828/2700 (67,7%); celdas excluidas 50/450 (11,1%) |

No se publican resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El archivo completo declara 132 GB de pesos; este repositorio en Hugging Face ocupa 6,6 GB, aunque no se detalla qué subconjunto de carpetas contiene.
- El tamaño por checkpoint y la VRAM necesaria para inferencia no están disponibles; sus backbones son ligeros (SmolVLA y pi05) y con toda probabilidad caben en GPU de consumo, pero esto no está confirmado en la información suministrada.
- GPU recomendadas: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); los pesos están en safetensors bajo `<carpeta>/checkpoints/<step>/pretrained_model/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este archivo (SmolVLA / pi05) | DexVerse (mismo autor) | Otros modelos de manipulación robótica |
|---|---|---|---|
| Tipo | Checkpoints de políticas de manipulación con una mano | Checkpoints del mismo ecosistema | No disponible en la información están disponibles |
| Benchmark | DexJoCo-X, 21 celdas | Omitido en la model card por diseño de evaluación antiguo | No disponible |
| Pasos | 20k (SmolVLA) y 30k (pi05) | No disponible | No disponible |
| Contexto | No aplica | No aplica | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio en Hugging Face, 0 descargas y 0 likes en el momento de la consulta | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; no debe evaluarse con benchmarks habituales de LLM ni utilizarse como asistente.
- La licencia, los idiomas y la pipeline no están declarados en el repositorio, lo que impide asumir permisos de uso comercial o militar.
- No se incluyen los decodificadores de espacio latente (decodificadores de la mano), por lo que las políticas que usan espacio latente no son ejecutables de forma completa solo con este repositorio.
- Los resultados proceden de celdas seleccionadas (18 de 21); las celdas excluidas muestran tasas de éxito de 0/450 en la mayoría de variantes sin puntos de agarre fijos, y del 11,1% al 12,2% con A1 o GPC.
- Los valores de la variante `mshier-shared-hz` para el total de las 18 celdas entrenadas y para las celdas excluidas no figuran en la información disponible.
- El archivo corresponde a una semana concreta y a un solo criterio de evaluación; evaluaciones diagnósticas están excluidas y varias carpetas de DexVerse quedan omitidas, lo que limita comparaciones históricas.
- Riesgo de sesgo y de alucinación: no aplica en el sentido habitual de LLM; el riesgo relevante es de transferencia (las políticas pueden degradarse en tareas no vistas) y de sobreajuste a las 18 celdas de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa ni README en castellano; la documentación está en coreano e inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-12-14
- Resultados de búsqueda web sin relación con el modelo (contexto de criptomonedas): https://www.gate.com/learn/articles/our-across-thesis/1232
- Resultado de búsqueda web sin relación con el modelo (contexto de criptomonedas): https://coinbureau.com/review/zircuit-review
- Artículos sobre pi05 y SmolVLA, y repositorios de las políticas y del benchmark DexJoCo-X: no disponible en la información suministrada.
