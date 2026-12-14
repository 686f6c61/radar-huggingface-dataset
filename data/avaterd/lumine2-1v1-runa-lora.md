# Avaterd/lumine2-1v1-runA-lora

## Resumen

Lumine2 1v1 mid-lane, run A (LoRA) es un adaptador PEFT de tipo LoRA desarrollado por el usuario Avaterd sobre el modelo base LumineResearch/Lumine2. Se trata de un ajuste fino orientado a un dominio muy concreto: actuar como agente de juego en partidas 1 contra 1 en la linea central (mid-lane) de League of Legends, empleando al campeon Ezreal. El adaptador se entrena sobre el modelo de lenguaje de Lumine2 y reutiliza su formato de acciones, plantilla de chat y system prompt.

El modelo se publica en el contexto de la White Circle Halo Competition, una competicion centrada en agentes de juego, y su proposito es mejorar la precision en la seleccion de acciones y la punteria de la habilidad Q respecto al modelo base. Segun la model card, el adaptador alcanza un 82,04 % de precision en tokens de accion sobre un conjunto de validacion con teacher forcing, frente al 69,53 % del modelo base, y reduce la mediana de error de apuntado de Q de 179 px a 88 px.

Se distribuye con licencia Apache-2.0 y un tamano de repositorio de 0,6 GB, coherente con un adaptador LoRA de rango 64. No se especifican datos sobre arquitectura interna, numero de parametros del modelo base, longitud de contexto ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo de lenguaje de LumineResearch/Lumine2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA de rango 64 y alpha 64; tamano de repo 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 64 aplicado sobre el modelo de lenguaje de Lumine2. No se dispone de informacion sobre la arquitectura subyacente del modelo base (tipo de transformer, numero de capas, dimensiones ocultas ni mecanismos de atencion). El adaptador conserva el formato de acciones, la plantilla de chat y el system prompt definidos por Lumine2, de modo que la interfaz de entrada y salida es la del modelo base.

El entrenamiento se realizo durante 4.000 pasos sobre fotogramas (frames) de partidas 1 contra 1 en mid-lane con Ezreal, etiquetados por una politica de linea programada mediante script. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se detalla la composicion o el volumen del dataset mas alla de la descripcion de los frames y su etiquetado. La evaluacion reportada es con teacher forcing sobre un conjunto reservado (held-out), lo que mide la precision de prediccion de acciones dada la secuencia correcta previa, no el rendimiento en juego autonomo.

## Capacidades

- Prediccion de acciones de juego en partidas 1 contra 1 en mid-lane de League of Legends con el campeon Ezreal.
- Seleccion de tokens de accion con una precision del 82,04 % en validacion con teacher forcing.
- Apuntado de la habilidad Q con una mediana de error de 88 px en el conjunto de validacion.
- Reutilizacion del formato de acciones, plantilla de chat y system prompt del modelo base Lumine2.
- Integracion como adaptador PEFT sobre Lumine2 mediante la libreria peft.
- No se dispone de informacion sobre soporte de tool calling, capacidades de agente multi-paso, multilinguesimo, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Agente de juego en mid-lane 1v1: el adaptador se carga sobre Lumine2 para controlar a Ezreal en enfrentamientos individuales de linea central, aprovechando su precision mejorada en la seleccion de acciones y en el apuntado de Q.
- Evaluacion comparativa de politicas de juego: sirve como referencia entrenada con una politica programada para medir la brecha entre imitacion supervisada y comportamiento autonomo en entornos de League of Legends.
- Investigacion en agentes basados en modelos de lenguaje: permite estudiar como un LoRA de rango 64 modifica el comportamiento de un modelo de lenguaje generalista en un dominio de acciones discretas y continuas.
- Baseline para competiciones de agentes: al estar vinculado a la White Circle Halo Competition, puede usarse como punto de partida o comparacion en futuras ediciones o retos similares.
- Generacion de datos sinteticos de juego: las predicciones del adaptador sobre frames pueden emplearse para etiquetar o aumentar datasets de entrenamiento de otros agentes.
- Pruebas de integracion PEFT: util para validar pipelines de carga de adaptadores LoRA sobre Lumine2 con la libreria peft y el formato safetensors.
- Analisis de punteria y control motor en agentes: la metrica de error de apuntado de Q permite evaluar la calidad de la senal de control en tareas que requieren precision espacial.

## Benchmarks y rendimiento

| Metrica | Lumine2 1v1 run A (LoRA) | Lumine2 base |
|---|---|---|
| Precision en tokens de accion (held-out, teacher forcing) | 82,04 % | 69,53 % |
| Mediana de error de apuntado de Q | 88 px | 179 px |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Lumine2, cuyo tamano no se especifica. El adaptador en si ocupa 0,6 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga como adaptador PEFT mediante la libreria peft sobre Lumine2; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (agentes de juego basados en modelos de lenguaje para League of Legends) en la informacion proporcionada. La unica comparacion documentada es contra el modelo base Lumine2, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en partidas 1 contra 1 en mid-lane con Ezreal; su comportamiento fuera de ese escenario no esta documentado.
- La metrica de 82,04 % se obtiene con teacher forcing, lo que no garantiza un rendimiento equivalente en juego autonomo con errores acumulados.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento del modelo en dominios ajenos al juego.
- No se especifican limitaciones de contexto ni de idioma.
- La licencia es Apache-2.0, lo que permite uso comercial, pero League of Legends es una marca registrada de Riot Games y el modelo no esta respaldado por Riot Games.
- El modelo base Lumine2 debe obtenerse por separado y puede tener sus propias condiciones de uso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de su rendimiento.
- No se detalla el proceso de etiquetado mas alla de una politica programada, lo que puede introducir sesgos derivados de dicha politica en las acciones aprendidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runA-lora
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
