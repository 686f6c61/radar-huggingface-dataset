# DevHunterAI/RubiCoder-v2

## Resumen

RubiCoder-v2 es un sistema experto híbrido para asistencia en programación Python desarrollado por DevHunterAI. No es un modelo de lenguaje convencional: combina una capa simbólica (análisis AST, 18 reglas y emparejamiento ponderado por IDF) con un núcleo neuronal minúsculo de 49.735 parámetros llamado TinyCoreV2, que actúa como capa de decisión multi-tarea con tres cabezas (router top-k de expertos, generación de plantillas y explicación). El sistema se orquesta mediante un componente denominado PME2.

El modelo resuelve un problema muy acotado: dado un enunciado en turco o inglés sobre una tarea de Python, seleccionar y rellenar una de las 245 plantillas de código verificadas por compilación, o bien explicar una estructura de datos. Su relevancia no reside en la escala, sino en el enfoque: un núcleo neuronal de ~50K parámetros que arbitra entre expertos simbólicos, con un bucle de validación que compila el resultado y lo parchea si falla.

Es el sucesor de RubiCoder-10K y amplía el núcleo de una sola cabeza a tres cabezas entrenadas de forma multi-tarea sobre 49.000 ejemplos. La ventana de contexto del núcleo neuronal es de solo 8 tokens, lo que refleja que el modelo no procesa lenguaje libre sino señales muy comprimidas procedentes de la capa simbólica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capa simbólica (AST + 18 reglas) + núcleo neuronal MLP con 3 cabezas y Mini-GRU |
| Parametros totales | 49.735 |
| Parametros activos | no disponible (no es MoE; el router top-k mezcla 2-3 expertos simbólicos, no subredes neuronales) |
| Longitud de contexto | 8 tokens (ventana del núcleo neuronal TinyCoreV2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (prioritario) e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (repo); el núcleo neuronal se distribuye como `neural_core_v2.pt` |

Desglose de parámetros del núcleo neuronal: embedding 576×16 (9.216), trunk MLP 128→80→72→64 (20.824), cabeza router 64→39 expertos (2.535), cabeza de generación 64→245 plantillas (15.925), cabeza de explicación 64→8 grupos (520) y Mini-GRU (~715).

## Arquitectura y entrenamiento

El flujo de inferencia es: entrada → router basado en regex con 0 parámetros → orquestador PME2 → tres ramas en paralelo (capa simbólica, TinyCoreV2 y bucle de retroalimentación). La capa simbólica es, por diseño, la decisora principal; el núcleo neuronal aporta el pool top-k de expertos y arbitra empates. El bucle de retroalimentación genera código, lo valida con `compile()` y AST, y aplica un parche seguro o genera un segundo candidato si la validación falla.

TinyCoreV2 es un MLP de tres etapas con tres cabezas de salida independientes. Se entrenó de forma multi-tarea sobre 49.000 ejemplos, con precisiones en held-out de 82% para el router, 77% para generación y 86% para explicación (frente al ~50% de la versión v1 con una sola cabeza). La generación está restringida a un conjunto cerrado de 245 plantillas verificadas por compilación; el modelo no escribe código libre. El stripping de raíces del turco es basado en reglas, por lo que algunas formas derivadas no se reconocen.

## Capacidades

- Selección de experto (router top-k): mezcla 2-3 expertos en lugar de elegir uno solo, mejorando la robustez de la decisión.
- Generación de código a partir de plantillas: produce fragmentos Python a partir de 245 plantillas compiladas y verificadas, no código libre.
- Modo `duzelt` (auto-parche): corrige código mediante validación AST y parcheo seguro.
- Modo `iskelet` (esqueleto): genera un esqueleto de código a partir de un docstring.
- Modo `hangi yapi` (qué estructura): recomienda estructuras de datos para un problema dado.
- Explicación: clasifica y explica en 8 grupos de conceptos.
- Validación simbólica: bucle generar → verificar AST → parchear.
- Multilingüe limitado: turco (prioritario) e inglés.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente de snippets Python para tareas recurrentes: el sistema mapea enunciados cortos en turco o inglés a una de las 245 plantillas verificadas, útil para entornos donde se prefiere código canónico y compilado antes que generación libre.
- Docencia de programación en turco: el modo `hangi yapi` sugiere estructuras de datos adecuadas y el modo `iskelet` convierte un docstring en un esqueleto, lo que encaja en materiales didácticos con estudiantes turcoparlantes.
- Autocorrección de fragmentos de código: el modo `duzelt` valida con AST y aplica parches seguros, apropiado como paso de saneamiento en un pipeline de revisión.
- Recomendación de estructuras de datos: dado un problema descrito, el sistema devuelve la estructura recomendada y su justificación, útil en herramientas de ayuda integradas en IDE.
- Generación de esqueletos a partir de especificaciones: convertir docstrings en plantillas de funciones para arrancar módulos nuevos con estructura consistente.
- Prototipado de asistentes de código de bajísimo coste: con 49.735 parámetros y licencia MIT, sirve como banco de pruebas para arquitecturas híbridas simbólico-neuronales en entornos con recursos mínimos.
- Filtro o enrutador previo: su cabeza router puede clasificar intenciones de programación antes de derivar a un modelo mayor, reduciendo coste en pipelines de varios modelos.

## Benchmarks y rendimiento

Datos publicados en la model card (benchmark fijo de 303 preguntas y precisión en held-out):

| Metrica | v1 | v2 |
|---|---|---|
| Top-1 plantilla (benchmark 303 preguntas) | 85,1% | 85,8% |
| Pool de experto correcto (benchmark 303 preguntas) | no disponible | 87,8% |
| Precisión router (held-out) | ~50% (una sola cabeza) | 82% |
| Precisión generación (held-out) | ~50% (una sola cabeza) | 77% |
| Precisión explicación (held-out) | ~50% (una sola cabeza) | 86% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el núcleo neuronal tiene 49.735 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: paquete Python propio `pme2` (clase `PME2` y `TinyCoreV2.from_pretrained`), CLI `rubicoder2.py`, demo `demo2.py` y benchmark `testset.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño del núcleo y la naturaleza simbólica del pipeline, se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. RubiCoder-v2 no es comparable en la práctica con modelos de lenguaje de código convencionales (CodeLlama, StarCoder, Qwen-Coder u otros) porque no genera código libre, sino que selecciona entre 245 plantillas cerradas mediante una capa simbólica. Su categoría real es la de sistemas expertos híbridos de nicho, sin alternativas públicas equivalentes identificadas en la información disponible.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| RubiCoder-v2 | 49.735 | 8 tokens (núcleo) | Híbrido simbólico-neuronal, plantillas cerradas | MIT |
| Modelos de código convencionales | miles de millones | miles de tokens | Generación libre autorregresiva | variable |
| RubiCoder-10K (v1) | no disponible | no disponible | Híbrido, una sola cabeza | MIT |

## Limitaciones y advertencias

- Generación restringida: solo produce una de 245 plantillas; no escribe código libre ni resuelve problemas fuera de ese conjunto.
- Contexto mínimo: la ventana del núcleo neuronal es de 8 tokens; toda la comprensión del lenguaje recae en la capa simbólica basada en reglas y regex.
- Idiomas limitados a turco e inglés, con sesgo claro hacia el turco; el stripping de raíces turcas es basado en reglas y pierde algunas formas derivadas.
- Riesgo de alucinación bajo en el sentido clásico (salida cerrada), pero riesgo de selección incorrecta de plantilla o experto cuando la entrada se aleja de los patrones de entrenamiento.
- La capa simbólica es la decisora principal: el comportamiento del sistema depende fuertemente de las 18 reglas y del emparejamiento IDF, no del núcleo neuronal.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright.
- Sin datos publicados de cuantización, latencia, throughput ni despliegue en servidores de inferencia estándar; la integración requiere usar el paquete `pme2` del propio repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- Fecha de creación del repositorio posterior a la fecha de consulta habitual (2026-12-05), dato a tener en cuenta al evaluar su trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/RubiCoder-v2
- Modelo predecesor: https://huggingface.co/DevHunterAI/RubiCoder-10K
