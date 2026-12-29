# myaRyonosiku/Llama-Synapse-English-3D

## Resumen

Llama-Synapse-English-3D es un prototipo de investigacion para CPU desarrollado por el usuario myaRyonosiku, disenado para estudiar el enrutamiento de senales espaciales en un pequeno modelo GRU en ingles. A pesar del nombre, el modelo no utiliza los checkpoints de Llama de Meta: la arquitectura y los pesos son independientes, y el nombre solo reconoce que el corpus de entrenamiento fue generado por Llama 3.1 70B Instruct como profesor sintetico.

El modelo codifica cada token BPE a nivel de byte en cuatro activaciones espaciales que se propagan por 100 sitios con pesos de senal fijos y angulos de enrutamiento entrenables. La version general planar tiene 703.588 parametros; la adaptada suma 729.908 mas un decodificador condicionado por tema opcional de 652.288 parametros. Los modelos solidos (bola y cubo) anaden 100 angulos de elevacion y se entrenan por transferencia desde el modelo planar.

Es relevante como ejemplo de investigacion en arquitecturas de enrutamiento dinamico de muy bajo coste computacional, ya que todo el entrenamiento e inferencia se realiza en CPU (Intel Core i5-1334U, 16 GB de RAM) sin GPU. El repositorio ocupa 0.0 GB y no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 2 capas con proyeccion aprendida y enrutamiento espacial dinamico (4 activaciones espaciales por token, 100 sitios, hasta 5 saltos) |
| Parametros totales | 703.588 (planar general); 703.688 (bola y cubo solidos); 729.908 (adaptado) + 652.288 (decodificador condicionado por tema) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (la model card indica que no se especifica licencia para el modelo y codigo originales; el dataset fuente es Apache-2.0 con profesor Llama 3.1 70B Instruct) |
| Formato de pesos | checkpoints PyTorch propios; inferencia con Python personalizado (no safetensors/GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido poco convencional: cada token BPE a nivel de byte se codifica en cuatro activaciones espaciales que interactuan con pesos de senal fijos y coeficientes de contraccion en 100 sitios, modulados por angulos de enrutamiento entrenables. Las ramas se propagan hasta cinco saltos y una proyeccion aprendida seguida de dos capas GRU predice los tokens del asistente. Los modelos solidos (bola y cubo) utilizan marcos 3D por rama con rotacion horizontal y vertical, y transfieren las representaciones planares mediante angulos ajustados y una proyeccion regularizada; la superficie esferica se entreno por separado.

El entrenamiento se realizo sobre el split publico de `HuggingFaceTB/everyday-conversations-llama3.1-2k` (revision `14f543216b9ba42b6b951dc5bd199460d193b162`), con 2.160 dialogos de entrenamiento y 100 de validacion, longitud codificada de 434.856 posiciones de token por epoca, tokenizador BPE a nivel de byte de 2.048 tokens. La adaptacion a dialogos cortos uso 733 prompts de entrenamiento, 80 de desarrollo y 160 frases de respuesta escritas por el autor. El modelo general se entreno 20 epocas en 4 hilos de CPU (21,7 minutos en planar, 18,0 minutos en superficie esferica). Los solidos se ajustaron con 350 pasos de optimizacion y proyeccion regularizada, sin duracion registrada. La loss de lenguaje se aplica solo a los tokens objetivo del asistente. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles mediante decodificador de lenguaje no restringido en modo `--raw`.
- Clasificacion de prompt en 80 temas y generacion de una de dos respuestas aprendidas por tema en modo neural.
- Modo de recuperacion que puntua ejemplos de entrenamiento y aplica reglas simples para hechos de sesion.
- Conversacion multi-turno con memoria local de sesion (comandos `/new` y `/quit`).
- Inferencia offline en CPU con los pesos incluidos.
- No dispone de tool calling, function calling, vision, audio ni capacidades agenticas multi-paso documentadas.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en enrutamiento espacial de senales: el modelo permite estudiar como los angulos de enrutamiento y las geometrias (plano, esfera, bola, cubo) afectan la representacion de tokens en un entorno controlado y reproducible en CPU.
- Prototipado rapido de chatbots de dominio cerrado: el modo neural clasifica el prompt en 80 temas y devuelve una respuesta aprendida, util para validar flujos de conversacion antes de escalar a modelos mayores.
- Experimentos academicos de transferencia geometrica: la transferencia del modelo planar a solidos mediante proyeccion regularizada sirve como banco de pruebas para tecnicas de alineacion de representaciones.
- Demostraciones educativas de arquitecturas GRU con enrutamiento dinamico: el codigo Python personalizado y los checkpoints de ~2,9 MB por geometria permiten ejecutar y modificar el modelo en portatiles sin GPU.
- Evaluacion de retrieval asistido en dialogos: el modo de recuperacion puntua ejemplos del corpus y aplica reglas de sesion, adecuado para comparar estrategias de recuperacion frente a generacion pura.
- Linea base de bajo coste en benchmarks de comprension conversacional: con 703.588 parametros y entrenamiento en ~20 minutos en CPU, sirve como referencia minima frente a modelos de miles de millones de parametros.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Parafrasis escritas (80 items), acierto de tema con clasificador | 61/80 en planar, bola y cubo |
| Parafrasis escritas (80 items), acierto con recuperacion | 71/80 |
| Opcion multiple (103 items, 4 opciones), modelo planar | 70 correctas |
| Opcion multiple, angulos planares congelados | 68 correctas |
| Opcion multiple, superficie esferica | 61 correctas |
| Opcion multiple, bola solida | 72 correctas |
| Opcion multiple, cubo solido | 67 correctas |
| Subconjunto comun de 24 items, bola solida (ranking por verosimilitud) | 16 correctas |
| Subconjunto comun de 24 items, Qwen3-8B Q4_K_M (prompting por letra) | 24 correctas |
| Precision next-token planar general tras adaptacion completa | 11,15% (frente a 37,02% del modelo general) |

El autor advierte que los metodos de evaluacion difieren, se uso una sola semilla y no se establece ninguna ventaja geometrica ni equivalencia con modelos de 8B. Las parafrasis y comprobaciones fueron escritas en la misma sesion de desarrollo.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el autor registro entrenamiento e inferencia en un Intel Core i5-1334U (10 nucleos, 12 hilos logicos) con 16 GB de RAM y sin GPU.
- VRAM estimada: no aplica; el modelo no requiere GPU y los checkpoints ocupan ~2,9 MB por geometria (general) y ~5,6 MB (adaptado con decodificador).
- GPU recomendadas: no disponibles; el proyecto no documenta uso de GPU.
- Cabe en cualquier consumer GPU o incluso en CPU de gama baja por su tamano inferior a 1 MB de parametros.
- Opciones de despliegue: unicamente Python personalizado con `chat.py`, `volumes.py` y `fetch_data.py`, con Python 3.13 y las dependencias de `requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en las ejecuciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en subconjunto de 24 items | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Synapse-English-3D (bola solida) | 703.688 (+652.288 decodificador opcional) | no disponible | 16/24 por ranking de verosimilitud | no disponible | Hugging Face, inferencia Python propia |
| Qwen3-8B Q4_K_M | ~8.000 millones (cuantizado) | no disponible | 24/24 por prompting de letra | no disponible en la informacion | disponibilidad publica estandar |
| Lamda/Llama 3.1 70B Instruct (profesor del corpus) | ~70.000 millones | no disponible | no evaluado en la ficha | Llama 3.1 License (term | no incluido en el repo |

La comparativa directa con otros modelos del mismo tamano no esta disponible en la informacion proporcionada; el unico contraste documentado es con Qwen3-8B sobre 24 items, con metodos de evaluacion distintos (ranking por verosimilitud frente a prompting por letra) y una sola semilla, por lo que no permite conclusiones sobre equivalencia o ventaja.

## Limitaciones y advertencias

- El modelo es un prototipo de investigacion, no un modelo de produccion; la model card lo describe explicitamente como tal.
- La adaptacion completa a dialogos cortos degrada la precision next-token del modelo planar general del 37,02% al 11,15%; para el modelo general debe usarse `--base`.
- El modo neural solo genera una de dos respuestas aprendidas por tema, lo que limita la diversidad y naturalidad de las respuestas.
- El modo `--raw` pierde con frecuencia el tema de la conversacion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Las evaluaciones usan un unico seed, metodos no homogeneos entre modelos y ejemplos escritos por el mismo autor, lo que debilita la validez de las comparaciones.
- No se especifica licencia para el modelo ni el codigo original; el dataset fuente es Apache-2.0 pero el profesor Llama 3.1 70B Instruct esta sujeto a la Llama 3.1 License, lo que puede afectar al uso comercial.
- No se midieron latencia, uso pico de RAM ni throughput, por lo que no hay datos de rendimiento en produccion.
- El repositorio no registra descargas ni likes, y el autor no ha publicado evaluaciones independientes.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D
- Dataset fuente: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Licencia de Llama 3.1: https://www.llama.com/llama3_1/license/
- Metricas registradas: `results/public_test.json` (dentro del repositorio)
- Imagen de resultados: `results/volumes.png` (dentro del repositorio)
