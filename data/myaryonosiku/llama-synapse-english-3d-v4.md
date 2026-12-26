# myaRyonosiku/Llama-Synapse-English-3D-v4

## Resumen

Llama-Synapse-English-3D v4 es un modelo de investigación experimental publicado por el usuario myaRyonosiku en Hugging Face. No es un transformer convencional ni un modelo derivado de Llama: emplea una arquitectura propia en PyTorch, orientada a CPU, en la que la generación se realiza sobre un grafo tridimensional de 2.000 sitios decodificadores con 16.000 enlaces dirigidos, 200 anclas de entrada y 12 cámaras de 24 sitios. A pesar del nombre, el autor indica explícitamente que no incluye pesos de Meta Llama.

El problema que aborda es acotado: conversaciones cortas en inglés sobre un inventario cerrado de 80 temas conocidos. El modelo aprende dónde empiezan las palabras, predice el tema del prompt y genera la respuesta token a token. Cada sitio decodificador puede modificar su área de recepción, su forma y su velocidad de deformación, lo que constituye la innovación principal de la versión v4.

Su relevancia es estrictamente de investigación. El resultado destacado del autor es el aumento de respuestas exactas de 29/160 en v3 a 148/160 en el conjunto original de paráfrasis diarias, logrando 340/400 (85,00%) en el total de prompts de un solo turno y 510/512 (99,61%) en elecciones con contexto de dos opciones. El propio autor advierte de que no se ha evaluado como chatbot de propósito general, que la tasa de aprendizaje de las deformaciones no aportó coincidencias exactas adicionales frente al control de tasa fija y que el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo tridimensional personalizado con enrutamiento dinámico, CNN de caracteres para entrada y decodificador de 2.000 sitios; sin GRU, LSTM ni modelo de lenguaje externo en inferencia |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; soporta prompts de un solo turno y elecciones contextuales de seguimiento |
| Tipos de cuantizacion | No disponible (inferencia en CPU con PyTorch y SafeTensors) |
| Idiomas soportados | Inglés (código `en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors y PyTorch |

## Arquitectura y entrenamiento

La entrada combina una CNN de caracteres que aprende los huecos entre palabras a partir de texto inglés intacto y corrupto, una segunda red que estima cuánto confiar en los espacios visibles, patrones de activación de palabras aprendidos, puntuaciones de identidad léxica y una rama posicional BPE a nivel de bytes. Para las elecciones contextuales se utiliza un lector espacial de palabras con atención. El lector de entrada emplea 1.000 sitios y el tema predicho selecciona un prototipo exclusivo de entrenamiento que contribuye al estado inicial del decodificador y escribe en doce cámaras finales; el autor subraya que no se recupera texto de respuesta.

El decodificador tiene 2.000 sitios, 16.000 enlaces dirigidos, 200 anclas de entrada y 12 cámaras de 24 sitios. La memoria local y la entrada guían las señales salientes y una dependencia de volumen aprendida modula la emisión. Entre pasos de decodificación solo se conservan el último token, los estados de los sitios y la geometría actual. La adaptación local se implementa con funciones separadas que predicen objetivos de área y de relación de ejes, y después deciden la rapidez con la que aproximarse a cada objetivo a partir de la señal entrante y del estado previo del sitio; las tasas se recalculan en cada paso y los coeficientes entrenados permanecen fijos en inferencia. Memoria y forma se reinician entre prompts.

El entrenamiento utiliza el corpus sintético Everyday Conversations (HuggingFaceTB/everyday-conversations-llama3.1-2k). No se informa del número de tokens, de la composición detallada del dataset ni de fases de RLHF o DPO. El proyecto se ejecuta con Python 3.13 y cuatro hilos de CPU. Se proporcionan cinco condiciones ejecutables mediante `--mode` (`adaptive`, `original`, `refit`, `neutral` y `average`), todas con 340/400 de respuestas exactas en un solo turno y 510/512 en contexto; la pérdida NLL de referencia por tokens oscila entre 0,153866 (refit) y 0,154191 (original), diferencias pequeñas que el autor considera sin evidencia clara de mejora.

## Capacidades

- Generación de texto en inglés para conversaciones cortas dentro de un inventario cerrado de 80 temas.
- Predicción explícita del tema del prompt antes de generar la respuesta.
- Reconocimiento de palabras y segmentación a partir de texto con espacios intactos o corruptos.
- Elecciones contextuales de dos opciones con seguimiento, incluyendo pares de temas retenidos en ambos órdenes.
- Generación token a token sobre grafo tridimensional con geometría adaptable por sitio.
- Ejecución local en CPU sin credenciales de API ni acceso a red tras la instalación.
- Script de evaluación integrado que comprueba las 456 decisiones de coincidencia exacta por semilla y modo.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: permite reproducir y modificar una arquitectura de grafo con enrutamiento dinámico y medir su efecto frente a controles de tasa fija, con los cinco modos ya implementados.
- Evaluación de mecanismos de memoria local: los 2.000 sitios con memoria y geometría que se reinician entre prompts sirven para estudiar cómo la memoria a corto plazo modula la emisión de señales sin recurrir a atención clásica.
- Experimentos de segmentación de palabras: la CNN de caracteres y la red de confianza en espacios pueden reutilizarse para estudiar reconocimiento léxico sobre texto con espaciado deficiente.
- Banco de pruebas de enrutamiento por tema: los prototipos de tema que inicializan el decodificador y escriben en doce cámaras ofrecen un caso controlado para comparar inicialización condicionada frente a inicialización neutra.
- Docencia y divulgación: el requisito de solo CPU, la ausencia de dependencias de red y el evaluador de coincidencia exacta lo hacen adecuado para demostrar ciclos completos de entrenamiento, inferencia y evaluación en un portátil.
- Estudio de degradación controlada: el autor documenta fallos conocidos y tasas de acierto por conjunto de paráfrasis (92,50%, 78,75% y 80,63%), lo que permite analizar sensibilidad a la redacción de los prompts.

## Benchmarks y rendimiento

| Evaluacion | Respuestas exactas | Tasa |
|---|---:|---:|
| Paráfrasis diarias originales | 148 / 160 | 92,50% |
| Primer conjunto adicional de redacciones | 63 / 80 | 78,75% |
| Segundo conjunto adicional de redacciones | 129 / 160 | 80,63% |
| Total de prompts de un solo turno | 340 / 400 | 85,00% |
| Elecciones contextuales de dos opciones | 510 / 512 | 99,61% |

| Modo | Experimento | NLL de tokens de referencia |
|---|---|---:|
| `adaptive` | Tasas aprendidas con inicio al 65% para memoria corta y 6,5% para memoria larga | 0,153883 |
| `original` | Modelo de superficie v4 con tasas fijas | 0,154191 |
| `refit` | Tasas fijas con el mismo presupuesto adicional de entrenamiento para objetivos de forma | 0,153866 |
| `neutral` | Tasas aprendidas con inicio al 33,176% para todos los sitios | 0,154066 |
| `average` | Cada tasa adaptativa fijada en su media del conjunto de entrenamiento | 0,153916 |

Los recuentos agrupan dos checkpoints que vieron los mismos prompts, con dos frases de referencia por tema. El conjunto contextual prueba 32 pares de temas retenidos en ambos órdenes, con ambas selecciones y dos redacciones de seguimiento; mide una tarea de ordenación concreta y no memoria de diálogo general. Los conjuntos de prueba se han revisado a lo largo del desarrollo, incluido el diseño de la arquitectura. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica haber probado con Python 3.13 y cuatro hilos de CPU.
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB en disco.
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante PyTorch y la clase `Synapse` del script `synapse_v4.py`, con pesos en SafeTensors leídos localmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Synapse-English-3D v4 | No disponible | No disponible | 340/400 en un solo turno; 510/512 en contexto | No disponible | Hugging Face, 0 descargas |
| Llama-Synapse-English-3D v3 | No disponible | No disponible | 29/160 respuestas exactas en paráfrasis originales | No disponible | Hugging Face |
| Chatbots de propósito general (familia Llama 3.1) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Términos de Llama 3.1 | Hugging Face |

La comparación directa con modelos de alineación estándar no es posible con los datos disponibles: v4 se mide con coincidencia exacta contra referencias en un inventario cerrado de 80 temas, mientras que los benchmarks convencionales no aparecen en la información proporcionada. El propio autor distingue este modelo de un chatbot de uso general.

## Limitaciones y advertencias

- Propósito exclusivamente investigador y experimental; no evaluado como chatbot de propósito general.
- Inventario de temas muy limitado (80 temas conocidos) e idioma único: inglés.
- Puede responder con confianza a la pregunta equivocada, según advierte el autor.
- No demuestra memoria de diálogo general; el conjunto contextual mide solo una tarea de ordenación.
- Las tasas de deformación aprendidas no produjeron coincidencias exactas adicionales frente al control de tasa fija.
- Las diferencias de NLL entre modos son pequeñas (0,153866 a 0,154191) y no hay evidencia clara de mejora.
- Los conjuntos de evaluación se han revisado durante el desarrollo, incluido el diseño de la arquitectura, por lo que pueden estar contaminados.
- Licencia no disponible, lo que impide confirmar condiciones de uso comercial o atribución.
- Repositorio sin descargas ni likes y de tamaño 0,0 GB: no hay evidencia de verificación por terceros.
- El nombre del proyecto rinde homenaje al corpus de conversaciones; aun así, el autor declara que no incorpora pesos de Meta Llama y remite a los términos de Llama 3.1 (enlace truncado en la información disponible).
- No especifica parámetros totales ni longitud de contexto, lo que dificulta comparaciones cuantitativas con modelos estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v4
- Versión anterior v3: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v3
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Notas de investigación: ./RESEARCH.md (dentro del repositorio)
- Registros de ejecución: ./results.json (dentro del repositorio)
- Prompts y referencias de evaluación: ./evaluation.json (dentro del repositorio)
- Términos de Llama 3.1: enlace truncado en la información disponible
