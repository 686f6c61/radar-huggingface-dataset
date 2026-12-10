# benjuntilla/Ministral-3-8B-Instruct-2512-name-pronunciation-lora

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) construido sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer denso de 8.000 millones de parametros de Mistral AI. El adaptador lo desarrolla el equipo formado por Ben Juntilla, Daniel Lee y Ash Srivastava para la competicion White Circle Halo, en la pista `ft-mistral`. Su tarea es muy concreta: dado el nombre de una persona o un lugar, devolver un objeto JSON con el idioma en que se pronuncia, su transcripcion en AFI (IPA) y, cuando existe, la lectura inglesa establecida con transcripcion y respelling.

El problema que resuelve es la pronunciacion automatica de nombres propios, un caso notoriously dificil para los sistemas TTS y para los asistentes de voz, porque los nombres propios no siguen las reglas fonotacticas de la lengua del texto y a menudo proceden de idiomas que el modelo no ha visto etiquetados. El adaptador convierte al modelo base en un front-end de pronunciacion que puede alimentar un motor de sintesis de voz.

Es relevante porque demuestra que un ajuste fino supervisado pequeno (12,6 millones de tokens de finalizacion, 46,9 minutos en una H100) puede reducir el error fonetico a la mitad sobre el modelo base, manteniendo practicamente intactas las capacidades generales de razonamiento, matematicas, conocimiento y uso de herramientas. El adaptador ocupa 0,4 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Ministral-3-8B-Instruct-2512 |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa `max_length` 2048) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible como lista; el modelo predice el codigo ISO 639-1 del idioma de cada nombre |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion y MLP del transformer base. Se entrena con Halo (configuracion `ministral3-8b-pron-lora.yaml`, ejecucion `pron-v2.3`) mediante ajuste fino supervisado: tasa de aprendizaje 1e-4, scheduler coseno con 32 pasos de calentamiento, 32 filas por paso, `max_length` 2048 con `padding_free`, semilla 42 y calculo de la perdida solo en los turnos del asistente. El entrenamiento completo son 1.704 pasos (0,41 epocas, 12,6 millones de tokens de finalizacion) sobre 134.168 filas y tarda 46,9 minutos en una sola H100.

Los datos de entrenamiento combinan 101.643 filas de pronunciacion (plantillas de say-my-name y de Wikipedia en ingles) con 33.881 filas de chat general procedentes de UltraChat 200K (un 25 % del total). Esta mezcla de chat general busca preservar las capacidades del modelo base durante el ajuste. La model card documenta ademas un protocolo de deteccion de contaminacion que compara cada nombre de entrenamiento con cada nombre reservado mediante reglas exactas, de token compartido y de edicion cercana, con resultado de cero filas y cero nombres coincidentes en las cuatro particiones evaluadas.

## Capacidades

- Generacion de transcripciones foneticas en AFI (IPA) para nombres de personas y lugares, sin barras ni diacriticos de estres en la salida.
- Identificacion del idioma de pronunciacion del nombre con codigo ISO 639-1, tanto si el usuario lo proporciona como si no.
- Produccion de la lectura inglesa establecida, con transcripcion AFI y respelling en el que la silaba tonica va en mayusculas.
- Salida estrictamente estructurada en un unico objeto JSON, lo que facilita su integracion en pipelines.
- Conversacion general y seguimiento de instrucciones heredados del modelo base (IFEval 0,607 en el guard de capacidades).
- Razonamiento matematico (0,928 en el guard de 250 items) y conocimiento general (MMLU 0,684).
- Uso de herramientas y function calling (BFCL 0,930, identico al modelo base).
- Capacidad multilingue en la medida en que el modelo base la conserva; la model card no detalla una lista cerrada de idiomas.

## Casos de uso

- Front-end de sintesis de voz: el adaptador recibe el nombre y devuelve la transcripcion AFI que se pasa directamente a un motor TTS, evitando que el sintetizador aplique reglas de lectura inglesas a nombres de otros idiomas.
- Asistentes de voz y agendas: al programar una reunion o un recordatorio con un nombre extranjero, el sistema puede generar la pronunciacion correcta para que el asistente lo lea en voz alta sin errores.
- Locucion automatica de noticias y deportes: los nombres de deportistas y figuras publicas de origen diverso se transcriben con su idioma de origen antes de la sintesis, reduciendo las pronunciaciones incorrectas en emisiones en directo.
- Enriquecimiento de bases de datos de contactos: un proceso por lotes puede anadir a cada registro el idioma, la transcripcion AFI y la lectura inglesa, con salida JSON validable y sin intervencion manual.
- Herramientas de accesibilidad: lectores de pantalla que necesitan pronunciar nombres propios en el idioma adecuado en lugar de aplicar las reglas del idioma de la interfaz.
- Evaluacion y correccion de pronunciacion en aprendizaje de idiomas: el sistema compara la lectura del estudiante con la transcripcion AFI de referencia generada por el adaptador.
- Investigacion en fonetica computacional: el adaptador sirve como linea base reproducible para estudiar la transferencia de conocimiento fonetico en modelos de lenguaje de 8.000 millones de parametros.

## Benchmarks y rendimiento

Conjunto de comprobacion de 382 nombres del split de test de say-my-name, decodificacion greedy. PER es la tasa de error de fonemas con estres, puntos silabicos y barras de union eliminados.

| Sistema | Variante | PER | EM (agnostico) | EM (estricto) | Precision de idioma |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (base) | etiquetado | 0,311 | 22,3 % | 14,4 % | proporcionado |
| Ministral-3-8B-Instruct-2512 (base) | sin etiquetar | 0,356 | 18,1 % | 9,7 % | 72,8 % |
| + este LoRA (v2.3, paso 1.704) | etiquetado | 0,158 | 49,5 % | 44,0 % | proporcionado |
| + este LoRA (v2.3, paso 1.704) | sin etiquetar | 0,201 | 44,0 % | 38,7 % | 88,5 % |

Nombres reservados de Wikipedia y say-my-name (600 filas del split de test v2, semilla 0, estratificado, sin etiquetar, greedy, maximo 300 tokens):

| Metrica | Filas | Base | + este LoRA |
|---|---|---|---|
| Precision de idioma | 600 | 64,3 % | 81,8 % |
| PER de AFI (menor es mejor) | 600 | 0,341 | 0,216 |
| Coincidencia exacta de AFI | 600 | 16,3 % | 38,3 % |
| PER de lectura nativa | 489 | 0,316 | 0,188 |
| PER de lectura inglesa | 114 | 0,635 | 0,485 |
| Coincidencia exacta de lectura inglesa | 114 | 8,8 % | 19,3 % |
| Coincidencia exacta de respelling | 42 | 0,0 % | 19,0 % |

Guard de capacidades generales (750 items, greedy, mismas respuestas base y ajustada desde un unico motor vLLM):

| Categoria | Items | Base | Ajustado | Ajustado − base, IC 95 % |
|---|---|---|---|---|
| Matematicas | 250 | 0,956 | 0,928 | −0,028 [−0,064, +0,004] |
| Instrucciones (IFEval) | 150 | 0,567 | 0,607 | +0,040 [−0,053, +0,133] |
| Conocimiento (MMLU) | 250 | 0,696 | 0,684 | −0,012 [−0,052, +0,028] |
| Uso de herramientas (BFCL) | 100 | 0,930 | 0,930 | +0,000 [−0,050, +0,050] |
| Global | 750 | 0,788 | 0,783 | −0,005 [−0,032, +0,021] |

Ningun intervalo de confianza del 95 % queda completamente por debajo de cero. En matematicas, 13 items solo los acierta el modelo base frente a 6 del adaptador (McNemar p = 0,167).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en safetensors; el modelo base de 8.000 millones de parametros en BF16 requiere aproximadamente 16 GB de VRAM solo para los pesos.
- El entrenamiento documentado se ejecuto en una unica H100 en 46,9 minutos, con 32 filas por paso y longitud maxima de 2048.
- Para inferencia en BF16 se recomienda una GPU de 24 GB o mas (RTX 4090, L40S, A100 40 GB, H100). Con cuantizacion de 8 bits el modelo base cabe en torno a 10-12 GB; con 4 bits, en torno a 6-8 GB, por lo que es viable en GPUs de consumo como RTX 3060 de 12 GB o RTX 4070.
- El adaptador se puede fusionar con el modelo base o cargarse por separado con PEFT.
- Despliegue: la evaluacion oficial usa vLLM con soporte de LoRA (`--lora`); tambien es compatible con TGI y con llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- No se publican datos de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Ministral-3-8B) | 8.000 M (base) | no disponible | LoRA especializado en pronunciacion AFI | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8.000 M | no disponible | Modelo de instrucciones general | Apache 2.0 | Hugging Face |
| Modelos TTS con lexico de pronunciacion (p. ej. eSpeak, festival) | no disponible | no disponible | Reglas y lexico, sin modelo neuronal | GPL u otras | Amplia |
| G2P neuronales especializados (p. ej. modelos seq2seq de grafema a fonema) | decenas de millones | no disponible | Traduccion grafema-fonema por idioma | variable | variable |

La comparacion cuantitativa con alternativas especializadas no esta disponible en la informacion proporcionada; la model card solo compara contra el modelo base.

## Limitaciones y advertencias

- Tasa de error de fonemas de 0,201 sin etiquetar en el conjunto de comprobacion y 0,216 en nombres reservados: aproximadamente uno de cada cinco fonemas es incorrecto.
- El vietnamita es el idioma mas debil del conjunto de comprobacion, con PER sin etiquetar de 0,409 sobre 50 nombres.
- La lectura inglesa solo coincide exactamente en el 19,3 % de las 114 filas reservadas que tienen una, y el respelling en el 19,0 % de 42.
- La precision matematica del guard cae 2,8 puntos (intervalo del 95 % [−6,4, +0,4]), aunque el resultado no es estadisticamente significativo.
- Un unico entrenamiento y una unica semilla; no hay estimacion de varianza entre ejecuciones.
- Riesgo de alucinacion en nombres poco frecuentes o de idiomas con poca representacion en los datos: el modelo puede inventar una transcripcion plausible pero incorrecta.
- Los sesgos del modelo base (derivados de UltraChat y de los datos de Mistral) no se han auditado en esta ficha.
- La model card advierte que una pronunciacion erronea del nombre de una persona puede ofender; conviene revisar las lecturas que importan antes de usarlas en produccion.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base y de los datos de entrenamiento para uso comercial.
- No se dispone de informacion sobre la longitud de contexto efectiva del modelo base en esta ficha.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/benjuntilla/Ministral-3-8B-Instruct-2512-name-pronunciation-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/benjuntilla/name-pronunciation-ipa-sft
- Repositorio Halo: https://github.com/whitecircle/halo
- Perfil del autor: https://github.com/benjuntilla
- Perfil del coautor: https://github.com/Kl527
- Perfil del coautor: https://github.com/ashworks1706
