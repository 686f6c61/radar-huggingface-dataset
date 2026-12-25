# 1rvyn/Decision-Speakers-30B-A3B-v0.1

## Resumen

Decision-Speakers-30B-A3B-v0.1 es un adaptador LoRA publicado por el usuario 1rvyn sobre el modelo base PolyAI/Dialog-DCN-1-30B-A3B. Su tarea concreta es ordenar y puntuar candidatos a hablante para un enunciado de audio corto, incluyendo la opcion de indicar que ningun candidato coincide con la voz escuchada (no-match). Se entrena especificamente para tareas de atribucion de hablante en dominios juridicos, parlamentarios y de reuniones publicas.

El adaptador se entrena con QLoRA sobre un backbone congelado cuantizado en NF4 con computo en BF16, rango 16 y alpha 32, aplicado unicamente a las proyecciones Q/K/V/O de la atencion del modelo de lenguaje; el codificador de audio permanece congelado. El repositorio contiene solo los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye bajo licencia Apache 2.0.

Su relevancia para desarrolladores e investigadores reside en que ofrece un ejemplo reproducible de adaptacion PEFT para tareas de decision con salida categorica (ranking de candidatos + opcion no-match) sobre un backbone de audio-lenguaje MoE de 30B con 3B activos, lo que permite reutilizar el adaptador y evaluar su transferencia a otros corpus de audio con hablantes identificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base PolyAI/Dialog-DCN-1-30B-A3B (arquitectura del backbone: no disponible) |
| Parametros totales | No disponible el total del backbone; el adaptador LoRA rango 16 en Q/K/V/O ocupa aproximadamente 0,1 GB en disco |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base congelada en NF4; computo en BF16 durante el entrenamiento del adaptador |
| Idiomas soportados | No disponibles (los datos de entrenamiento son audio y transcripciones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre PolyAI/Dialog-DCN-1-30B-A3B. El adaptador emplea rango 16 y alpha 32 y se aplica unicamente a las proyecciones de query, key, value y output de la atencion del modelo de lenguaje. El backbone se mantiene congelado y cuantizado en NF4, con computo en BF16, mientras que el codificador de audio tambien permanece congelado durante el entrenamiento. El checkpoint seleccionado corresponde al paso 800.

Los datos de entrenamiento consisten en audio alineado con transcripciones de procedimientos judiciales, sesiones parlamentarias y reuniones publicas, todos en ingles. Las tareas cubiertas incluyen emparejamiento de voz, identificacion de hablantes retenidos (withheld speakers) y reconocimiento temprano de roles. El autor indica explicitamente que no se emplearon ejemplos del set EARS durante el entrenamiento. No se detalla el numero de tokens, horas de audio ni la composicion exacta del dataset.

## Capacidades

- Ordenacion de candidatos a hablante para un enunciado de audio corto.
- Deteccion de no-match: el modelo puede indicar que ninguno de los candidatos propuestos coincide con la voz.
- Emparejamiento de voz (voice matching) entre un segmento de audio y un conjunto de hablantes candidatos.
- Manejo de hablantes retenidos no vistos durante el entrenamiento.
- Identificacion temprana de roles en dominios juridicos, parlamentarios y de reuniones publicas.
- Integracion con el pipeline de inferencia de audio del modelo base Dialog-DCN-1-30B-A3B antes de puntuar opciones.
- No se documentan capacidades de generacion de texto, tool calling, uso de agentes ni capacidades multilingues; no disponibles.

## Casos de uso

- **Transcripcion de sesiones parlamentarias con diarizacion asistida**: dado un turno de audio corto, se puntuan los escaños o hablantes candidatos y se descartan los que no coinciden, reduciendo la revision manual en grabaciones de horas de duracion.
- **Verificacion de identidad en actas judiciales**: comprobar si el hablante de un segmento coincide con el declarante o testigo esperado, con opcion de rechazo para intervinientes no listados.
- **Deteccion de hablantes nuevos en reuniones publicas**: el modelo puede devolver la opcion no-match para activar la creacion de un nuevo perfil de hablante cuando la voz no coincide con los candidatos actuales.
- **Etiquetado de rol temprano en grabaciones**: identificar si un segmento corresponde a juez, fiscal, abogado o testigo a partir de un extracto muy corto, facilitando el etiquetado semiautomatico de corpus.
- **Procesos de evaluacion sobre corpus propios**: el adaptador puede aplicarse sobre el backbone para medir la transferencia del ranking de hablantes a otros dominios de audio con transcripciones, que es el uso directo permitido por la licencia Apache 2.0.
- **Enriquecimiento de pipelines de diarizacion existentes**: combinar las puntuaciones del modelo con un sistema de diarizacion clasico para resolver casos ambiguos entre varios hablantes con voces parecidas.
- **Herramienta de control de calidad**: validar que las etiquetas de hablante asignadas manualmente en un corpus coinciden con las puntuaciones del adaptador, generando una lista de segmentos a revisar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB y se carga con PEFT sobre el modelo base, por lo que el requisito real de VRAM lo marca PolyAI/Dialog-DCN-1-30B-A3B.
- Para el backbone de 30B con 3B activos, la inferencia requiere cargar el peso total aunque solo se activen 3B parametros; con cuantizacion NF4 se estima una huella de VRAM en el entorno de 16 a 20 GB, cantidad no confirmada en la informacion disponible.
- GPU recomendadas: H100 o A100 para inferencia sin cuantizar; para cuantizacion NF4 o 4 bits se requiere al menos una GPU profesional de 24 GB (A10, L4, RTX 4090) con margen limitado, dato a validar.
- No se dispone de confirmacion de que el backbone completo quepa en GPU de consumo en configuraciones de 8-16 GB.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base siguiendo las instrucciones de inferencia de audio de PolyAI/Dialog-DCN-1-30B-A3B. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1rvyn/Decision-Speakers-30B-A3B-v0.1 | Backbone 30B totales (3B activos, segun el nombre); adaptador LoRA compacto | No disponible | Apache 2.0 | Hugging Face (18 descargas, 0 likes a fecha de creacion) |
| PolyAI/Dialog-DCN-1-30B-A3B | Mismo backbone, 30B totales con 3B activos | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA de atribucion de hablante | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento publicados para ningun modelo de la tabla.

## Limitaciones y advertencias

- Solo se distribuyen los pesos del adaptador; es imprescindible cargar el backbone PolyAI/Dialog-DCN-1-30B-A3B en la revision indicada (`8aedfdd55304aa4915ed6fdc6633183274bf004e`) antes de usarlo.
- Las caracteristicas externas de hablante, la calibracion y la cabeza de opciones no estan incluidas; las puntuaciones deben interpretarse con cautela y validarse en el audio propio.
- El entrenamiento se realizo exclusivamente con audio en ingles; no hay evidencia de transferencia a otros idiomas.
- Los datos de entrenamiento son de dominio especifico (tribunales, parlamentos y reuniones publicas en ingles), por lo que el rendimiento fuera de esos dominios no esta caracterizado.
- No se emplearon ejemplos de EARS en el entrenamiento, pero tampoco se publica evaluacion sobre EARS ni sobre otros corpus de referencia.
- Riesgo de alucinacion en la puntuacion: al no incluir la cabeza de opciones ni calibracion, los rankings pueden no estar bien calibrados y requerir umbrales ajustados por dominio.
- El checkpoint seleccionado es el paso 800 de un entrenamiento sin curva de evaluacion publicada; no hay garantia de que sea el optimo.
- El backbone cuantizado en NF4 durante el entrenamiento introdujo ruido de cuantizacion que puede afectar a la precision del adaptador al cargarse en BF16 o FP16.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que las grabaciones y transcripciones de entrenamiento estan excluidas del repositorio; los derechos sobre los datos originales no se transfieren.
- Modelo muy reciente y con escasa adopcion (18 descargas, 0 likes): no hay evidencia de comunidad ni mantenimiento continuado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/1rvyn/Decision-Speakers-30B-A3B-v0.1
- Backbone base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Revision concreta del backbone indicada por el autor: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B/tree/8aedfdd55304aa4915ed6fdc6633183274bf004e
- Libreria PEFT: https://huggingface.co/docs/peft
