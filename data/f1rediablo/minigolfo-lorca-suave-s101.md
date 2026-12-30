# f1rediablo/minigolfo-lorca-suave-s101

## Resumen

`minigolfo-lorca-suave-s101` es un modelo de lenguaje pequeno (97,64 M de parametros) publicado por el usuario f1rediablo en Hugging Face bajo licencia Apache 2.0. Se presenta como una variante de la familia `lorca`, entrenada con la misma arquitectura y optimizador, pero introduciendo una rampa progresiva suave de perdida por idioma y dominio durante el entrenamiento. El modelo esta orientado al ecosistema `spanislm` y emplea etiquetas propias de la familia (`parametro-golfo`, `minigolfo`).

La relevancia de esta publicacion radica en su caracter experimental: documenta una tecnica concreta de ponderacion de perdida multilingue (rampa de 0 a 1 en el 55 % inicial del entrenamiento, ratio de aproximadamente 2,4x, media normalizada a 1,0 y orden secuencial intacto) aplicada sobre 500 M de tokens y 2,948e17 FLOPs. El resultado reportado es un BPB ponderado v1.2 de 1,0203, desglosado por idioma: ES 0,9269, CA 1,0137, GL 1,0724 y EU 1,1618.

El repositorio ocupa 2,0 GB y contiene pesos en formato safetensors. No se dispone de informacion sobre pipeline, idiomas declarados ni datos de benchmarks estandar, por lo que la evaluacion debe apoyarse en la metrica BPB proporcionada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GQA 10/5, Spline-KAN C1 por canal, mezcla adaptativa de salida en 6 ramas y puntero con distancia/frecuencia (16 capas, d=640) |
| Parametros totales | 97,64 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la metrica BPB cubre ES, CA, GL y EU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia `lorca`: 16 capas con dimension de modelo d=640, atencion con GQA en configuracion 10/5, capas Spline-KAN C1 por canal, una mezcla adaptativa de salida en 6 ramas y un mecanismo de puntero basado en distancia y frecuencia. El entrenamiento utiliza el optimizador NorMuon V4 con Cautious WD, el mismo empleado en `lorca`.

La innovacion respecto a la variante base es la rampa progresiva suave de perdida por idioma y dominio: la ponderacion pasa de 0 a 1 durante el 55 % inicial del entrenamiento, con un ratio de aproximadamente 2,4x, media normalizada a 1,0 y orden secuencial de los datos intacto. El entrenamiento se realizo sobre 500 M de tokens, lo que supone 2,948e17 FLOPs. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto autoregresiva en el marco de la familia `spanislm`.
- Procesamiento de texto en espanol, catalan, gallego y euskera segun el desglose de BPB reportado (ES 0,9269, CA 1,0137, GL 1,0724, EU 1,1618).
- Modelado de lenguaje con mecanismo de puntero por distancia y frecuencia, orientado a tareas de copia y recuperacion de tokens del contexto.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento o capacidades especiales: no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre ponderacion de perdida multilingue: el modelo sirve como referencia reproducible de la rampa progresiva de perdida por idioma y dominio, permitiendo comparar su BPB (1,0203) con la variante base `lorca`.
- Modelado de lenguaje en lenguas peninsulares: su evaluacion desglosada en ES, CA, GL y EU lo hace adecuado para tareas de continuacion de texto y evaluacion de perplejidad en estos idiomas.
- Prototipado de modelos pequenos en entornos con recursos limitados: con 97,64 M de parametros y pesos safetensors de 2,0 GB, puede ejecutarse en hardware modesto para pruebas de generacion de texto.
- Investigacion sobre capas Spline-KAN: la arquitectura incorpora Spline-KAN C1 por canal, lo que permite estudiar el comportamiento de este tipo de capas en modelos de escala reducida.
- Estudio de mecanismos de puntero: el puntero con distancia y frecuencia puede analizarse en tareas de copia de entidades o recuperacion de informacion del contexto.
- Evaluacion de optimizadores: el uso de NorMuon V4 con Cautious WD lo convierte en un banco de pruebas para comparar dinamicas de entrenamiento frente a otros optimizadores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB ponderado v1.2 (`ck_100`) | 1,0203 |
| BPB ES | 0,9269 |
| BPB CA | 1,0137 |
| BPB GL | 1,0724 |
| BPB EU | 1,1618 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 97,64 M de parametros, los pesos en precision completa ocuparian aproximadamente 0,4 GB, aunque el repositorio ocupa 2,0 GB.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: por el tamano del modelo, es previsible que quepa en GPU de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponibles (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-lorca-suave-s101 | 97,64 M | No disponible | BPB ponderado 1,0203 | Apache 2.0 | Hugging Face |
| `lorca` (variante base citada) | 97,64 M | No disponible | No disponible | No disponible | No disponible |
| Alternativas externas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con la variante base `lorca`, de la que se indica que comparte arquitectura y optimizador pero no incorpora la rampa progresiva de perdida.

## Limitaciones y advertencias

- El modelo tiene 97,64 M de parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor escala.
- No se han publicado evaluaciones en benchmarks estandar, solo la metrica BPB; el rendimiento en tareas concretas es desconocido.
- El desglose de BPB muestra un rendimiento inferior en euskera (1,1618) y gallego (1,0724) frente a espanol (0,9269), lo que sugiere menor calidad en esas lenguas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no disponible, lo que impide planificar usos con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, por lo que no cuenta con validacion de la comunidad.
- No se especifican formatos de cuantizacion ni compatibilidad con herramientas de despliegue, lo que dificulta su adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-lorca-suave-s101
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
