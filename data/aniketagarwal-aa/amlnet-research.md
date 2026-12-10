# AniketAgarwal-aa/AMLNet-Research

## Resumen

AMLNet-Research es un repositorio de Hugging Face publicado por el usuario AniketAgarwal-aa que contiene un modelo de clasificación tabular orientado a la detección de blanqueo de capitales (anti-money laundering, AML) y fraude financiero. El artefacto se distribuye con la librería PyTorch Geometric (pyg) y joblib, lo que sugiere una combinación de redes neuronales sobre grafos y modelos serializados de scikit-learn para procesar datos tabulares y relacionales de transacciones financieras. El entrenamiento declarado se apoya en el dataset IBM AMLSim, un simulador ampliamente utilizado en la literatura de detección de fraude.

El repositorio es de tipo "research": no se presenta como un modelo de lenguaje ni como un sistema generativo, sino como un artefacto de machine learning especializado en una tarea concreta de clasificación. Su relevancia radica en que aborda un problema de alto impacto regulatorio y económico (detección de flujos de dinero ilícito) mediante grafos de transacciones, una aproximación que captura relaciones entre cuentas que los modelos puramente tabulares no pueden representar. El tamaño del repositorio es de 0,1 GB, coherente con un modelo pequeño o mediano más artefactos auxiliares.

La información pública disponible es muy limitada: no se detallan parámetros, arquitectura exacta, longitud de contexto (concepto no aplicable a este tipo de modelo) ni resultados de benchmarks. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es MIT, aunque la restricción de acceso añade una capa adicional de control sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafos (PyTorch Geometric) combinada con clasificación tabular; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a clasificación tabular/grafos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | joblib y artefactos PyTorch Geometric (pyg); safetensors no confirmado |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | IBM AMLSim (declarado en tags) |
| Pipeline | tabular-classification |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea PyTorch Geometric, lo que implica el uso de capas de message passing sobre grafos (posiblemente GCN, GAT, GraphSAGE o variantes) para modelar relaciones entre entidades financieras, como cuentas, transacciones o clientes. La presencia de joblib sugiere que parte del pipeline incluye modelos serializados de scikit-learn, probablemente para preprocesamiento, ingeniería de características o un clasificador tabular complementario en un esquema híbrido.

El dataset declarado es IBM AMLSim, un simulador sintético de transacciones bancarias diseñado para generar escenarios de blanqueo de capitales con etiquetas ground truth. No se especifican el número de tokens (no aplica), la composición exacta del dataset, ni si hubo etapas de ajuste fino, regularización o validación cruzada. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, que no tienen sentido en este dominio. La información sobre hiperparámetros, función de pérdida y métricas de entrenamiento no está disponible.

## Capacidades

- Clasificación binaria o multiclase de transacciones o entidades financieras como sospechosas o no sospechosas de blanqueo de capitales.
- Modelado de relaciones entre cuentas y transacciones mediante grafos, lo que permite propagar señales de riesgo a través de vecindarios.
- Procesamiento de datos tabulares con posibles características agregadas por entidad (volumen, frecuencia, patrones temporales).
- Integración con pipelines de PyTorch Geometric para entrenamiento e inferencia sobre grafos heterogéneos o homogéneos.
- Serialización vía joblib para desplegar componentes del pipeline en entornos Python.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, ya que no es un modelo de lenguaje.

## Casos de uso

- Detección de redes de blanqueo en banca: el modelo puede aplicarse sobre el grafo de transacciones de una entidad financiera para identificar clústeres de cuentas con patrones compatibles con estratificación o integración de fondos, aprovechando la estructura relacional que los modelos tabulares no capturan.
- Monitorización de cumplimiento normativo (AML/KYC): integrado en un sistema de alertas, permite priorizar revisiones manuales de analistas al puntuar entidades por riesgo, reduciendo el volumen de falsos positivos frente a reglas heurísticas.
- Análisis de fraude en pagos: aplicable a grafos de transferencias entre comercios y tarjetas para detectar anillos de fraude o cuentas mula, usando las aristas como transacciones y los nodos como entidades.
- Investigación académica en detección de fraude: sirve como baseline reproducible sobre IBM AMLSim para comparar arquitecturas GNN frente a enfoques tabulares clásicos en experimentos de AML.
- Prototipado de sistemas de scoring de riesgo: el artefacto joblib permite integrar el modelo en servicios Python existentes para generar puntuaciones de riesgo por lote o en tiempo casi real.
- Auditoría y explicabilidad regulatoria: al operar sobre grafos, permite trazar qué vecindarios contribuyen a una alerta, facilitando la documentación exigida por reguladores financieros.
- Evaluación de pipelines híbridos grafo-tabular: útil para equipos que quieran medir la ganancia de incorporar estructura de grafo frente a features tabulares en tareas de clasificación financiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo puede ejecutarse en CPU o en GPUs de gama baja, pero no se confirman requisitos.
- GPU recomendadas: no disponible; por el tamaño, probablemente cualquier GPU con al menos 4-8 GB de VRAM sea suficiente, aunque no está documentado.
- Compatibilidad con GPU de consumo: probablemente sí (RTX 3060, RTX 4090, etc.) dado el tamaño reducido, pero no confirmado.
- Opciones de despliegue: PyTorch Geometric para inferencia sobre grafos, joblib para cargar componentes serializados, y potencialmente TorchServe o FastAPI para exponer el modelo como servicio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| AMLNet-Research | GNN + tabular | IBM AMLSim | MIT | Restringido (gated) | Ficha actual |
| Modelos GNN AML genéricos (p. ej., GraphSAGE, GAT sobre AMLSim) | GNN | IBM AMLSim | Variable | Público | No hay un modelo de referencia único publicado en HF con estas características |
| Detectores tabulares clásicos (XGBoost, Random Forest sobre features AML) | Tabular | IBM AMLSim | Variable | Público | Ampliamente usados como baseline en literatura AML |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas; los modelos citados son categorías genéricas, no artefactos específicos comparables.

## Limitaciones y advertencias

- El modelo se entrena sobre datos sintéticos (IBM AMLSim), por lo que su generalización a datos reales de instituciones financieras no está validada y puede degradarse significativamente.
- No se documentan métricas de rendimiento, curvas ROC/PR ni matrices de confusión, lo que impide evaluar su calidad objetiva.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- La licencia MIT permite uso comercial, pero la restricción de acceso y la falta de documentación sobre el origen de los datos pueden plantear dudas en auditorías regulatorias.
- Riesgo de sesgo: los datos sintéticos pueden no reflejar la distribución real de tipologías de blanqueo ni la diversidad geográfica o sectorial de las entidades financieras.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso; cualquier expectativa en ese sentido es incorrecta.
- La información sobre arquitectura exacta, hiperparámetros y composición del dataset es insuficiente para reproducir el entrenamiento.
- En producción, un modelo AML debe complementarse con revisión humana y controles regulatorios; las alertas automáticas no deben usarse como única base para decisiones de bloqueo o reporte.

## Enlaces

- Hugging Face: https://huggingface.co/AniketAgarwal-aa/AMLNet-Research
- Dataset IBM AMLSim (referencia): no se proporciona enlace directo en la información disponible
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
