# BurnyCoder/trigintaduonion-neural-network

## Resumen

Trigintaduonion neural network es un repositorio de investigación publicado por BurnyCoder que contiene pesos portables en PyTorch, código fuente, un protocolo de evaluación versionado y resultados regenerables para una tarea de razonamiento geométrico basada en sensores de 32 componentes. El modelo se enmarca en el campo del aprendizaje geométrico profundo (geometric deep learning) y utiliza álgebra hipercompleja de 32 dimensiones (trigintaduoniones) como sustrato numérico para procesar coordenadas de sensores ordenadas.

El repositorio no es un modelo de lenguaje: es una colección de checkpoints para clasificación de escenas en mundos simulados. Cada checkpoint tiene asociada una arquitectura, un entorno numérico y una semilla concretos, y se evalúa mediante un protocolo preregistrado. El tamaño del repositorio es de 0,1 GB y la licencia es MIT.

La relevancia del trabajo es metodológica: el autor publica intervalos de confianza, criterios de emparejamiento direccional y un protocolo de evaluación preregistrado, lo que permite auditar la reproducibilidad de los resultados. Los datos disponibles no permiten determinar el número de parámetros, la longitud de contexto ni el rendimiento frente a modelos de lenguaje convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en PyTorch basada en álgebra hipercompleja de 32 componentes (trigintaduoniones); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa escenas con coordenadas de sensores) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea de clasificación de escenas, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se describe como una red neuronal con representaciones hipercomplejas de 32 componentes, en la línea del aprendizaje geométrico profundo. El modelo recibe coordenadas ordenadas de sensores en un mundo simulado específico y produce una clasificación de escena. Cada checkpoint está vinculado a una arquitectura, un entorno numérico y una semilla determinados, lo que sugiere un diseño experimental orientado a la reproducibilidad más que a un modelo único de propósito general.

El entrenamiento se realizó sobre escenas generadas en 8 mundos simulados independientes, con conjuntos de evaluación held-out. El protocolo incluye una comparación entre una red emparejada con la regla de sensores canónica y otra emparejada con una versión aleatorizada, además de una prueba sobre un conjunto corregido de imágenes naturales. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO, que no aplican a esta tarea.

## Capacidades

- Clasificación de escenas a partir de coordenadas ordenadas de sensores de 32 componentes en mundos simulados.
- Procesamiento de escenas por lotes (batched scenes) con selección opcional mediante índice.
- Evaluación reproducible mediante CLI (`uv run trig32 predict ...`) con manifiesto de ejecución y pesos safetensors.
- Razonamiento geométrico sobre reglas de sensores emparejadas o aleatorizadas, con cuantificación del beneficio del emparejamiento.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje geométrico profundo: el repositorio permite replicar experimentos sobre álgebra hipercompleja de 32 componentes usando los checkpoints y el protocolo preregistrado, lo que facilita la comparación entre entornos numéricos.
- Evaluación de robustez ante reglas de sensores: la comparación entre sensores canónicos y aleatorizados (con una ventaja media de 39,59 puntos porcentuales) sirve para estudiar cuánto depende el modelo de la estructura del dominio.
- Auditoría de reproducibilidad: el CLI con manifiesto de ejecución y semilla permite regenerar resultados y verificar los intervalos de confianza publicados.
- Docencia en álgebra hipercompleja aplicada: los ejemplos JSON por lotes y el código fuente permiten ilustrar cómo se codifican escenas con 32 componentes y cómo se clasifican.
- Pruebas de protocolos de preregistro: el repositorio incluye un protocolo de evaluación versionado que puede usarse como plantilla para experimentos con criterios direccionales predefinidos.
- Análisis de imágenes naturales como control: el conjunto corregido de imágenes naturales permite estudiar si la ventaja del emparejamiento canónico se traslada fuera de los mundos simulados (el intervalo -0,80 a +0,24 descarta una ventaja de un punto).

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo de confianza (95%) |
|---|---|---|
| Precisión en escenas held-out, sensor canónico (8 mundos) | 90,04% | 89,28% a 90,79% |
| Precisión en escenas held-out, sensor aleatorizado | 90,06% | 89,63% a 90,49% |
| Beneficio medio del emparejamiento, sensores canónicos | 39,59 puntos porcentuales | no disponible |
| Beneficio medio del emparejamiento, sensores aleatorizados | 39,58 puntos porcentuales | no disponible |
| Diferencia pareada canónico menos aleatorizado en imágenes naturales | -0,28 puntos | -0,80 a +0,24 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible; al ser una red de clasificación en PyTorch, debería ejecutarse en CPU y en GPUs consumer, aunque no se especifica.
- ¿Cabe en GPU consumer? Probablemente sí por el tamaño del repositorio, pero no está confirmado en la documentación.
- Opciones de despliegue: CLI propio del repositorio (`uv run trig32 predict`), PyTorch y safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de clasificación de escenas con álgebra hipercompleja de 32 componentes ni ofrece métricas de otras alternativas en la misma tarea.

## Limitaciones y advertencias

- El modelo está diseñado para escenas de mundos simulados concretos; no es un modelo de propósito general ni un modelo de lenguaje.
- Los resultados dependen del emparejamiento entre la red y la regla de sensores; la ventaja desaparece en el conjunto de imágenes naturales (diferencia de -0,28 puntos).
- No se documentan sesgos, pero al entrenar en mundos simulados puede heredar sesgos de la generación de datos.
- Riesgo de alucinación no aplicable en el sentido habitual; el riesgo es de clasificación errónea fuera de la distribución simulada.
- La licencia MIT permite uso comercial, pero el modelo no está validado para producción fuera de su dominio experimental.
- No se especifican requisitos de hardware, parámetros ni contexto, lo que limita la planificación de despliegue.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/trigintaduonion-neural-network
- Repositorio de investigación: https://github.com/BurnyCoder/trigintaduonion-neural-network
- Explorador de estudios: https://burnycoder.github.io/trigintaduonion-neural-network/
- Protocolo de evaluación: reports/preregistration.md (dentro del repositorio)
