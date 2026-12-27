# FanyuyangGao/Phadora-E

## Resumen

Phadora-E es un modelo de regresion tabular desarrollado por FanyuyangGao para predecir las constantes elasticas de monocristal C11, C12 y C44 de soluciones solidas BCC y FCC, asi como el factor de contraste promedio de dislocaciones C0(h00). El modelo se entrena con 3.729 registros de la literatura, principalmente calculos de primeros principios, procedentes de aleaciones de uno a cuatro elementos, y esta disenado para extrapolar a aleaciones de alta entropia con cinco o mas elementos, un regimen donde los calculos ab initio resultan costosos.

Su interes radica en que cubre un hueco practico: la caracterizacion elastica de aleaciones multicomponente es necesaria para modelar dislocaciones y analizar difraccion de rayos X, pero no existe una via experimental o computacional rapida para cribar composiciones. Phadora-E ofrece predicciones en milisegundos con un pipeline de Deep Forest y encoders de subconjuntos de red, empaquetado en un repositorio de 0,1 GB con 9 expertos (tres semillas por nivel y fase).

Se publica bajo licencia GPL-3.0, con codigo y programa para Windows en GitHub, e incluye una puerta de fiabilidad que pondera los niveles de prediccion segun el numero de elementos de la aleacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble jerarquico de encoders de subconjuntos de red (14.043 parametros cada uno) y modelos Deep Forest (random forest + extra-trees, 100 arboles por capa) mas un modelo de extra-trees de 192 arboles para el cambio de C' y C44 al anadir un elemento |
| Parametros totales | No disponible (el modelo se almacena como arboles y matrices en archivos `.npz`; el repo completo ocupa 0,1 GB, con 9 expertos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion tabular sobre composicion y fase) |
| Tipos de cuantizacion | No aplica (arboles de decision y numpy arrays; no hay pesos en punto flotante cuantizables) |
| Idiomas soportados | Ingles (según la model card; la tarea no es linguistica) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.npz` (NumPy) por experto, mas `config.json` |

## Arquitectura y entrenamiento

Phadora-E separa el problema en dos partes independientes, BCC y FCC. Cada parte se organiza en cuatro niveles: L1 (elementos puros, prediccion por promedio de composicion), L2 (hasta dos elementos), L3 (hasta tres elementos) y L4 (hasta cuatro elementos). Los niveles L2, L3 y L4 combinan encoders de subconjuntos de red (representaciones sobre subconjuntos de la red cristalina, 14.043 parametros cada uno) con modelos Deep Forest apilados (cada capa con un random forest y un extra-trees forest de 100 arboles). Ademas, cada experto incluye tres modelos de extra-trees de 192 arboles que modelan el cambio de C' y C44 al anadir un elemento.

Una aleacion de n elementos utiliza los niveles hasta L-n. Una puerta de fiabilidad, ajustada sobre predicciones out-of-fold, pondera la contribucion de cada nivel. Las predicciones finales promedian tres semillas por nivel y fase, lo que reduce la varianza del ensemble. El factor C0 se calcula a partir de las constantes elasticas predichas mediante DISCO para los sistemas de deslizamiento {110}⟨111⟩ (BCC) y {111}⟨110⟩ (FCC); C0 es el punto medio entre los valores de borde puro y tornillo puro, y `C0_low` y `C0_high` delimitan ese rango.

El entrenamiento usa 3.729 registros mayoritariamente de primeros principios: BCC con 63, 673, 924 y 84 aleaciones de 1, 2, 3 y 4 elementos (total 1.744); FCC con 63, 1.275, 390 y 257 (total 1.985). El conjunto de entrenamiento cubre 40 elementos en BCC y 63 en FCC.

## Capacidades

- Prediccion de las constantes elasticas de monocristal C11, C12 y C44 (en GPa) a partir de la composicion y de la fase cristalina (BCC o FCC).
- Calculo derivado del factor de contraste promedio de dislocaciones C0(h00) para los sistemas de deslizamiento {110}⟨111⟩ en BCC y {111}⟨110⟩ en FCC, mediante DISCO.
- Suministro de un intervalo de incertidumbre para C0 (`C0_low`, `C0_high`) que refleja el rango entre los modelos de borde puro y de tornillo puro.
- Extrapolacion deliberada a aleaciones de alta entropia con cinco o mas elementos, no vistas durante el entrenamiento.
- Ensemble de tres semillas por nivel y fase para promediar predicciones y reducir ruido.
- Puerta de fiabilidad que incorpora predicciones de niveles inferiores cuando la aleacion tiene pocos elementos.
- Interfaz de linea de comandos (descarga de pesos y prediccion) y programa grafico para Windows.
- No incluye capacidades linguisticas ni generativas: es un regresor tabular especializado.

## Casos de uso

- Cribado de aleaciones de alta entropia: dado un conjunto de composiciones candidatas (preselecciones de cinco o mas elementos), Phadora-E permite obtener C11, C12 y C44 en milisegundos por candidato, reduciendo el numero de calculos DFT o experimentos necesarios antes de medir propiedades elasticas.
- Evaluacion de estabilidad elastica: comprobacion rapida de las condiciones de Born (C11 > 0, C11 > C12, C11 + 2·C12 > 0 y la condicion sobre C44) sobre composiciones generadas por algoritmos de busqueda o modelos generativos, para descartar candidatos inestables antes de sintetizar.
- Analisis de difraccion de rayos X: la prediccion de C0 es directamente util para el ajuste de perfiles de difraccion (por ejemplo, en la herramienta DISCO) y para estimar el ensanchamiento de picos por dislocaciones en aleaciones multicomponente.
- Modelado cristaloplastico y estructural: los valores de C11, C12 y C44 son los parametros de entrada de modelos de dinamica de dislocaciones y de elastoplasticidad en la escala de grano; la prediccion rapida permite barrer composiciones en la fase de diseno parametrico.
- Diseno por componentes: al separar las fases BCC y FCC, el modelo permite evaluar la diferencia entre las dos estructuras para una misma composicion y estimar la influencia de la fase en la rigidez, C' y C44.
- Integracion en flujos de trabajo de investigacion: el paquete `phadora_e` se instala via pip y expone un `Predictor` con `predict_one(composicion, fase)`, lo que facilita su uso dentro de scripts Python que ya procesen composiciones desde bases de datos o conductores de experimentacion automatica.
- Estimacion con intervalo de confianza: para composiciones donde C' es pequeno, el intervalo `C0_low`–`C0_high` y la puerta de fiabilidad permiten decidir si el resultado es lo bastante solido para reutilizar en un calculo posterior o si conviene un calculo DFT directo.

## Benchmarks y rendimiento

Las pruebas se realizaron sobre aleaciones de cinco o mas elementos no usadas en entrenamiento ni en seleccion de modelo, con valores de referencia de primeros principios.

| Fase | Aleaciones | MAE C11 / C12 / C44 (GPa) | MAE C0 | Cobertura del rango de C0 | Tasa de acierto en C0 |
|---|---|---|---|---|---|
| BCC | 120 | 18,8 / 10,2 / 7,9 | 0,0162 | 68,6 % | 81,7 % |
| FCC | 26 | 7,0 / 6,7 / 7,9 | 0,0100 | 50,7 % | 61,5 % |

La cobertura del rango es la fraccion del rango de referencia entre borde y tornillo cubierta por el rango predicho. La tasa de acierto es la proporcion de aleaciones cuyo C0 de referencia cae dentro del rango predicho. No se publican datos sobre exactitud de los niveles L1 a L4 por separado ni sobre tiempo de inferencia.

## Requisitos de hardware

- No requiere GPU: el modelo es un ensemble de arboles y encoders sobre NumPy, y la inferencia se ejecuta en CPU. La descarga de pesos ocupa aproximadamente 0,1 GB.
- VRAM estimada: no aplica (no hay inferencia con aceleracion grafica documentada).
- GPU recomendadas: no aplica; cualquier CPU x86-64 moderna deberia ejecutar la inferencia. Si se usara GPU, no hay datos publicados de soporte.
- Inferencia en CPU: esperada en el orden de milisegundos por prediccion, aunque no se han publicado medidas de latencia ni de throughput. El calculo de C0 con DISCO, sin embargo, anade una etapa numerica adicional cuyo coste no se documenta.
- Opciones de despliegue: paquete Python `phadora_e` via pip, interfaz de linea de comandos (`python main.py`) y programa grafico para Windows. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Dependencias: se instalan con `pip install -r requirements.txt` y la descarga de pesos se hace con `python main.py download`.

## Comparativa con modelos similares

No se han localizado en la informacion disponible alternativas directamente comparables para prediccion de elasticos de aleaciones de alta entropia con esta formulacion ni con estas metricas. En su lugar se recogen las diferencias con las aproximaciones que suelen emplearse para la misma tarea.

| Modelo / enfoque | Naturaleza | Tipo de prediccion | Contexto/composicion | Licencia | Estado |
|---|---|---|---|---|---|
| Phadora-E | Ensemble Deep Forest jerarquico por fases | C11, C12, C44 y C0 con intervalo | Componentes de 1 a 4 elementos, generaliza a 5 o mas | GPL-3.0 | Publicado en HF y GitHub |
| Calculos DFT directos | Ab initio | Constantes elasticas de alta exactitud | Cualquier composicion | No aplica | No disponible |
| Media de regla de mezcla | Heuristica sobre componentes | Aproximaciones de propiedades elasticas | Cualquier composicion | No aplica | No es un modelo |
| Potenciales interatomicos por aprendizaje profundo | Redes neuronales sobre configuraciones atomicas | Propiedades derivadas de simulacion molecular | Cualquier composicion | Variada | No disponible |

La principal ventaja de Phadora-E frente a DFT es el coste computacional; su principal limitacion es que no modela fases ordenadas ni orden de corto alcance, lo que el resto de enfoques de simulacion atomistica si puede capturar.

## Limitaciones y advertencias

- El modelo describe soluciones solidas desordenadas; las fases ordenadas y el orden de corto alcance no estan incluidos, por lo que no debe usarse para aleaciones donde el ordenamiento sea esperado.
- Para elementos fuera de las listas de entrenamiento (40 elementos en BCC y 63 en FCC) las predicciones son extrapolaciones y deben tratarse con cautela.
- C0 es sensible a errores pequenos en las constantes elasticas cuando C' es cercano a cero, lo que puede inflar el error del factor de contraste en aleaciones con tendencia a la inestabilidad elastica.
- El conjunto de test de FCC es pequeno (26 aleaciones), y la cobertura del rango de C0 en FCC (50,7 %) y la tasa de acierto (61,5 %) son notablemente inferiores a las de BCC, por lo que las predicciones en fase FCC deben validarse con mas cuidado.
- El error absoluto medio en C11 para BCC es de 18,8 GPa, considerable si se compara con valores tipicos de constantes elasticas; conviene tener en cuenta los intervalos y no solo los valores puntuales.
- La licencia GPL-3.0 es copyleft: si se integra el modelo en un producto distribuido, puede obligar a liberar el codigo del producto bajo la misma licencia; revisar antes de usarlo en contexto comercial cerrado.
- No se documentan sesgos linguisticos ni de dominio, pero si sesgos derivados de los datos de entrenamiento: predominio de DFT sobre medicion experimental, sobre-representacion de ciertos elementos y composiciones de hasta cuatro elementos.
- El pipeline depende de DISCO para el calculo de C0 y de un paquete Python propio; no se han publicado versiones ni compatibilidades probadas mas alla de las instrucciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/FanyuyangGao/Phadora-E
- Codigo y programa Windows: https://github.com/fanyuyanggao/Phadora-E
- DISCO (calculador de factores de contraste): https://github.com/PaoloScardi/DISCO
