# AI999X/astronomy-ai999x

## Resumen

astronomy-ai999x es un motor de cálculo astronómico desarrollado por AI999X, distribuido como repositorio de Hugging Face con el pipeline declarado de question-answering. No se trata de un modelo de lenguaje neuronal con pesos transformer, sino de un motor compilado (escrito en Rust, con build en Python puro para plataformas no x86-64) que resuelve 67 cálculos organizados en 13 temas de astronomía y astrofísica: mecánica celeste y órbitas, propiedades estelares, radiación de cuerpo negro, magnitudes y distancias, conceptos básicos de cosmología, el Sol y entorno espacial, y parámetros de plasma.

El objetivo del proyecto es ofrecer respuestas deterministas, paso a paso y con unidades explícitas, sin dependencia de red ni de servidores externos: la model card insiste en la ejecución totalmente offline en el propio equipo del usuario. Cuando falta un dato de entrada o está fuera de rango, el motor devuelve una explicación en lugar de un número, lo que el autor presenta como estrategia de "cero alucinación".

Su relevancia ahora es de nicho pero clara: cubre el caso de uso de resolución de problemas de astronomía con trazabilidad total (fórmula, pasos, unidades) para docencia, tareas y validación de cálculos, con cuatro vías de uso (aplicación de escritorio, línea de comandos, navegador y paquete de Python). El repositorio ocupa 0,1 GB y acumula 40 descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de cálculo determinista en Rust (con build en Python puro para macOS/ARM); no es una red neuronal transformer |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado; el autor no declara tamaño de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica / no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; distribución como aplicación de escritorio, CLI y paquete Python, no como ficheros de pesos (safetensors/GGUF no aplican) |

## Arquitectura y entrenamiento

El componente es un motor compilado que implementa 67 cálculos sobre 13 temas, cada uno con su fórmula, sus pasos intermedios y sus unidades. La model card menciona explícitamente mecánica celeste y órbitas, propiedades estelares, radiación de cuerpo negro, magnitudes y distancias, cosmología básica, el Sol y entorno espacial, y parámetros de plasma. La implementación se distribuye en Rust para Windows y Linux x86-64 y como build en Python puro en el resto de plataformas (macOS, ARM), con la promesa de resultados idénticos entre plataformas.

No hay información sobre entrenamiento con datos, RLHF, DPO ni ajuste fino: el proyecto no describe un proceso de aprendizaje automático. La "evaluación" declarada en el model-index del autor es un conjunto de 350 preguntas documentadas con respuestas de referencia, ejecutadas en Windows y Linux con Python 3.10 a 3.14, con una precisión declarada de 1,0 y la anotación de resultados idénticos en cada plataforma. Ese resultado está marcado como no verificado (`verified: false`) en los metadatos.

## Capacidades

- Resolución de cálculos astronómicos paso a paso, con fórmula explícita, pasos intermedios y unidades.
- Cobertura de 13 temas: mecánica celeste y órbitas, propiedades estelares, radiación de cuerpo negro, magnitudes y distancias, cosmología básica, Sol y entorno espacial, y parámetros de plasma (entre otros).
- Ejemplos concretos citados en la model card: distancia por paralaje, transferencia de Hohmann entre órbitas circulares, tiempo de lookback a partir de un desplazamiento al rojo, luminosidad estelar por Stefan-Boltzmann, altitud y azimut a partir de ángulo horario y declinación, radio de Schwarzschild, semiamplitud de velocidad radial de una estrella y temperatura de equilibrio de un planeta.
- Gestión explícita de entradas ausentes o fuera de rango: devuelve una razón en texto en lugar de un número inventado.
- Ejecución completamente offline en el equipo del usuario.
- Cuatro interfaces: aplicación de escritorio (Windows y Linux), línea de comandos `astronomy` (Windows y Linux), versión en navegador y paquete de Python (`pip install astronomy-ai999x`) para Python 3.10 o superior.
- Escenas y gráficas generadas a partir del resultado calculado en la aplicación de escritorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso conversacional ni capacidades multimodales (visión o audio).

## Casos de uso

- Resolución de problemas de mecánica orbital en docencia universitaria: el motor calcula transferencias de Hohmann, parámetros orbitales y radio de Schwarzschild mostrando fórmula, pasos y unidades, lo que permite al estudiante revisar el desarrollo en lugar de recibir solo el resultado final.
- Corrección y generación de problemas de astrofísica estelar: con cálculos de luminosidad por Stefan-Boltzmann y propiedades estelares, un docente puede generar enunciados y verificaciones con trazabilidad completa de unidades.
- Laboratorio de cosmología básica: cálculo del tiempo de lookback a partir de un desplazamiento al rojo para prácticas de aula, sin depender de conexión a internet ni de servicios en la nube.
- Astronomía observacional de aficionado: conversión de ángulo horario y declinación a altitud y azimut para planificar observaciones, ejecutable en un portátil sin red durante una sesión de campo.
- Análisis de exoplanetas en investigación preliminar: temperatura de equilibrio planetario y semiamplitud de velocidad radial para comprobaciones rápidas de órdenes de magnitud antes de pasar a un pipeline de análisis completo.
- Integración en pipelines de Python para validación: el paquete `astronomy-ai999x` permite llamar a los 67 cálculos desde scripts de Python 3.10+ y usar las respuestas como comprobaciones de referencia en tests o cuadernos.
- Uso en entornos sin conectividad o con requisitos de privacidad: al ejecutarse offline en local, encaja en aulas, laboratorios aislados o despliegues donde no se permite enviar datos a servicios externos.
- Aplicación de escritorio para divulgación: las escenas y gráficas generadas a partir del resultado calculado sirven para explicar visualmente conceptos como la distancia por paralaje o la temperatura de equilibrio de un planeta.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del model-index declarado por el autor. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

| Tarea | Conjunto de evaluación | Métrica | Valor | Notas |
|---|---|---|---|---|
| Astronomy question answering | Golden answers (350 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | Accuracy | 1,0 | "Idéntico en cada plataforma"; marcado como `verified: false` por el autor |

## Requisitos de hardware

- VRAM estimada: no aplica; no es un modelo de pesos neuronales y no requiere GPU.
- GPU recomendadas: ninguna. El motor es de CPU.
- Compatibilidad con GPU de consumo: no aplica.
- Tamaño del repositorio: 0,1 GB.
- Plataformas soportadas: Windows y Linux x86-64 mediante motor compilado en Rust; macOS y ARM mediante build en Python puro con las mismas respuestas declaradas.
- Versión de Python para el paquete: 3.10 o superior.
- Opciones de despliegue: aplicación de escritorio (ZIP para Windows, tar.gz para Linux), CLI `astronomy`, versión en navegador y paquete `pip install astronomy-ai999x`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este componente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los motores de cálculo astronómico deterministas no son directamente comparables con modelos de lenguaje de propósito general, y no se han facilitado alternativas de la misma categoría.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astronomy-ai999x | Motor de cálculo determinista (Rust/Python) | No disponible | No disponible | Apache 2.0 | Hugging Face, escritorio, CLI, navegador, pip |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su alcance se limita a los 67 cálculos de 13 temas documentados.
- El resultado de accuracy de 1,0 procede del autor y está marcado como no verificado; no se ha validado de forma independiente.
- Solo soporta inglés; no se documenta soporte de otros idiomas.
- La cobertura temática es cerrada: consultas fuera de los 13 temas o de los 67 cálculos no obtendrán respuesta calculada.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de modelo ni requisitos de memoria.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantía; conviene revisar el fichero LICENSE del repositorio para obligaciones concretas.
- Dependencia de plataforma: el motor compilado solo está disponible para Windows y Linux x86-64; en macOS y ARM se usa el build en Python puro, lo que puede afectar al rendimiento aunque el autor declara resultados idénticos.
- No se documentan mecanismos de actualización de constantes físicas ni política de mantenimiento del proyecto; en producción conviene fijar la versión del paquete.
- El proyecto no describe sesgos ni riesgos de alucinación en el sentido habitual de un LLM; el riesgo principal es de cobertura (entradas fuera de rango devueltas como explicación en texto) y de expectativas si se integra como si fuese un asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI999X/astronomy-ai999x
- Página del modelo (demostración en navegador y capacidades): https://www.ai999x.com/models/astronomy-ai999x/
- Aplicación de escritorio, Windows x86-64: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-astronomy-1.6.8-windows-x86_64.zip
- Aplicación de escritorio, Linux x86-64: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-astronomy-1.6.8-linux-x86_64.tar.gz
- Línea de comandos, Windows x86-64: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- Línea de comandos, Linux x86-64: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de la aplicación de escritorio: https://github.com/AI999X/ai999x-desktop
- Vídeo de demostración: https://www.ai999x.com/?ax_shot=astronomy-ai999x/clip.mp4
