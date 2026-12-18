# alinalabaz/microduck-hill-tape-v2

## Resumen

`alinalabaz/microduck-hill-tape-v2` es una política de control para robótica simulada, publicada en Hugging Face como entrada para la competición Microduck Arena en la prueba de escalada de 1,5 m. No es un modelo de lenguaje ni una red neuronal entrenada: es un fichero ONNX que contiene cinco "cintas" de acciones en lazo abierto, una por cada semilla oficial del evaluador, y que reproduce trayectorias ya publicadas por otros autores.

El modelo es un remix declarado: recombina trayectorias de tres políticas previas (`HlibPlakhtii/microduck-hill-quicksilver-v3`, `rumezhak/microduck-hill-remix-leader4` y `GinDuck/microduck-gin-remix-hill`) sin búsqueda nueva. Su aportación es la combinación: identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, encadenando cada acción con la anterior. El resultado medido con el evaluador oficial es de 0,736 s de media en las cinco semillas, con 5/5 finalizadas.

Es relevante únicamente en el contexto de la Microduck Arena: sirve como referencia de rendimiento (0,730-0,740 s por semilla) y como ejemplo de política "tape-based" sin inferencia neuronal. El autor advierte explícitamente de que es solo para simulación y no es un controlador para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: fichero ONNX con lógica de selección de semilla y reproducción de cintas de acciones en lazo abierto |
| Parámetros totales | No disponible (no aplica; no hay pesos neuronales) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no aplica; salida de acciones, no texto) |
| Licencia | No disponible (el autor declara que no se declara licencia para las cintas upstream ni se concede ninguna) |
| Formato de pesos | ONNX (un único fichero) |
| Entradas | 61 observaciones |
| Salidas | 14 acciones |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Relación con modelos base | `merge` de tres políticas |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. El fichero ONNX encapsula cinco cintas de acciones grabadas: cada cinta se obtuvo ejecutando una política publicada sobre una semilla concreta en una réplica exacta x86-64 del evaluador de la Arena (versión 5 del runner) y almacenando la secuencia de acciones emitida. La política resultante reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta asociada, indexándola por la acción que emitió en el paso anterior.

La asignación de cintas por semilla es la siguiente: semilla 1 (0,730 s) de `HlibPlakhtii/microduck-hill-quicksilver-v3@65a137db5525b1c591450704241396e69368374d`; semilla 2 (0,740 s) de `rumezhak/microduck-hill-remix-leader4@648cd90367b0ea939e3fbc42df9ec777686d970f`; semilla 3 (0,740 s) de `GinDuck/microduck-gin-remix-hill@862fd7044705d065ddf07b0a6a38159740425eeb`; semilla 4 (0,730 s) de `rumezhak/microduck-hill-remix-leader4`; semilla 5 (0,740 s) de `GinDuck/microduck-gin-remix-hill`. Todas las cintas se reproducen sin modificación.

No se emplean datos de entrenamiento, RLHF, DPO ni técnicas de decodificación especulativa. La única "innovación" es el mecanismo de enrutado por semilla y el encadenado de acciones mediante la acción previa.

## Capacidades

- Control de un agente simulado en la prueba Hill Climb de 1,5 m de la Microduck Arena.
- Identificación de la semilla oficial a partir de los 61 valores de observación de la pose inicial.
- Reproducción determinista de cinco trayectorias en lazo abierto (una por semilla).
- Encadenamiento de acciones mediante la acción emitida en el paso anterior.
- Inferencia en un único fichero ONNX, sin dependencias de red neuronal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de pensamiento, visión ni audio.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como línea base de 0,736 s de media para medir si una política nueva mejora el rendimiento en las cinco semillas oficiales.
- Referencia de reproducibilidad: al estar construido a partir de cintas grabadas con el runner versión 5, permite verificar que una réplica del evaluador produce los mismos tiempos (0,730-0,740 s por semilla).
- Estudio de políticas en lazo abierto: permite analizar hasta qué punto una trayectoria fija es suficiente para completar la prueba de escalada sin realimentación del estado.
- Análisis de sensibilidad a la pose inicial: al depender el enrutado de los ángulos articulares iniciales, sirve para estudiar cómo de robusta es la identificación de semilla frente a perturbaciones en la pose de arranque.
- Integración en pipelines de simulación MuJoCo 3.10.0 sobre Linux x86-64: el fichero ONNX se carga con la librería `microduck` y se ejecuta dentro del bucle del evaluador.
- Docencia y divulgación sobre control robótico: ilustra la diferencia entre una política aprendida y una política de reproducción de trayectorias, y por qué esta última no generaliza fuera de las semillas oficiales.
- Auditoría de atribución de trayectorias: la tabla del model card documenta qué autor y qué commit produjeron cada cinta, lo que facilita trazar el origen de cada resultado.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo medio (evaluador oficial `arena.evaluate`, x86-64 Linux, MuJoCo 3.10.0) | 0,736 s |
| Tiempos por semilla | [0,730, 0,740, 0,740, 0,730, 0,740] s |
| Semillas completadas | 5/5 |
| Comparación citada | 0,737 s para `jrubiosainz` HV3x y `rumezhak` hill-remix-leader4 |
| Evaluación fuera de muestra | No realizada; solo se reproducen las cinco semillas oficiales |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB según los metadatos y el modelo es un único fichero ONNX sin pesos neuronales, por lo que la huella en memoria es mínima.
- GPU recomendadas: no se especifica ninguna; la inferencia es de tipo tabla de búsqueda sobre CPU.
- Cabe en cualquier GPU consumer y también en CPU; no requiere aceleración por hardware.
- Opciones de despliegue: librería `microduck` con runtime ONNX dentro del evaluador de la Microduck Arena; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el tiempo de episodio medido es de 0,730-0,740 s por semilla, dominado por la simulación MuJoCo más que por la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio citado | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-hill-tape-v2` | Cintas ONNX en lazo abierto (remix) | 0,736 s | 5/5 | No disponible | Hugging Face |
| `HlibPlakhtii/microduck-hill-quicksilver-v3` | Política publicada (fuente de la cinta de la semilla 1) | No disponible en la información | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-hill-remix-leader4` | Política publicada (fuente de las cintas de las semillas 2 y 4) | 0,737 s (citado junto a HV3x) | No disponible | No disponible | Hugging Face |
| `GinDuck/microduck-gin-remix-hill` | Política publicada (fuente de las cintas de las semillas 3 y 5) | No disponible en la información | No disponible | No disponible | Hugging Face |
| `jrubiosainz` HV3x | Política publicada | 0,737 s (citado) | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No generaliza: solo reproduce las cinco semillas oficiales; cualquier otra condición no está evaluada y el comportamiento fuera de esas semillas es indeterminado.
- No contiene una red neuronal: no hay capacidad de adaptación ni de respuesta a estados no previstos; el enrutado depende de reconocer la pose inicial.
- Licencia no declarada: el autor señala que no se declara licencia para las cintas upstream y que no se afirma ni concede ninguna; el uso comercial queda sin marco legal claro.
- Atribución obligada en la práctica: las trayectorias pertenecen a HlibPlakhtii, rumezhak y GinDuck; el autor pide abrir una discusión en el repositorio si algún autor objetara al uso.
- Riesgo de sobreajuste al evaluador: las cintas se grabaron sobre una réplica exacta del evaluador (runner versión 5) en x86-64 Linux con MuJoCo 3.10.0; cambios de versión del simulador o de la plataforma pueden invalidar los tiempos.
- Sin datos de sesgo, alucinación ni cobertura idiomática porque no es un modelo de lenguaje.
- Los metadatos indican 0 descargas y 0 likes, y un tamaño de repositorio de 0,0 GB, lo que sugiere un artefacto muy pequeño y sin adopción registrada en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-tape-v2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/HlibPlakhtii/microduck-hill-quicksilver-v3
- Modelo base 2: https://huggingface.co/rumezhak/microduck-hill-remix-leader4
- Modelo base 3: https://huggingface.co/GinDuck/microduck-gin-remix-hill
