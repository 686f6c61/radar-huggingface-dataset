# alinalabaz/microduck-tug-rating-v78

## Resumen

`microduck-tug-rating-v78` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, orientada específicamente a la competición *Tug of War* de la Microduck Arena (un espacio de evaluación gestionado por Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte explícitamente de que se trata de un modelo solo para simulación y que no debe usarse en hardware real.

El artefacto es un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Su comportamiento es híbrido: en los cinco combates de rating (*rating bouts*) reproduce cintas de acciones en lazo abierto grabadas previamente, mientras que en cualquier otro combate (incluidos los de copa) ejecuta una red neuronal afinada mediante aprendizaje por refuerzo en siete rondas consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada al ecosistema Microduck: se trata de un *merge* y *remix* de decenas de políticas previas de otros autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`) que mejora marginalmente la marca de rating hasta 169.025613 cm, frente a los 169.022478 cm de su propia versión anterior (`tug-rating-v77`) y los 169.025601 cm del líder en el momento de su construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (política de control) exportada a ONNX; 61 entradas / 14 salidas; arquitectura interna exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política se distribuye como un único archivo ONNX que mapea 61 observaciones a 14 acciones. El comportamiento es dual: para los cinco *rating bouts*, el modelo detecta el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, usando como clave la acción emitida en el paso anterior. Para cualquier otro combate (y en particular los de copa, que arrancan con una semilla aleatoria secreta), actúa desde el primer paso mediante la red afinada.

El entrenamiento de la red se realizó por aprendizaje por refuerzo en siete ejecuciones sucesivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. El ajuste movió las cuatro capas de la red (ningún peso en más de 0,09) y dejó intacto el normalizador de observaciones. Las cintas de rating provienen de grabaciones de políticas de `jrubiosainz` más búsqueda local del autor, con ganancias declaradas entre 0,00000 y 0,0001 cm. No se documentan datos sobre número de tokens, composición de dataset ni uso de RLHF/DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Control de política para el simulador de la Microduck Arena, con 61 observaciones de entrada y 14 acciones de salida.
- Reproducción de cintas de acciones en lazo abierto para los cinco *rating bouts*, activada por reconocimiento de la pose inicial.
- Ejecución de política neuronal en el resto de combates, incluidos los de copa con semilla aleatoria.
- Habilidad de tracción (*pulling*) heredada de las políticas de `DenRakEiw` y `rumezhak`, refinada con RL propio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta *tool calling*, *function calling*, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada candidata en el *Tug of War* de la arena para medir su marca de rating (169.025613 cm) frente a otras políticas publicadas.
- Investigación en aprendizaje por refuerzo aplicado a control: el modelo documenta una cadena de siete rondas de RL y *merges* sucesivos que puede reproducirse como referencia metodológica.
- Estudio de estrategias de *remix* de políticas: permite analizar cómo combinar cintas de lazo abierto con una red neuronal afinada para distintos tipos de episodio.
- Benchmarking de políticas en combates con semilla aleatoria: al no dispararse las cintas en los combates de copa, sirve para evaluar la generalización de la red subyacente.
- Experimentación en simulación de robótica con entradas de 61 dimensiones y salidas de 14 acciones, útil para validar pipelines de inferencia ONNX de baja dimensión.
- Comparación de marcas de rating entre políticas de la misma familia (`tug-rating-v77`, `tug-rating-v78`, `tug-r409 search remix`) para estudiar la contribución marginal de cada mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo). La model card solo reporta la marca de rating en la Microduck Arena:

| Metrica | Valor |
|---|---|
| Rating (Tug of War) | 169.025613 cm |
| Rating de `tug-rating-v77` (version anterior) | 169.022478 cm |
| Rating de `jrubiosainz/microduck-tug-r409 search remix` | 169.025601 cm |
| Ganancia de la busqueda local por bout | 0,00000 a 0,0001 cm |

No se dispone de datos de latencia, throughput ni precisión en otros benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio se reporta como 0.0 GB y se trata de un único archivo ONNX de dimensiones bajas (61 entradas, 14 salidas), por lo que en la práctica cabría en cualquier hardware capaz de ejecutar ONNX Runtime.
- GPU recomendadas: no disponibles; no se documentan requisitos específicos.
- Cabida en GPU de consumo: presumiblemente sí en cualquier GPU de consumo o incluso en CPU, dado el tamaño reducido del archivo, aunque el dato exacto no está publicado.
- Opciones de despliegue: ONNX Runtime es la vía natural al distribuirse como archivo ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v78` | Política ONNX (Microduck) | 169.025613 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v77` | Política ONNX (Microduck) | 169.022478 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r409-e53bb619` | Política (Microduck) | 169.025601 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base del afinado | No disponible en la informacion | No disponible | Hugging Face |

Las diferencias de rating entre las tres entradas con dato son inferiores a 0,01 cm, por lo que la mejora es marginal y se apoya en *remix* y búsqueda local más que en un cambio arquitectónico.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo para simulación y **no es un controlador para un robot real**.
- Licencia no disponible: no hay garantía documentada de uso comercial.
- El comportamiento fuera de los cinco *rating bouts* depende íntegramente de la red afinada; las cintas de lazo abierto no se activan en combates de copa con semilla aleatoria, por lo que el rendimiento en esos casos no está respaldado por la cinta.
- Mejoras de rating muy pequeñas (del orden de milésimas de centímetro) y sensibles a la reproducibilidad del simulador y de la arena.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingües; cualquier expectativa en ese sentido es errónea.
- Se desconoce el número de parámetros, la arquitectura interna exacta y los requisitos de hardware detallados.
- El modelo es un *merge* de decenas de políticas previas; los sesgos y comportamientos heredados de esas políticas no están documentados de forma independiente.
- No se documentan sesgos conocidos ni riesgo de alucinación en el sentido habitual, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v78
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base del afinado (`rumezhak`): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Referencia de rating líder en el momento de la construcción: `jrubiosainz/microduck-tug-r409-e53bb619` (https://huggingface.co/jrubiosainz/microduck-tug-r409-e53bb619)
