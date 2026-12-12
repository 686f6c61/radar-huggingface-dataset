# abdulelah1kh/SkyQuery-Qwen3-1.7B

## Resumen

SkyQuery Qwen3-1.7B es un adaptador LoRA de tipo QLoRA construido sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario abdulelah1kh como proyecto de curso. Su proposito concreto es la seleccion de herramientas (tool selection) y la generacion de argumentos para llamadas a funciones sobre datos de deteccion aerea almacenados, en el dominio del idioma arabe. No se trata de un modelo de proposito general, sino de un ajuste fino especializado en un conjunto cerrado de esquemas de herramientas definidos por el propio proyecto.

El adaptador se entrena sobre 450 ejemplos (268 propios del proyecto SkyQuery y 182 filtrados del dataset AISA-AR-FunctionCall, con licencia Apache-2.0), con 32 ejemplos de validacion tambien propios y un Golden Test reservado. La arquitectura subyacente es la del transformer denso de Qwen3-1.7B, con 1.720.574.976 parametros totales, y el adaptador se distribuye en formato PEFT (safetensors) y tambien como GGUF.

Su relevancia es limitada y acotada: demuestra un flujo completo y reproducible de ajuste fino con QLoRA 4-bit NF4 sobre una GPU de consumo (Tesla T4 en Colab, 4284,7 segundos de entrenamiento) para una tarea de function calling en arabe. Es util como referencia metodologica y como componente dentro de una aplicacion mayor, no como modelo autonomo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.720.574.976 (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (rango 16) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso una longitud maxima de secuencia de 3328 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para el entrenamiento; pesos distribuidos tambien en GGUF |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3, fijado en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Sobre el se aplica un ajuste fino con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion del modelo base, adaptadores LoRA de rango 16, alpha 32, dropout 0,05 y tasa de aprendizaje 0,0002. El entrenamiento duro tres epochs con tamano de batch por dispositivo de 1, acumulacion de gradiente de 8, longitud maxima de secuencia de 3328 y perdida calculada solo sobre la completacion (completion-only loss). Se ejecuto en una Tesla T4 en Colab durante 4284,7 segundos.

Los datos de entrenamiento combinan 268 ejemplos propios del proyecto SkyQuery y 182 ejemplos filtrados de AISA-AR-FunctionCall (Apache-2.0, revision `5bb4d6efaee23ff75eb5c1f5469e37eb056a3371`), con 32 ejemplos de validacion propios y un Golden Test reservado. Las perdidas registradas fueron 0,4999 / 0,0948 (epoch 1), 0,0428 / 0,0318 (epoch 2) y 0,0146 / 0,0175 (epoch 3) para entrenamiento y validacion respectivamente. El adaptador emplea la plantilla de chat de Qwen3 con el modo de razonamiento (etiquetas think) desactivado. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares de instruccion y llamada a herramienta.

## Capacidades

- Seleccion de herramientas (tool selection) dentro de un conjunto cerrado de esquemas definido por el proyecto SkyQuery.
- Generacion de argumentos para llamadas a funciones sobre datos de deteccion aerea almacenados.
- Generacion de texto conversacional en arabe, heredada del modelo base Qwen3-1.7B.
- Soporte de tool calling / function calling restringido a los esquemas del proyecto; la validacion de esquema y de argumentos es responsabilidad de la aplicacion, no del adaptador.
- No se documenta soporte de agentes multi-paso, vision, audio ni otras capacidades especiales.
- Multilingue limitado: el unico idioma declarado es el arabe.

## Casos de uso

- Consulta de detecciones aereas almacenadas: el adaptador traduce una peticion en lenguaje natural arabe a una llamada de funcion con argumentos (filtros, rangos, identificadores) que la aplicacion ejecuta contra su base de datos; encaja porque el entrenamiento se hizo exactamente sobre ese tipo de esquemas.
- Interfaz conversacional de consulta para analistas: un front-end en arabe envia la pregunta del usuario al adaptador, que devuelve la herramienta y los argumentos; la aplicacion valida el esquema antes de ejecutar y presenta el resultado.
- Enrutado de intenciones en un backend de datos: el adaptador actua como clasificador y extractor de parametros para decidir que endpoint interno invocar, reduciendo logica de enrutado manual.
- Prototipado rapido de asistentes de dominio: al ser un adaptador PEFT sobre un modelo de 1,7B, se puede cargar junto al modelo base en una GPU de consumo para iterar sobre nuevos esquemas de herramientas.
- Referencia metodologica para equipos que quieran replicar un pipeline QLoRA reproducible: el autor documenta notebooks, hashes sha256 de los ficheros de entrenamiento y revisiones fijas del modelo base y del dataset.
- Generacion de plantillas de llamadas para pruebas: el adaptador puede producir llamadas de ejemplo que sirvan como casos de prueba de la capa de validacion de la aplicacion.
- Demostracion academica de function calling en arabe: util en docencia e investigacion para ilustrar el ajuste fino de tool calling con datos escasos (450 ejemplos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (0,0146 y 0,0175 en el tercer epoch), que no constituyen una evaluacion de capacidad y no son comparables con metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en fp16 requiere aproximadamente 3,5 GB de VRAM; en cuantizacion 4-bit, alrededor de 1,5-2 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una Tesla T4 (16 GB) fue suficiente para el entrenamiento QLoRA y es tambien suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con cuantizacion GGUF.
- Opciones de despliegue: llama.cpp u Ollama mediante los pesos GGUF publicados; vLLM o TGI con el adaptador PEFT cargado sobre el modelo base; la libreria PEFT para integracion directa en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyQuery Qwen3-1.7B | 1,72B (base) + adaptador LoRA | no disponible | Tool calling en arabe sobre esquemas cerrados | no disponible | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en esta ficha | Modelo base generalista, multilingue | no disponible en esta ficha | Hugging Face |
| Adaptadores de function calling sobre modelos pequenos | variable | variable | Tool calling generico | variable | Hugging Face |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; el modelo base Qwen3-1.7B es la referencia natural, y SkyQuery se diferencia unicamente por el ajuste LoRA en el dominio arabe de deteccion aerea.

## Limitaciones y advertencias

- Ambito muy restringido: el adaptador esta disenado para los esquemas de herramientas del proyecto SkyQuery; fuera de ellos su comportamiento no esta garantizado.
- Requiere validacion externa: la model card indica explicitamente que las salidas necesitan validacion de esquema y de argumentos, y que la ejecucion de herramientas y la validacion a nivel de aplicacion son independientes del adaptador.
- Riesgo de alucinacion: con solo 450 ejemplos de entrenamiento, es probable que el modelo invente nombres de herramientas o argumentos fuera de esquema; la capa de validacion es imprescindible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: solo se declara arabe; el rendimiento en otros idiomas no esta evaluado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-1.7B y la del adaptador antes de desplegarlo.
- Datos de entrenamiento escasos y de origen mixto (268 ejemplos propios y 182 de un dataset publico), lo que limita la generalizacion.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas.
- El modo de razonamiento (etiquetas think) esta desactivado; no debe esperarse capacidad de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulelah1kh/SkyQuery-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset AISA-AR-FunctionCall: https://huggingface.co/datasets/AISA-Framework/AISA-AR-FunctionCall
- Repositorio del proyecto (datos y preprocesamiento): https://github.com/Mason-alharthi/skyquery-arabic-tool-calling/tree/ca895d9d4c17172ba37318b0aeae3fa2dba75b96
