# Chitraksh23/DropCue

## Resumen

DropCue es un clasificador de texto de pequeno tamano desarrollado por Chitraksh23 que resuelve un problema muy concreto: interpretar notas de entrega en hinglish (mezcla de ingles y hindi romanizado) que mencionan dos lugares y decidir a cual de ellos se refiere el cliente. El modelo recibe la nota junto con los dos fragmentos de lugar y devuelve una de tres etiquetas: FIRST, SECOND o ASK (cuando la eleccion no se puede resolver). La motivacion es practica: un repartidor que ve dos direcciones en una nota necesita saber cual es la correcta, y a veces necesita llamar al cliente.

Tecnicamente es un clasificador lineal entrenado desde cero con NumPy, sin dependencias de frameworks de deep learning. Funciona con features binarias sobre secuencias contiguas de uno a tres tokens y selecciona la mayor de tres puntuaciones lineales. No es un modelo generativo ni un transformer: es un modelo de bolsa de n-gramas con tres cabezas lineales, pensado para ejecutarse en CPU. Su relevancia radica en el enfoque: datos sinteticos, entrenamiento reproducible y un caso de uso muy especifico de logistica en mercados donde se mezcla ingles y hindi romanizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal con features binarias de n-gramas (1-3 tokens) y tres cabezas lineales (FIRST, SECOND, ASK) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa la nota completa mas los dos spans de lugar como entrada) |
| Tipos de cuantizacion | no disponible (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | ingles (en) e hindi romanizado / hinglish (hi) |
| Licencia | MIT |
| Formato de pesos | JSON (weights.json), sin pickle |

## Arquitectura y entrenamiento

El modelo reemplaza los nombres de lugar literalmente mencionados por marcadores de posicion y aprende pesos para secuencias contiguas de uno a tres tokens. La prediccion es el argmax de tres puntuaciones lineales, una por etiqueta. El entrenamiento usa features binarias, inicializacion a cero, descenso de gradiente por lotes completos, 300 actualizaciones, tasa de aprendizaje 0.6 y coeficiente L2 de gradiente 0.001. Las metricas se calculan por coincidencia exacta.

Los datos son completamente sinteticos, generados con asistencia de Codex, sin registros privados de clientes. El generador baraja con semilla 71 y produce familias de redaccion divididas en train (18 familias, 10 lugares), desarrollo (3 familias, 6 lugares) y test (6 familias, 6 lugares). Tanto los marcos de redaccion como los vocabularios de lugares se dividen antes del emparejamiento. Cada CSV contiene nota, primer lugar, segundo lugar, etiqueta e ID de familia local al split. El archivo data/DropCue.csv es la exportacion de prompt/completion solo de entrenamiento para Adaptive Data.

## Capacidades

- Clasificacion de notas de entrega con dos lugares mencionados en una de tres etiquetas: FIRST, SECOND o ASK.
- Interpretacion de hinglish (hindi romanizado mezclado con ingles), incluyendo negaciones y correcciones del tipo "gate one pe nahi, lobby pe rakhna".
- Manejo de la etiqueta ASK para cubrir elecciones no resueltas, dos lugares rechazados o casos en que cualquiera de los dos es valido.
- Requiere que el usuario proporcione los dos spans de lugar como entrada, literales, no solapados y en orden de mencion.
- Inspeccion directa de pesos en weights.json sin necesidad de cargar un pickle.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion previa al despacho en logistica de ultima milla: el sistema de gestion de pedidos extrae los dos lugares de la nota y consulta a DropCue para decidir a cual enviar el repartidor. Es adecuado porque el modelo esta entrenado especificamente para notas con dos lugares y orden de mencion.
- Filtrado de notas ambiguas hacia revision humana: cuando la salida es ASK, el pedido se marca para que un operador llame al cliente antes de asignar ruta. La etiqueta ASK existe precisamente para estos casos.
- Normalizacion de notas de clientes en plataformas de e-commerce con base de usuarios en India: el modelo interpreta expresiones en hinglish que los clasificadores en ingles estandar no reconocen.
- Analisis offline de errores: el proyecto incluye un demo.html y un script demo.py para inspeccionar los pesos tras reentrenar, util para equipos que quieran auditar por que el modelo eligio una etiqueta concreta.
- Evaluacion comparativa de adaptaciones de datos: el flujo permite sustituir el modelo base por uno adaptado y comparar predicciones con las mismas entradas y ajustes, usando train.py sobre predictions.txt.
- Prototipado de clasificadores ligeros en CPU: al depender solo de NumPy y ejecutarse en CPU, sirve como base para experimentos de clasificacion de texto con requisitos minimos de infraestructura.
- Integracion en pipelines de bajo coste: el formato JSON de pesos y la ausencia de dependencias pesadas permiten desplegarlo en entornos sin GPU.

## Benchmarks y rendimiento

| Modelo | Precision validacion | Precision test | Macro F1 test |
|---|---:|---:|---:|
| Siempre elegir segundo | 33.3% | 33.3% | 0.167 |
| Softmax unigrama | 66.7% | 61.1% | 0.614 |
| DropCue softmax | 55.6% | 94.4% | 0.944 |

DropCue acerto 510 de 540 notas de test. Los 30 errores provienen del patron "stick with X over Y". En validacion el modelo mostro una debilidad mayor: invirtio ambas direcciones de "please use X, don't go to Y" y "X pe mat, Y pe hi leave karo". El orden de palabras ayudo en test y perjudico en validacion. El autor advierte que estas cifras son diagnosticos de plantilla: las seis familias de test contienen solo 18 marcos de frase distintos, cada uno repetido con 30 pares. La precision real en mensajeria no se conoce.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con Python 3.11+ y NumPy (entorno probado con Python 3.14 y NumPy 2.3.5).
- Opciones de despliegue: ejecucion directa con predict.py, generate.py y verify.py; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DropCue | no disponible | no disponible | 94.4% (macro F1 0.944) | MIT | Hugging Face |
| Softmax unigrama (linea base del propio proyecto) | no disponible | no disponible | 61.1% (macro F1 0.614) | no disponible | incluido en el proyecto |
| Siempre elegir segundo (linea base trivial) | 0 | no aplica | 33.3% (macro F1 0.167) | no disponible | linea base |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (clasificacion de notas de entrega en hinglish con dos lugares). El propio proyecto incluye dos lineas base como referencia interna.

## Limitaciones y advertencias

- Las cifras de rendimiento son diagnosticos de plantilla: solo 18 marcos de frase distintos en test, cada uno repetido con 30 pares. La precision real en mensajeria es desconocida.
- El patron "stick with X over Y" concentra los 30 errores de test.
- En validacion el modelo invirtio ambas direcciones de "please use X, don't go to Y" y "X pe mat, Y pe hi leave karo".
- La etiqueta ASK es una clase aprendida y no ofrece garantia de incertidumbre.
- El autor recomienda revision humana antes de actuar, especialmente con expresiones no familiares.
- El modelo requiere que el usuario proporcione los dos spans de lugar de forma literal, no solapada y en orden de mencion; no extrae los lugares por si mismo.
- Las notas de entrenamiento con "ya" u "or" sueltos aparecieron solo en la clase ASK tras eliminar la instruccion compartida; casos de test como "Choose X or, actually, use Y" pueden romper ese atajo.
- Los datos son sinteticos y generados con asistencia de Codex; no provienen de registros reales de clientes.
- La adaptacion descrita en la model card reporta una ganancia relativa del 20% en calidad de datos, pero es una evaluacion de datos separada de la precision de prediccion.
- La licencia MIT permite uso comercial, pero no hay declaracion de garantias ni soporte.
- El modelo no es generativo y no cubre tareas fuera de la clasificacion de notas con dos lugares.

## Enlaces

- Hugging Face: https://huggingface.co/Chitraksh23/DropCue
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
