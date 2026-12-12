# guillaume-cassez/cityscape-blob-loss-kofler

## Resumen

`cityscape-blob-loss-kofler` es un depósito de pesos entrenados para segmentación semántica sobre Cityscapes a resolución completa (1024×2048) con 19 clases oficiales. Lo publica Guillaume Cassez (con Stanislas Larnier como coautor del manuscrito asociado) como investigación independiente. No es un modelo de lenguaje ni un modelo generativo: es un artefacto de visión por computador orientado a conducción autónoma, empaquetado como pesos de red exportados desde los checkpoints exactos que produjeron los números publicados.

El interés del depósito no está en superar el estado del arte, sino en documentar un resultado negativo con rigor metodológico. El trabajo compara una pérdida auxiliar *blob-loss* (Kofler, IPMI 2023), que da el mismo peso a cada instancia, frente a una referencia emparejada CE + Dice. La conclusión es que la blob-loss por sí sola no compensa: gana IoU en objetos finos y recall de peatones, pero pierde en la media global, y solo rinde como experto dentro de una mezcla de expertos.

Arquitectura: ConvNeXt-V2-Base preentrenado en ImageNet-22K como backbone y UPerNet como cabecera de segmentación. Se publican dos brazos (`G_blob` y `B_dice`) con tres semillas cada uno (42, 123, 456), entrenados 160 épocas en precisión mixta BF16. El repositorio ocupa 2,9 GB y la licencia de los pesos es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-V2-Base (ImageNet-22K) + UPerNet (segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024×2048 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no aplica (visión); metadatos en `en` |
| Licencia | MIT (pesos y código); manuscritos CC-BY-4.0 |
| Formato de pesos | safetensors (fp32, solo pesos de red, sin estado de optimizador ni RNG) |

## Arquitectura y entrenamiento

El modelo es un segmentador denso clásico de dos etapas: backbone convolucional ConvNeXt-V2-Base inicializado desde ImageNet-22K y cabecera UPerNet que agrega características piramidales para producir un mapa de 19 clases a resolución completa. La entrada es 1024×2048, es decir, resolución nativa de Cityscapes sin downsampling agresivo, lo que encarece el entrenamiento y la inferencia pero preserva detalle en objetos finos (postes, señales, peatones lejanos).

El eje experimental es la función de pérdida. El brazo `G_blob` usa CE + Dice + 0,5·blob-loss (Kofler, IPMI 2023), una pérdida instance-balanced que iguala el peso de cada instancia independientemente de su área. El brazo `B_dice` es la referencia emparejada con CE + Dice. Ambos se entrenan 160 épocas con precisión mixta BF16 y tres semillas, y se evalúan con el mIoU dataset-level oficial de `cityscapesScripts` sobre un holdout pre-registrado compartido (las primeras 500 imágenes del split de validación). No se documentan en la información disponible ni el número de tokens (no aplica), ni la composición exacta del dataset más allá de Cityscapes, ni si hubo ajuste por RLHF/DPO (no aplica a un segmentador).

## Capacidades

- Segmentación semántica densa de 19 clases oficiales de Cityscapes (carretera, acera, edificio, vegetación, cielo, persona, vehículos, señales, etc.) a 1024×2048.
- Mejora específica en IoU de objetos finos y recall de peatones en el brazo `G_blob` frente a la referencia CE + Dice.
- Tres semillas por brazo para análisis de varianza y reproducibilidad.
- Exportación limpia de pesos (safetensors fp32) lista para cargar con `safetensors.torch.load_file`.
- Reproducibilidad sin GPU: scripts que regeneran tablas y figuras desde matrices de confusión por imagen.
- No soporta tool calling, agentes, modo thinking, visión general fuera de dominio, audio ni generación de texto.

## Casos de uso

- Investigación sobre funciones de pérdida en segmentación: el par `G_blob`/`B_dice` con tres semillas permite aislar el efecto de una pérdida instance-balanced frente a una referencia emparejada, algo poco frecuente en la literatura.
- Baseline reproducible para conducción autónoma urbana: sirve como punto de partida con métrica oficial `cityscapesScripts` sobre un holdout fijo, útil para comparar nuevas pérdidas auxiliares sin renegociar el protocolo de evaluación.
- Análisis de objetos finos: el brazo `G_blob` es adecuado cuando la prioridad es detectar postes, señales y peatones pequeños, aunque la media global baje; útil en estudios de seguridad vial centrados en usuarios vulnerables.
- Componente experto en una mezcla de expertos: el propio trabajo concluye que la blob-loss solo compensa como experto de un MoE, por lo que estos pesos encajan como miembro de un ensemble con enrutado por región o clase.
- Docencia y divulgación sobre resultados negativos: el depósito incluye procedencia completa (configs, métricas por semilla, scripts) y sirve como ejemplo de publicación rigurosa de un hallazgo que no mejora el estado del arte.
- Auditoría de protocolos de evaluación: las matrices de confusión por imagen permiten recalcular métricas y verificar afirmaciones sin depender de GPU ni de los autores.

## Benchmarks y rendimiento

mIoU dataset-level oficial (%), recalculado desde las matrices de confusión por imagen del holdout publicado y contrastado con las tablas del paper:

| Brazo | Épocas | Pérdida | mIoU medio | mIoU por semilla |
|---|---|---|---|---|
| `G_blob` | 160 | CE + Dice + 0,5·blob (Kofler, IPMI 2023) | 81,263 | 42: 81,297 · 123: 81,291 · 456: 81,202 |
| `B_dice` | 160 | CE + Dice (referencia emparejada) | 81,093 | 42: 81,429 · 123: 80,861 · 456: 80,989 |

La diferencia en media es de 0,17 puntos a favor de `G_blob`, pero la varianza entre semillas de `B_dice` (rango 0,57) es mayor que esa diferencia, de ahí la lectura cauta del autor. El detalle por clase de cada ejecución está en `<arm>/seed<S>/metadata.json`. No se han publicado en la información disponible resultados de otros benchmarks (ADE20K, BDD100K, etc.) ni comparaciones numéricas con otros segmentadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; a 1024×2048 con backbone Base y UPerNet, se espera un consumo alto, pero no se cita cifra.
- GPU recomendadas: no disponible; por tamaño de backbone, una GPU con al menos 16-24 GB es un punto de partida razonable, pero no está confirmado por el autor.
- Cabe en GPU de consumo: no confirmado; la resolución completa y el backbone Base hacen probable que las GPUs de 8 GB no sean suficientes.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la lógica de arquitectura del repositorio compañero (`src/`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un segmentador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Clases | mIoU (Cityscapes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cityscape-blob-loss-kofler` (`G_blob`) | ConvNeXt-V2-Base + UPerNet | 1024×2048 | 19 | 81,263 (holdout 500 imgs) | MIT | Hugging Face |
| `cityscape-blob-loss-kofler` (`B_dice`) | ConvNeXt-V2-Base + UPerNet | 1024×2048 | 19 | 81,093 (holdout 500 imgs) | MIT | Hugging Face |
| Segmentadores ConvNeXt-V2 + UPerNet de referencia | ConvNeXt-V2 + UPerNet | variable | 19 | no disponible en esta ficha | variable | no disponible |

No se dispone en la información proporcionada de cifras comparables de otros segmentadores sobre el mismo holdout, por lo que la comparación numérica con alternativas queda como no disponible.

## Limitaciones y advertencias

- Resultado negativo por diseño: la blob-loss no mejora la media global de forma robusta; la ganancia de 0,17 puntos es menor que la dispersión entre semillas de la referencia.
- Dominio restringido a Cityscapes (conducción urbana alemana); el rendimiento fuera de ese dominio no está evaluado.
- Evaluación sobre un holdout de 500 imágenes, no sobre el split de validación completo; las cifras no son directamente comparables con números publicados sobre val completo.
- Pesos en fp32 sin cuantizaciones publicadas; el despliegue en producción requiere convertir y validar por cuenta propia.
- No hay datos de sesgo, robustez ante condiciones adversas (lluvia, noche, desenfoque) ni análisis de fallos por clase más allá de las matrices de confusión.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí de falsos positivos en clases finas y confusiones entre clases visualmente próximas.
- Licencia MIT para pesos y código, permisiva para uso comercial; los manuscritos y figuras son CC-BY-4.0 y exigen atribución. Los datos de Cityscapes mantienen su propia licencia y no se redistribuyen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/guillaume-cassez/cityscape-blob-loss-kofler
- Código, configs, métricas y scripts: https://github.com/guillaume-cassez/cityscape-blob-loss-kofler
- Página de proyecto y PDF (EN/FR): https://guillaume-cassez.fr/voiture-autonome/cityscapes/blob-loss-kofler/
- DOI de concepto (Zenodo): https://doi.org/10.5281/zenodo.23083559
- DOI del depósito vigente en el momento de redacción: https://doi.org/10.5281/zenodo.23147260
- Depósito hermano (regresión de mapas de distancia): https://huggingface.co/guillaume-cassez/cityscape-distmap-aux-regression
- Depósito hermano (boundary loss Kervadec): https://huggingface.co/guillaume-cassez/cityscape-boundary-loss-kervadec
- Depósito hermano (expertos MoE v3): https://huggingface.co/guillaume-cassez/cityscape-moe-v3-experts
- Depósito hermano (MedNeXt blob-loss BraTS 2023 GLI): https://huggingface.co/guillaume-cassez/mednext-blobloss-brats2023gli
