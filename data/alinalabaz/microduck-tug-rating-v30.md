# alinalabaz/microduck-tug-rating-v30

## Resumen

`microduck-tug-rating-v30` es una política de control para robots simulados publicada por el usuario `alinalabaz` en Hugging Face, pensada exclusivamente para la competición Tug of War de la Microduck Arena. Se distribuye como un único fichero ONNX que recibe 61 observaciones y devuelve 14 acciones y no tiene nada que ver con un modelo de lenguaje: es una red neuronal pequeña de cuatro capas entrenada por refuerzo para tirar de una cuerda en un entorno físico simulado.

El modelo es un remix sobre una cadena larga de políticas previas de otros autores (DenRakEiw, jrubiosainz y rumezhak). Su red subyacente proviene de `rumezhak/microduck-tug-cup7-tug14-search-own` y fue ajustada por el autor en siete rondas de fine-tuning por refuerzo contra el campo de la Copa, además de incorporar cinco "cintas" de acciones en lazo abierto para las rondas de rating. La ficha es relevante para desarrolladores e investigadores que siguen el ecosistema de benchmarks de robótica simulada de bajo coste, aunque el modelo no es utilizable fuera de ese entorno.

No se dispone de datos sobre tamaño de pesos, contexto, idiomas ni licencia: la model card no los proporciona y el repositorio ocupa 0,0 GB, lo que sugiere un artefacto muy pequeño o un alojamiento sin pesos en LFS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para política de control robótico, exportada a ONNX; cuatro capas (según la model card, "all four layers") |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 61 observaciones por paso, soporte de lazo abierto de cinco cintas de acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política tiene una entrada de 61 observaciones y una salida de 14 acciones. Para las cinco rondas de rating (semillas 1 a 5) el modelo funciona en lazo abierto: reconoce el inicio de una ronda de rating a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones pregrabada, encadenada según la acción emitida en el paso anterior. Para cualquier otra ronda, incluidas todas las de Copa, actúa desde el primer paso con la red ajustada.

La red es una política con la forma de su punto de partida (`rumezhak/microduck-tug-cup7-tug14-search-own`, revisión `916771bd`), a la que el autor aplicó siete ejecuciones sucesivas de fine-tuning por refuerzo contra el campo de la Copa. El mayor cambio aplicado a cualquier peso fue de 0,088 y el típico de 0,01; el normalizador de observaciones quedó sin tocar. Las cinco cintas de rating se grabaron de políticas de DenRakEiw y jrubiosainz (v17g, v17b, r27 y v17f) y solo una de ellas recibió una mejora mínima de búsqueda local (+0,00002 cm en la semilla 5). La puntuación de cada ronda de rating es un número de 32 bits en centímetros, de modo que las mejoras se mueven en escalones discretos.

## Capacidades

- Control de política para la tarea de tirar de la cuerda (Tug of War) en la Microduck Arena simulada.
- Reproducción determinista de cinco cintas de acciones en lazo abierto para las rondas de rating con semillas 1 a 5.
- Política reactiva por paso para rondas de Copa con semilla aleatoria secreta, donde ninguna cinta llega a dispararse.
- Entrada fija de 61 observaciones y salida de 14 acciones por paso.
- Exportación a ONNX, apta para inferencia ligera.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües, modo de razonamiento ni audio.

## Casos de uso

- Participación en la liga de rating de la Microduck Arena: el modelo reconoce la pose inicial de cada ronda de rating y reproduce la cinta optimizada, obteniendo puntuaciones de entre 168,55 cm y 169,47 cm según la semilla.
- Competición en la Copa de la Microduck Arena: en rondas con semilla aleatoria secreta actúa la red ajustada desde el primer paso, sin depender de cintas.
- Estudio de transferencia por refuerzo en robótica simulada: sirve para analizar cómo siete rondas de fine-tuning contra un campo competitivo modifican una política base sin alterar el normalizador de observaciones.
- Evaluación de estrategias de búsqueda local y evolución de políticas: las cintas de rating reflejan el historial de mejoras entre varios autores y permiten medir ganancias marginales en centímetros.
- Integración en pipelines de la librería `microduck`: el fichero ONNX se carga como política dentro del entorno de simulación para reproducir resultados o generar nuevas variantes.
- Benchmarking de remixes en un ecosistema abierto: permite comparar esta entrada con las políticas base de DenRakEiw, jrubiosainz y rumezhak citadas en la model card.

## Benchmarks y rendimiento

La model card solo publica las puntuaciones de las cinco rondas de rating; no hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

| Ronda de rating | Puntuación (cm) | Fuente de la cinta | Ganancia de búsqueda local |
|---|---|---|---|
| Semilla 1 | 169,05695 | `DenRakEiw/microduck-git-pull-force-v17g-169006` | +0,00000 cm |
| Semilla 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` | +0,00000 cm |
| Semilla 3 | 168,82380 | `jrubiosainz/microduck-tug-r27-8ad6477d` | +0,00000 cm |
| Semilla 4 | 169,46824 | `DenRakEiw/microduck-git-pull-force-v17f-169006` | +0,00000 cm |
| Semilla 5 | 168,55769 | `DenRakEiw/microduck-git-pull-force-v17f-169006` | +0,00002 cm |

La media de las cinco rondas se cita en la cabecera de la model card como 169,006687 cm (frente a 169,006673 cm de `tug-rating-v29` y 169,006686 cm de `git-pull-force-v17g-169006`). En rondas de Copa la red se comporta, según el autor, exactamente igual que la de `tug-rating-v29`.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio figura como 0,0 GB, indicativo de un artefacto ONNX muy pequeño.
- GPU recomendadas: no disponible; al ser un único fichero ONNX cabe presumiblemente en CPU y en cualquier GPU consumer, pero la información proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible explícitamente, aunque por el formato ONNX y el reducido tamaño no debería ser un cuello de botella.
- Opciones de despliegue: librería `microduck` y runtime ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating citada | Estado |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v30` | Política ONNX (remix) | 169,006687 cm (media) | Entrada actual |
| `alinalabaz/microduck-tug-rating-v29` | Política base de esta entrada | 169,006673 cm (media) | Base de la red |
| `DenRakEiw/microduck-git-pull-force-v17g-169006` | Política base de la cinta 1 | 169,006686 cm (media); 169,05695 cm en semilla 1 | Base parcial |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la red de Copa | no disponible | Punto de partida |

No se dispone de parámetros, contexto ni licencia de estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de simulación: la model card indica literalmente que no es un controlador para un robot real.
- Sin licencia declarada: no se puede asumir ningún permiso de uso comercial.
- Dependencia de cadenas de fusiones y remixes de terceros: la mayoría de cintas y pesos provienen de otros autores y las condiciones de uso de los modelos base no se documentan aquí.
- Riesgo de atribución ambigua: el autor reconoce que las cinco cintas de rating de este modelo coinciden cinco decimales con la entrada "Tug Norris" de GinDuck del 2026-12-13 y no sabe cuál de las dos se publicó primero.
- Efectividad limitada en Copa: la mejora de la red respecto a `tug-rating-v29` es nula en la práctica ("plays exactly like it").
- Resultados de rating condicionados por semilla: las puntuaciones oscilan entre 168,55769 cm y 169,46824 cm, con mejoras marginales de búsqueda local que no superan 0,00002 cm.
- No dispone de métricas de sesgo, robustez o alucinación porque no es un modelo generativo; los riesgos propios son de rendimiento físico simulado.
- No hay información sobre cuantizaciones soportadas ni sobre idiomas, contexto o tokens: no aplica fuera de la tarea de control.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v30
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de la red de Copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: no disponible en la información proporcionada como URL directa
- Modelos base `DenRakEiw/microduck-git-pull-force-*` y `jrubiosainz/microduck-tug-*`: referenciados en la model card sin URL explícita, accesibles bajo el espacio de nombres correspondiente en Hugging Face.
