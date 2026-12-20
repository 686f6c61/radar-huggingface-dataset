# AlienHu/nav2-turn7-no-history-20261219-6a16a2f

## Resumen

`AlienHu/nav2-turn7-no-history-20261219-6a16a2f` es un adaptador LoRA para navegacion visual-lenguaje (visual-language navigation, VLN) construido sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario AlienHu como una ablacion experimental concreta: el modelo recibe unicamente la observacion RGB actual (640x480, campo de vision horizontal de 90 grados) y una instruccion en ingles, sin historial de acciones, sin longitud de historial, sin marcas temporales, sin imagenes previas ni memoria visual. El ejecutor del simulador mantiene, eso si, una guarda externa contra tres giros puros consecutivos, de modo que el controlador completo no es estrictamente sin estado.

El interes de esta publicacion es metodologico: aislar cuanto de la capacidad de navegacion depende del historial frente a la observacion inmediata, usando un backbone de 4B parametros con LoRA de rango 8 (alpha 16) sobre 40 proyecciones de atencion/MLP del modulo de lenguaje, mas una proyeccion de entrada y un decodificador de dos capas con 26 consultas de movimiento, una consulta de ruta de siete clases y una consulta de STOP. El total entrenable es de 170.241.033 parametros. El autor no reclama resultados de evaluacion en bucle cerrado (SR/SPL): la publicacion entrega pesos y registros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (40 objetivos LoRA, rango 8, alpha 16) + proyeccion de entrada + decodificador de 2 capas con 26 consultas de movimiento, 1 consulta de ruta (7 clases) y 1 consulta STOP |
| Parametros totales | No disponible (base Qwen3.5-4B + 170.241.033 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la tarea no usa historial; entrada = imagen RGB actual + instruccion) |
| Tipos de cuantizacion | No disponible (los snapshots se distribuyen en `.pt` con pesos de inferencia en precision de entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible (los terminos originales de Matterport3D y del dataset siguen aplicando) |
| Formato de pesos | `.pt` (snapshots de inferencia con claves `model`, `update`, `config` y `seen`); no se incluyen pesos base ni optimizador |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3.5-4B` (revision base `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) especializado en navegacion visual-lenguaje. Sobre el backbone congelado se entrenan 40 objetivos LoRA (rango 8, alpha 16), una proyeccion de entrada para la observacion visual y un decodificador ligero de dos capas que produce 26 consultas de movimiento (acciones primitivas con terminal F, de una a cuatro primitivas por accion), una consulta de ruta de siete clases y una consulta de STOP. El STOP se supervisa en el ultimo fotograma y se dispara con `sigmoid(logit) >= 0.5` antes de decodificar movimiento o giro; el autor advierte explicitamente que ese umbral no esta calibrado sobre datos de validacion retenidos.

El entrenamiento consistio en una pasada barajada sobre 725.466 ejemplos reales en 2.268 actualizaciones de optimizador con batch global 320 (cuatro GPU RTX 5880 Ada, 80 ejemplos por GPU, acumulacion 1). El ultimo batch fisico contiene 26 ejemplos reales y 294 filas de relleno enmascaradas que no contribuyen a las perdidas. La composicion del dataset es 632.374 ejemplos de movimiento, 62.340 de giro puro y 30.752 de STOP; 608.710 ejemplos tienen supervision activa de movimiento de punto caliente unico. Los giros puros son izquierda/derecha de 60, 75 o 90 grados (cuatro a seis rotaciones de 15 grados). Se incluyen los trece snapshots nativos (actualizacion 1, cada 200 actualizaciones y la 2.268), seleccionados por `latest.json` -> `update-2268.pt`; ningun checkpoint se elige por metrica de validacion.

## Capacidades

- Navegacion visual-lenguaje a partir de una unica observacion RGB de 640x480 con FOV horizontal de 90 grados y una instruccion en ingles.
- Prediccion de acciones de movimiento compuestas por una a cuatro primitivas terminadas en F.
- Prediccion de giros puros discretos (izquierda/derecha, 60/75/90 grados).
- Deteccion de fin de episodio mediante una consulta STOP con umbral sigmoide 0,5.
- Clasificacion de ruta en siete clases mediante una consulta dedicada.
- Operacion sin historial de acciones, sin memoria visual y sin marcas temporales: cada decision depende solo del fotograma actual y la instruccion.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido: es un cabezal de politica para simulacion, no un asistente conversacional.

## Casos de uso

- Investigacion en ablaciones de memoria en VLN: el modelo sirve como condicion de control "sin historial" para medir la contribucion del historial de acciones y de la memoria visual en tareas de navegacion (por ejemplo, comparando SR/SPL con y sin historial sobre Matterport3D).
- Politica de navegacion en simulador con ejecutor externo: se integra como controlador de bajo nivel que emite primitivas de movimiento y giro, dejando la guarda anti-bucle de tres giros consecutivos en el ejecutor del simulador.
- Estudio de sensibilidad a la observacion inmediata: al depender solo del fotograma actual, permite analizar que decisiones de navegacion son resolubles de forma reactiva y cuales requieren memoria.
- Generacion de trayectorias sinteticas para aumento de datos: las salidas de movimiento y giro sobre escenas Matterport3D pueden usarse para etiquetar rollouts adicionales en pipelines de entrenamiento.
- Analisis de calibracion del umbral STOP: el umbral 0,5 no calibrado es un objeto de estudio directo para experimentos de deteccion de fin de episodio en navegacion.
- Reproduccion de experimentos: los snapshots incluyen `update`, `config` y el contador `seen`, y el autor publica hashes SHA256 del plan de entrenamiento y de las superposiciones de datos, lo que facilita la replicacion exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion en bucle cerrado se deja a los receptores y que no se reclama ningun resultado de SR/SPL. Las metricas nativas de `COMPLETE.json` (recall de giro y precision de retorno a movimiento) son metricas de conjunto de entrenamiento, no resultados de navegacion en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 8,9 GB e incluye trece snapshots `.pt`; el backbone Qwen3.5-4B en precision de entrenamiento ronda los 8-9 GB de pesos, mas el adaptador y el decodificador (170 M parametros entrenables).
- GPU recomendadas: el entrenamiento se realizo en cuatro RTX 5880 Ada (80 ejemplos por GPU, batch global 320). Para inferencia basta una GPU con al menos ~10-12 GB de VRAM en precision nativa; con cuantizacion del backbone (no distribuida en este repo) cabria en consumer de 8 GB, aunque habria que reconstruir el adaptador.
- Cabe en consumer GPU: si, en tarjetas de 12 GB o superiores en precision nativa; en 8 GB solo con cuantizacion del backbone, no incluida.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). Los snapshots son `.pt` con `model`, `update`, `config` y `seen`, y el autor remite al codigo fuente emparejado en GitHub para la carga y ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de navegacion visual-lenguaje ni resultados de evaluacion que permitan comparar rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Sin evaluacion en bucle cerrado: no hay SR/SPL ni metricas de navegacion reales; las cifras de `COMPLETE.json` son de entrenamiento.
- Umbral STOP sin calibrar: el autor advierte que `sigmoid(logit) >= 0.5` no esta calibrado sobre datos retenidos.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para instrucciones en ingles.
- Sin historial: no puede resolver tareas que requieran memoria visual, conteo de pasos o desambiguacion dependiente de acciones previas; la guarda anti-bucle vive en el simulador, no en el modelo.
- Licencia no disponible: no se declara licencia para el adaptador; los terminos de acceso de Matterport3D y del dataset original siguen aplicando.
- Pesos base no incluidos: el repo no empaqueta pesos de Qwen3.5-4B, mallas de escena ni imagenes de entrenamiento; hay que obtenerlos por separado respetando sus licencias.
- Riesgo de sobreajuste al dataset: una sola pasada sobre 725.466 ejemplos con 2.268 actualizaciones y seleccion por ultimo checkpoint, sin metrica de validacion que elija el mejor.
- Publicacion de investigacion: 0 descargas y 0 likes en el momento de la consulta; no hay senales de uso en produccion ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-turn7-no-history-20261219-6a16a2f
- Codigo fuente emparejado: https://github.com/WaltzZ105/nav2-turn7-no-history/tree/6a16a2f6de3cb8ff480d93b96b7383dfeb01e090
- Dataset: https://huggingface.co/datasets/WaltzZ105/nav2-turn7-no-history/tree/27221c859d9232c81aae3ad4136c1129076c1be5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
