# alinalabaz/microduck-tug-rating-v85

## Resumen

`alinalabaz/microduck-tug-rating-v85` es una política de control para robótica simulación, no un modelo de lenguaje: un fichero ONNX de 61 observaciones de entrada y 14 acciones de salida, entrenado para la competición de Tug of War de la Microduck Arena de Pollen Robotics. Lo publica el usuario alinalabaz y es la versión 85 de una serie de refrescos diarios de la puntuación de rating, con fecha 2026-12-27.

El modelo combina dos mecanismos: para los cinco "rating bouts" reproduce cintas de acciones en lazo abierto aprendidas de otros participantes, y para cualquier otro combate (incluidos todos los de copa) ejecuta una red neuronal con la arquitectura de `rumezhak/microduck-tug-cup7-tug14-search-own`, afinada por refuerzo en siete ejecuciones sucesivas y con un remezclado de pesos de terceros (DenRakEiw, jrubiosainz, rumezhak).

Su relevancia es acotada y experimental: sirve como caso de estudio de búsqueda local y ajuste por RL de políticas muy pequeñas junto a un ranking comunitario, y como línea base para medir progreso en la arena. La propia model card advierte que es "solo simulación" y que no es un controlador válido para un robot real. El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña exportada como ONNX (61 observaciones de entrada, 14 acciones de salida); la documentación menciona cuatro capas |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica: política de control por paso de simulación, sin ventana de texto |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Pipeline declarado | robotics |
| Libreria | microduck |
| Tamano del repo | 0.0 GB |
| Relacion con modelos base | merge sobre más de 70 modelos base de la serie microduck-tug |

## Arquitectura y entrenamiento

El componente de rating es una tabla de cinco cintas de acciones en lazo abierto: la política reconoce un inicio de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Para el resto de combates, incluidos todos los de copa (que arrancan de una semilla aleatoria secreta y por tanto nunca activan cintas), actúa una red con la forma de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`.

El entrenamiento documentado es una cadena de ajuste por refuerzo contra el campo de copa en siete ejecuciones consecutivas, partiendo de `tug-cup7-tug14-search-own` (a su vez `songkran-duck-tug14` de DenRakEiw con la última capa reajustada por rumezhak). Las ejecuciones de `tug-rating-v7` a `tug-rating-v19` cubren la primera; esta versión es la séptima. El ajuste movió las cuatro capas ligeramente, sin ningún peso por encima de 0,09, y dejó intacto el normalizador de observaciones. Sobre las cintas, la búsqueda local propia aporta mejoras de entre 0,00000 y 0,0001 cm por combate. No se documentan datos de tokens, dataset, RLHF ni DPO propios de un LM.

## Capacidades

- Generacion de acciones de control (14 salidas) a partir de 61 observaciones, pensada para el Tug of War simulado de Microduck Arena.
- Modo dual: reproduccion determinista de cintas de accion en los cinco combates de rating reconocidos por la pose inicial.
- Politica activa (red) para cualquier otro combate, incluidos los de copa con semilla aleatoria secreta.
- Memoria de un paso: la seleccion de cinta se indexa por la accion emitida en el paso anterior.
- Precision de rating declarada: 169,050008 cm, frente a 169,049884 cm de `tug-rating-v84` y 169,049983 cm de `jrubiosainz/microduck-tug-r453 search remix`.
- No es un modelo de lenguaje: no hay generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Participación en el Tug of War de la Microduck Arena: se sube el ONNX como entrada de la arena para los combates de rating y de copa; es el uso literal para el que se publica.
- Línea base reproducible de ranking: la tabla de fuentes de cada combate permite comparar exactamente cuánto aporta cada búsqueda local (ganancias de hasta 0,0001 cm) frente a copias anteriores.
- Estudio de ajuste por RL sobre políticas mínimas: las siete ejecuciones documentadas permiten analizar empíricamente cuánto mejora un pequeño presupuesto de RL cuando las ganancias se miden en centésimas de micrómetro.
- Analítica de sensibilidad de pesos: al documentarse un movimiento máximo de 0,09 por peso y un normalizador sin cambios, sirve para estudiar la sensibilidad de la política a perturbaciones acotadas.
- Evaluación de políticas que cambian según el contexto: el disparo de cintas por ángulos articulares iniciales es un ejemplo de análisis de "recetas aprendidas" frente a control reactivo.
- Protocolo de experimentación comunitaria: la cadena de modelos base (más de 70 entradas) es material de trazabilidad para auditar procedencia y remezclas en una arena pública.

## Benchmarks y rendimiento

La model card no publica benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K u equivalentes), pero sí métricas de la arena, que son la medida de rendimiento de esta política:

| Metrica | Valor |
|---|---|
| Tug-rating-v85 (este modelo) | 169.050008 cm |
| Tug-rating-v84 (version anterior) | 169.049884 cm |
| `jrubiosainz/microduck-tug-r453 search remix` (lider en el momento del build) | 169.049983 cm |
| Fuente de la cinta de rating, semilla 1 | `jrubiosainz/microduck-tug-r438-fc09f18f@eb2689c9` (run 01MAWABE94V62MQ4J27YGB, publicada 2026-12-27T17:56:38Z); 169.07326 cm en el origen, mejora de búsqueda local +0.00000 cm |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Es un único ONNX con 61 entradas y 14 salidas; el repositorio ocupa 0,0 GB, por lo que la inferencia cabe con holgura en cualquier GPU de consumo, en CPU e incluso en microcontroladores si el runtime lo permite.
- GPU recomendadas: no disponibles; el autor no publica ni requisitos ni benchmark de latencia. Dado el tamaño, no hay motivo documentado para exigir A100, H100 ni RTX 4090.
- Despliegue: librería `microduck` y runtime ONNX; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (son servidores de modelos de lenguaje y no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas de arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v85` | No disponible (ONNX, 61->14) | No aplica | 169.050008 cm | No disponible | Publico en HF, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-r453 search remix` | No disponible | No aplica | 169.049983 cm | No disponible | Publico en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | No disponible | No disponible | Publico en HF; base del ajuste de cup |
| `DenRakEiw/microduck-songkran-duck-tug14` | No disponible | No aplica | No disponible | No disponible | Publico en HF; base dos niveles atras |

No se dispone de datos de arquitectura, parametros o licencia de los comparadores; la comparativa se limita a la métrica de rating publicada y a la relación de linaje.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que es una entrada para Microduck Arena y que no es un controlador para un robot real.
- Sin licencia declarada: habría que contactar al autor antes de cualquier uso fuera de la arena.
- Métrica de precisión extrema: las diferencias entre modelos son del orden de 0,00001 a 0,0001 cm, y la mejora de la búsqueda local del propio autor en la cinta de semilla 1 es de 0,00000 cm; cualquier conclusión sobre "mejor" debe matizarse con la resolución de la medida.
- Dependencia de cintas: en los combates de rating el comportamiento es una reproducción en lazo abierto, no una política reactiva; un cambio en la pose inicial puede impedir el disparo correcto.
- Dependencia de datos de terceros: el peso de la política viene de un remezclado de modelos de DenRakEiw, jrubiosainz y rumezhak, sin documentación propia de datos ni de semillas de entrenamiento.
- Alucinación y sesgos: no aplican en el sentido de un LM, pero no hay evaluación de robustez frente a perturbaciones del entorno no vistas, ni de sesgos en las condiciones de la arena.
- Proyecto experimental y comunitario: 0 descargas y 0 likes; la versión se refresca a diario y puede quedar obsoleta en horas.
- Idiomas, tool calling, contexto largo y multilingüismo: no disponibles por no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v85
- Microduck Arena (spaces de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base del ajuste de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Fuente de la cinta de rating, semilla 1: https://huggingface.co/jrubiosainz/microduck-tug-r438-fc09f18f
- Otros modelos de la serie citados: `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-r453` search remix (más de 70 modelos base listados en los tags)
