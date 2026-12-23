# Kexia89/neural-llm

## Resumen

Neural LLM es un prototipo de investigación publicado por el usuario Kexia89 en Hugging Face que combina un modelo de lenguaje con una "cabeza" EEG aprendida. Mientras el componente de lenguaje genera texto, el componente EEG convierte la representación interna actual del modelo en una ventana corta de señal artificial de 60 canales a 200 Hz, que se visualiza como un trazado inspirado en electroencefalografía. El objetivo declarado es explorar la intersección entre generación de lenguaje natural y visualización de señales cerebrales, dando forma temporal continua a un estado interno del modelo que de otro modo sería invisible.

El paquete se distribuye como un state dictionary de PyTorch (`neural LLM.pt`) junto con una demo en Gradio (`app.py`), scripts de entrenamiento y un `requirements.txt`. No incluye la implementación, configuración ni tokenizador del modelo base, que el usuario debe aportar por separado mediante la variable de entorno `BASE_MODEL_PATH`. El repositorio ocupa aproximadamente 0,1 GB y no declara licencia, idiomas ni pipeline.

Es relevante únicamente como experimento conceptual y material docente: no hay métricas, validación externa ni datos de rendimiento publicados, y el propio autor insiste en que la salida es EEG sintético y no una medición neurológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje (base no especificada) con cabeza EEG acoplada; salida de 60 canales a 200 Hz |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dataset de entrenamiento es en inglés) |
| Licencia | No disponible (el autor indica que no había licencia en la carpeta de origen y no se afirma ninguna) |
| Formato de pesos | PyTorch state dictionary (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura consiste en un modelo de lenguaje base, cuya implementación y configuración no se distribuyen, envuelto en un wrapper que añade una cabeza EEG. En cada token generado, la cabeza proyecta la representación interna del modelo de lenguaje a una ventana temporal corta de señal sintética con 60 canales, muestreada a 200 Hz. La visualización de la demo etiqueta los canales como frontales, temporales, centrales, parietales y occipitales, pero el autor aclara que esas etiquetas son ayudas de visualización y no implican localización biológica ni validez clínica.

El entrenamiento se apoya en EEG real alineado con eventos a nivel de palabra de participantes que escuchaban el primer capítulo de *Alice's Adventures in Wonderland*. El pipeline de preprocesado remuestrea las grabaciones, filtra y estandariza la señal EEG y empareja ventanas cortas de señal con el contexto reciente de palabras. Los scripts `01_build_text_eeg_pairs.py` y `02_train_neural_llm.py` documentan ese flujo. No se especifican número de tokens de entrenamiento, composición del dataset, tamaño del modelo base, ni si hubo ajuste por RLHF o DPO. El EEG crudo no se incluye en el repositorio y debe obtenerse de las fuentes originales bajo sus propios términos CC BY 4.0.

## Capacidades

- Generación de texto mediante el modelo de lenguaje base que el usuario debe aportar.
- Generación de una ventana EEG sintética por token, con 60 canales predichos.
- Visualización en vivo de trazados representativos de canales frontales, temporales, centrales, parietales y occipitales.
- Interfaz de demostración en Gradio (`app.py`) para inspeccionar texto y señal de forma conjunta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el material de entrenamiento descrito es en inglés.
- Capacidades especiales: modo de razonamiento, visión o audio no disponibles; la única modalidad adicional es la señal EEG sintética.

## Casos de uso

- Demostración docente sobre multimodalidad: el modelo permite mostrar en clase cómo un estado interno de un LLM puede proyectarse a una serie temporal y cómo cambia al variar el texto de entrada, usando la demo de Gradio.
- Prototipado de interfaces cerebro-ordenador conceptuales: diseñadores de interfaces pueden usar las trazas sintéticas para explorar representaciones visuales de señal sin necesidad de datos de pacientes reales.
- Investigación metodológica sobre alineamiento texto-señal: los scripts de construcción de pares y entrenamiento sirven como plantilla reproducible para experimentar con otros corpus de escucha naturalista.
- Generación de datos sintéticos para pruebas de software: las ventanas de 60 canales a 200 Hz pueden emplearse como entradas falsas para validar pipelines de visualización o de procesado de señal antes de usar datos reales.
- Comunicación científica y divulgación: las trazas etiquetadas por regiones sirven para ilustrar conceptos de neurotecnología en materiales divulgativos, siempre que se presente explícitamente como señal sintética.
- Evaluación de infraestructura de despliegue de modelos multimodal: el wrapper permite probar integraciones de PyTorch con interfaces web y flujos de carga de checkpoints externos en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no había métricas de rendimiento ni validación externa en la carpeta de origen, y no se hacen afirmaciones sobre fidelidad biológica, generalización o valor diagnóstico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende por completo del modelo de lenguaje base que se aporte, cuyo tamaño no se especifica. El checkpoint empaquetado ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible, al no conocerse el modelo base.
- Compatibilidad con GPU de consumo: no determinable con la información disponible; vendrá determinada por el modelo base elegido.
- Opciones de despliegue: la única documentada es la demo de Gradio con PyTorch (`pip install -r requirements.txt` y `BASE_MODEL_PATH=/path/to/base_model python app.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de lenguaje con cabeza EEG acoplada, y el autor no ofrece referencias a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo base aportado por el usuario introducirá los suyos propios.
- Riesgo de alucinación: no evaluado; el componente de lenguaje hereda el riesgo del modelo base y la señal EEG es generada, no medida.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto; el entrenamiento descrito se basa en texto en inglés de un único capítulo de *Alice's Adventures in Wonderland*, lo que limita la generalización.
- Restricciones de licencia: el repositorio no declara licencia y el autor advierte de que subir el paquete no concede derechos de reutilización. El dataset EEG de origen está bajo CC BY 4.0 y requiere respetar sus términos.
- Caveat para producción: es un prototipo de investigación sin validación externa. Las trazas sintéticas pueden parecer biológicamente plausibles sin reflejar actividad neuronal real. El autor prohíbe explícitamente su uso en sanidad, inferencia de estados mentales, reconocimiento de identidad, vigilancia o decisiones que afecten a personas.
- Dependencia de componentes externos: sin la implementación, configuración y tokenizador del modelo base, el checkpoint no puede cargarse.
- El uso de EEG humano en investigación exige consentimiento, protección de privacidad, revisión ética y gobernanza de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Kexia89/neural-llm
- Brennan, J. R., & Hale, J. T. (2019), *Hierarchical structure guides rapid linguistic predictions during naturalistic listening*: https://doi.org/10.1371/journal.pone.0207741
- Brennan, J. R. (2023), *EEG Datasets for Naturalistic Listening to "Alice in Wonderland" (v2)*: https://doi.org/10.7302/746w-g237
- Registro del dataset BIDS: https://doi.org/10.82901/nemar.nm000180
