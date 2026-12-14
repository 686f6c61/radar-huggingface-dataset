# keyduu/tfm-dependency-graphsage

## Resumen

`tfm-dependency-graphsage` es un repositorio de artefactos experimentales publicado por el usuario keyduu en Hugging Face. No contiene un modelo de lenguaje, sino las salidas de un trabajo de fin de máster (TFM) centrado en la predicción de incompatibilidades de dependencias en el ecosistema PyPI mediante redes neuronales de grafos, concretamente GraphSAGE. El repositorio complementa una serie de repositorios de código en GitHub que cubren la construcción del dataset, varias líneas base y el propio modelo.

El problema que aborda es la detección temprana de conflictos entre paquetes de Python: dado un grafo de dependencias extraído de PyPI, el modelo GraphSAGE aprende representaciones de nodos para clasificar si dos paquetes son incompatibles. Se compara contra tres líneas base: una heurística basada en PEP 440, modelos tabulares y un MLP local sin estructura de grafo. Los artefactos incluyen checkpoints (`.pt`), preprocesadores y métricas por semilla, así como análisis de resolvers, eficiencia e inferencia repetida.

La relevancia de este repositorio es metodológica y reproducible: la versión v0.1.1 documenta un cierre estadístico del dataset MVD 2.2 con verificación de hashes SHA-256 y LFS sobre 40 checkpoints, 40 preprocesadores y 40 ficheros de predicciones, además de una corrección del contraste de Wilcoxon por continuidad. No es un modelo listo para producción ni una librería de inferencia: es material de investigación reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraphSAGE (red neuronal de grafos) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`), preprocesadores y predicciones; empaquetado con `joblib` |

## Arquitectura y entrenamiento

El modelo se basa en GraphSAGE, un esquema de agregación de vecindarios para grafos que genera embeddings de nodos mediante muestreo y agregación de vecinos. En este caso, los nodos representan paquetes de PyPI y las aristas, relaciones de dependencia. La tarea es la predicción de incompatibilidades entre pares de paquetes, evaluada contra una heurística PEP 440, modelos tabulares y un MLP local. El repositorio no detalla el número de capas, las dimensiones ocultas, la función de agregación ni el número de parámetros del modelo.

Los datos de entrenamiento provienen del dataset MVD 2.2, cuya construcción se documenta en el repositorio `tfm-dependency-data`. El manifiesto de las 40 ejecuciones identifica el Parquet final mediante el SHA-256 `7834efc509a38c885fbbbc46cedbbed04b461ad08b6e6243793f8bb6b8ccb20b`. No se especifican en la información disponible el número de nodos, aristas, paquetes ni el volumen de ejemplos de entrenamiento. Tampoco se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de grafos y no de lenguaje.

La innovación metodológica destacable es la trazabilidad: la versión v0.1.1 no modifica pesos, predicciones, umbrales ni datos; solo actualiza `results/analysis-v2_2/analysis.json` y `wilcoxon_holm.csv` para incorporar la corrección de continuidad del contraste aproximado de Wilcoxon cuando hay diferencias nulas. En la comparación principal GraphSAGE-B3, el valor bruto pasa de `0.050612432239184685` a `0.0580240199462214`, mientras que el valor ajustado de Holm se mantiene en `1.0`. La familia de contrastes se mantiene en 96.

## Capacidades

- Predicción de incompatibilidades entre paquetes de PyPI a partir de la estructura del grafo de dependencias.
- Aprendizaje de representaciones de nodos (embeddings) mediante agregación de vecindarios GraphSAGE.
- Comparación reproducible frente a tres líneas base: heurística PEP 440 (B1), modelos tabulares (B2) y MLP local (B3).
- Generación de checkpoints por semilla (40 ejecuciones) con preprocesadores y predicciones asociadas.
- Análisis de resolvers, eficiencia e inferencia repetida incluidos en `analysis/`.
- Muestra cualitativa de errores para inspección manual.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigación reproducible en grafos de dependencias: el repositorio permite replicar los experimentos del TFM con los checkpoints y métricas por semilla, verificando la integridad mediante los hashes documentados.
- Auditoría de conflictos en PyPI: el modelo puede emplearse como componente de un pipeline que detecte pares de paquetes con alta probabilidad de incompatibilidad antes de instalar, usando el grafo de dependencias como entrada.
- Evaluación de líneas base: los artefactos de B1, B2 y B3 permiten comparar el rendimiento de un enfoque GNN frente a heurísticas PEP 440 y modelos tabulares en el mismo dataset MVD 2.2.
- Estudio metodológico de validación estadística: el contraste de Wilcoxon con corrección de Holm y la corrección de continuidad documentada sirven como referencia para diseñar evaluaciones con múltiples semillas.
- Docencia y formación en GNN: el repositorio, junto con los repositorios de código asociados, constituye un caso completo de construcción de dataset, entrenamiento, evaluación y análisis de errores.
- Análisis de errores cualitativo: la muestra cualitativa de errores en `analysis/` permite estudiar patrones de fallo del modelo y de los resolvers comparados.
- Integración en herramientas de gestión de dependencias: los embeddings de nodos podrían alimentar un sistema de recomendación de versiones compatibles, aunque requeriría trabajo de ingeniería adicional no incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas por semilla y resultados de la comparación GraphSAGE/MLP en `results/`, pero los valores concretos no se detallan en la model card. El único dato numérico publicado es el del contraste de Wilcoxon: valor bruto `0.0580240199462214` y valor ajustado de Holm `1.0` en la comparación principal GraphSAGE-B3 (v0.1.1).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo GraphSAGE sobre un grafo de PyPI, el requisito depende del tamaño del grafo y del número de vecinos muestreados, no de una ventana de contexto.
- GPU recomendadas: no disponible. Un modelo de grafos de este tipo suele ejecutarse en CPU o en GPU de gama media, pero no se documenta en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el repositorio contiene checkpoints `.pt` de PyTorch y artefactos `joblib`, por lo que el despliegue requeriría cargar los pesos con PyTorch y el código del repositorio `tfm-dependency-graphsage`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tfm-dependency-graphsage | GraphSAGE (GNN) | no disponible | no aplica | no disponible | Hugging Face (artefactos) |
| tfm-dependency-baseline-pep440 (B1) | Heurística PEP 440 | no aplica | no aplica | no disponible | GitHub |
| tfm-dependency-baseline-tabular (B2) | Modelos tabulares | no disponible | no aplica | no disponible | GitHub |
| tfm-dependency-baseline-mlp (B3) | MLP local | no disponible | no aplica | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, más allá del contraste estadístico GraphSAGE-B3 citado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta instrucciones, tool calling ni razonamiento conversacional.
- El repositorio contiene artefactos experimentales de un TFM, no un paquete listo para producción; requiere el código de los repositorios asociados para su uso.
- La licencia no está especificada, lo que impide determinar las condiciones de uso comercial.
- Los idiomas soportados no están documentados; el ámbito es el ecosistema PyPI y el dominio de dependencias de Python.
- El rendimiento depende del dataset MVD 2.2 concreto; no se documenta su cobertura, sesgo de muestreo ni representatividad del ecosistema PyPI completo.
- El valor ajustado de Holm en la comparación principal es `1.0`, lo que indica que no se detecta una diferencia estadísticamente significativa frente a la línea base MLP tras la corrección por comparaciones múltiples.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto en el sentido habitual de los modelos de lenguaje.
- La información sobre arquitectura interna (capas, dimensiones, agregación) y sobre el volumen de entrenamiento no está disponible, lo que limita la reproducibilidad sin consultar el código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keyduu/tfm-dependency-graphsage
- Código del modelo GraphSAGE: https://github.com/keyduu/tfm-dependency-graphsage
- Construcción del MVD: https://github.com/keyduu/tfm-dependency-data
- Dataset: https://huggingface.co/datasets/keyduu/pypi-dependency-compatibility-mvd
- Línea base B1 (heurística PEP 440): https://github.com/keyduu/tfm-dependency-baseline-pep440
- Línea base B2 (modelos tabulares): https://github.com/keyduu/tfm-dependency-baseline-tabular
- Línea base B3 (MLP local): https://github.com/keyduu/tfm-dependency-baseline-mlp
- Etiqueta B3 v0.2.1: https://github.com/keyduu/tfm-dependency-baseline-mlp/tree/v0.2.1
