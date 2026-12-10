# colome84/guess-the-elo-models

## Resumen

Guess the Elo es una coleccion de modelos empaquetados como pickles de Python que predicen el rating de ajedrez de ambos jugadores en una partida de blitz o rapid de Lichess. Para cada jugador, el modelo estima la mediana de la puntuacion Elo junto con los cuantiles del 10 % y del 90 %, lo que permite ofrecer una prediccion con intervalo de incertidumbre en lugar de un unico valor puntual. Lo desarrolla el usuario colome84 como parte de la aplicacion "Guess the Elo", y su publicacion en Hugging Face responde a la necesidad de servir los artefactos entrenados del proyecto.

Tecnicamente no es un modelo de lenguaje ni un transformer generativo al uso, sino un ensemble de regresion tabular con tres componentes: un modelo de gradient boosting (LightGBM), una red recurrente GRU y un transformer con atencion ALiBi. Dos variantes estan disponibles: una que consume caracteristicas derivadas de Stockfish a 5.000 nodos y otra que prescinde del motor de ajedrez. El repositorio ocupa aproximadamente 0,1 GB y se distribuye como pickles de Python, no como safetensors ni GGUF.

Su relevancia es acotada pero concreta: demuestra un enfoque hibrido (boosting + secuencial + atencion) para estimar fuerza de juego a partir de trazas de partidas, un problema de regresion con incertidumbre que aparece en plataformas de ajedrez, sistemas antitrampas o analitica de jugadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: LightGBM + GRU + transformer con atencion ALiBi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: secuencia de movimientos y relojes de una partida) |
| Tipos de cuantizacion | no disponible (pickles de Python; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: entrada ajedrecistica) |
| Licencia | no disponible |
| Formato de pesos | pickles de Python (`.pkl`); requiere `src/` y versiones fijadas de LightGBM, scikit-learn y PyTorch |

## Arquitectura y entrenamiento

El ensemble combina tres miembros con pesos fijos: LightGBM con peso 0,2, una GRU con peso 0,3 y un transformer con atencion ALiBi con peso 0,5. La variante `ensemble_engine.pkl` consume movimientos, relojes y evaluaciones de Stockfish a 5.000 nodos; la variante `ensemble_no_engine.pkl` elimina las entradas del motor y se queda con movimientos y relojes. La salida es una regresion por jugador que produce la mediana y los cuantiles del 10 % y del 90 % del rating, es decir, una prediccion distribucional.

Los datos proceden de la base de datos abierta de Lichess (CC0): partidas de septiembre y octubre de 2026 para entrenamiento y noviembre de 2026 para test, con particion por jugador y por control de tiempo. El rango de ratings cubierto es 600–2800. Los jugadores de test no aparecen en entrenamiento y el modelo nunca ve nombres, titulos ni ratings como entrada, lo que evita fugas de informacion directas. No se documentan en la informacion disponible el numero de tokens ni si hubo RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Prediccion del rating Elo mediano de ambos jugadores en partidas de blitz y rapid de Lichess.
- Estimacion de intervalos de incertidumbre mediante cuantiles del 10 % y del 90 %.
- Funcionamiento en dos modos: con caracteristicas de motor (Stockfish a 5.000 nodos) y sin ellas.
- Generalizacion a jugadores no vistos en entrenamiento (particion estricta por jugador).
- Rango de ratings soportado: 600–2800.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso; es un modelo de regresion tabular.

## Casos de uso

- Analitica de plataformas de ajedrez: estimar la fuerza de un jugador a partir de una partida concreta para enriquecer perfiles o estadisticas, usando la variante con motor cuando se dispone de evaluaciones de Stockfish.
- Deteccion de anomalias y apoyo antitrampas: comparar el rating predicho con el real y con el intervalo de confianza para senalar partidas con desviaciones significativas.
- Emparejamiento y recomendacion de rivales: usar la mediana predicha para sugerir oponentes de nivel similar en partidas rapidas o blitz.
- Investigacion sobre estimacion de fuerza de juego: el ensemble hibrido (boosting + GRU + ALiBi) sirve como linea base reproducible con particion por jugador.
- Educacion y entrenamiento: mostrar al jugador una estimacion de su nivel a partir de una partida y el margen de error esperado.
- Evaluacion sin motor: desplegar la variante `ensemble_no_engine.pkl` en entornos donde no se puede ejecutar Stockfish, aceptando un MAE mayor (219,3 frente a 194,5).

## Benchmarks y rendimiento

| Modelo | Entradas | Test MAE |
|---|---|---|
| `ensemble_engine.pkl` | movimientos, relojes, Stockfish 19 a 5.000 nodos | 194,5 |
| `ensemble_no_engine.pkl` | movimientos, relojes | 219,3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un ensemble de LightGBM, GRU y transformer pequeno empaquetado en pickles, se espera inferencia en CPU, aunque no se documentan requisitos.
- GPU recomendadas: no disponible; no se especifican.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Despliegue: carga mediante Python con `src/` del proyecto y versiones fijadas de LightGBM, scikit-learn y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (regresion de rating en ajedrez a partir de trazas de partidas).

## Limitaciones y advertencias

- Solo cubre partidas de Lichess de blitz y rapid con ratings entre 600 y 2800; fuera de ese rango la fiabilidad no esta garantizada.
- Entrenado con partidas de septiembre y octubre de 2026 y evaluado en noviembre de 2026; puede degradarse con cambios en la poblacion de jugadores o en el formato de la plataforma.
- Los pickles de Python son un riesgo de seguridad: solo deben cargarse si se confia en el origen, tal como advierte la propia model card.
- Requiere el codigo del proyecto (`src/`) y versiones fijadas de las dependencias; la reproducibilidad depende de ese entorno.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No se documentan sesgos especificos, pero al entrenar solo con Lichess puede no generalizar a otras plataformas o a ajedrez presencial.
- Riesgo de alucinacion no aplica; el riesgo relevante es el error de prediccion, con MAE de 194,5 y 219,3 segun la variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colome84/guess-the-elo-models
- Base de datos abierta de Lichess (CC0), citada como fuente de datos: https://database.lichess.org/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
