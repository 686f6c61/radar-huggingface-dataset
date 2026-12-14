# momererkoc/serinkent-models

## Resumen

SerinKent models es un repositorio de modelos de aprendizaje automatico tabular desarrollados por el usuario momererkoc, orientados al analisis de islas de calor urbana en Estambul mediante datos de teledeteccion procedentes de Copernicus. El repositorio agrupa varios modelos entrenados con LightGBM y CatBoost, identificados como M1 (cobertura del suelo), M2 (temperatura superficial), M4 (crecimiento urbano) y M5 (prediccion), segun la model card.

A diferencia de un modelo de lenguaje generativo, no se trata de una red neuronal transformer ni de un modelo fundacional: son modelos de gradient boosting sobre caracteristicas tabulares extraidas de imagenes de satelite. El proyecto parece vinculado a un hackathon climatico (el codigo asociado esta en un repositorio de GitHub con la referencia "iklim_hack_cop31"), lo que explica su enfoque aplicado y su alcance acotado a una region geografica concreta.

El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto recien publicado o de uso interno. Su relevancia es limitada fuera del contexto del hackathon, pero resulta un ejemplo de aplicacion de ML tabular a problemas de clima urbano con datos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (LightGBM y CatBoost); no es un transformer |
| Parametros totales | no disponible (no aplica en el sentido de redes neuronales; los arboles no se miden en parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelos tabulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo indica 0.0 GB; probablemente ficheros de modelos de LightGBM/CatBoost, pero no se especifica) |

## Arquitectura y entrenamiento

Los modelos estan construidos con algoritmos de gradient boosting sobre arboles de decision: LightGBM y CatBoost. Se entrenaron para cuatro tareas distintas segun la model card: M1 para cobertura del suelo (land cover), M2 para temperatura de superficie (surface temperature), M4 para crecimiento urbano y M5 para prediccion. Las caracteristicas de entrada proceden presumiblemente de imagenes de satelite Copernicus, aunque la model card no detalla el pipeline de extraccion de caracteristicas ni el numero de muestras.

No se dispone de informacion sobre el numero de arboles, profundidad, hiperparametros, esquema de validacion ni composicion del dataset de entrenamiento. La model card indica que las metricas estan en un fichero `registry.json` del repositorio, pero no se han incluido en la informacion proporcionada. El codigo de entrenamiento y evaluacion esta en un repositorio de GitHub externo.

## Capacidades

- Prediccion tabular de variables relacionadas con islas de calor urbana: cobertura del suelo (M1), temperatura superficial (M2), crecimiento urbano (M4) y prediccion (M5).
- Procesamiento de caracteristicas derivadas de datos de teledeteccion Copernicus.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No tiene capacidades multilingues ni modo de pensamiento.
- No soporta vision directa: opera sobre caracteristicas tabulares previamente extraidas, no sobre imagenes en bruto.

## Casos de uso

- Analisis de islas de calor urbanas en Estambul: los modelos M1 y M2 permiten clasificar cobertura del suelo y estimar temperatura superficial a partir de caracteristicas de satelite, lo que sirve para identificar zonas criticas de calor.
- Planificacion urbana y priorizacion de intervenciones: el modelo M4 de crecimiento urbano puede usarse para proyectar expansion de suelo construido y anticipar zonas con riesgo de incremento termico.
- Estudios de mitigacion climatica local: combinando M2 y M5 se pueden simular escenarios de temperatura bajo cambios en cobertura del suelo.
- Investigacion academica en teledeteccion aplicada: el codigo y los modelos sirven como base reproducible para experimentos con datos Copernicus en ambito urbano.
- Integracion en cuadros de mando climaticos: al ser modelos tabulares ligeros, se pueden desplegar en pipelines de inferencia por lotes sobre datos geoespaciales.
- Prototipado en hackathones y proyectos civicos: el repositorio esta asociado a un hackathon climatico, por lo que es adecuado como punto de partida para equipos que quieran replicar el enfoque en otras ciudades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las metricas estan en `registry.json`, pero no se han incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos de gradient boosting se ejecutan en CPU.
- GPU recomendadas: no necesarias; el entrenamiento y la inferencia de LightGBM/CatBoost pueden hacerse en CPU, con soporte opcional de GPU para CatBoost.
- Cabe en cualquier equipo consumer: si, en CPU, con requisitos de memoria proporcionales al tamano del dataset de caracteristicas.
- Opciones de despliegue: no se especifican; al ser modelos de LightGBM/CatBoost, se desplegarian mediante sus librerias nativas (lightgbm, catboost) o exportandolos a ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, y el repositorio no publica metricas que permitan comparar con alternativas de la misma categoria (gradient boosting para teledeteccion urbana).

## Limitaciones y advertencias

- Alcance geografico restringido: los modelos estan entrenados especificamente para Estambul, por lo que su transferencia a otras ciudades no esta garantizada.
- Ausencia de metricas publicas en la informacion disponible: no se puede evaluar su precision real sin consultar `registry.json`.
- Repositorio con 0.0 GB y 0 descargas: no hay evidencia de uso ni de validacion por terceros.
- La model card esta en turco y es muy breve; faltan detalles sobre datos, validacion y limitaciones conocidas.
- No es un modelo de lenguaje: no debe usarse para tareas de generacion de texto, razonamiento ni agentes.
- Riesgo de sesgo derivado de los datos Copernicus y de la region de entrenamiento; no se documenta ningun analisis de sesgo.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; conviene revisar el codigo del repositorio de GitHub para conocer dependencias y condiciones de los datos fuente.
- Las fechas de creacion y actualizacion (2026-12-14) son posteriores a la fecha actual, lo que sugiere un posible error de metadatos o una publicacion programada; conviene verificarlo antes de usar el repositorio en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momererkoc/serinkent-models
- Codigo en GitHub: https://github.com/vflai/iklim_hack_cop31
- Copernicus (datos fuente referenciados en las etiquetas): https://www.copernicus.eu
