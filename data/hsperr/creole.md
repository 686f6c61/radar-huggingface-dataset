# hsperr/creole

## Resumen

Creole es un bot de bridge de contrato (contract bridge) desarrollado por Henning Sperr. Se compone de dos redes neuronales: una red conjunta de 28,1 M de parámetros que puja y rompe empates en el juego de cartas, y una red de creencias de 52,4 M de parámetros que estima quién posee cada carta no vista. A diferencia de su predecesor Pidgin, que solo jugaba un sistema de puja propio, Creole es capaz de pujar 33 sistemas distintos (2/1 GF, SAYC, Acol, Polish Club, Precision, WBridge5, entre otros) indicando en cada momento qué sistema usa cada bando.

El modelo resuelve el problema de la información imperfecta en el bridge combinando una red de puja entrenada con self-play y una capa de juego de cartas basada en PIMC (Perfect Information Monte Carlo) con creencias aprendidas. Es relevante porque demuestra que una única red puede operar con múltiples sistemas de puja convencionales sin reentrenar, lo que facilita su integración en servidores de bridge existentes mediante la API Seat Robot de Brill (compatible con BEN).

El repositorio ocupa 0,3 GB y los pesos se distribuyen como state dicts de PyTorch en float32. La inferencia es solo CPU, con aproximadamente 0,8 GB de memoria, unos 15 ms por puja y 0,2 s por carta en un hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red conjunta: transformer causal (8 capas, ancho 512, 8 cabezas) con cabeza de puja (38 salidas) y cabeza de carta (encoder de atención de 2 capas sobre 52 cartas). Red de creencias: MLP con compuertas, 8 bloques SwiGLU, ancho 1024 |
| Parametros totales | 80,5 M (28,1 M red conjunta + 52,4 M red de creencias) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre secuencias de eventos de la partida: pujas y cartas) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (dominio específico de bridge, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | State dicts de PyTorch (`torch.load(..., weights_only=True)`), float32 |

## Arquitectura y entrenamiento

La red conjunta es un transformer causal de 8 capas y ancho 512 con 8 cabezas de atención que procesa la secuencia de eventos de la partida (primero las pujas, después las cartas). En cada paso se suman embeddings aprendidos del sistema de puja propio y del de los oponentes. La cabeza de puja produce 38 salidas (las pujas posibles) y la cabeza de carta es un encoder de atención de 2 capas sobre las 52 cartas. La red de creencias es un MLP con compuertas de 8 bloques SwiGLU y ancho 1024 que lee la vista del asiento (mano, dummy, cartas jugadas, subasta), ambos sistemas y un token de estilo de juego, y devuelve el propietario de cada carta no vista.

El entrenamiento se realizó en cuatro fases: (1) self-play con un solo sistema, supervisado sobre 6,4 M de manos jugadas por Pidgin V3.1 y 82 000 pasos de RL de liga con IMPs duplicados y correa KL; (2) supervisión con 33 sistemas durante 37 000 pasos, usando datos de BEN, 18 M de subastas de pujadores previos (EPBot, BRL, redes de investigación de Pidgin) y 7,4 M de subastas de EPBot con diez cartas de convenciones adicionales; (3) RL de liga con 33 sistemas durante 4 500 pasos con self-play y liga PFSP, con correa KL ajustada (estrecha en pujas tempranas, laxa en profundidad); (4) red de creencias a partir de la de Pidgin V4 (incluyendo 1,15 M de manos de WBridge5), afinada con datos de BEN, ampliada a 33 sistemas y reentrenada sobre unos 30 M de manos (61 962 pasos). Todas las manos proceden del dataset público Pgx DDS.

El juego de cartas usa PIMC: se muestrean 64 distribuciones de cartas a partir de las probabilidades de creencia suavizadas por temperatura (T = 1,3, con ponderación por importancia), se resuelven todas con doble dummy sin límite de tiempo, gana el contrato de puntuación duplicada esperada óptima (con un prior de salida inicial de la red conjunta), y la cabeza de carta de la red conjunta rompe empates dentro de 15 puntos mediante argmax enmascarado. La puja es codiciosa, sin búsqueda durante la subasta.

## Capacidades

- Puja en 33 sistemas de bridge de contrato: 2/1 GF (GIB/BBO, BEN 2/1 y ocho cartas EPBot 2/1), SAYC (ocho variantes), Acol, Polish Club (WJ), Precision, UCBC, WBridge5 y VieNNa (el sistema propio de Pidgin).
- Juego de cartas mediante PIMC con red de creencias aprendida y doble dummy exacto.
- Selección de sistema por bando mediante los parámetros `ourSystem` y `theirSystem`.
- Servidor HTTP compatible con la API Seat Robot de Brill (BEN-compatible): endpoints `/apis/brill/bid`, `/lead` y `/play`.
- Inferencia solo CPU con aproximadamente 0,8 GB de memoria.
- No dispone de búsqueda durante la subasta ni genera explicaciones de las pujas (`explanation` vacío).
- No procesa lenguaje natural ni otros dominios fuera del bridge.

## Casos de uso

- Servidor de bridge online: Creole se despliega como contenedor Docker (`ghcr.io/hsperr/creole`) y expone los endpoints de la API Seat Robot de Brill, de modo que puede sustituir o complementar bots existentes en plataformas compatibles con BEN sin cambiar el protocolo.
- Análisis de subastas con múltiples sistemas: al aceptar `ourSystem` y `theirSystem` por petición, permite comparar cómo pujaría un mismo reparto bajo SAYC frente a 2/1 o Precision, útil para herramientas de entrenamiento y estudio de sistemas.
- Práctica de jugadores humanos: el bot responde en unos 15 ms por puja y 0,2 s por carta en CPU, lo que permite partidas interactivas en tiempo real sobre hardware modesto sin GPU.
- Evaluación de sistemas de puja: al soportar 33 sistemas y 9 sistemas de investigación en el registro (`brl_fsp`, `D75`, `E46`, etc.), sirve para medir el rendimiento de cartas de convenciones EPBot o de sistemas alternativos frente a oponentes como Lia, Brill o BEN.
- Investigación en información imperfecta: la combinación de red de creencias (52,4 M parámetros) y PIMC con 64 muestras es un caso de estudio reproducible para métodos de búsqueda con creencias aprendidas en juegos de información imperfecta.
- Integración en pipelines de análisis de manos: la red conjunta y la red de creencias pueden cargarse como state dicts de PyTorch (`weights_only=True`) desde el repositorio de código (`creole/model.py`) para procesar lotes de manos del dataset Pgx DDS sin levantar el servidor.

## Benchmarks y rendimiento

Resultados en IMPs duplicados por tablero con intervalo de confianza del ±95%. Creole puja el sistema indicado; el oponente puja el suyo. Se compara con Pidgin V4 en los mismos tableros.

| Oponente | Sistema de Creole | Tableros | Creole | Pidgin V4 |
|---|---|---|---|---|
| Lia | 2/1 | 200 | −0,01 ± 0,88 | +1,12 ± 0,89 |
| Lia | VieNNa | 194 | +0,85 ± 0,99 | — |
| Brill | GIB / BBO | 100 | +0,78 ± 1,26 | +1,23 |
| BEN | GIB / BBO | 100 | +0,32 ± 1,07 | +1,24 |
| Pidgin V4 | VieNNa | 400 | +0,34 ± 0,59 | — |

## Requisitos de hardware

- Inferencia solo CPU: aproximadamente 0,8 GB de memoria RAM para el servidor completo.
- No requiere GPU; los pesos en float32 suman unos 322 MB en disco (repositorio de 0,3 GB).
- Latencia estimada en un hilo: unos 15 ms por puja y 0,2 s por carta.
- Despliegue recomendado mediante Docker: `docker run -p 8080:8080 ghcr.io/hsperr/creole`.
- Carga directa de pesos con PyTorch (`torch.load(..., weights_only=True)`) usando las clases de `creole/model.py` del repositorio de código.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Sistemas de puja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Creole | 80,5 M (28,1 M + 52,4 M) | Transformer causal + MLP de creencias + PIMC | 33 sistemas | Apache-2.0 | Pesos en Hugging Face, código y Docker en GitHub |
| Pidgin V4 | No disponible en la informacion | Red de puja y creencias propia | Un sistema propio (VieNNa) | No disponible en la informacion | Hugging Face (`hsperr/pidgin`) |
| Lia | No disponible | Bot de bridge | No disponible | No disponible | No disponible |
| Brill | No disponible | Bot de bridge | GIB / BBO | No disponible | No disponible |
| BEN | No disponible | Redes de puja y juego | GIB / BBO | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los intervalos de confianza de la evaluación incluyen cero y las muestras son pequeñas (100 a 400 tableros).
- Frente a estos bots, Pidgin V4 obtuvo puntuaciones más altas; Creole sacrifica fuerza máxima en un solo sistema a cambio de amplitud (33 sistemas).
- Es más débil que Lia, Brill y BEN en problemas de juego de declarante.
- No realiza búsqueda durante la subasta y las pujas no llevan explicaciones (`explanation` vacío).
- Nueve sistemas de investigación del registro (`brl_fsp`, `D75`, `E46`, etc.) funcionan pero no están ajustados.
- El grado de fidelidad de un sistema con cartas EPBot al sistema real depende de cuán fielmente lo puje EPBot.
- No se publican los datos de entrenamiento ni los entrenadores; reconstruir Creole exige regenerar decenas de millones de subastas y repetir las fases descritas.
- Los pesos se entrenaron sobre salidas de otros programas; no se incluye código ni datos de esos programas.
- Licencia Apache-2.0 con copyright de Henning Sperr; permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/hsperr/creole
- Pidgin (modelo predecesor): https://huggingface.co/hsperr/pidgin
- Repositorio de código: https://github.com/hsperr/creole
- Documento de entrenamiento: https://github.com/hsperr/creole/blob/main/TRAINING.md
- Imagen Docker: `ghcr.io/hsperr/creole`
- API Seat Robot de Brill: https://brill.aalborgdata.dk/seat-api.html
- Dataset Pgx DDS: https://huggingface.co/datasets/sotetsuk/dds_dataset
