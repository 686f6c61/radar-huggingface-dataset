# JasonLeon/Ludork-MapML

## Resumen
Ludork-MapML es un conjunto de cuatro checkpoints de PyTorch desarrollados por JasonLeon (repositorio `JasonLeon/Ludork-MapML` en Hugging Face) para la generación procedural de mapas de tipo tilemap, específicamente layouts de plantas para juegos tipo Magic Tower. Cada checkpoint condiciona la red con siete condiciones de layout y está especializado en una rejilla concreta (11×11 o 13×13) y en un tipo de anclaje (escaleras en los modelos "regular", portales en los bordes en los modelos "bigmap").

El problema que aborda es la generación automática de plantas jugables con reglas estructurales (conectividad, colocación de objetos, distribución de espacio) en un pipeline de desarrollo de juegos. El autor ha dejado únicamente los pesos y los metadatos de red; el código MapML necesario para instanciar el modelo, los manifiestos de partición y los datos de entrenamiento no forman parte de la publicación, lo que limita su reutilización directa.

La relevancia ahora es limitada: el repositorio tiene 0 descargas y 0 likes, tamaño de 0,0 GB y no declara licencia ni idiomas. Se trata más de una publicación técnica de artefactos que de un modelo listo para producción. Las cifras de entrenamiento y validación publicadas (3.364 rejillas de entrenamiento en `regular_11`, 122 en `bigmap_11`, etc.) permiten situar su alcance, pero no hay benchmarks de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal PyTorch personalizada (MapML MapModel); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de generación de rejillas, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoints en precisión nativa de PyTorch) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (`.pt` / state dictionary) |
| Entradas | Siete condiciones de layout |
| Rejillas soportadas | 11×11 y 13×13 (grupos regular y bigmap) |
| Entorno probado | Python 3.12 y PyTorch 2.11 en macOS CPU y Windows CUDA |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de `MapModel`; solo indica que se instancia a partir de la configuración `state["network"]` y que cada checkpoint incluye diccionario de estado, ajustes de red, estadísticas de estilo, tipo de mapa, semilla de entrenamiento y métricas de selección. Se trata, por tanto, de un modelo condicionado por siete variables de layout que predice rejillas de 11×11 o 13×13 celdas.

El pipeline de entrenamiento filtró proyectos de RPG Maker XP, RPG Maker VX y H5, descartando plantas sin objetos recogibles confirmados y penalizando el hacinamiento y el espacio vacío. Las estadísticas de layout se extrajeron de 113 plantas elegibles del proyecto 雷霆缉毒 (nombre romanizado no disponible). Las particiones de validación provienen de proyectos H5. Los volúmenes publicados son: `regular_11` con 3.364 rejillas de entrenamiento y 382 de validación (época seleccionada 90), `regular_13` con 2.964 y 432 (época 95), `bigmap_11` con 122 y 8 (época 140) y `bigmap_13` con 2.675 y 274 (época 40). No consta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación procedural de layouts de planta en rejilla de 11×11 y 13×13.
- Condicionamiento con siete condiciones de layout para guiar la generación.
- Dos modos de anclaje: escaleras (modelos `regular`) y portales en los bordes (modelos `bigmap`).
- Compatible con cadenas de puntuación y detección de duplicados del pipeline MapML completo, siempre que se disponga de los manifiestos e rejillas codificadas.
- Renderizado posterior mediante un proyecto H5 compatible con datos de referencia de enemigos y jugador.
- No hay capacidades de texto, visión, audio, tool calling, razonamiento multilingüe ni agentes.

## Casos de uso
- Generación de plantas de Magic Tower en prototipado: el modelo produce rejillas de 11×11 o 13×13 condicionadas por siete parámetros, lo que permite generar variantes rápidamente durante la fase de diseño.
- Validación de pipelines de generación procedural: los checkpoints sirven como referencia de distribución de layouts para comprobar si un generador alternativo produce mapas con estadísticas similares a los de 113 plantas reales.
- Generación de contenido para mods de RPG Maker XP y VX: los layouts predichos pueden exportarse a un proyecto compatible del motor siempre que se tenga el código de renderizado y los datos de referencia.
- Detección de patrones degenerados: el modelo `bigmap_11`, con solo 122 rejillas de entrenamiento, permite estudiar modos de fallo (corredores paralelos repetitivos) y compararlos con los modelos más entrenados.
- Investigación en generación procedural condicionada: los cuatro checkpoints permiten comparar el efecto del tamaño de rejilla y del número de ejemplos de entrenamiento sobre las métricas de selección publicadas.
- Generación de mapas para test de conectividad y colocación de objetos: el modelo puede integrarse en un script que compruebe rutas y posiciones de ítems antes de usar el layout en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta número de rejillas de entrenamiento y validación, época seleccionada y que las métricas de selección están dentro de cada checkpoint, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada: no disponible (no se indica el número de parámetros ni el tamaño en bytes de los checkpoints; el repositorio ocupa 0,0 GB).
- El autor declara haber probado los pesos en CPU (macOS) y en CUDA (Windows), por lo que la inferencia debería ejecutarse en hardware modesto si el modelo es pequeño, pero no se confirma.
- GPU recomendadas: no disponibles.
- No hay datos sobre si cabe en GPU de consumo; la prueba en macOS CPU sugiere, aunque no confirma, que no requiere acelerador.
- Opciones de despliegue: inferencia nativa en PyTorch (Python 3.12, PyTorch 2.11). No hay exportación a ONNX, GGUF, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay información en la model card ni en la ficha de Hugging Face sobre modelos comparables de generación procedural de tilemaps (por ejemplo, Wave Function Collapse u otros generadores condicionados). Los datos disponibles no permiten una comparación rigurosa en parámetros, contexto, rendimiento o licencia.

| Aspecto | Ludork-MapML | Alternativas comparables |
|---|---|---|
| Parámetros | No disponible | No disponible |
| Tipo de salida | Rejillas 11×11 y 13×13 | No disponible |
| Condicionamiento | Siete condiciones de layout | No disponible |
| Licencia | No disponible | No disponible |
| Datos de entrenamiento | 2.964–3.364 rejillas (regular) y 122–2.675 (bigmap) | No disponible |

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial; debe consultarse al autor antes de cualquier explotación.
- Ausencia de código: la instanciación requiere el código MapML coincidente con `MapModel(**state["network"])`; sin él los pesos no son directamente utilizables.
- Faltan manifiestos, rejillas codificadas y corpus de entrenamiento; la generación completa con puntuación y detección de duplicados no puede replicarse solo con este repositorio.
- El renderizado necesita un proyecto H5 compatible y datos de referencia de enemigos y jugador que no se incluyen.
- El modelo `bigmap_11` tiene una base de muestra muy pequeña (122 rejillas de entrenamiento y 8 de validación), lo que favorece corredores paralelos repetitivos y layouts degenerados.
- No se simula combate acumulativo ni se garantiza que una planta sea completable; la conectividad, la colocación de ítems y la jugabilidad deben verificarse manualmente.
- La validación proviene exclusivamente de proyectos H5, con posible sesgo de dominio frente a mapas de otros motores.
- Riesgo de alucinación estructural: el modelo puede generar celdas sin sentido lógico (habitaciones cerradas, objetos inalcanzables) que requieren comprobación posterior.
- No hay información sobre sesgos ni sobre idiomas; el modelo no genera ni procesa texto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/JasonLeon/Ludork-MapML
- Checkpoints citados en la model card: `Runs/regular_11/best.pt`, `Runs/regular_13/best.pt`, `Runs/bigmap_11/best.pt`, `Runs/bigmap_13/best.pt`
- Checksums: `SHA256SUMS` (dentro del repositorio)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
