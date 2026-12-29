# cbbl-skku-org/SorbFormer

## Resumen

SorbFormer es un framework multimodal de kernel neuronal interpretable desarrollado por el Computational Biology and Bioinformatics Laboratory (CBBL) de la Universidad Sungkyunkwan (SKKU). Su objetivo es predecir el Root Concentration Factor (RCF) y el Transpiration Stream Concentration Factor (TSCF) de contaminantes organicos ambientales en plantas, dos parametros clave en estudios de absorcion vegetal y evaluacion de riesgo ambiental.

El modelo combina embeddings precomputados de modelos de lenguaje molecular (BioT5+ y ChemBERTa-3) con un Gaussian Process respaldado por una red neuronal de grafos, lo que permite obtener predicciones calibradas (con formalismo conforme al 90%) y analisis de dominio de aplicabilidad. El repositorio, de 2,8 GB, incluye checkpoints completos de 48 estudios (8 splits x 6 configuraciones = 1.200 ficheros `.pt`), bundles de despliegue para 4 splits de generalizacion y embeddings congelados.

Es relevante ahora porque ofrece una alternativa reproducible y con incertidumbre cuantificada frente a modelos de regresion opacos en quimica ambiental, con licencia MIT y artefactos listos para despliegue en aplicaciones web y scripts de prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework multimodal de kernel neuronal: Gaussian Process con red neuronal de grafos y embeddings de modelos de lenguaje molecular (BioT5+, ChemBERTa-3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos y artefactos en precision FP64 para el GP y checkpoint estandar de PyTorch) |
| Idiomas soportados | no disponibles (modelo especializado en quimica y ciencia ambiental, no orientado a texto general) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); artefactos auxiliares serializados en FP64 (Cholesky del GP, preprocesadores, constantes de calibracion conforme al 90%) |

## Arquitectura y entrenamiento

SorbFormer integra dos vistas moleculares precomputadas: embeddings de BioT5+ (`QizhiPei/biot5-plus-base`) y de ChemBERTa-3 (`DeepChem/ChemBERTa-100M-MLM`), almacenados en el directorio `embeddings/` (~322 MB). Sobre esas representaciones se construye un Gaussian Process cuyo kernel es una red neuronal de grafos entrenada de forma que el modelo produce a la vez una prediccion puntual y una estimacion de incertidumbre calibrada mediante prediccion conforme (90% de cobertura). Los bundles de despliegue incluyen la memoria de Cholesky en FP64, preprocesadores ajustados en cada fold y referencias de dominio de aplicabilidad.

El entrenamiento se organiza en 48 estudios resultantes de 8 splits x 6 configuraciones, con validacion cruzada de 5 folds y 5 semillas (1.200 checkpoints `.pt` en `checkpoints/`, ~1,2 GB). Los cuatro splits de generalizacion cubiertos son Chemical (por defecto, disjunto en compuestos), Species, Random y Study. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO (no disponible). Como innovacion destacable, el framework expone interpretabilidad mediante analisis de atribucion y evaluacion de dominio de aplicabilidad (`scripts/07_run_interpretability.py`, `scripts/08_evaluate_applicability_domain.py`).

## Capacidades

- Prediccion de RCF (Root Concentration Factor) y TSCF (Transpiration Stream Concentration Factor) para contaminantes organicos ambientales.
- Cuantificacion de incertidumbre mediante Gaussian Process con calibracion conforme al 90%.
- Evaluacion de dominio de aplicabilidad para detectar extrapolacion fuera de la distribucion de entrenamiento.
- Analisis de interpretabilidad con referencias de atribucion.
- Integracion de dos vistas moleculares (BioT5+ y ChemBERTa-3) en un esquema multimodal.
- Generalizacion evaluada en cuatro regimenes: compuestos no vistos (Chemical), especies no vistas (Species), particion aleatoria (Random) y estudios no vistos (Study).
- Inferencia desplegable mediante web app interactiva (`app.py`) y script de linea de comandos (`scripts/predict.py`).
- No orientado a generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de riesgo ambiental de plaguicidas: predecir RCF y TSCF de compuestos candidatos antes de ensayos de campo, usando el bundle Chemical-disjoint y la calibracion conforme para priorizar que compuestos requieren ensayo experimental.
- Registro regulatorio de agroquimicos: generar estimaciones con intervalos de confianza calibrados del 90% y dominio de aplicabilidad documentado para sustentar expedientes de autorizacion.
- Tamizado virtual de bibliotecas de contaminantes: procesar lotes de compuestos con `scripts/predict.py` y los embeddings precomputados de BioT5+ y ChemBERTa-3 para descartar candidatos con baja absorcion radicular.
- Investigacion en fitorremediacion: seleccionar especies y combinaciones suelo-compuesto con mayor potencial de translocacion al flujo transpiratorio (TSCF alto) empleando el split Species.
- Validacion de estudios externos: aplicar los bundles Study y Species a cohortes prospectivas y comprobar con el evaluador de dominio de aplicabilidad si las predicciones son fiables.
- Reproduccion y benchmarking metodologico: regenerar los 1.200 checkpoints y las metricas de los 48 estudios con `scripts/06_reproduce_results.py` para comparar frameworks de regresion en quimica ambiental.
- Demostracion interactiva en laboratorio o aula: desplegar la web app (`app.py`) con el bundle Chemical de ~54 MB para consultas puntuales sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU no es estrictamente necesaria: los bundles de despliegue son autocontenidos y el GP opera sobre la matriz de Cholesky precomputada en FP64, por lo que la inferencia puede ejecutarse en CPU.
- VRAM estimada: no disponible de forma explicita; el bundle Chemical (~54 MB) permite inferencia en CPU con memoria RAM moderada, mientras que el bundle completo (~261 MB) y los 1.200 checkpoints (~1,2 GB) requieren almacenamiento, no VRAM.
- GPU recomendadas: no disponible. Ninguna GPU es imprescindible; una RTX 4090 o cualquier GPU consumer con PyTorch puede acelerar el reentrenamiento, pero la prediccion usa artefactos ya serializados.
- Cabe en cualquier equipo consumer en modo inferencia (CPU o GPU).
- Opciones de despliegue: PyTorch, `app.py` (web app), `scripts/predict.py` (CLI) y `scripts/download_artifacts.py` para descarga selectiva. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SorbFormer | no disponible | no disponible | Prediccion de RCF y TSCF con incertidumbre calibrada | MIT | Hugging Face + GitHub + web app |
| El resto de modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por los autores; al entrenarse con datasets internos de RCF y TSCF, el rendimiento fuera de esas familias quimicas y especies puede degradarse.
- Riesgo de extrapolacion: aunque el framework incluye evaluacion de dominio de aplicabilidad, las predicciones fuera de la distribucion de entrenamiento deben interpretarse con cautela.
- Cobertura limitada: el modelo predice exclusivamente RCF y TSCF para contaminantes organicos; no aborda otras metricas de absorcion ni compuestos inorganicos.
- Idiomas: no aplica; no es un modelo de lenguaje general.
- Licencia MIT: permite uso comercial sin restricciones, pero no se ofrecen garantias sobre adecuacion regulatoria ni exactitud de las predicciones.
- Produccion: los includes de calibracion conforme al 90% solo son validos bajo las condiciones de los splits y cohorts evaluados; recalibrar si se cambia el dominio de aplicacion.
- Tamaño del repositorio: 2,8 GB, con 1.200 checkpoints y embeddings precomputados; descargar solo los bundles necesarios mediante `--deploy`, `--deploy-all`, `--champions` o `--all`.
- Reproducibilidad: depende de las versiones de PyTorch y de las dependencias del repositorio GitHub; no disponible informacion sobre fijado de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/cbbl-skku-org/SorbFormer
- Repositorio GitHub: https://github.com/cbbl-skku-org/SorbFormer
- Web app interactiva: https://balalab-skku.org/SorbFormer/
- Laboratorio CBBL, SKKU: https://balalab-skku.org/
- BioT5+: https://huggingface.co/QizhiPei/biot5-plus-base
- ChemBERTa-3: https://huggingface.co/DeepChem/ChemBERTa-100M-MLM
