# AdityaKhowal/PolyTopia-inkling-mini-2-v3

## Resumen

PolyTopia-inkling-mini-2-v3 es un agente jugador de PolyTopia derivado de Inkling 2 Mini Base (thinkingmachines/Inkling-2-Mini-Base) mediante un parche parcial de pesos recurrentes. Lo publica el usuario AdityaKhowal en Hugging Face y combina un evaluador congelado de movimientos legales con una actualizacion en vivo del tablero. El repositorio contiene un fichero safetensors de 9,1 MiB con los pesos de reemplazo de la rama activa, junto con calificaciones de movimientos congeladas, mapeo de caracteristicas, contextos y etiquetas.

El modelo resuelve la seleccion de movimientos legales en PolyTopia frente al bot Crazy y se evaluo en dos paneles: uno de 144 inicios sobre seis terrenos y otro archivado de 123 inicios comparado con GPT-6.3 Astra medium. Es relevante porque demuestra un enfoque de actualizacion recurrente parcial sobre un modelo base congelado, entrenado en un Apple M1, en lugar de reentrenar la red completa.

El proyecto se distribuye como codigo de inferencia local para Apple Silicon (libreria MLX) y no es compatible con el auto-loader estandar de Transformers: requiere el modelo base original, dependencias fijadas en requirements.txt y un proceso de inferencia monohilo dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Inkling 2 Mini Base con parche recurrente parcial (capas recurrentes 16 y 17, indexacion cero) |
| Parametros totales | No disponible (solo se indica que el fichero safetensors de pesos de reemplazo ocupa 9,1 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (rama activa) mas ficheros auxiliares de evaluador congelado, mapeo de caracteristicas, contextos y etiquetas |
| Libreria | mlx |
| Modelo base | thinkingmachines/Inkling-2-Mini-Base (revision b733a3f3232b24bf3f8015d80ca16705d972d40a) |
| Tarea | reinforcement-learning / game-playing |

## Arquitectura y entrenamiento

El jugador parte de Inkling 2 Mini Base congelado y aplica un parche parcial de pesos recurrentes: dos capas recurrentes propias de Inkling (16 y 17, indexacion cero) procesan tres tokens de resumen del tablero dos veces. Las consultas de mensaje aprendidas y las matrices de compuerta ajustan el flujo de informacion entre pasadas. El resto de la red permanece congelada. El agente recibe el preset de terreno publico y el modo de juego al inicio, y cada dos turnos actualiza prioridades estrategicas a partir de casillas exploradas, recursos, tecnologia, ciudades y tropas. Cada eleccion se restringe a los movimientos legales actuales. Un vocabulario en cache suministra representaciones de la red original. No se ejecuta el modelo completo en cada movimiento ni se genera una cadena de pensamiento escrita.

El entrenamiento combino comparaciones de movimientos desde posiciones identicas a partir de partidas guardadas (2.029 posiciones y 2.026 comparaciones utiles, con 384 comparaciones reservadas por semilla) y 48 partidas de exploracion locales con gradiente de politica usando victorias terminales relativas a una linea base guardada. Las semillas de evaluacion reportadas se excluyeron del entrenamiento. Los resultados miden el efecto combinado de los cambios del jugador y no aislar el efecto del bucle recurrente. El entrenamiento se realizo en un Apple M1.

## Capacidades

- Seleccion de movimientos legales en PolyTopia sobre observaciones filtradas por niebla, con IDs de propietario relativos al jugador.
- Actualizacion estrategica cada dos turnos a partir de casillas exploradas, recursos, tecnologia, ciudades y tropas.
- Soporte de los modos Perfection (1), Domination (2) y Might (4), y de los presets de terreno 1-6, con tamanos de mapa 11, 14, 16 y 18 documentados en la evaluacion.
- Razonamiento multi-paso limitado al bucle recurrente de dos pasadas sobre tokens de resumen del tablero.
- No dispone de tool calling, function calling, generacion de texto general, vision, audio ni capacidades multilingues documentadas.
- No genera cadena de pensamiento escrita.

## Casos de uso

- Agente de juego local en Apple Silicon: el jugador se ejecuta en un proceso monohilo con MLX sobre macOS, cargando el modelo base original y los ficheros del repositorio, y devuelve el indice del movimiento legal elegido.
- Evaluacion de politicas sobre estados de partida: el evaluador congelado de movimientos legales permite comparar decisiones en posiciones identicas, util para analisis de sensibilidad por terreno y modo.
- Investigacion en actualizaciones recurrentes parciales: el parche de las capas 16 y 17 sirve como caso de estudio de ajuste de bajo coste sobre un modelo base congelado.
- Integracion en un host de simulacion compatible: el host debe suministrar arrays enteros en el orden de esquema de player/schema.py (tiles de forma alto x ancho x 32, 20 globales, 64 banderas de tecnologia y N x 4 comandos legales) y consumir el indice devuelto.
- Verificacion de reproducibilidad: el script check.py valida hashes de ficheros y puntuaciones, y el jugador empaquetado reprodujo recuentos de turnos, acciones y resultados de tres comprobaciones de repeticion locales, una por modo.
- Comparacion informal con bots de referencia: el panel archivado de 123 inicios permite contrastar el rendimiento frente a GPT-6.3 Astra medium en Perfection, Domination y Might.

## Benchmarks y rendimiento

Resultados frente al bot Crazy (mismos inicios dentro de cada fila):

| Panel | Inkling 2 Mini Base | v1 | v3 | GPT-6.3 Astra medium |
|---|---:|---:|---:|---:|
| Seis terrenos, 144 inicios | 0 | 73 | 80 | No disponible |
| Comparacion archivada, 123 inicios | 0 | 71 | 73 | 70 |

Desglose por terreno en el panel de seis terrenos (victorias sobre 24):

| Terreno | v1 | v3 |
|---|---:|---:|
| Dryland | 9 | 6 |
| Lakes | 14 | 21 |
| Continents | 19 | 17 |
| Archipelago | 13 | 16 |
| Water World | 2 | 6 |
| Pangea | 16 | 14 |

Fuera de Lakes, ambos ganaron 59/120. Fuera de la combinacion original de Lakes y Perfection, v3 gano 74/136 frente a 68/136. La diferencia global v3 menos v1 fue de +4,9 puntos porcentuales con intervalo bootstrap pareado por mapa del 95 % de -5,6 a +15,3. El autor indica que estos resultados no establecen superioridad amplia ni transferencia a reglas no familiares.

Panel archivado (123 inicios completados no Water World, cada jugador frente al bot por separado):

| Modo | v3 | Astra |
|---|---:|---:|
| Perfection | 24/33 | 7/33 |
| Domination | 21/43 | 26/43 |
| Might | 28/47 | 37/47 |

La diferencia agregada de +2,4 puntos tiene intervalo del 95 % de -10,1 a +15,1. Una partida de v3 alcanzo el limite de turnos y cuenta como no victoria. El autor califica esta comparacion como informal y no como evidencia de superioridad estadistica.

## Requisitos de hardware

- Entrenamiento realizado en un Apple M1; no se documenta el hardware de inferencia minimo.
- El fichero de pesos de reemplazo ocupa 9,1 MiB, pero la inferencia requiere ademas el modelo base Inkling 2 Mini Base completo; no se publica su huella de memoria.
- No se documentan GPU NVIDIA recomendadas (A100, H100, RTX 4090) ni compatibilidad con CUDA.
- El runtime esta probado en macOS con Python 3.12 y las versiones de requirements.txt, usando MLX; no se documenta soporte en GPU de consumo fuera de Apple Silicon.
- Despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible; se ejecuta mediante el codigo del repositorio (player.py, check.py) en un proceso monohilo dedicado porque el runtime sustituye temporalmente la funcion de mascara de atencion de Inkling al evaluar la rama activa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (panel 144 inicios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyTopia-inkling-mini-2-v3 | No disponible (parche de 9,1 MiB sobre base) | No disponible | 80 victorias | No disponible | Hugging Face, MLX |
| PolyTopia-inkling-mini-2-v1 | No disponible | No disponible | 73 victorias | No disponible | Hugging Face |
| PolyTopia-inkling-mini-2-v2 | No disponible | No disponible | No disponible (el autor indica que no es necesario descargarlo) | No disponible | Hugging Face |
| Inkling 2 Mini Base (sin ajuste) | No disponible | No disponible | 0 victorias en la interfaz de evaluacion | No disponible | Hugging Face (thinkingmachines) |
| GPT-6.3 Astra medium | No disponible | No disponible | No disponible en el panel de 144; 70 en el panel archivado | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el rendimiento depende del terreno (Water World es el peor caso, con 6/24 victorias en v3) y del modo.
- Riesgo de alucinacion: no aplica a generacion de texto, pero el agente puede elegir movimientos suboptimos; las evaluaciones no establecen transferencia a reglas no familiares.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto ni soporte de idiomas; el agente no genera texto.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial permitido sin consultar al autor y al modelo base.
- El auto-loader estandar de Transformers no puede ejecutar este jugador personalizado; es necesario el codigo del repositorio.
- Requiere el modelo base en la revision b733a3f3232b24bf3f8015d80ca16705d972d40a y un host que suministre observaciones filtradas por niebla en el esquema exacto (indices de casilla en orden row-major y -1 para coordenadas ausentes).
- El runtime sustituye temporalmente la funcion de mascara de atencion de Inkling, por lo que debe usarse un proceso de inferencia monohilo dedicado.
- Los resultados comparativos con v1 y Astra tienen intervalos de confianza que incluyen el cero; el panel archivado ya se habia examinado antes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y el repositorio figura con tamano 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o que la metadata no esta actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Version anterior v1: https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia
- Version anterior v2: https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v2
- Resultados por inicio: results.csv (en el repositorio del modelo)
- Script de verificacion: check.py (en el repositorio del modelo)
- Esquema del host: player/schema.py (en el repositorio del modelo)
