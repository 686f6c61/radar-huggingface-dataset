# asymmetricOps/ksa-gdl-stgnn-production

## Resumen

`ksa-gdl-stgnn-production` es una colección de variantes de redes neuronales de grafos espacio-temporales (ST-GNN) orientadas a la predicción mensual de producción de petróleo en pozos, con modelado explícito de interferencia entre pozos vecinos. Lo desarrolla el usuario `asymmetricOps` y se publica bajo licencia Apache-2.0. El problema que resuelve es el forecasting de volumen de crudo a horizontes de 3, 6 y 12 meses a partir de históricos mensuales reales de campo, no datos sintéticos.

El entrenamiento se realizó sobre el North Dakota Industrial Commission (NDIC) Monthly Production Report público: 137 ficheros mensuales entre 2015_05 y 2026_09, con 24.510 pozos georreferenciados agregados en 1.167 celdas espaciales de 5,5 km x 5,5 km. El repo incluye cuatro variantes (una referencia sin grafo y tres ST-GNN con distintos mecanismos relacionales y físicos) con 35.660 a 116.888 parámetros, entrenadas en una Tesla T4 en 4.236 s.

Su relevancia radica en dos factores: es un ejemplo reproducible de GDL aplicado a datos de registro público con partición espacial estricta (los pozos de una misma celda nunca se reparten entre train/val/test, evitando fuga de información), y compara sistemáticamente variantes con y sin grafo, sin física y con un cabezal de declino de Arps informado por física, lo que permite evaluar el valor añadido del grafo y del prior físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ST-GNN; variantes con codificador GRU por pozo, atención de adyacencia dinámica kNN y cabezal Arps informado por física |
| Parametros totales | 35.660 (`gru_nograph`), 87.636 (`dynadj_stgnn`), 108.372 (`pc_rel_stgnn`), 116.888 (`pi_arps_pc_stgnn`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin componente de texto) |
| Licencia | Apache-2.0 (pesos y código); los datos NDIC conservan sus propios términos |
| Formato de pesos | safetensors (`<variant>/model.safetensors`) |

## Arquitectura y entrenamiento

Existen cuatro variantes en el repositorio. `gru_nograph` es la referencia sin grafo: un codificador GRU por pozo seguido de una cabeza MLP con las mismas entradas. `dynadj_stgnn` introduce un grafo kNN dinámico por origen de predicción, con pesos de atención derivados de la distancia, el acimut y la diferencia de fechas de finalización. `pc_rel_stgnn` es un ST-GNN relacional padre-hijo con mensajes tipificados (hermano, desde padre, hacia hijo), recencia del hijo y features de tendencia de vecinos en las aristas. `pi_arps_pc_stgnn` añade un backbone `pc_rel_stgnn` con cabeza de declino hiperbólico de Arps (qi, Di, b, desplazamiento temporal) más un residuo de interferencia en el grafo; la función de pérdida suma el ajuste de Arps al histórico observado y una penalización L2 sobre el residuo.

El particionado es espacial: los pozos se agrupan en celdas de 5,5 km x 5,5 km por localización superficial y las celdas se asignan 70/15/15 a train/val/test con semilla numpy 20261123, de modo que pozos de la misma zona (pad-mates) no se reparten entre conjuntos. Los orígenes de train y val cubren 2016_04..2023_09 (val usa los últimos 12) y el test usa orígenes posteriores 2024_09..2025_09 solo con pozos de celdas de test. La parada temprana se selecciona sobre val. Los totales son 14.461 / 2.836 / 3.075 pozos con objetivos y 957.056 / 30.594 / 36.209 pares (pozo, origen).

## Capacidades

- Predicción mensual de producción de petróleo a horizontes h = 3, 6 y 12 meses desde un mes origen.
- Modelado de interferencia pozo a pozo mediante grafo espacial y mensajes relacionales padre-hijo.
- Ajuste de un modelo de declino de Arps hiperbólico informado por física que restringe la forma de la curva predicha.
- Manejo de pozos nuevos (la métrica `new_wells_*` filtra pozos vistos por primera vez <= 6 meses antes del origen).
- Exclusión de meses en los que el pozo no aparece en el informe, con métricas calculadas solo sobre pozos con petróleo > 0 en el mes origen.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Planificación de producción a 3 y 12 meses por pozo en campos maduros: la variante `pc_rel_stgnn` produce el MAE más bajo de la tabla en los tres horizontes (509,1 / 500,1 / 461,1 bbl/mes), por lo que es la opción por defecto para elaborar previsiones de volumen mensual de un activo.
- Identificación de interferencia entre pozos: las variantes `dynadj_stgnn` y `pc_rel_stgnn` construyen el grafo a partir de distancia, acimut y fecha de finalización, lo que permite analizar qué pozos se comportan como vecinos competidores y aislar el impacto de nuevos pozos sobre los existentes.
- Triaje de pozos nuevos: al excluir de la métrica los pozos vistos por primera vez más de 6 meses antes del origen, el modelo está calibrado para evaluar rendimiento de producción de pozos recién perforados frente a su declino esperado.
- Validación de modelos de declino de Arps: la variante `pi_arps_pc_stgnn` devuelve parámetros interpretables (qi, Di, b, desplazamiento temporal) además del residuo de interferencia, útil para contrastar árboles de declino calculados con el método clásico frente al ajuste aprendido.
- Análisis de sensibilidad frente a la topología de pozos: comparar `gru_nograph` y las variantes con grafo sobre las mismas entradas permite cuantificar el valor marginal del contexto de vecindad frente a señales puramente autorregresivas.
- Investigación en GDL aplicada a series de registros públicos: el repositorio tira de boletines públicos NDIC sin formulario de licencia, lo que lo hace adecuado como banco de pruebas reproducible de particionado espacial y evitar fuga de información.
- Monitorización de cartera de pozos: con 46 pozos por celda de media en test y 30.594 pares (pozo, origen) en validación, el pipeline puede ejecutarse mensualmente para actualizar previsiones de cuota de producción.

## Benchmarks y rendimiento

Métricas de test sobre pozos retenidos y orígenes posteriores retenidos, reportadas como MAE (bbl/mes) / sMAPE (%):

| Modelo | Tipo | Params | h=3 | h=6 | h=12 |
|---|---|---|---|---|---|
| predict_train_mean | trivial | 0 | 1731,0 / 98,7 | 1411,0 / 95,1 | 1085,5 / 90,8 |
| persistence | referencia | 0 | 785,3 / 47,7 | 970,0 / 54,3 | 1186,2 / 62,2 |
| arps_fit | referencia | 0 | 722,9 / 46,7 | 793,0 / 51,0 | 878,9 / 58,4 |
| gru_nograph | referencia | 35.660 | 515,7 / 38,6 | 504,0 / 42,8 | 466,3 / 47,7 |
| dynadj_stgnn | novedosa | 87.636 | 514,0 / 38,6 | 500,0 / 42,7 | 462,3 / 47,7 |
| pc_rel_stgnn | novedosa | 108.372 | 509,1 / 38,6 | 500,1 / 42,7 | 461,1 / 47,4 |
| pi_arps_pc_stgnn | novedosa | 116.888 | 515,3 / 38,6 | 499,4 / 42,7 | 461,6 / 47,5 |

Observaciones cuantitativas: las variantes con grafo mejoran el MAE de `gru_nograph` en 1,7-2,2 bbl/mes a h=6 y en 2,3-2,4 bbl/mes a h=12, mientras que en sMAPE la ganancia destructiva es de décimas. El salto frente a `arps_fit` es mucho mayor: a h=12 se pasa de 878,9 a 461,1 bbl/mes de MAE. El `results.json` del repositorio contiene métricas por semilla y medias de semilla. No se han publicado resultados de benchmarks en la informacion disponible más allá de esta tabla propia de forecasting.

## Requisitos de hardware

- Entrenamiento: realizado en una Tesla T4 con un tiempo de reloj de 4.236 s para el conjunto de variantes.
- Inferencia: con 35.660 a 116.888 parámetros, el modelo es del orden de cientos de KB en float32; la VRAM necesaria para los pesos es despreciable y el cuello de botella es el tamaño del grafo (24.510 pozos, 1.167 celdas) y el número de orígenes a evaluar.
- Consumer GPU: cabe holgadamente en cualquier GPU con unos pocos GB de VRAM; no se han publicado mediciones específicas por tarjeta.
- Opciones de despliegue: el repositorio entrega pesos en safetensors para PyTorch, no incluye servidores de inferencia tipo vLLM, TGI, llama.cpp ni Ollama. No dispone de cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han aportado modelos comparables de terceros para forecasting de producción NDIC. La comparativa relevante está dentro del propio repositorio:

| Modelo | Tipo | Params | MAE h=12 (bbl/mes) | sMAPE h=12 (%) | Grafo | Física | Licencia |
|---|---|---|---|---|---|---|---|
| predict_train_mean | trivial | 0 | 1085,5 | 90,8 | no | no | Apache-2.0 |
| persistence | referencia | 0 | 1186,2 | 62,2 | no | no | Apache-2.0 |
| arps_fit | referencia | 0 | 878,9 | 58,4 | no | sí | Apache-2.0 |
| gru_nograph | referencia | 35.660 | 466,3 | 47,7 | no | no | Apache-2.0 |
| dynadj_stgnn | ST-GNN | 87.636 | 462,3 | 47,7 | sí | no | Apache-2.0 |
| pc_rel_stgnn | ST-GNN relacional | 108.372 | 461,1 | 47,4 | sí | no | Apache-2.0 |
| pi_arps_pc_stgnn | ST-GNN + Arps | 116.888 | 461,6 | 47,5 | sí | sí | Apache-2.0 |

## Limitaciones y advertencias

- El grafo se construye con coordenadas superficiales de boca de pozo del NDIC; los ramales horizontales (2 millas en el Bakken) no se representan, por lo que las features de espaciado y acimut son aproximaciones de la geometría subterránea.
- Los pozos que ya estaban produciendo en el primer mes disponible tienen antigüedad real desconocida y se marcan como tales.
- Los resultados son un backtest sobre informes mensuales públicos y no están validados frente a datos de operadores.
- Existe fuga potencial de entorno operativo: el horizonte de test (orígenes 2024_09..2025_09) es posterior al de entrenamiento, pero comparte campo petrolífero y prácticas operativas, de modo que la generalización a otras cuencas está sin verificar.
- Dependencia de los datos NDIC: 137 ficheros mensuales descargados de un portal público sujeto al cláusula de exención de responsabilidad del DMR; no se ofrece copia del dataset en el repo (tamaño del repo 0,0 GB) y la reproducibilidad depende de que el portal mantenga los ficheros.
- El sMAPE es prácticamente plano entre `gru_nograph` y las variantes con grafo (38,6 a h=3, 42,7-42,8 a h=6, 47,4-47,7 a h=12), por lo que la ventaja del grafo y del prior de Arps debe matizarse: es clara frente a los baselines clásicos, pero marginal dentro de la familia neuronal.
- Corrección documentada: el número de ficheros mensuales se generó como "2" por un bug en `model_card()` de `train.py` y se corrigió a mano a 137; no hubo otros cambios.
- Licencia Apache-2.0 para código y pesos; los datos de terceros conservan sus propios términos y deben revisarse antes de uso comercial de pipelines derivados.
- Costes pioneros de las variantes con física: `pi_arps_pc_stgnn` no mejora el MAE de `pc_rel_stgnn` de forma sistemática (461,6 frente a 461,1 a h=12; 515,3 frente a 509,1 a h=3) pese a tener más parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asymmetricOps/ksa-gdl-stgnn-production
- Dataset NDIC Monthly Production Report: https://www.dmr.nd.gov/oilgas/mprindex.asp
- Aviso legal del DMR: https://www.dmr.nd.gov/oilgas/disclaimer.asp
