# mikan-research/banking77-qwen3-0.6b-gguf

## Resumen

Banking77-qwen3-0.6b-gguf es un modelo de clasificación de intenciones para banca online, desarrollado por mikan-research. Se trata de un ajuste fino por destilación del modelo Qwen3-0.6B, entrenado para leer un mensaje corto de un cliente de banca y asignarlo a una de las 77 categorías de intención predefinidas del dataset Banking77 (por ejemplo, tarjeta no recibida, tipo de cambio incorrecto o retirada de efectivo pendiente).

El modelo resuelve un problema concreto: clasificar consultas bancarias con la precisión de un modelo grande (Qwen3-30B-A3B, 30 000 millones de parámetros) pero con un tamaño unas 50 veces menor, lo que permite ejecutarlo en hardware propio sin GPU. La versión publicada es un único archivo GGUF de 397 MB cuantizado a 4 bits (Q4_K_M), pensado para llama.cpp sobre CPU, con un tiempo de respuesta de aproximadamente 0,5 segundos en un procesador de 2 núcleos.

Su relevancia actual radica en que demuestra que la destilación de un modelo grande a uno muy pequeño puede mantener la precisión en tareas de clasificación estrechas: obtuvo un 84,9 % de accuracy frente al 85,6 % del modelo profesor en el conjunto de test de Banking77, superando un criterio de aceptación fijado de antemano (no más de 2 puntos de diferencia con un 95 % de confianza). La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de 596 millones de parámetros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B), ajustado por LoRA y destilado |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens en la configuracion de inferencia documentada (n_ctx=1024) |
| Tipos de cuantizacion | Q4_K_M (4 bits); el modelo base admite otras cuantizaciones GGUF via llama.cpp |
| Idiomas soportados | No disponible (el dataset Banking77 es predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 397 MB); existen variantes w4a16 y LoRA en otros repositorios |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parámetros. Sobre él se aplicó un ajuste fino mediante LoRA (solo se entrena un adaptador pequeño, no el modelo completo), lo que permite reproducir el entrenamiento en una única GPU gratuita. El adaptador resultante se fusionó con el modelo base, se convirtió a GGUF y se cuantizó a Q4_K_M con llama.cpp para inferencia en CPU.

El proceso de destilación consistió en que un modelo profesor, Qwen3-30B-A3B (MoE de 30 000 millones de parámetros), etiquetara 8 222 mensajes de clientes de ejemplo; esas respuestas se usaron como datos de entrenamiento, sin anotación humana. La evaluación se realizó sobre 3 080 mensajes del split de test de Banking77 con etiquetas verificadas por personas. El criterio de aceptación se fijó antes del entrenamiento: el modelo pequeño pasa si, con un 95 % de confianza, su precisión no es más de 2 puntos inferior a la del modelo grande. La cuantización a 4 bits redujo el tamaño de 1,19 GB a 397 MB con una pérdida de 0,7 puntos de accuracy. La decodificación en evaluación se restringió con una gramática de llama.cpp para forzar la salida a una de las 77 etiquetas válidas.

## Capacidades

- Clasificación de intenciones de banca online en 77 categorías fijas del dataset Banking77.
- Generación de texto restringida a etiquetas mediante gramáticas de llama.cpp.
- Inferencia en CPU sin GPU, con un archivo único de 397 MB.
- Formato de chat de Qwen3 con modo de razonamiento desactivado (etiquetas think vacías en el prompt).
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües no documentadas; el entrenamiento se basa en un dataset en inglés.
- No dispone de visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y el sistema lo deriva al equipo o al artículo de ayuda correspondiente, aprovechando su precisión del 84,9 % y su latencia de 0,5 segundos en CPU.
- Clasificación en el borde (edge): al caber en 397 MB y ejecutarse sin GPU, puede desplegarse en portátiles o servidores modestos dentro de la infraestructura del banco, evitando enviar texto de usuarios a servidores de terceros.
- Pretratamiento en pipelines de atención al cliente: actúa como primer filtro barato antes de invocar un modelo mayor, reduciendo coste y latencia en el flujo global.
- Etiquetado automático de históricos de conversaciones: permite clasificar grandes volúmenes de mensajes ya almacenados para análisis y segmentación, con un coste de cómputo mínimo.
- Prototipado rápido de asistentes bancarios: sirve para validar la viabilidad de un clasificador de intenciones en una demo o MVP antes de invertir en infraestructura mayor.
- Clasificación por lotes en CPU: al no requerir GPU, puede ejecutarse en paralelo en flotas de CPU para procesar lotes de mensajes con un throughput predecible.
- Filtrado previo en sistemas de compliance: detecta consultas sobre tipos de cambio, retiradas pendientes o tarjetas no recibidas para priorizar su revisión.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de intenciones | Banking77 (test, 3 080 ejemplos) | Accuracy | 84,9 % |

Referencia del modelo profesor Qwen3-30B-A3B en el mismo test: 85,6 %. El modelo pequeño supera el criterio de aceptación predefinido (no más de 2 puntos por debajo con un 95 % de confianza). Otras variantes del mismo ajuste obtienen 85,0 % (w4a16) y 85,6 % (LoRA).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo GGUF Q4_K_M ocupa 397 MB en disco y puede cargarse íntegramente en RAM.
- GPU recomendadas: no aplica para esta versión; la variante w4a16 está pensada para vLLM sobre GPU.
- Cabe en cualquier GPU de consumo y en CPU de 2 núcleos; el autor reporta unos 0,5 segundos por respuesta en un procesador de 2 núcleos.
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentado); también es compatible con otros runners GGUF como Ollama o servidores basados en llama.cpp.
- Latencia y throughput: aproximadamente 0,5 s por consulta en CPU de 2 núcleos según el autor; el throughput en lote no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-qwen3-0.6b-gguf (este) | 596 M | 1024 (inferencia) | 84,9 % | Apache 2.0 | GGUF en HF |
| banking77-qwen3-0.6b-w4a16 | 596 M | No disponible | 85,0 % | Apache 2.0 | Pesos 4 bits para vLLM |
| banking77-qwen3-0.6b-lora | 596 M (base) + adaptador | No disponible | 85,6 % | Apache 2.0 | Adaptador LoRA de 40 MB |
| Qwen3-30B-A3B (profesor) | 30 000 M (MoE) | No disponible | 85,6 % | No disponible en la informacion | Modelo abierto |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 77 intenciones de Banking77; fuera de ese dominio su salida no es fiable.
- El dataset y el entrenamiento son predominantemente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación mitigado parcialmente por la gramática que restringe la salida a etiquetas válidas, pero la etiqueta elegida puede ser incorrecta en aproximadamente un 15 % de los casos.
- La accuracy del 84,9 % es un dato declarado por el autor y no verificado de forma independiente.
- La ventana de contexto usada en inferencia es de 1024 tokens; mensajes muy largos pueden truncarse.
- La cuantización a 4 bits introduce una pérdida de 0,7 puntos de accuracy respecto al adaptador LoRA sin cuantizar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y del dataset Banking77.
- No debe usarse como generador de texto general ni como agente; su función es la clasificación restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-gguf
- Variante w4a16: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-w4a16
- Variante LoRA: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-lora
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/banking77-distill
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan: https://github.com/mikan-research/mikan
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
