# AI999X/biomedical-science-ai999x

## Resumen

biomedical-science-ai999x es una herramienta de cálculo y resolución de problemas de ciencias biomédicas publicada por AI999X bajo licencia Apache 2.0. No es un modelo de lenguaje con pesos neuronales: la model card lo describe como un motor compilado («One compiled engine, four ways to use it») que resuelve 96 cálculos repartidos en 10 temas —farmacocinética, epidemiología, estadística de pruebas diagnósticas, análisis de supervivencia, biomecánica, modelos de neurona y física de imagen médica— devolviendo fórmula, pasos, unidades y una explicación cuando falta un dato o está fuera de rango.

Se distribuye en cuatro formatos: aplicación de escritorio para Windows y Linux, interfaz de línea de comandos (`biomedical-science`), versión web y paquete de Python (`pip install biomedical-science-ai999x`), con ejecución 100 % local y sin conexión. El repositorio de Hugging Face ocupa 0,1 GB y declara el pipeline `question-answering` con el idioma inglés como único soportado.

Su relevancia radica en el enfoque determinista: en lugar de generar texto probabilístico, calcula resultados reproducibles a partir de fórmulas explícitas, lo que elimina el riesgo de alucinación numérica en tareas de docencia y verificación de cálculos biomédicos. La model card marca explícitamente que los resultados son cálculos cuantitativos y no asesoramiento clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de cálculo compilado con solucionador de problemas paso a paso (no es una red neuronal; no disponible la arquitectura interna del binario) |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica / no disponible (no se publican pesos cuantizables) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; se distribuye como binarios compilados para Windows y Linux (x86-64) y como paquete de Python (con build en Python puro para macOS y ARM) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal ni un proceso de entrenamiento con datos y tokens. La model card define el producto como «one compiled engine» que cubre 96 cálculos en 10 temas, cada uno con su fórmula, sus pasos y sus unidades. El paquete de Python instala el mismo motor compilado en Windows y Linux (x86-64) y una implementación en Python puro en macOS y ARM que, según el autor, produce las mismas respuestas.

No se documentan datos de entrenamiento, composición del dataset, número de tokens, ni fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Las etiquetas del repositorio mencionan Rust y Python, lo que sugiere que el motor compilado está implementado en Rust con enlaces o envoltorios en Python, aunque la model card no lo confirma de forma explícita.

## Capacidades

- Resolución de 96 cálculos biomédicos en 10 temas: farmacocinética y modelos de dosis, modelos epidémicos (SIR), estadística de pruebas diagnósticas (curvas ROC), análisis de supervivencia (Kaplan-Meier, modelo de Cox), biomecánica (modelo de Windkessel), modelos de neurona (Hodgkin-Huxley, ecuación de Goldman-Hodgkin-Katz) y física de imagen médica (MRI, ultrasonidos).
- Salida con fórmula, pasos intermedios y unidades para cada cálculo.
- Gestión explícita de entradas ausentes o fuera de rango: devuelve una explicación en lenguaje llano en lugar de un número.
- Ejecución completamente offline y local, sin llamadas a servicios externos.
- Cuatro interfaces: aplicación de escritorio (Windows y Linux), línea de comandos, navegador y librería de Python 3.10+.
- Escenas y gráficas generadas a partir del resultado calculado en la aplicación de escritorio.
- No se documentan capacidades de generación de texto libre, razonamiento abierto, código, matemáticas generales, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Docencia de farmacocinética: cálculo de la concentración en un modelo monocompartimental tras bolo intravenoso, mostrando fórmula, pasos y unidades para que el estudiante verifique el resultado a mano.
- Epidemiología computacional: obtención del tamaño final de una epidemia en un modelo SIR (fracción final de susceptibles y fracción de ataque) a partir de los parámetros de transmisión y recuperación.
- Análisis de supervivencia en investigación clínica: estimación de Kaplan-Meier y mediana de supervivencia a partir de datos de seguimiento, con la curva generada en la aplicación de escritorio.
- Estadística de pruebas diagnósticas: cálculo de la odds ratio de una tabla 2x2 de exposición-resultado con intervalo de Woolf (logit) para estudios epidemiológicos observacionales.
- Neurociencia y biofísica: obtención del potencial de membrana mediante la ecuación de Goldman-Hodgkin-Katz a partir de las concentraciones de K, Na y Cl, útil en prácticas de laboratorio y modelado de neuronas.
- Física de imagen médica: cálculos cuantitativos de MRI y ultrasonidos para asignaturas de física médica y verificación de parámetros de adquisición.
- Integración en pipelines de Python: uso de `pip install biomedical-science-ai999x` para incorporar los cálculos en cuadernos de análisis o scripts de validación con respuestas reproducibles entre plataformas.
- Verificación cruzada de cálculos: la salida determinista y la ausencia de generación libre permiten usarla como referencia frente a resultados producidos por modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor | Nota |
|---|---|---|---|---|
| Question answering (ciencias biomédicas) | Golden answers (649 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | Accuracy | 1,0 | «Identical on every platform»; `verified: false` |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el producto no ejecuta inferencia sobre GPU ni carga pesos neuronales.
- GPU recomendadas: no disponible; no se requiere GPU.
- Compatibilidad con GPU de consumo: no aplica.
- CPU y sistema operativo: Windows y Linux (x86-64) para los binarios compilados; macOS y ARM mediante la build en Python puro.
- Requisito de Python: 3.10 o superior para la instalación vía `pip`.
- Tamaño del repositorio: 0,1 GB.
- Opciones de despliegue: aplicación de escritorio, CLI, navegador y paquete de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no hay pesos de modelo que servir.
- Latencia y throughput: no disponibles; al tratarse de cálculos deterministas locales, no se publican cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (motores de cálculo biomédico deterministas) ni datos de terceros que permitan una comparación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona de forma abierta y no debe evaluarse con criterios de LLM (perplejidad, MMLU, HumanEval).
- Solo admite inglés como idioma.
- Cobertura acotada a 96 cálculos en 10 temas; cualquier problema fuera de ese catálogo queda sin resolver.
- La model card advierte de que los resultados son cálculos cuantitativos y no asesoramiento clínico ni médico; no deben emplearse para decisiones de tratamiento.
- El único benchmark declarado (accuracy 1,0 sobre 649 preguntas) está marcado como no verificado y procede de un conjunto de evaluación propio del autor (`ai999x-evaluation`), por lo que no es una medida independiente.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de memoria.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, sin garantías.
- El paquete solo ofrece binarios compilados para Windows y Linux x86-64; en macOS y ARM se instala una build en Python puro cuya equivalencia funcional está declarada por el autor, pero no verificada de forma independiente.
- No se documenta el proceso de validación de las fórmulas ni la revisión por expertos clínicos.

## Enlaces

- Hugging Face: https://huggingface.co/AI999X/biomedical-science-ai999x
- Página del modelo en AI999X: https://www.ai999x.com/models/biomedical-science-ai999x/
- Capacidades del modelo: https://www.ai999x.com/models/biomedical-science-ai999x/#capabilities
- Aplicación de escritorio, Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-biomedical-science-1.6.8-windows-x86_64.zip
- Aplicación de escritorio, Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-biomedical-science-1.6.8-linux-x86_64.tar.gz
- Línea de comandos, Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- Línea de comandos, Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de escritorio: https://github.com/AI999X/ai999x-desktop
- Instalación en Python: `pip install biomedical-science-ai999x`
- Vídeo de demostración: https://www.ai999x.com/?ax_shot=biomedical-science-ai999x/clip.mp4
