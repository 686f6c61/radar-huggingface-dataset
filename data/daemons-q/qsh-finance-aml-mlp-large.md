# Daemons-Q/qsh-finance-aml-mlp-large

## Resumen

`qsh-finance-aml-mlp-large` es un perceptrón multicapa (MLP) en formato ONNX para clasificación tabular binaria orientada a la detección de blanqueo de capitales (AML, anti-money laundering). Lo publica el usuario Daemons-Q como parte de la demostración de orquestación criptográfica QSMPC-QKD-QHE-AI-Hybrid, un proyecto que ejecuta inferencia sobre datos cifrados combinando esquemas CKKS (cifrado homomórfico) y circuitos garbled.

El modelo actúa como sustituto no lineal de un profesor de gradient boosting (XGBoost) sobre las mismas 114 variables: 32 atributos propios de la transacción y de sus cuentas (11 de ellos agregados por cuenta calculados de forma causal), 79 variables de ventana por transacción y 3 variables de par. Tiene 23.106 parámetros y una arquitectura [114, 128, 64, 2] con activaciones ReLU, pensada para que las capas lineales se ejecuten bajo CKKS y las ReLU y el argmax en circuitos garbled.

Su relevancia es doble: por un lado, demuestra que un modelo de 23 K parámetros puede igualar el rendimiento del gradient boosting sobre las mismas variables en el corpus sintético IBM AMLworld HI-Small (F1 de clase minoritaria ~0,628 frente a ~0,632 del profesor); por otro, sirve como pieza reutilizable en despliegues de privacidad reforzada, incluida ejecución en navegador con onnxruntime-web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso [114, 128, 64, 2] con activaciones ReLU y salida argmax |
| Parametros totales | 23.106 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; ventana de agregacion de 2.048 transacciones, alcance maximo de 17 minutos) |
| Tipos de cuantizacion | no disponible (pesos publicados en ONNX; `weights.json` con 16 filas de control) |
| Idiomas soportados | no disponible (clasificacion tabular, sin entrada de texto) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | ONNX (`library_name: onnx`), mas `weights.json` |

## Arquitectura y entrenamiento

El modelo es un MLP de tres capas ocultas densas con dimensiones 114 -> 128 -> 64 -> 2 y activaciones ReLU. La entrada son 114 variables tabulares derivadas de transacciones de IBM AMLworld HI-Small: 32 atributos de la transacción y de sus cuentas (11 agregados por cuenta calculados causalmente), 79 variables de ventana por transacción (fan-in, fan-out, estadísticas de vértice y scatter-gather en ventanas temporales, en lotes de 2.048 transacciones con un alcance máximo de 17 minutos) y 3 variables de par. Las variables se procesan en lotes de 2.048 transacciones al estilo del Graph Feature Preprocessor, sin enumeración de ciclos.

El entrenamiento utiliza destilación generalizada (Lopez-Paz et al., ICLR 2016): la etiqueta efectiva es 0,7 veces la etiqueta original más 0,3 veces la probabilidad que asigna el profesor Multi-PNA+EU de IBM (semilla 1, con estadísticas de BatchNorm recalculadas sobre la ventana de ajuste) a la misma transacción y ventana. Los pesos de clase y el peso de destilación se eligieron sobre la ventana de validación. El escalado y la semilla también se seleccionaron en validación. La partición temporal es 56 % ajuste (2.843.872 transacciones), 14 % validación (710.969) y 30 % test (1.523.504). El entrenamiento completo tardó 283,1 segundos.

La innovación principal no está en la arquitectura sino en el esquema de ejecución: las capas lineales se evalúan bajo CKKS y las funciones no lineales (ReLU y argmax) en circuitos garbled, lo que permite clasificar transacciones sin exponer los datos al operador del modelo. El mapa de calibración del autor advierte de que la página de demostración muestra logits y la decisión binaria, no probabilidades de riesgo calibradas; la sigmoide sin calibrar se imprime solo contra el umbral operativo.

## Capacidades

- Clasificación binaria tabular de transacciones financieras como sospechosas o no sospechosas de blanqueo de capitales.
- Inferencia sobre datos cifrados: capas lineales bajo CKKS y no linealidades en circuitos garbled.
- Compatibilidad con onnxruntime-web, lo que permite ejecución en el navegador del cliente.
- Distilación de un profesor de grafos (Multi-PNA+EU) con una concordancia medida de 0,999185 sobre el conjunto de evaluación.
- Etiquetado "quantum-safe" y "privacy-preserving" en el ecosistema del proyecto, orientado a entornos con requisitos de seguridad poscuántica.
- No soporta generación de texto, razonamiento, código, visión, audio, tool calling ni agentes: es un clasificador tabular de propósito específico.
- Capacidad multilingüe: no aplica, no procesa texto.

## Casos de uso

- Monitorización antimonopolio de transacciones sobre lotes: el modelo clasifica lotes de 2.048 transacciones con alcance de 17 minutos, adecuado para pipelines batch que evalúan cada transacción con su contexto inmediato y no requieren agregación histórica larga.
- Cumplimiento regulatorio con datos cifrados: al ejecutarse bajo CKKS y circuitos garbled, permite que una entidad financiera externalice la puntuación de riesgo sin revelar los atributos de la transacción ni de las cuentas al proveedor del modelo.
- Evaluación en el navegador del analista: con onnxruntime-web el modelo puede correr localmente en la estación del analista, útil para prototipos o auditorías donde los datos no deben salir del entorno del usuario.
- Sustituto ligero de un gradient boosting en producción: con 23.106 parámetros y un F1 de clase minoritaria de 0,628 frente a 0,6368 del booster sobre las mismas variables, es una alternativa de un solo orden de magnitud menor en tamaño para ETFs de baja latencia o despliegues con restricciones de memoria.
- Prototipado de privacidad en investigación: sirve como referencia reproducible para comparar métodos de privacidad computacional (MPC, CKKS) frente a un modelo de referencia de coste bajo y rendimiento conocido sobre AMLworld.
- Formación y auditoría de alumnos o investigadores: el repositorio incluye 16 filas retenidas en `weights.json` para verificar que la implementación cifrada reproduce las salidas del modelo en claro, algo valioso como test de integración de pipelines criptográficos.

## Benchmarks y rendimiento

Métricas medidas por el autor sobre el conjunto de test (1.523.504 transacciones, semilla 0, umbral de decisión 0,94103 fijado en validación):

| Metrica | Valor |
|---|---|
| accuracy | 0,998885 |
| auprc | 0,643212 |
| auprc_baseline | 0,00152346 |
| auroc | 0,988645 |
| minority_class_f1 | 0,627795 |
| median_of_seeds_minority_f1 | 0,623607 |
| min_of_seeds_minority_f1 | 0,594431 |
| max_of_seeds_minority_f1 | 0,636814 |
| precision | 0,639 |
| recall | 0,616975 |
| teacher_agreement | 0,999185 |
| n_train / n_val / n_test | 2.843.872 / 710.969 / 1.523.504 |
| wall_clock_s | 283,1 |

Comparación con baselines publicados en HI-Small (métrica objetivo: F1 de clase minoritaria / blanqueo):

| Modelo | F1 minoritaria | Protocolo | Fuente |
|---|---|---|---|
| GFP + XGBoost | 0,6323 ± 0,0017 | Split 60/20/20, lotes de 128 | Altman et al., NeurIPS 2023 |
| GFP + LightGBM | 0,6286 | Split 60/20/20, lotes de 128 | Altman et al., NeurIPS 2023 |
| PNA | 0,5677 | Split 60/20/20 | Altman et al., NeurIPS 2023 |
| GFP + XGBoost | 0,6477 ± 0,0047 | Lotes de 2.048 | Blanusa et al., ICAIF 2024 |
| Multi-PNA+EU | 0,6816 | Split 60/20/20 | Egressy et al., AAAI 2024 |
| GNN ReLU / polinomial | 0,6372 / 0,6470 | no especificado | Bilgi et al., arXiv:2610.18054v2 |
| TCEE-PNA + Pair-PNA + Nbr-Attn | 0,7788 ± 0,0134 | Split 64/19/17, embeddings Chronos-2 congelados | arXiv:2610.29667v1 |
| ExSTraQt | 0,7890 ± 0,0023 | Split GFP 60/20/20, 5 semillas | Tariq y Hassani, ACM SAC '26 |
| ExSTraQt | 0,8089 ± 0,0032 | Split FraudGT, 5 semillas | Tariq y Hassani, ACM SAC '26 |
| Multi-FraudGT | 0,7581 ± 0,0075 | Split Small HI | MEGA, TMLR 08/2026 |
| Este modelo (MLP sobre 114 variables) | 0,6278 (mediana 0,6236; máx. 0,6368) | Split temporal 56/14/30, lotes de 2.048 | Este repositorio |

Comparación directa relevante: el booster XGBoost sobre estas mismas 114 variables obtiene AUPRC 0,6368 frente a 0,6432 de este MLP. El profesor XGBoost del proyecto (mismos ajustes, otra semilla) alcanza AUPRC 0,6428. Todas las cifras de terceros usan protocolos distintos del de este proyecto (60/20/20, 64/19/17 o split FraudGT frente al 56/14/30 temporal aquí empleado), por lo que la comparación entre filas no es estrictamente homogénea salvo en la fila del propio booster.

## Requisitos de hardware

- VRAM: al tratarse de un modelo de 23.106 parámetros en ONNX (repositorio de 0,1 GB), la inferencia en claro cabe en memoria de CPU (unos pocos MB) sin necesidad de GPU. No se han publicado cifras de memoria para la ejecución cifrada CKKS/garbled, que domina el coste frente al propio modelo.
- GPU recomendadas: no aplica para inferencia estándar; el modelo puede ejecutarse en CPU. Para el pipeline criptográfico el cuello de botella es el esquema CKKS, no la GPU en particular.
- GPU de consumo: sí cabe en cualquier GPU de consumo, e incluso en microprocesadores embebidos o en el navegador mediante onnxruntime-web.
- Opciones de despliegue: onnxruntime (Python, C++, Web), onnxruntime-web en navegador; exportable a otros runners ONNX. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos generativos en GGUF o safetensors.
- Latencia y throughput: no disponibles de forma directa; el entrenamiento tardó 283,1 s para ~2,84 M de muestras, lo que da una idea del coste de ajuste pero no del throughput de inferencia cifrada.

## Comparativa con modelos similares

En esta categoría (clasificadores tabulares/grafos para AML sobre AMLworld) los modelos publicados son mayoritariamente pipelines de gradient boosting o redes de grafos que no se distribuyen como pesos ONNX reutilizables:

| Modelo | Naturaleza | Entrada | F1 minoritaria publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GFP + XGBoost (IBM) | Boosting con features de grafo | 114 + features de ventana | 0,6323 (lotes 128) / 0,6477 (lotes 2048) | Código de IBM | Pipeline publicable |
| PNA / Multi-PNA+EU | GNN sobre grafo | Grafo de transacciones completo | 0,5677 / 0,6816 | Según paper | No como pesos únicos |
| TCEE-PNA | GNN con embeddings Chronos-2 | Grafo + series temporales | 0,7788 | Según paper | No como pesos únicos |
| ExSTraQt | Modelo de grafos cuasi-temporales | Grafo | 0,7890 (split GFP) | Según paper | No como pesos únicos |
| Este MLP (Daemons-Q) | MLP tabular | 114 variables | 0,6278 | CDLA-Sharing-1.0 | ONNX en Hugging Face |

La diferencia clave es que este modelo es un clasificador tabular ligero de 23 K parámetros, no un modelo de grafos completo, y está empaquetado para ejecución cifrada y en navegador. Su rendimiento está en línea con el booster sobre las mismas variables, pero por debajo de los modelos de grafos publicados más recientes (ExSTraQt, TCEE-PNA), aunque los protocolos de evaluación no son directamente comparables.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos (IBM lo declara así en la documentación de AMLworld); el rendimiento sobre datos reales de entidades financieras no está validado y no debe extrapolarse sin evaluación adicional.
- La accuracy de 0,998885 es engañosa dada la fuerte desproporción de clases; las métricas operativas relevantes son F1 minoritaria (~0,628), AUPRC (~0,643), precisión (0,639) y recall (0,617), todas lejos de niveles de producción sin revisión humana.
- El umbral de decisión (0,94103) se fijó sobre validación y la sigmoide de salida no está calibrada como probabilidad de riesgo; usar un umbral distinto cambia drásticamente precisión y recall.
- El modelo está destilado de un profesor (Multi-PNA+EU) y hereda sus sesgos y errores; cualquier fallo del profesor puede propagarse.
- La ventana de agregación tiene un alcance máximo de 17 minutos con lotes de 2.048 transacciones, lo que limita la detección de patrones de lavado que requieran contexto temporal más largo.
- Licencia CDLA-Sharing-1.0: es una licencia de compartición de datos, no una licencia de software estándar; hay que revisar sus términos antes de uso comercial o redistribución, y las 16 filas retenidas en `weights.json` quedan sujetas a la licencia de los datos de origen.
- El modelo "quantum-safe" del etiquetado hace referencia al ecosistema de orquestación poscuántica del proyecto, no a una propiedad de seguridad criptográfica verificable del propio archivo de pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de auditoría independiente.
- No hay documentación sobre sesgos demográficos o geográficos, ni sobre comportamiento con idiomas o monedas distintas de las del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-mlp-large
- Proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Graph Feature Preprocessor (Blanusa et al., ICAIF 2024): https://arxiv.org/abs/2402.08593
- ExSTraQt, "Extracting Money Laundering Transactions from Quasi-Temporal Graph Representation" (Tariq y Hassani, ACM SAC '26, doi:10.1145/3748522.3779790), leído en arXiv:2604.02899v1
- TCEE-PNA, "Leveraging Time-Series Foundation Models for Financial Crime Detection" (ACM ICAIF '26): https://arxiv.org/abs/2610.29667
- MEGA (TMLR 2026): https://arxiv.org/abs/2412.00241
- Bilgi et al., version polinomial de GNN bajo CKKS: https://arxiv.org/abs/2610.18054
- Destilacion generalizada (Lopez-Paz et al., ICLR 2016), referencia citada sin enlace directo en la model card.
