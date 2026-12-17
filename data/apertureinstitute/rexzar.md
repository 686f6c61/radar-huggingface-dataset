# ApertureInstitute/RexZar

## Resumen

RexZar (Rexas Caezar) es un modelo de lenguaje denso de aproximadamente 3.000 millones de parámetros orientado a tareas de programación agéntica, desarrollado por Felix Remigiyovich Leilion-Golovin (IlumCI/FeLGa) en el Aperture Institute. Se construye a partir del checkpoint abierto Nanbeige/Nanbeige4.3-3B, sobre el que el instituto ha realizado un entrenamiento adicional centrado en trayectorias de ingeniería de software a escala de repositorio, trazas de razonamiento de conjuntos agénticos abiertos y un ajuste de identidad propio.

El modelo emplea la arquitectura NanbeigeForCausalLM (22 capas, dimensión oculta 3072, 48 cabezas de atención, vocabulario de 166.144 tokens) con inferencia de tipo "loop" (capas recurrentes repetidas). Su entrenamiento principal se ha ajustado a una ventana de contexto de 32.768 tokens, lo que le permite navegar y modificar bases de código extensas en lugar de resolver problemas aislados de un solo disparo.

La relevancia actual del modelo reside en su enfoque: en lugar de competir en paridad con modelos frontera en generación de código puntual, apuesta por el trabajo agéntico de largo horizonte (localizar el cambio, editar, ejecutar pruebas y recuperarse de fallos) en un tamaño que cabe en GPU de consumo. La distribución se realiza en formato GGUF Q4_K_M de aproximadamente 2 GB, ejecutable con llama.cpp en GPU de clase 4 GB o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer denso, 22 capas, hidden 3072, 48 cabezas, vocabulario 166144, inferencia "loop" con capas recurrentes repetidas) |
| Parametros totales | ~3B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (ajuste de entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo ocupa 10,3 GB en total |
| Idiomas soportados | No disponible |
| Licencia | WTFPL |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

RexZar hereda la arquitectura NanbeigeForCausalLM del checkpoint base Nanbeige/Nanbeige4.3-3B: un transformer denso de 22 capas con dimensión oculta de 3072, 48 cabezas de atención y un vocabulario de 166.144 tokens. La inferencia utiliza un mecanismo "loop" de capas recurrentes repetidas, que requiere una compilación de llama.cpp con soporte para la arquitectura Nanbeige (`LLM_ARCH_NANBEIGE`, `src/models/nanbeige.cpp`).

El entrenamiento adicional realizado por el Aperture Institute se compone de tres bloques: trayectorias de ingeniería de software a escala de repositorio (decenas de miles de ejecuciones resueltas de agentes SWE-agent y OpenHands, con navegación de repositorio, localización del cambio, edición y ejecución de pruebas, ajustadas a 32k de contexto); trazas de razonamiento procedentes de conjuntos de datos agénticos abiertos Fable y GLM; y un ajuste supervisado de identidad para que el modelo reconozca su propio origen y no se atribuya a Nanbeige, Qwen ni otros modelos. No se han publicado detalles sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de ingeniería de software.
- Programación agéntica a escala de repositorio: navegar bases de código desconocidas, localizar el punto de cambio, editar y ejecutar pruebas.
- Recuperación de fallos en ejecuciones multi-paso (ejecutar, observar el resultado, corregir).
- Soporte de tool calling y function calling, implícito en el entrenamiento con agentes SWE-agent y OpenHands.
- Razonamiento multi-paso con trazas de razonamiento de conjuntos agénticos abiertos.
- Ajuste de identidad propio: el modelo declara ser RexZar y no reclama ser el modelo base ni otros modelos.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Mantenimiento de repositorios heredados: dado un repositorio extenso y una descripción de un fallo, el modelo puede navegar la estructura, localizar los archivos relevantes y proponer un parche dentro de su ventana de 32k tokens, lo que le permite manejar varios archivos de código en una sola pasada.
- Agente de CI/CD con ejecución y corrección: integrado como agente que edita código, ejecuta la suite de pruebas y, ante un fallo, lee la salida y reintenta, aprovechando su entrenamiento en trayectorias de SWE-agent y OpenHands.
- Asistente de refactorización acotada: tareas de renombrado, extracción de funciones o actualización de APIs en las que el modelo debe inspeccionar llamadas y definiciones dispersas por el repositorio antes de editar.
- Generación de pruebas unitarias: a partir del código existente, el modelo puede proponer pruebas y validarlas ejecutándolas, con la ventaja de que el bucle de ejecución y corrección está dentro de su entrenamiento.
- Despliegue en portátil o entorno sin GPU dedicada: el archivo Q4_K_M de ~2 GB se ejecuta con llama.cpp en GPU de clase 4 GB o en CPU, lo que permite usarlo como asistente local de programación sin depender de la nube.
- Prototipado de agentes de investigación: al ser un modelo pequeño con soporte de tool calling y contexto de 32k, sirve como banco de pruebas para pipelines agénticos antes de escalar a modelos mayores.
- Exploración y documentación de código: pedir al modelo un resumen de la arquitectura de un repositorio o la ruta de llamada entre módulos, aprovechando el contexto largo y la capacidad de navegación entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo GGUF Q4_K_M (~2 GB de pesos); el repositorio completo ocupa 10,3 GB.
- GPU recomendadas: GPU de clase 4 GB (portátil) para Q4_K_M; el modelo también puede ejecutarse en CPU. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPU de clase 4 GB con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp con soporte de arquitectura Nanbeige (`LLM_ARCH_NANBEIGE`), mediante `llama-server -m rexzar-final-q4km.gguf --jinja -ngl 99 -c 32768`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RexZar | ~3B denso | 32.768 tokens | Programación agéntica a escala de repositorio | WTFPL | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B | ~3B denso | No disponible | Modelo base generalista | No disponible | Checkpoint abierto en Hugging Face |
| Modelos de código de ~3B de otros proveedores | No disponible | No disponible | Generación de código generalista | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre RexZar y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo denso de 3B: no alcanza paridad con modelos frontera en programación de un solo disparo; su ventaja está en el trabajo agéntico de largo contexto, no en problemas de competición.
- Puede equivocarse con seguridad sobre flags, APIs y comportamiento de librerías; el propio autor recomienda ejecutar y probar sus sugerencias antes de confiar en ellas.
- Para trabajo crítico de seguridad o exploits novedosos, el autor indica que la salida debe tratarse como borrador a verificar, no como verdad establecida.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay garantía de cobertura multilingüe.
- Licencia WTFPL: permisiva y sin restricciones de uso comercial, pero conviene revisar las obligaciones de la licencia del modelo base Nanbeige/Nanbeige4.3-3B, que no se detalla en la información disponible.
- Requiere una compilación de llama.cpp con soporte de arquitectura Nanbeige; las versiones sin `LLM_ARCH_NANBEIGE` no cargarán el modelo.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación en detalles de API y configuración, agravado por el tamaño reducido del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApertureInstitute/RexZar
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
