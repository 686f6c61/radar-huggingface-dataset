# dlwj/gobanlens-move-manifold

## Resumen

GobanLens Move Manifold (experimento EXP-142) es un modelo desarrollado por el usuario dlwj para el analisis de partidas de Go (weiqi). Se trata de un decodificador de consecuencias condicionado por jugada ("Move-Conditioned Consequence Decoder") con tronco compartido, entrenado frente a intervenciones contrafactuales generadas por el motor KataGo `kata1-b28c512nbt`. El modelo evalua, para una posicion dada y una jugada candidata, las consecuencias diferenciales de esa jugada en terminos de propiedad territorial, rol y forma, cubriendo tableros de 9x9, 13x13 y 19x19.

El artefacto se distribuye en formato ONNX (FP16 e INT8) y esta orientado a ejecucion en navegador mediante ONNX Runtime Web (WebGPU y WASM), lo que lo convierte en una pieza de inferencia ligera (12 MB el tronco principal, menos de 1 MB el decodificador) pensada para aplicaciones interactivas de analisis de Go. Su relevancia radica en el enfoque contrafactual: no solo estima el valor de una jugada, sino que cuantifica el coste de ignorar una amenaza, abandonar una zona o responder localmente, lo que resulta util para explicar jugadas a jugadores humanos.

La informacion publicada es escasa en cuanto a arquitectura interna y datos de entrenamiento; la model card se centra en artefactos, hashes y metricas de validacion contrafactual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de consecuencias condicionado por jugada con tronco compartido (super-brain + decoder); detalles internos no disponibles |
| Parametros totales | no disponible (tamano de artefactos: 12.032 MB tronco FP16, 0.623 MB decodificador FP16, 0.37 MB decodificador INT8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre posiciones de tablero de 9x9, 13x13 y 19x19) |
| Tipos de cuantizacion | FP16 e INT8 |
| Idiomas soportados | no disponible (modelo especifico de Go, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (ir_version=9) |

## Arquitectura y entrenamiento

El modelo se compone de dos artefactos: un "Super-Brain + Feat32" en FP16 (12.032 MB, SHA-256 `fb1e94ba...`) y un "MoveConsequenceDecoder" disponible en FP16 (0.623 MB) e INT8 (0.37 MB). La model card indica que se trata de un decodificador de consecuencias condicionado por jugada con tronco compartido, entrenado contra intervenciones contrafactuales de KataGo `kata1-b28c512nbt`: `O_m`, `O_tenuki`, `O_local`, `C_ignore`, `C_leave`, supervivencia de PV, roles y formas. El entrenamiento cubre los tres tamanos de tablero (9x9, 13x13, 19x19) en modo `full`, con 4.800 raices y K=4 candidatas por raiz.

No se detalla en la informacion disponible la arquitectura interna (tipo de capas, numero de bloques, dimensiones de embedding), el numero de tokens o posiciones de entrenamiento, ni si se emplearon tecnicas de ajuste adicionales. Las verificaciones reportadas incluyen `min_cos=1.0` y `orig7_max_diff=0.0` para los artefactos FP16, y `min_cos=0.999634` para el decodificador INT8, lo que sugiere una conversion a ONNX fiel respecto al modelo original.

## Capacidades

- Evaluacion de consecuencias de jugadas candidatas en Go sobre tableros de 9x9, 13x13 y 19x19.
- Estimacion de deltas de propiedad territorial (`O_m`, `O_tenuki`, `O_local`).
- Cuantificacion del coste de ignorar una amenaza (`C_ignore`) y de abandonar una zona (`C_leave`).
- Prediccion de supervivencia de la variante principal (PV survival).
- Clasificacion de roles y formas de las piedras o grupos (AUROC medio de 0.8789 en roles y 0.9789 en formas).
- Ranking por pares de jugadas candidatas (87.95% de acierto).
- Inferencia en navegador via ONNX Runtime Web con backend WebGPU y WASM.
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling; es un modelo especializado en analisis de Go.

## Casos de uso

- Analisis interactivo de partidas en navegador: el modelo puede ejecutarse con ONNX Runtime Web (WebGPU/WASM) para mostrar al usuario, tras cada jugada, el coste de ignorar una amenaza o de abandonar una zona, sin necesidad de servidor.
- Explicacion de jugadas a jugadores de Go: usando las salidas `C_ignore` y `C_leave`, una interfaz puede indicar cuanto se pierde por no responder a una amenaza o por dejar una zona, con MAE de 0.63 y 0.72 puntos respectivamente.
- Revision de errores en partidas de 19x19: el modelo evalua candidatas con K=4 por raiz y ranking por pares al 87.95%, lo que permite priorizar jugadas alternativas en revisiones post-partida.
- Entrenamiento y estudio de jugadores: la clasificacion de roles (AUROC 0.8789) y formas (AUROC 0.9789) permite etiquetar grupos y piedras para ejercicios didacticos.
- Integracion en pipelines de analisis de Go: al distribuirse en ONNX con cuantizacion INT8 de 0.37 MB, puede embeberse en aplicaciones moviles o web con requisitos de memoria muy bajos.
- Comparacion contrafactual de variantes: la prediccion de supervivencia de PV y los deltas de propiedad permiten comparar lineas alternativas y mostrar cual preserva mejor la ventaja territorial.
- Investigacion sobre modelos de Go: el modelo sirve como referencia para estudiar la relacion entre jugada, forma y territorio frente a las salidas del motor KataGo.

## Benchmarks y rendimiento

Metricas de validacion contrafactual en datos held-out reportadas en la model card:

| Metrica | Valor |
|---|---|
| Ownership Delta Cosine | 0.5203 |
| Pairwise Rank Accuracy | 87.95% |
| Score Diff MAE (`Q_m`) | 1.06 pts |
| Tenuki Regret MAE (`C_ignore`) | 0.63 pts |
| Leave Cost MAE (`C_leave`) | 0.72 pts |
| Role Mean AUROC | 0.8789 |
| Form Mean AUROC | 0.9789 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, por no ser aplicables a un modelo especializado en Go.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el tronco FP16 ocupa 12.032 MB y el decodificador 0.623 MB (FP16) o 0.37 MB (INT8), por lo que cabe en cualquier GPU consumer y en entornos sin GPU dedicada via WASM.
- GPU recomendadas: no requiere GPU dedicada; con WebGPU puede ejecutarse en GPUs integradas o consumer (RTX 4090, GPUs de portatil, etc.) sin restricciones de memoria relevantes.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con soporte WebGPU o incluso en CPU mediante WASM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM, verificado segun la model card); otros runtimes ONNX (ONNX Runtime, etc.) no se mencionan explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens Move Manifold (EXP-142) | Decodificador de consecuencias de jugadas en Go (ONNX) | no disponible (artefactos de 12 MB + 0.6 MB) | no aplica | MIT | Hugging Face |
| KataGo `kata1-b28c512nbt` | Motor de Go (red neuronal de politica y valor) | no disponible en la informacion | no aplica | no disponible en la informacion | Referencia usada para entrenamiento |
| Otros modelos de analisis de Go | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La informacion publicada es escasa: no se detallan arquitectura interna, datos de entrenamiento ni parametros, lo que dificulta evaluar su generalizacion fuera de las condiciones de validacion.
- El modelo es especifico de Go y no ofrece capacidades de lenguaje, vision ni generacion de texto; no debe usarse fuera de ese dominio.
- El Ownership Delta Cosine de 0.5203 indica una correlacion moderada en la estimacion de cambios de propiedad, por lo que las salidas territoriales deben tratarse como aproximaciones.
- Las metricas de error (MAE de 0.63 a 1.06 puntos) implican que las estimaciones de coste de jugada no son exactas y pueden inducir a error en posiciones criticas.
- No hay informacion sobre sesgos, comportamiento en posiciones atipicas ni sobre el proceso de entrenamiento (posibles sesgos heredados de KataGo y de la seleccion de raices).
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el aviso de copyright debe conservarse; no se especifican restricciones adicionales.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de mantenimiento o soporte comunitario.
- No se han publicado datos de latencia, throughput ni de comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-move-manifold
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
