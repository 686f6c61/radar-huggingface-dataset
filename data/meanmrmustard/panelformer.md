# meanmrmustard/panelformer

## Resumen

PanelFormer es un modelo de completado de matrices diseñado para estimar efectos de tratamiento en datos de panel (unidades x periodos), prediciendo los resultados contrafactuales no observados de las celdas tratadas. Lo publica meanmrmustard en Hugging Face como un ajuste concreto (warm-start) de 77.998.496 parámetros realizado por Apoorva Lal, partiendo del modelo base Tabimpute/TabImpute (MatrixFormer-Impute).

El problema que resuelve es el de la inferencia causal en paneles: dado un conjunto de resultados observados y una máscara de tratamiento, el modelo imputa los resultados no tratados de las celdas tratadas y calcula el efecto medio del tratamiento sobre los tratados (ATT). Es relevante porque evita depender de supuestos paramétricos rígidos de los estimadores clásicos (diferencias en diferencias, efectos fijos interactivos) y ofrece un estimador aprendido sobre datos sintéticos.

La arquitectura es una red tipo transformer especializada en completado de matrices (encerrada en el paquete Python `panelformer`), con pesos en formato safetensors de PyTorch, licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB. La longitud de contexto y los idiomas no están definidos en el sentido habitual de un modelo de lenguaje: la entrada son matrices numéricas de unidades por fechas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para completado de matrices (paquete `panelformer`, derivado de MatrixFormer-Impute) |
| Parametros totales | 77.998.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada matricial de unidades x periodos) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precisión no especificada) |
| Idiomas soportados | no aplica / no disponible (modelo numérico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la familia MatrixFormer-Impute, una arquitectura de tipo transformer pensada para completar matrices con celdas faltantes, aplicada aquí a paneles económicos. La entrada son dos arrays de la misma forma: resultados `Y` (con `NaN` en las celdas no registradas) y una máscara booleana de tratamiento `W`. El estimador oculta todas las observaciones tratadas antes del escalado y la predicción, y para cada celda tratada observada resta el resultado no tratado imputado del observado, promediando las diferencias para obtener el ATT.

El entrenamiento de este checkpoint concreto usó la semilla 7201, 12.500 actualizaciones de AdamW, 50.000 paneles sintéticos y 50 épocas; es el primero de tres semillas emparejadas. El currículo de datos proviene de `pypanelsim` e incluye efectos fijos interactivos con resultados continuos, binarios, de Poisson y beta, con adopción común y escalonada dependiente de asignación aleatoria, niveles previos, tendencias, shocks recientes o una carga de factor latente. La función objetivo es el error cuadrático por celda y no se usan observaciones de estudios publicados en los lotes de entrenamiento. El modelo parte de MatrixFormer-Impute (TabImpute) como inicialización (warm-start) y se afina con el currículo sintético de paneles.

## Capacidades

- Estimación del efecto medio del tratamiento sobre los tratados (ATT) en datos de panel mediante imputación de contrafactuales.
- Completado de matrices con valores faltantes (`NaN`) en resultados numéricos.
- Manejo de adopción de tratamiento común y escalonada.
- Soporte de resultados continuos, binarios, de Poisson y beta (según el currículo de entrenamiento).
- Ejecución local de predicciones para paneles nuevos (`model.estimate_att(Y, W)`).
- Punto de partida para reentrenamiento (warm start) y entrenamiento continuado con paneles simulados a partir de datos propios del usuario.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes: es un modelo numérico especializado.

## Casos de uso

- Evaluación de políticas públicas con datos de panel: el modelo imputa los resultados no tratados de las unidades tratadas y permite calcular el ATT sin imponer una forma funcional paramétrica fija.
- Estudios de diferencias en diferencias con adopción escalonada: al soportar adopción común y escalonada en su currículo, encaja en diseños donde las unidades adoptan el tratamiento en momentos distintos.
- Análisis de experimentos con variables binarias o de recuento: el entrenamiento incluye resultados binarios, de Poisson y beta, útil para tasas de conversión, incidencias o proporciones.
- Simulación y validación de estimadores: combinado con `pypanelsim`, permite generar paneles sintéticos con verdad conocida y comparar la estimación del modelo frente a estimadores clásicos.
- Análisis exploratorio de series económicas con datos faltantes: el completado de matrices puede usarse para reconstruir celdas no registradas antes de aplicar otros análisis.
- Reentrenamiento con datos propios: mediante warm start y entrenamiento continuado sobre paneles simulados a partir de datos del estudio, se adapta el modelo a una distribución de resultados concreta.
- Contraste de supuestos mediante placebo: el propio autor recomienda chequeos con asignaciones placebo semejantes a la aplicación para validar que los resultados visibles predicen bien la media no tratada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte que las métricas agregadas del estudio promedian entre varios ajustes y no describen este checkpoint de forma individual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,99 M de parámetros, un checkpoint en fp32 ocupa aproximadamente 312 MB de pesos, y en fp16/bf16 alrededor de 156 MB, más el estado de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con entorno de ejecución PyTorch es viable, incluidas A100, H100 y RTX 4090.
- ¿Cabe en GPU de consumidor?: sí, atendiendo al tamaño del repositorio (0,3 GB) y al número de parámetros; el ejemplo de la model card funciona en CPU.
- Opciones de despliegue: paquete Python `panelformer` (instalable con `pip install git+https://github.com/apoorvalal/panelformer.git@v0.1.0`) sobre PyTorch; se indica ejecución en CPU en el ejemplo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanelFormer (este checkpoint) | 77,99 M | no disponible (matriz unidades x periodos) | Completado de matrices con transformer, finetune de MatrixFormer-Impute | Apache 2.0 | Hugging Face + paquete `panelformer` |
| MatrixFormer-Impute (Tabimpute/TabImpute) | no disponible en la info | no disponible | Completado de matrices sintéticamente preentrenado | no disponible en la info | Hugging Face |
| TabImpute (modelo base de Tabimpute) | no disponible en la info | no disponible | Imputación tabular | no disponible en la info | Hugging Face |

No se dispone de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Estimador de puntos: la interpretación causal exige que los resultados visibles predigan suficientemente bien la media no tratada de las celdas tratadas; no es una garantía automática.
- Sensibilidad a la aplicación: el rendimiento puede variar con la distribución del resultado, el solapamiento (overlap) y la regla de selección.
- Validación recomendada: el autor sugiere comprobar el supuesto con asignaciones placebo similares a la aplicación.
- Métricas agregadas: los datos del estudio promedian entre ajustes; no representan a este checkpoint de forma individual.
- Muestras pequeñas/una única ejecución: este release es una sola ejecución (primero de tres semillas emparejadas), lo que limita la inferencia sobre su variabilidad.
- No es un modelo de lenguaje: no ofrece capacidades de texto, código, visión, tool calling ni multilingüismo; la longitud de contexto no está definida como en LLM.
- Licencia: Apache 2.0 permite uso comercial; no se indica ninguna restricción adicional en la información disponible.
- Sin benchmarks publicados: no hay cifras de rendimiento para comparar directamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/meanmrmustard/panelformer
- Modelo base: https://huggingface.co/Tabimpute/TabImpute/tree/727574989ddebe71860141c9a8b9f6e7958e3cce/matrixformer/impute
- Código y paquete Python: https://github.com/apoorvalal/panelformer
- Paper de PanelFormer: https://lalten.org/quomodoc/docs/panelformer
- Pypanelsim: https://github.com/apoorvalal/pypanelsim
- Paper (Saha et al., 2610.06751): https://arxiv.org/abs/2610.06751v2
- Paper (Feitelberg et al., TabImpute): https://arxiv.org/abs/2510.02625
- Implementación original: https://github.com/jacobf18/tabular
