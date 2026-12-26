# Dexverse-CSI/ckpt-archive-2026-12-07

## Resumen

`ckpt-archive-2026-12-07` es un repositorio de archivo publicado por Dexverse-CSI que agrupa 54 carpetas de puntos de control (checkpoints) entrenados para tareas de manipulación robótica diestra (dexterous manipulation) en el benchmark DexJoCo-X de una sola mano. No se trata de un modelo único, sino de una colección de variantes de políticas robóticas construidas sobre dos espinas dorsales (*backbones*) distintas: `pi05` y `SmolVLA`. Los pesos se guardan en formato safetensors y el repositorio ocupa 80,5 GB.

El interés de este archivo es que documenta una comparativa experimental amplia sobre espacios latentes de mano y cabezales de atención: codificadores de articulaciones compartidos (MS18, HF12, HF16, HF18s), pérdidas de alineación entre manos y dedos (E1 a E4), y arquitecturas de *multi-stream* con atención compartida o separada. Los resultados por celda (aciertos/total) se reportan en la model card y permiten comparar variantes entre sí, con tasas que oscilan entre el 36,2 % y el 71,9 % de aciertos sobre las celdas entrenadas.

No es un modelo de lenguaje ni un modelo multimodal de propósito general: no hay datos de contexto, idiomas, licencia ni pipeline declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas robóticas basadas en backbones `pi05` y `SmolVLA`, con cabezales de acción multi-cabeza (multi-stream) y espacios latentes de mano |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Numero de checkpoints | 54 carpetas, 82 GB de pesos (repositorio de 80,5 GB) |
| Benchmark | DexJoCo-X (una sola mano) |
| Paso de entrenamiento reportado | 20k en todos los checkpoints listados |
| Celdas de entrenamiento | 18 de 21 (excluidas: `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`) |
| Batch | b128 |

## Arquitectura y entrenamiento

Cada carpeta corresponde a un checkpoint entrenado sobre el benchmark DexJoCo-X, con dos backbones documentados: `pi05` y `SmolVLA`. Las variantes difieren principalmente en la representación de la acción: espacios latentes `MS18` (códec de token de articulación compartido para 7 manos con dimensión latente 8) más valores de muñeca ×2; espacios `T18` (obtenidos de XL-VLA con poses aleatorias y poses de demostración); y una familia `HF` (`HF12-w2`, `HF16-w2`, `HF18act`, `HF18d8`, `HF18s`) de espacios jerárquicos de dedos con tokens de articulación actuados y de imitación, con dimensión latente 32.

Las variantes sobre `HF18s` introducen pérdidas de alineación entre manos y entre dedos (E1, E2 y E4), sesgos de atención relacional entre dedos (E3) y distintas configuraciones de cabezal: una rama base, dos ramas con atención conjunta, `multi-stream full-shared`, `mshier-own` (pesos separados por stream) y `mshier-shared` (pesos compartidos entre dedos). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se menciona que los decodificadores de espacio latente no están incluidos en este repositorio.

## Capacidades

- Generación de acciones de manipulación robótica para una sola mano sobre el conjunto de tareas de DexJoCo-X.
- Representación de acciones con espacios latentes compartidos entre morfologías de mano (MS18, HF12, HF16, HF18s).
- Modelado jerárquico de la mano: articulaciones actuadas y articulaciones de imitación (mimic), con tokens separados por dedo.
- Atención multi-stream con configuraciones de pesos compartidos (`mshier-shared`) o separados (`mshier-own`).
- Pérdidas de alineación entre manos y entre dedos (E1, E2, E4) y sesgos de atención relacional (E3).
- Integración de valores de muñeca (*wrist values* ×2) junto con la acción de los dedos.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- **Investigación en representaciones latentes de mano**: comparar `MS18`, `T18`, `HF12-w2`, `HF16-w2` y `HF18s` en el mismo benchmark para aislar el efecto del espacio de acción; la model card ya lista tasas de acierto por variante (por ejemplo, 1601/2700 frente a 1723/2700).
- **Desarrollo de cabezales multi-stream en robótica**: partir de `mshier-own` (1941/2700, 71,9 %) o `mshier-shared` (1910/2700, 70,7 %) como línea base al diseñar nuevas arquitecturas de atención para manos diestras.
- **Transferencia entre morfologías de mano**: usar los checkpoints `MS18`, que definen un códec común de articulaciones para 7 manos, como punto de partida para adaptar políticas a un nuevo efector final.
- **Reproducción de experimentos**: el repositorio documenta paso (20k), batch (b128), celdas de entrenamiento (18 de 21) y exclusiones, lo que facilita replicar resultados de referencia en DexJoCo-X.
- **Estudio de pérdidas auxiliares**: comparar las variantes con pérdidas E1, E2, E3 y E4 frente a las versiones sin ellas para evaluar el impacto en el éxito de tarea (por ejemplo, E1: 1639/2700 frente a 1578/2700 de E3).
- **Archivo histórico de pesos**: conservar pesos de una semana concreta (2026-12-07 a 2026-12-13) para trazabilidad de experimentos en robótica de manipulación.

## Benchmarks y rendimiento

Los resultados disponibles son de éxito/total sobre las celdas de entrenamiento del benchmark DexJoCo-X, recalculados desde las carpetas de evaluación originales y excluyendo evaluaciones diagnósticas. La model card indica que los resultados de DexVerse de la disposición antigua se omiten.

| Variante (resumen) | Backbone | Espacio de acción / cabezal | Resultado (éxito/total) |
|---|---|---|---|
| `pi05 ... ms18d8w2` | pi05 | MS18 (latente 8) + muñeca ×2, 1 rama | 1451/2700 (53,7 %); celdas excluidas 0/450 |
| `pi05 ... xlvla_t18` | pi05 | T18 (XL-VLA ajustado) | 978/2700 (36,2 %); excluidas 0/450 |
| `smolvla ... hf12sw2` | SmolVLA | HF12-w2 + muñeca ×2 | 1601/2700 (59,3 %) |
| `smolvla ... hf16sw2` | SmolVLA | HF16-w2 + muñeca ×2 | 1719/2700 (63,7 %) |
| `smolvla ... hf18actw2` | SmolVLA | HF18act (latente 32) + muñeca ×2 | 1462/2700 (54,1 %) |
| `smolvla ... hf18d8w2` | SmolVLA | HF18d8 (latente 8) + muñeca ×2 | 1609/2700 (59,6 %) |
| `smolvla ... hf18sfiw2` | SmolVLA | HF18s + E2 + muñeca ×2 | 1576/2700 (58,4 %) |
| `smolvla ... hf18sfw2` | SmolVLA | HF18s + E1 + muñeca ×2 | 1639/2700 (60,7 %) |
| `smolvla ... hf18sgfiw2` | SmolVLA | HF18s + sesgo relacional + E4 | 1447/2700 (53,6 %) |
| `smolvla ... hf18sgw2` | SmolVLA | HF18s + E3 (sesgo relacional) | 1578/2700 (58,4 %) |
| `smolvla ... hf18sw2 ... aejoint` | SmolVLA | 2 ramas (muñeca / mano, attention conjunta) | 1723/2700 (63,8 %) |
| `smolvla ... msfull-shared` | SmolVLA | multi-stream full-shared | 1807/2700 (66,9 %) |
| `smolvla ... mshier-own` | SmolVLA | mshier-own | 1941/2700 (71,9 %) |
| `smolvla ... mshier-own sd43` | SmolVLA | mshier-own | 1728/2700 (64,0 %) |
| `smolvla ... mshier-own sd44` | SmolVLA | mshier-own | 1901/2700 (70,4 %) |
| `smolvla ... mshier-shared` | SmolVLA | mshier-shared | 1910/2700 (70,7 %) |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 80,5 GB en total, repartidos en 54 carpetas de checkpoints; el peso medio por checkpoint no está declarado.
- VRAM estimada: no disponible (no se indican parámetros totales por checkpoint).
- GPU recomendadas: no disponible; por el tamaño de los pesos y la naturaleza robótica de los modelos, se requiere GPU con capacidad suficiente para el checkpoint elegido, pero no hay cifras en la información.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama, TGI ni similar; los pesos están en safetensors bajo `<folder>/checkpoints/<step>/pretrained_model/`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark dominante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ckpt-archive-2026-12-07` (pi05) | no disponible | no disponible | DexJoCo-X: hasta 1451/2700 (53,7 %) | no disponible | Hugging Face, 80,5 GB |
| `ckpt-archive-2026-12-07` (SmolVLA, mshier-own) | no disponible | no disponible | DexJoCo-X: 1941/2700 (71,9 %) | no disponible | Hugging Face, 80,5 GB |
| `T18` (XL-VLA ajustado) | no disponible | no disponible | DexJoCo-X: 978/2700 (36,2 %) | no disponible | dentro del mismo repo |

No se ofrecen datos de otros modelos comparables fuera de este repositorio en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia: no puede asumirse uso comercial permitido.
- No se declara pipeline, idiomas ni tarea reconocida por la librería de Hugging Face.
- Los resultados de la model card son sobre celdas de entrenamiento (18 de 21); las 3 celdas excluidas (`hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`) quedan fuera de la evaluación y en varias variantes puntúan 0/450.
- Los resultados de DexVerse con la disposición antigua se omiten; la comparación es parcial.
- Los decodificadores de espacio latente no están incluidos, por lo que los checkpoints no son directamente desplegables sin ese componente.
- No hay información sobre sesgos, alucinación o composición del dataset de entrenamiento.
- El repositorio no tiene descargas ni likes en el momento de la consulta (0 y 0), lo que limita la validación comunitaria.
- La model card contiene algún dato incompleto o inconsistente: p. ej. `hf18d8w2` cita "0/300 (0,0 %) [20칸]" frente a "0/450" en el resto, y varias variantes omiten la línea de celdas excluidas.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-12-07
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
