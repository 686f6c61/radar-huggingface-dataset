# mangaba-ai/jepa-sigreg-ulb

## Resumen

`mangaba-ai/jepa-sigreg-ulb` es un par de encoders preentrenados con JEPA (Joint Embedding Predictive Architecture) orientados a la deteccion de fraude en transacciones tabulares y series temporales. Lo desarrolla Mangaba AI y se publica en Hugging Face con la libreria `pytorch`. El modelo se entrena de forma auto-supervisada sobre ventanas de 32 transacciones consecutivas del dataset ULB de fraude en tarjetas de credito, y se acompaña de una cabeza de clasificacion supervisada para la tarea final de fraude.

El repositorio incluye dos variantes del mismo pipeline que solo difieren en el regularizador anti-colapso: `vicreg/` (varianza y covarianza, al estilo VICReg) y `sigreg/` (SIGReg, del trabajo LeJEPA, que comprueba si las proyecciones del embedding siguen una gaussiana estandar). El encoder es un transformer pre-norm de 4 capas, dimension 128 y 4 cabezas, con un predictor de 2 capas. El interes practico es metodologico: compara dos regularizadores auto-supervisados sobre un problema real de fraude con datos tabulares y ventanas temporales, aunque los resultados publicados son preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm (encoder JEPA) + predictor de 2 capas + cabeza de fraude |
| Parametros totales | no disponible (dim 128, 4 capas, 4 cabezas; conteo exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 transacciones consecutivas (ventana fija) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo tabular / series temporales) |
| Licencia | other (propiedad intelectual de Mangaba AI, ver seccion de propiedad intelectual del card) |
| Formato de pesos | PyTorch `.pt` (`encoder.pt`, `fraud_best.pt`) |

## Arquitectura y entrenamiento

El encoder es un transformer pre-norm de 4 capas con dimension 128 y 4 cabezas de atencion, acompañado de un predictor de 2 capas, siguiendo el esquema JEPA de prediccion en el espacio de representaciones. El preentrenamiento se realiza sobre ventanas de 32 transacciones consecutivas del dataset ULB, etiquetadas como positivas si contienen al menos una fraude. Se entrena durante 2000 pasos con learning rate 3e-4, mascara del 40% y EMA inicial de 0,996.

La innovacion tecnica reside en la comparacion de dos regularizadores anti-colapso: VICReg (pesos de varianza 1,0 y covarianza 0,04) y SIGReg de LeJEPA (peso 0,05 con 256 proyecciones, que testa si las proyecciones del embedding siguen una gaussiana estandar). El fine-tune supervisado se ejecuta durante 5 epocas con learning rate 1e-4 en el encoder y 1e-3 en la cabeza, usando BCE con peso de clase. El codigo de entrenamiento no es publico.

## Capacidades

- Extraccion de representaciones auto-supervisadas sobre ventanas de 32 transacciones tabulares.
- Clasificacion binaria de fraude mediante la cabeza supervisada incluida en `fraud_best.pt`.
- Deteccion de anomalias en series temporales de transacciones con contexto fijo de 32 pasos.
- Comparacion controlada de regularizadores anti-colapso (VICReg frente a SIGReg) en un mismo pipeline.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues: es un modelo especializado en datos tabulares y series temporales.

## Casos de uso

- Deteccion de fraude en tarjetas de credito: el encoder procesa ventanas de 32 transacciones y la cabeza supervisada devuelve una probabilidad de fraude por ventana, util para priorizar alertas en un sistema de scoring.
- Investigacion en aprendizaje auto-supervisado tabular: el par de variantes permite reproducir y comparar VICReg frente a SIGReg sobre un dataset publico de fraude, como referencia metodologica.
- Prototipado de sistemas de alertas antifraude: la ventana fija de 32 transacciones encaja con pipelines de streaming que agrupan eventos por lotes antes de inferir.
- Analisis de anomalias en series de transacciones: el embedding preentrenado puede reutilizarse como extractor de caracteristicas para clasificadores aguas abajo distintos de la cabeza de fraude original.
- Evaluacion de modelos con clases muy desbalanceadas: el uso de BCE con peso de clase y las metricas AP y recall@1%FPR sirven de plantilla para problemas con pocos positivos.
- Benchmark interno de regularizadores anti-colapso: equipo de investigacion que quiera validar LeJEPA/SIGReg frente a VICReg en datos tabulares puede partir de estos checkpoints.

## Benchmarks y rendimiento

Resultados publicados en el card sobre el conjunto de validacion, epoca 5, una sola semilla:

| Regularizador | AP | AUC | recall@1%FPR |
|---|---|---|---|
| VICReg | 0,801 | 0,913 | 0,779 |
| SIGReg (LeJEPA) | 0,806 | 0,913 | 0,779 |

La diferencia de AP es de 0,005, dentro del margen que el propio autor considera no fiable con una unica semilla y 68 positivos en validacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en el card; por arquitectura (transformer de 4 capas, dim 128) el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el checkpoint se carga con `torch.load(..., map_location="cpu")`, por lo que la inferencia en CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (incluso integradas), dado el tamano reducido del encoder.
- Opciones de despliegue: inferencia directa con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El propio card solo compara internamente las dos variantes (VICReg frente a SIGReg) del mismo pipeline.

## Limitaciones y advertencias

- Una sola semilla por variante, sin intervalo de confianza; diferencias de AP por debajo de ~0,01 no son fiables.
- El fine-tune se evaluo en el split de validacion (`--eval_split val`), por lo que los numeros son optimistas.
- La validacion contiene solo 68 positivos, lo que limita la potencia estadistica de las metricas.
- El dataset ULB no incluye identificador de cliente; las ventanas mezclan origenes y el modelo no representa el escenario de produccion con secuencias por cliente.
- No se ha probado con datos reales de clientes.
- El codigo de entrenamiento es privado; la reproducibilidad completa no esta garantizada.
- La licencia es `other` y los pesos son propiedad intelectual de Mangaba AI (titularidad registrada a nombre del fundador hasta la constitucion del CNPJ); el uso comercial requiere revisar los terminos con el autor.
- El dataset ULB no se redistribuye; debe respetarse la licencia original de `David-Egea/Creditcard-fraud-detection`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Dataset: https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Web de Mangaba AI: https://mangaba.ia.br
