# hoangnam12332/ibm-hr-attrition-dt

## Resumen

`hoangnam12332/ibm-hr-attrition-dt` es un clasificador tabular basado en un arbol de decision de scikit-learn, publicado por el usuario hoangnam12332, que estima la probabilidad de abandono (attrition) de empleados a partir del dataset IBM HR Analytics Employee Attrition. No es una red neuronal ni un modelo de lenguaje: es un pipeline clasico de machine learning tabular con pesos balanceados por clase, pensado para ser explicable y facil de auditar.

El artefacto incluye el preprocesado y el estimador en un unico fichero pickle, con un transformador personalizado (`HRFeatureEngineer`) definido en `ml_utils.py`. El arbol final usa criterio de entropia, profundidad maxima 4, tamano minimo de hoja 10 y pesos de clase balanceados, y se evaluo sobre una unica particion estratificada 80/20 con `random_state=42`.

Su relevancia es limitada y de caracter educativo: el propio autor advierte de que los datos de entrenamiento son ficticios y de que las metricas historicas no garantizan rendimiento prospectivo. Con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como una demostracion reproducible de un flujo de clasificacion tabular, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (CART) de scikit-learn con pipeline de preprocesado |
| Parametros totales | No disponible (modelo no parametrico; el tamano depende de los nodos y hojas del arbol) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por filas, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos en formatos cuantizables) |
| Idiomas soportados | No disponible (las entradas son variables tabulares del dataset, no texto) |
| Licencia | MIT |
| Formato de pesos | Pickle de joblib (`.pkl`) con transformador personalizado `HRFeatureEngineer` |

## Arquitectura y entrenamiento

El modelo es un arbol de decision de scikit-learn configurado con criterio de entropia, profundidad maxima 4, minimo de 10 muestras por hoja y pesos de clase balanceados. La seleccion de hiperparametros se realizo antes de la evaluacion final, y el preprocesado se ajusta unicamente dentro de los pliegues de entrenamiento para evitar fuga de informacion.

El conjunto de datos de partida es el IBM HR Analytics Employee Attrition, de caracter ficticio segun la propia model card. No se documenta el numero de filas, el numero de variables ni la composicion exacta del split, mas alla de que se trata de una particion estratificada 80/20 con semilla 42 y de que la clase positiva es `Yes`. No se menciona uso de tecnicas como RLHF, DPO ni ajuste fino adicional; el entrenamiento es un ajuste supervisado clasico sobre datos tabulares.

## Capacidades

- Clasificacion binaria tabular: predice abandono (`Yes`/`No`) a partir de una fila de atributos de empleado.
- Salida de probabilidad: al ser un arbol de scikit-learn, permite `predict_proba` para ordenar casos por riesgo.
- Explicabilidad intrinseca: un arbol de profundidad 4 genera reglas interpretables y rutas de decision trazables.
- Manejo de desbalanceo: incorpora pesos de clase balanceados y reporta metricas orientadas a la clase positiva (precision, recall, F1, PR-AUC).
- Integracion con ecosistema Python: se carga con `joblib` y se ejecuta sobre un `DataFrame` de pandas.
- Capacidades multilingues, vision, audio, tool calling y razonamiento multi-paso: no disponibles; no aplica a este tipo de modelo.

## Casos de uso

- Analisis agregado de rotacion: usar el arbol para identificar que combinaciones de variables (por ejemplo, horas extra, satisfaccion laboral, antiguedad) concentran mayor riesgo de abandono en un informe de RRHH.
- Docencia de machine learning tabular: sirve como ejemplo completo de pipeline con preprocesado, seleccion de hiperparametros, pesos de clase y evaluacion con metricas adecuadas para clases desbalanceadas.
- Prototipado de sistemas de alerta temprana: como base para validar el flujo de datos y la infraestructura de scoring antes de sustituir el arbol por un modelo mas potente.
- Auditoria de sesgo en datos de RRHH: al ser interpretable, permite revisar si las reglas aprendidas dependen de variables sensibles o proxies de las mismas.
- Comparativa de referencia (baseline): su ROC-AUC de 0,6774 y su F1 de 0,3577 en la clase positiva sirven como linea base frente a modelos mas complejos sobre el mismo dataset.
- Validacion de herramientas de despliegue: permite probar la carga de pipelines con transformadores personalizados en entornos donde se exige reproducibilidad del pickle.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una unica particion estratificada 80/20 (`random_state=42`), con `Yes` como clase positiva:

| Metrica | Valor en holdout |
|---|---:|
| Accuracy | 0,7313 |
| Precision (Yes) | 0,2895 |
| Recall (Yes) | 0,4681 |
| F1 (Yes) | 0,3577 |
| ROC-AUC | 0,6774 |
| PR-AUC (Average Precision) | 0,3211 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de esta tabla, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU sobre tablas de tamano moderado.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no aporta ninguna ventaja frente a CPU.
- Opciones de despliegue: ejecucion directa con `joblib` y scikit-learn en Python; exportacion a otros formatos (por ejemplo ONNX) no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles; en la practica, la prediccion sobre un lote pequeno de filas es del orden de milisegundos, aunque el autor no publica mediciones.
- Dependencia critica de despliegue: hay que incluir `ml_utils.py` en el `PYTHONPATH` para que el pickle pueda deserializar `HRFeatureEngineer`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hoangnam12332/ibm-hr-attrition-dt` | Arbol de decision sobre tabla | No disponible (no paramétrico) | No aplica | MIT | Hugging Face, repo de codigo |
| Regresion logistica sobre el mismo dataset | Modelo lineal tabular | No disponible | No aplica | No disponible | No disponible |
| Random Forest o Gradient Boosting sobre el mismo dataset | Ensemble de arboles tabular | No disponible | No aplica | No disponible | No disponible |

No se dispone de resultados de otros modelos sobre la misma particion en la informacion proporcionada, por lo que no es posible establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Los datos de entrenamiento son ficticios segun el autor; las metricas historicas no demuestran rendimiento prospectivo en poblaciones reales.
- Una unica particion de holdout 80/20 sin validacion cruzada ni intervalos de confianza hace que las metricas sean fragiles, especialmente con una clase positiva minoritaria.
- El recall de 0,4681 y la precision de 0,2895 implican un numero elevado de falsos positivos y falsos negativos; el modelo no es adecuado para decisiones individuales.
- Riesgo de sesgo: las variables de RRHH pueden actuar como proxies de caracteristicas protegidas; no se documenta ningun analisis de equidad.
- Restricciones de uso por parte del autor: solo educacion y analisis agregado de plantillas; nunca como unica base para contratacion, promocion, compensacion o despido, con advertencia explicita sobre requisitos legales locales.
- Licencia MIT: permite uso comercial, pero la responsabilidad de cumplimiento legal y de proteccion de datos recae en el usuario.
- El formato pickle y el transformador personalizado introducen problemas de reproducibilidad y seguridad al cargar artefactos de terceros.
- No se documentan versiones de dependencias (scikit-learn, pandas), lo que puede provocar errores de deserializacion.
- Idioma y contexto: no aplica; cualquier inferencia debe respetar el esquema de columnas esperado por el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangnam12332/ibm-hr-attrition-dt
- Codigo fuente: https://github.com/NamNguyenHoangVn/hr-attrition-decision-tree
- Dataset: https://huggingface.co/datasets/hoangnam12332/ibm-hr-attrition
