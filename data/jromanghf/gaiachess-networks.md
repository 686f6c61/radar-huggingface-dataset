# jromanghf/gaiachess-networks

## Resumen

GaiaChess NNUE networks es el repositorio de redes neuronales de evaluación (NNUE) del motor de ajedrez UCI GaiaChess, desarrollado por jromanghf. A diferencia de un modelo de lenguaje, se trata de un conjunto de ficheros de pesos diseñados para ser cargados por el motor GaiaChess con el fin de evaluar posiciones de ajedrez de forma rápida y precisa durante la búsqueda. El repositorio agrupa cuatro generaciones de arquitectura incompatibles entre sí (T1, T2b, T7 y T9) y constituye un caso interesante de gestión de versiones de pesos en un proyecto de IA de dominio específico.

Las redes combinan un feature transformer de entrada dispersa con una red densa posterior, siguen el paradigma NNUE (evaluación eficiente con actualizaciones incrementales) y están entrenadas con datos generados por el propio motor. La generación más reciente, GaiaNet T9, tiene 67.584 entradas, una pila de salida de 192 buckets y tres salidas (evaluación más dos valores auxiliares sobre el sesgo de búsqueda superficial), con un tamaño de 142 MB por fichero.

La relevancia práctica radica en su política de publicación append-only y en la incorporación de un pie de integridad de 16 bytes (hash de arquitectura y hash de contenido) que impide cargar redes de una generación en un motor construido para otra. El repositorio pesa 1,3 GB y se distribuye bajo licencia GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (feature transformer disperso + red densa); cuatro generaciones incompatibles: T1, T2b, T7 y T9 |
| Parametros totales | No disponible (el autor publica tamaño de fichero por red, no recuento de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; es una función de evaluación estática de posiciones de ajedrez |
| Tipos de cuantizacion | Redes ya cuantizadas para inferencia entera: T2b con filas i16 (PST) e i8 (auxiliares); T7 y T9 con filas i8 y inferencia entera extremo a extremo |
| Idiomas soportados | No disponible (dominio ajedrez, sin procesamiento de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | Ficheros binarios propios con extensión `.bin` y pie de integridad de 16 bytes (hash de arquitectura + hash de contenido) |

Tamaños por fichero indicados por el autor: T2b, 87 MB; T7, 113 MB; T9, 142 MB. Tamaño total del repositorio: 1,3 GB.

## Arquitectura y entrenamiento

GaiaNet T1 usa 12 buckets de rey × 768 entradas PST más características filtradas de amenazas (unos 41.000 inputs), con capas 640 → CReLU + pairwise → 16 → 32 → 1 y 8 buckets de salida. GaiaNet T2b (releases 4.3.0 a 4.4.2) toma 12 buckets de rey × 768 entradas PST en filas i16 más 64.368 características auxiliares en filas i8 (4.560 pares de peones y 59.808 características filtradas de interacción entre piezas), acumuladas en una capa de 1024 neuronas, seguidas de SCReLU emparejada → 16 → 32 → 1, con 8 buckets de salida basados en material y una cabeza PSQT.

GaiaNet T7 (releases 4.4.3 a 4.5.1) indexa las entradas pieza-casilla por la casilla del rey (plegada a las columnas a–d, 32 casillas) y por si el oponente conserva dama, con 45.056 entradas y ambos reyes compartiendo un único plano. Sumadas a las 64.368 características auxiliares de T2b, todas las filas del feature transformer son i8 y se acumulan en una capa de 1024 neuronas por perspectiva; después, producto pairwise → 1024 dispersa → 32 → [x², x] → 64 → capa con compuertas (32 compuertas × 32 valores, h = relu(g)² · v) → 96 → 1, más una conexión skip desde la primera capa, con 32 pilas de salida seleccionadas por número de piezas y damas. Sin cabeza PSQT. Inferencia entera extremo a extremo.

GaiaNet T9 (releases 4.5.2 y posteriores) amplía entradas y salidas de T7: las entradas pieza-casilla se indexan por la casilla del rey y por uno de tres estados de material pesado de la perspectiva (el oponente tiene dama; no la tiene pero queda torre o dama en el tablero; ninguno de los dos casos), lo que da 67.584 entradas. La pila de salida es una de 192, elegida por número de piezas, damas, configuración de peones (peones en ambas alas, en una, ninguno) y si un bando tiene dos oficiales o más. La última capa produce tres salidas en lugar de una: la evaluación y dos valores auxiliares que estiman cuánto tiende a quedarse la búsqueda superficial por debajo y por encima de esa evaluación.

El entrenamiento se realizó con Bullet (para T1) y con entrenadores propios construidos sobre Bullet (T2b, T7, T9). Los datos de entrenamiento proceden en parte del propio motor: por ejemplo, `gaianet-t1-1000.bin` generó parte de los datos usados por sus sucesores. Se usaron objetivos WDL con distintos pesos (0,4; 0,3; 0,1 según la red), fine-tunes con decaimiento coseno de learning rate (por ejemplo, 60 superbatches a lr 1e-4), filtros estrictos de posiciones (90 % de omisión aleatoria de posiciones y posiciones desde la jugada 18 en e044) y, en T7, weight decay sobre el feature transformer. Las redes T7 y posteriores incluyen reordenación de neuronas del feature transformer para que los ceros caigan en los mismos grupos de 4 bytes, de modo que la capa dispersa lea aproximadamente un 24 % menos de grupos y el motor gane un 1,3 % de velocidad en Zen 5 y un 2 % en ARM.

## Capacidades

- Evaluación estática de posiciones de ajedrez para búsqueda alfa-beta dentro de un motor UCI.
- Inferencia entera incremental (actualizaciones NNUE) optimizada para CPU, sin necesidad de GPU.
- Selección de red por arquitectura mediante pie de integridad: el motor rechaza explícitamente una red de una generación distinta.
- Reordenación de pesos para acelerar la primera capa dispersa (red `gaianet-t2b-t6-ftperm.bin`, evaluaciones idénticas a t6).
- Tres salidas en T9: evaluación más dos valores auxiliares sobre el sesgo de búsqueda superficial.
- No dispone de generación de texto, tool calling, capacidades multilingües, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Integración en el motor GaiaChess para juego en motor UCI: se descarga el fichero `.bin` correspondiente a la versión del motor (por ejemplo `gaianet-t9.bin` para 4.5.2) y se carga al iniciar; el pie de integridad evita mezclar generaciones.
- Análisis de partidas y estudio de posiciones: la evaluación NNUE proporciona puntuaciones estables para informes de análisis, con la ventaja de que las redes están cuantizadas para CPU y funcionan sin acelerador.
- Torneos y pruebas de fuerza en CPU: al ser inferencia entera y con primera capa dispersa optimizada, la red T2b con permutación de neuronas reduce lecturas de memoria un 24 % y mejora la velocidad del motor, lo que afecta directamente al número de nodos por segundo en competición.
- Reproducibilidad y auditoría de versiones: la política append-only y el mapeo fichero–versión de motor documentado en la model card permiten reconstruir qué red usaba cada release (por ejemplo, 4.3.2–4.3.3 con `gaianet-t2b-e044.bin`).
- Aprendizaje y experimentación con entrenamiento de NNUE: el repositorio documenta recetas (superbatches, WDL, filtros, weight decay) y ofrece la cadena Bullet más entrenadores propios como referencia para reproducir el pipeline.
- Generación de datos de entrenamiento con auto-búsqueda: el caso documentado de `gaianet-t1-1000.bin` muestra cómo una red sirve para producir datos que entrenan a sus sucesoras; trasladable a un flujo propio de mejora iterativa.
- Investigación sobre optimización de kernels dispersos en CPU: los tres buckets de material de T9 y la reordenación en grupos de 4 bytes son un ejemplo concreto de co-diseño pesos–hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo aporta mediciones de rendimiento relativo del motor: aproximadamente un 1,3 % más de velocidad en Zen 5 y un 2 % en ARM con la red `gaianet-t2b-t6-ftperm.bin` frente a `gaianet-t2b-t6.bin`, gracias a leer un 24 % menos de grupos en la primera capa dispersa.

## Requisitos de hardware

- VRAM estimada: no aplica; inferencia en CPU. Requisito de memoria RAM condicionado por el tamaño de la red cargada: 87 MB (T2b), 113 MB (T7) o 142 MB (T9), más el consumo del propio motor.
- GPU recomendadas: no disponibles; no se menciona soporte GPU. Con el objetivo de IK de velocidade 1,3–2 %.你列一下GPU. no disponible.
- Cabe en consumer GPU: no disponible (la inferencia es de CPU; no se documenta ruta GPU).
- Opciones de despliegue: motor GaiaChess (repositorio https://github.com/jromang/gaiachess) con carga del fichero `.bin`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma absoluta; solo los porcentajes relativos de velocidad del motor citados arriba. El caso `gaianet-t2b-t6-ftperm.bin` reduce la lectura de grupos de la primera capa dispersa un 24 %.
- Comando auxiliar relevante: `gaiachess ftperm` para permutar neuronas del feature transformer.

## Comparativa con modelos similares

El repositorio no menciona otros proyectos de redes NNUE en la información disponible, por lo que no se dispone de datos comparativos verificados. Se resume a continuación el estado interno de las cuatro generaciones del propio proyecto:

| Generacion | Entradas | Capas destacadas | Buckets de salida | Salidas | Tamano por fichero | Releases |
|---|---|---|---|---|---|---|
| GaiaNet T1 | ~41.000 | 640 → CReLU + pairwise → 16 → 32 → 1 | 8 | 1 | no disponible | 4.2.0 – 4.2.5 |
| GaiaNet T2b | 12 × 768 PST + 64.368 auxiliares | 1024 → SCReLU emparejada → 16 → 32 → 1 | 8 (material) | 1 + PSQT | 87 MB | 4.3.0 – 4.4.2 |
| GaiaNet T7 | 45.056 + 64.368 auxiliares | 1024 → pairwise → 1024 dispersa → 32 → 64 → compuertas 32×32 → 96 → 1 | 32 (piezas y damas) | 1 | 113 MB | 4.4.3 – 4.5.1 |
| GaiaNet T9 | 67.584 + auxiliares | igual que T7 | 192 (piezas, damas, peones, oficiales) | 3 | 142 MB | 4.5.2+ |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- Incompatibilidad estricta entre generaciones: T1, T2b, T7 y T9 no cargan en el mismo motor; un fichero de una generación es rechazado por un motor construido para otra, y las releases hasta 4.5.1 rechazan `gaianet-t9.bin`.
- Confusión de nombres en la serie T1: `gaianet-t3b-1000.bin` (T1) y `gaianet-t2b-t3b.bin` (T2b) son redes no relacionadas; los prefijos antiguos usaban la segunda parte para identificar la generación de datos, no la arquitectura.
- Licencia GPL-3.0: cualquier distribución o producto derivado que incorpore estas redes queda sujeto a obligaciones de copyleft; conviene revisar la compatibilidad antes de integrar en software propietario.
- Dominio exclusivamente ajedrez: no es utilizable para tareas de lenguaje, visión ni razonamiento general.
- Sesgos y alucinación: no aplican en el sentido habitual de un modelo de lenguaje; el comportamiento depende de los datos generados por el propio motor y de los filtros de entrenamiento, que introducen sesgo hacia los estilos de posición presentes en esos datos.
- Política append-only: los ficheros publicados no se modifican nunca; un error en una red solo puede corregirse publicando un fichero nuevo con otro nombre.
- Uso en producción: fijar el nombre exacto de fichero en cada release del motor; no asumir que un `.bin` reciente es compatible con un binario antiguo.
- No se documentan requisitos de entorno, versión de compilador ni instrucciones de instalación en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jromanghf/gaiachess-networks
- Motor GaiaChess (GitHub): https://github.com/jromang/gaiachess
- Bullet, framework de entrenamiento usado por el autor: https://github.com/jw1912/bullet
