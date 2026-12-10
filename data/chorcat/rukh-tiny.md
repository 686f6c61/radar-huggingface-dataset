# chorcat/rukh-tiny

## Resumen

Rukh-tiny es un modelo de lenguaje tipo GPT decoder construido desde cero por el desarrollador independiente chorcat (Borja Gonzalez) como parte de Rukh, un curso que implementa un modelo de lenguaje para jugar al ajedrez de principio a fin. El modelo no genera lenguaje natural: lee una partida codificada en notacion UCI como secuencia de tokens y predice el siguiente movimiento. Con 5.309.952 parametros, un vocabulario fijo de 2030 tokens y una ventana de contexto de 200 movimientos, es la etapa mas pequena del proyecto y se publica como linea base para comparar con las etapas mayores (rukh-medium y rukh-medium-dpo).

El interes tecnico radica en su planteamiento minimalista: tokenizacion determinista por enumeracion fija (no aprendida), cabecera de modelado ligada a la embedding de tokens (tied embeddings), y exportacion a ONNX en fp16 e int8 para ejecucion en navegador mediante WebGPU y WASM. El modelo se distribuye con pesos safetensors y grafo ONNX, lo que permite inferencia en el cliente sin backend.

No obstante, el propio autor documenta que el modelo no alcanza los objetivos del proyecto: la legalidad sin mascara es del 94,5 % frente al 99 % exigido, y el Elo estimado es de 778 (IC 95 %: 479-904) frente al umbral de 1200. La demo aplica una mascara de legalidad antes del muestreo, por lo que nunca juega un movimiento ilegal, pero las ponderaciones por si solas no cumplen el criterio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder (transformer causal) implementado desde cero |
| Parametros totales | 5.309.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 movimientos |
| Tipos de cuantizacion | fp16 (ONNX), int8 (ONNX); pesos safetensors en precision original |
| Idiomas soportados | en (la salida es notacion UCI de ajedrez, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model-fp16.onnx, model-int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer causal con cabecera de modelado ligada a la embedding de tokens: el fichero de pesos contiene `tokens.weight` y no `lm_head.weight`, ya que ambos son el mismo tensor. Tras cargar los pesos es necesario re-ligar la cabecera (`model.lm_head.weight = model.tokens.weight`), tarea que la libreria `rukh` realiza en el constructor. El vocabulario es una enumeracion fija de 2030 tokens que no se aprende de los datos y se distribuye en `tokenizer/vocab.json`. La secuencia de entrada sigue el esquema `<bos> <w1800> <b1800> e2e4 e7e5 g1f3 ... <1-0> <eos>`, donde los dos tokens de cabecera codifican los bins de 100 Elo de blancas y negras, y los movimientos se expresan en UCI (`e2e4`, `e7e8q`, enroque como movimiento de dos casillas del rey, `e1g1`).

El entrenamiento se realizo sobre el dataset `chorcat/rukh-games-1800`, con 2,9 millones de partidas (frente a los 19,0 millones que utilizan las etapas medium). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta etapa. El autor describe esta variante como `tiny-greedy`, lo que sugiere decodificacion greedy durante la evaluacion. La innovacion practica mas destacable es la exportacion ONNX optimizada: el grafo devuelve unicamente los logits del ultimo paso con forma `(batch, vocab)`, lo que reduce el tensor de salida en un factor de doscientos y hace viable la inferencia en navegador con WebGPU (fp16) y fallback WASM (int8).

## Capacidades

- Prediccion del siguiente movimiento en partidas de ajedrez codificadas en notacion UCI.
- Generacion de partidas completas token a token con contexto de hasta 200 movimientos.
- Condicionamiento por nivel de Elo de ambos jugadores mediante tokens de cabecera (`<wXXXX>`, `<bXXXX>`).
- Soporte de promociones (`e7e8q`) y enroques (`e1g1`) dentro del espacio de vocabulario fijo.
- Inferencia en navegador mediante ONNX Runtime Web (WebGPU con fp16, WASM con int8).
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso fuera del dominio del ajedrez.
- No tiene capacidades multilingues en el sentido habitual: su unico "idioma" es la notacion UCI.

## Casos de uso

- Linea base para investigacion educativa: sirve como referencia minima en el curso Rukh para medir la mejora de las etapas superiores (medium, medium-dpo) en legalidad y Elo, con todas las etapas evaluadas sobre la misma escalera de Stockfish.
- Demo interactiva en navegador: el modelo int8 se ejecuta en el cliente mediante WASM y el fp16 mediante WebGPU, permitiendo jugar contra el modelo sin backend ni coste de servidor, tal como hace la demo oficial.
- Pruebas de infraestructura de inferencia ONNX: util para validar pipelines de exportacion, paridad numerica entre safetensors y ONNX (`onnx/parity.json`) y cuantizacion int8 en entornos web.
- Generacion de datos sinteticos de ajedrez: puede producir secuencias de movimientos para aumentar datasets de partidas, siempre que se aplique una mascara de legalidad externa para filtrar el 5,5 % de movimientos ilegales que propone sin mascara.
- Benchmarking de tecnicas de enmascaramiento: su tasa de legalidad del 94,5 % sin mascara lo convierte en un caso de prueba util para medir el impacto de mascaras de legalidad en la calidad de juego.
- Docencia sobre tokenizacion determinista: el vocabulario fijo de 2030 tokens y la codificacion de cabeceras Elo son un ejemplo compacto de diseno de espacio de tokens para dominios cerrados.
- Evaluacion de robustez en contextos largos: con 200 movimientos de ventana, permite estudiar el comportamiento del modelo en partidas largas y la degradacion de la prediccion cerca del limite de contexto.

## Benchmarks y rendimiento

Resultados medidos con `rukh eval --suite full` el 21 de septiembre de 2026:

| Metrica | Valor |
|---|---|
| Legalidad sin mascara, argmax | 94,5 % |
| Legalidad sin mascara, muestreo (T=0,05, top-k 1) | 94,5 % |
| Top-1 siguiente movimiento | 40,3 % |
| Top-3 siguiente movimiento | 67,1 % |
| Puzzles resueltos | 8,9 % |
| Elo estimado | 778 (IC 95 %: 479-904) |

Puzzles por banda de dificultad:

| Banda | Resueltos |
|---|---|
| 1000-1500 | 14,1 % |
| 1500-2000 | 8,6 % |
| 2000+ | 3,9 % |

Barras de aceptacion del proyecto:

| Barra | Objetivo | Medido | Veredicto |
|---|---|---|---|
| Legalidad sin mascara, argmax | al menos 99 % | 94,5 % | no cumplida |
| Elo estimado | al menos 1200 | 778 (IC 95 %: 479-904) | no cumplida |

El autor documenta que las valoraciones anteriores de las tarjetas (1007 para small, 1091 para medium, 64 para tiny) eran erroneas porque cuatro oponentes de Stockfish configurados con `Skill Level` recibieron etiquetas Elo manuales entre 428 y 581 puntos por debajo de su fuerza real medida. La escalera medida situa a esos oponentes en 1381, 1467, 1589 y 1678. La correccion desplaza todas las etapas de forma similar, por lo que las comparaciones entre ellas no cambian.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en cualquier cuantizacion; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU integrada o dedicada moderna; para WebGPU, navegadores con soporte estable de WebGPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo e incluso en CPU: el modelo int8 esta pensado para ejecutarse en WASM en el navegador.
- Opciones de despliegue: ONNX Runtime Web (WebGPU para fp16, WASM para int8), ONNX Runtime en servidor, libreria `rukh` para carga de safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto de 200 movimientos y los 5,3 M de parametros sugieren latencias de milisegundos en hardware moderno, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo estimado | Legalidad sin mascara | Licencia |
|---|---|---|---|---|---|
| rukh-tiny | 5,3 M | 200 movimientos | 778 | 94,5 % | Apache 2.0 |
| rukh-medium | no disponible | no disponible | 1504 | no disponible | Apache 2.0 |
| rukh-medium-dpo | no disponible | no disponible | 1529 | no disponible | Apache 2.0 |

Los modelos medium y medium-dpo pertenecen al mismo proyecto y se entrenaron sobre 19,0 millones de partidas frente a los 2,9 millones de tiny. No se dispone de informacion sobre sus parametros, contexto ni tasas de legalidad. No se conocen otros modelos comparables de este tamano especificamente orientados a ajedrez en la informacion disponible.

## Limitaciones y advertencias

- No cumple la barra de legalidad del proyecto: sin mascara propone movimientos ilegales en el 5,5 % de las posiciones. Cualquier uso en produccion debe aplicar una mascara de legalidad externa.
- No cumple la barra de Elo: 778 frente al objetivo de 1200. No es adecuado como motor de juego serio ni para analisis.
- Riesgo de alucinacion en el sentido de movimientos ilegales o secuencias incoherentes, especialmente cerca del limite de 200 movimientos de contexto.
- Sesgo de dominio: entrenado exclusivamente con partidas del dataset `chorcat/rukh-games-1800`; su comportamiento fuera de esa distribucion (niveles Elo extremos, variantes) no esta caracterizado.
- El condicionamiento por Elo depende de tokens de cabecera con bins de 100 Elo; no se documenta la fidelidad de ese control.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad y el autor lo publica explicitamente como linea base, no como release.
- Las cifras de Elo tienen un intervalo de confianza amplio (479-904) y se obtuvieron con Stockfish a 0,1 s por movimiento, muy por debajo de la calibracion de `UCI_Elo`; una partida de 160 alcanzo el limite de contexto y fue adjudicada.
- El grafo ONNX devuelve solo los logits del ultimo paso; no es adecuado para tareas que requieran logits de toda la secuencia sin modificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chorcat/rukh-tiny
- Repositorio del proyecto: https://github.com/borja-glez/rukh
- Demo en navegador: https://rukh.borjaglez.com/?stage=tiny-int8
- Blog del proyecto: https://lab.rukh.borjaglez.com
- Dataset de partidas: https://huggingface.co/datasets/chorcat/rukh-games-1800
- Dataset del tokenizador: https://huggingface.co/datasets/chorcat/rukh-tokenizer
