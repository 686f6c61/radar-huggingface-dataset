# abakei/amortized-psma-reg

## Resumen

`amortized-psma-reg` es un conjunto de tres modelos de registro de imagen médica desarrollados por el autor abakei (usuario de Hugging Face) para su participación en el desafío Learn2Reg 2026 PSMAReg. La tarea abordada es el registro deformable longitudinal de exploraciones PET/CT con trazador PSMA: alinear una exploración de seguimiento con su exploración basal para que biomarcadores como el volumen tumoral metabólico (MTV) y la glucólisis lesional total (TLG) sean comparables entre ambas.

El método combina un alineamiento rígido previo con ANTs y una red neuronal de doble flujo y resolución gruesa a fina (denominada DPWC, con 80,2 millones de parámetros) que predice un campo de deformación difeomórfico residual a partir de las imágenes CT. La innovación principal es una pérdida basada en el jacobiano de la lesión que impide que la deformación altere el volumen de las lesiones PET, preservando la validez de los biomarcadores.

El modelo es relevante porque el registro de imagen médica suele requerir optimización iterativa costosa (del orden de minutos u horas por par de volúmenes); este enfoque amortizado reduce el registro a una única pasada hacia delante de unos 20 segundos, lo que lo hace viable en flujos clínicos y de investigación a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de doble flujo, resolución gruesa a fina (DPWC), predicción de deformación difeomórfica residual |
| Parametros totales | 80,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen médica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de doble flujo con esquema grueso a fino (DPWC) que recibe dos volúmenes CT (basal fijo y seguimiento móvil) en una rejilla de 192 × 192 × 288 vóxeles y produce un campo de desplazamiento en vóxeles de forma (3, 192, 192, 288) sobre la rejilla basal. El registro se completa con un alineamiento rígido previo mediante ANTs antes de la pasada de la red. La deformación predicha es difeomórfica, lo que garantiza invertibilidad y regularidad del campo.

El entrenamiento se realizó sobre los datos de entrenamiento del desafío Learn2Reg 2026 PSMAReg (202 pares de entrenamiento con etiquetas de órganos y máscaras de lesiones PET). La función de pérdida combina términos de correlación cruzada normalizada (NCC), Dice, ciclo, suavidad y una pérdida específica sobre el jacobiano de la lesión (con pesos λc = 0,01 y λℓ = 1) que penaliza los cambios de volumen en las lesiones PET. Se publican tres variantes: `psmareg_challenge.pt` (modelo enviado al desafío, entrenado con etapas de calentamiento progresivo y aumento de datos), `psmareg_ablation_heldout.pt` (ablación sin aumento de datos, 300 épocas, entrenado sin 29 sujetos reservados) y `psmareg_allpairs.pt` (todos los pares con aumento de datos y ajuste fino final sobre todos los sujetos).

## Capacidades

- Registro deformable de imagen médica entre volúmenes CT basal y de seguimiento.
- Predicción de campos de desplazamiento difeomórficos en una única pasada hacia delante.
- Preservación del volumen de lesiones PET mediante la pérdida de jacobiano de la lesión, manteniendo comparables MTV y TLG.
- Registro amortizado con latencia aproximada de 20 segundos por par (frente a optimización iterativa clásica).
- Entrada fija de 192 × 192 × 288 vóxeles en la rejilla PSMAReg; pesos que fijan ese tamaño de entrada.
- Salida: campo de desplazamiento en vóxeles de forma (3, 192, 192, 288) sobre la rejilla basal.
- Integración mediante CLI (`psmareg-register`) y API Python (`load_pretrained`).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Seguimiento de respuesta terapéutica en cáncer de próstata: alinear exploraciones PET/CT de seguimiento con la basal permite comparar MTV y TLG entre visitas; la pérdida de jacobiano de la lesión evita que el propio registro distorsione los biomarcadores.
- Cuantificación longitudinal en ensayos clínicos: el registro amortizado de ~20 segundos por par hace viable procesar cohortes de cientos de pacientes sin la optimización iterativa de métodos clásicos.
- Integración en flujos de investigación con Learn2Reg: los modelos y el contenedor Docker permiten reproducir los resultados del desafío y servir como línea base sobre la partición reservada.
- Preprocesado para modelos posteriores: el campo de deformación generado puede usarse para propagar segmentaciones de órganos o lesiones entre exploraciones y alimentar modelos de segmentación o predicción.
- Ajuste fino sobre datos propios: `psmareg_allpairs.pt` está pensado como punto de partida para reentrenar con datos adicionales de la misma modalidad y rejilla.
- Investigación en registro médico: la variante de ablación (`psmareg_ablation_heldout.pt`) sirve para estudiar el efecto de la pérdida de jacobiano de la lesión y del aumento de datos en el rendimiento del registro.

## Benchmarks y rendimiento

Resultados sobre los 29 sujetos de la partición reservada del autor (un par por sujeto; MTV y TLG como error porcentual mediano; resto como medias). Solo `psmareg_ablation_heldout.pt` se entrenó sin esos sujetos; las otras dos puntuaciones son en muestra.

| Modelo | Reservado | Dice ↑ | HD95 (mm) ↓ | MTV (%) ↓ | TLG (%) ↓ | NDV (%) ↓ |
|---|---|---|---|---|---|---|
| `psmareg_challenge.pt` | no (en muestra) | 0,837 | 5,87 | 2,4 | 2,9 | 0,00075 |
| `psmareg_ablation_heldout.pt` | sí | 0,787 | 7,21 | 4,9 | 6,9 | 0,0019 |
| `psmareg_allpairs.pt` | no (en muestra) | 0,819 | 6,42 | 1,1 | 1,5 | 0,00013 |

En el conjunto de prueba oculto del desafío Learn2Reg 2026, `psmareg_challenge.pt` quedó tercero en precisión de registro y séptimo de 16 equipos en la clasificación global.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB de memoria GPU según la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 7 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100, H100) debería poder ejecutar la inferencia.
- Cabe en GPU de consumo: sí, con al menos 7 GB de VRAM.
- Opciones de despliegue: CLI `psmareg-register` y API Python `psmareg.load_pretrained`; también se ofrece una imagen Docker (`jrfu/psmareg_abakei`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia estimada: unos 20 segundos por par de volúmenes en GPU (incluyendo el alineamiento rígido previo con ANTs). No se proporciona throughput.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos concretos de registro deformable amortizado. La model card solo menciona la posición del modelo en el desafío Learn2Reg 2026 (tercero en precisión de registro, séptimo de 16 equipos en la clasificación global) y el uso de ANTs para el alineamiento rígido previo, sin tablas comparativas frente a métodos alternativos.

## Limitaciones y advertencias

- Entrenado exclusivamente con los datos de entrenamiento del desafío Learn2Reg 2026 PSMAReg; no se ha probado con otros escáneres, trazadores o campos de visión.
- Requiere que las imágenes se remuestreen a la rejilla PSMAReg de 192 × 192 × 288 vóxeles; los pesos fijan ese tamaño de entrada.
- Las puntuaciones de `psmareg_challenge.pt` y `psmareg_allpairs.pt` sobre la partición reservada son en muestra (no son estimaciones independientes de generalización).
- La referencia al artículo en arXiv está marcada como pendiente (TODO) en la model card.
- Licencia MIT: permite uso comercial, pero el modelo es de investigación médica y no se declara validación clínica ni regulatoria.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de deformaciones incorrectas en anatomías o lesiones fuera de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/abakei/amortized-psma-reg
- Código: https://github.com/Fjr9516/amortized-psma-reg
- Docker: https://hub.docker.com/r/jrfu/psmareg_abakei
- Release v1.0: https://github.com/Fjr9516/amortized-psma-reg/releases/tag/v1.0
- Artículo (arXiv): pendiente (TODO en la model card)
