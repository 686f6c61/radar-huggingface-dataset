# BarBar288/WeatherModel

## Resumen

WeatherModel es un ajuste fino de google/flan-t5-base publicado por el usuario BarBar288 en Hugging Face. El modelo combina el codificador-decodificador T5 con un componente LightGBM para predecir deltas (variaciones) sobre valores meteorologicos a partir de datos historicos, segun indica la model card. Su proposito declarado es el pronostico del cambio meteorologico en una unica localizacion y para un periodo de un dia.

El modelo se ha entrenado sobre el dataset BarBar288/WeatherRecords, con datos recogidos en Fort Wayne (Indiana, Estados Unidos), y utiliza datos de viento a favor (upwind) procedentes de Chicago e Indianápolis a traves de la API del NWS (National Weather Service). La relevancia es acotada: es un proyecto personal de nicho, no un modelo de proposito general, y su interes radica en el patron de uso de un T5 ajustado junto a un modelo tabular para una tarea concreta de prediccion meteorologica.

Los metadatos del Hub indican 247.577.856 parametros de pesos completos (coherente con flan-t5-base, de unos 250 millones) y un tamano de repositorio de 332,8 GB, dato llamativamente grande para un modelo de este tamano que sugiere la presencia de artefactos adicionales (por ejemplo, el componente joblib/LightGBM o checkpoints intermedios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) ajustado sobre google/flan-t5-base, combinado con LightGBM |
| Parametros totales | 247.577.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (flan-t5-base usa tipicamente 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (y joblib para el componente LightGBM) |

## Arquitectura y entrenamiento

El modelo parte de google/flan-t5-base, un transformer encoder-decoder de unos 250 millones de parametros. Sobre esa base se realiza un ajuste fino supervisado con el Trainer de Transformers, y la model card describe ademas un componente LightGBM que predice deltas de valores a partir de datos historicos. No se detalla como se combinan ambos componentes ni el formato exacto de la entrada/salida en produccion.

El entrenamiento se realiza diariamente con datos de una localizacion de Fort Wayne (Indiana), alimentados con informacion upwind de Chicago e Indianápolis via la API del NWS. Los hiperparametros declarados son: learning rate 1e-4, batch de entrenamiento y evaluacion de 4, semilla 42, optimizador AdamW (betas 0.9/0.999, epsilon 1e-8, variante fused), scheduler lineal y hasta 18 epocas, con parada temprana si no mejora la perdida de validacion tras 5 epocas. La perdida de validacion minima registrada es 0.6474 en la epoca 8, y la final mostrada es 0.6736 en la epoca 14. No se menciona RLHF, DPO ni datos sinteticos.

## Capacidades

- Generacion de texto condicionada a instrucciones (text2text-generation) orientada a la prediccion de cambios meteorologicos.
- Prediccion de deltas numericos sobre valores historicos mediante la combinacion declarada de T5 y LightGBM.
- Pronostico de cambio meteorologico para una unica localizacion y un periodo de un dia.
- Consumo de datos meteorologicos externos (API del NWS) como parte del pipeline descrito por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Pronostico meteorologico local de un dia en Fort Wayne: el modelo se usaria como componente del pipeline diario del autor, tomando datos upwind de Chicago e Indianápolis y devolviendo la variacion prevista.
- Prototipo de prediccion basada en deltas: util para experimentar con la idea de predecir incrementos respecto al dia anterior en lugar de valores absolutos.
- Estudio de pipelines hibridos T5 + LightGBM: sirve como ejemplo practico de como combinar un modelo de lenguaje seq2seq con un modelo de gradiente boosting tabular.
- Integracion de datos de la API del NWS: referencia para pipelines que consultan observaciones meteorologicas y las transforman en entradas de modelo.
- Docencia o aprendizaje sobre ajuste fino con Trainer: los logs de entrenamiento completos por epoca permiten ilustrar curvas de perdida y parada temprana.
- Pruebas de reproducibilidad de entrenamiento: los hiperparametros y la semilla estan documentados, lo que facilita replicar el proceso en un entorno controlado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). El model-index contiene la entrada WeatherModel con la lista de resultados vacia. El unico dato de evaluacion disponible es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion minima | 0.6474 (epoca 8) |
| Perdida de validacion final mostrada | 0.6736 (epoca 14) |
| Perdida de validacion inicial | 1.0004 (epoca 1) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos de flan-t5-base (unos 250 millones de parametros), mas overhead de activaciones.
- En fp16/bf16: en torno a 500 MB de pesos, apto para cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna con 4-8 GB de VRAM es suficiente para el componente T5; una RTX 3060, RTX 4090, A100 o H100 lo ejecutan sin problemas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, y puede ejecutarse en CPU para inferencias puntuales.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag tgi), Endpoints compatibles; Ollama, llama.cpp, vLLM y TGI no estan documentados por el autor para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BarBar288/WeatherModel | 247,6 M | no disponible | Pronostico meteorologico (T5 + LightGBM) | Apache 2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | 512 tokens (tipico) | Text2text general | Apache 2.0 | Hugging Face |
| google/flan-t5-large | 780 M | 512 tokens (tipico) | Text2text general | Apache 2.0 | Hugging Face |
| google/flan-t5-small | 77 M | 512 tokens (tipico) | Text2text general | Apache 2.0 | Hugging Face |

Los modelos comparables son la familia flan-t5 original; todos comparten arquitectura y licencia, pero solo WeatherModel incorpora el componente LightGBM y el dominio meteorologico especifico.

## Limitaciones y advertencias

- Alcance muy restringido: la model card indica explicitamente que no esta pensado para pronosticar areas grandes, solo una localizacion y un periodo de uno dia.
- Dependencia geografica: los datos proceden de Fort Wayne (Indiana) y de observaciones upwind de Chicago e Indianápolis; fuera de esa region el comportamiento no esta garantizado.
- Dependencia de la API del NWS: el pipeline descrito requiere acceso a datos externos; sin ellos no hay entradas validas.
- Idiomas: solo ingles segun los metadatos; espanol no esta soportado.
- Riesgo de alucinacion: al derivar de un modelo de lenguaje generativo, las salidas pueden contener valores poco fiables o inconsistentes; no se documenta validacion de seguridad.
- Repositorio de gran tamano (332,8 GB) frente a los 247,6 M de parametros: conviene revisar que artefactos adicionales se descargan antes de clonar, por coste de almacenamiento y ancho de banda.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de tipo copyleft, pero el autor no ofrece garantias sobre el rendimiento.
- La model card advierte que se genero automaticamente y probablemente necesita revision; varios campos (contexto, cuantizacion, benchmarks) no estan cumplimentados.
- No se documenta el procedimiento de evaluacion fuera del conjunto de validacion, ni metricas de error meteorologico (MAE, RMSE) que permitan juzgar la calidad practica del pronostico.

## Enlaces

- Hugging Face: https://huggingface.co/BarBar288/WeatherModel
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: no disponible (referenciado como BarBar288/WeatherRecords en los metadatos)
