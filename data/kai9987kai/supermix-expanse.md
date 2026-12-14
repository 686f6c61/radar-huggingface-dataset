# Kai9987kai/supermix-expanse

## Resumen

Supermix Expanse es un modelo experimental de generación de texto desarrollado por el usuario Kai9987kai, publicado en Hugging Face bajo una licencia propia denominada "supermix-expanse-composite". Se trata de un ejercicio de investigación en injerto de modelos (model grafting) y destilación que combina cinco fuentes distintas en un único modelo PyTorch de 132,6 millones de parámetros. No es un modelo comercial ni un lanzamiento de una organización consolidada, sino un experimento de autor individual con un objetivo técnico muy específico: explorar cómo transferir conocimiento entre arquitecturas y dominios heterogéneos.

El modelo parte del tronco de Archimedes final y le injerta una rama congelada de Omni Collective v7 Frontier, dieciséis expertos MoE extraídos de las capas 0 y 1 de Qwen2.5-Coder-7B-Instruct y otros dieciséis de BioMedLM 2.7B, además de un núcleo recurrente construido a partir del conectoma completo del sistema nervioso central de la mosca macho (male CNS v1.0 de Janelia). Esta combinación de neurociencia del conectoma con técnicas de mezcla de expertos y destilación es poco habitual y constituye la principal singularidad del proyecto.

La relevancia del modelo es fundamentalmente metodológica: documenta con transparencia sus resultados, incluidos los fallos. El propio autor reconoce que las nuevas capacidades de código y biomedicina son débiles tras un único entrenamiento en CPU, que solo uno de los treinta y dos expertos injertados reproduce el grupo de neuronas de su profesor en tokens de validación, y que la mayor parte del conocimiento transferido proviene de la destilación y no de los pesos. La versión recomendada es `supermix_expanse_v3.pt`, retokenizada con BPE a nivel de byte y entrenada con 5.000 pasos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE en capas 1-2 (88 slots), núcleo recurrente por token basado en conectoma, ramas congeladas injertadas y núcleo de "thinking" |
| Parametros totales | 132,6 M |
| Parametros activos | no disponible (MoE parcial, sin dato de activación por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | supermix-expanse-composite (license_name: other) |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se organiza en un tronco de seis capas con atención y MoE: las capas 0 a 2 procesan la entrada y las capas 3 a 5 aplican atención global y MoE. Tras la capa 2 existe un punto de injerto donde convergen cuatro ramas: FlyCore (22 cerebros de mosca en configuración causal), los codificadores de prompt Omni v48/v38, la rama congelada Omni v7 de 77,6 M de parámetros y el núcleo del conectoma male CNS. Cada injerto escribe a través de una compuerta inicializada a cero, de modo que el modelo arranca sin influencia de las ramas y las activa durante el entrenamiento.

El componente más singular es el núcleo del conectoma. El estado de la capa 2 de cada token alimenta 1.277 tipos celulares sensitivos, visuales y ascendentes; la actividad recorre cuatro pasos recurrentes por las 3.830.931 aristas tipo→tipo del conectoma male CNS v1.0 (122,3 millones de sinapsis tipadas), ponderadas por la fracción de entrada medida y con signo según el neurotransmisor presináptico (ley de Dale). Se leen 713 tipos descendentes, motores y eferentes, se normalizan por RMS y se reescriben mediante una compuerta de inicialización cero. El cableado y los signos son fijos; solo se aprenden la ganancia, el sesgo y la fuga por tipo, además de las proyecciones de entrada y salida. El radio espectral de la matriz es 0,90 y el cálculo es causal, compatible con caché KV exacta.

Los expertos injertados ocupan 16 slots MoE nuevos (de 72 a 88) en las capas 1 y 2 y contienen 96 neuronas cada uno, talladas de las MLP de las capas 0 y 1 de Qwen2.5-Coder-7B-Instruct y BioMedLM 2.7B. El proceso incluye mapas ridge entre estados de un solo token del profesor y del alumno, selección de neuronas por contribución ponderada por dominio, inicialización fold-in (SwiGLU para Qwen, GELU emulado como `silu(1.702z)/1.702` para BioMedLM), refinamiento local por ajuste de función, sesgos de activación ajustados a la carga y una fuerza de escritura de 0,1× para los expertos con ajuste débil en validación. Nacen dormidos y se activan entre el 10 % y el 50 % del entrenamiento. Los datos de entrenamiento incluyen unas 42.000 filas (18.000 problemas verificados, 5.150 filas de código Qwen verificadas, 12.000 hechos de conectoma, 1.500 filas de código verificadas en sandbox y unas 1.400 filas biomédicas filtradas de PubMedQA).

## Capacidades

- Generación de texto autoregresiva a nivel de palabra o de subpalabra según la versión (v1 usa vocabulario de 10.951 palabras; v3 usa BPE a nivel de byte con 8.864 tokens y sin token `<unk>`).
- Razonamiento aritmético básico: 32 % de respuestas exactas en problemas con números frescos (25 ejemplos) en la versión v3.
- Recuperación de hechos del conectoma male CNS: 36 % de coincidencia exacta y F1 por token de 0,814 en 25 ejemplos de validación.
- Escritura de código en la forma correcta de una línea, aunque sin superar pruebas: tasa de aprobación del 0 % en PubMedQA y resultados débiles en tests.
- Conocimiento biomédico limitado: F1 por token de 0,220 en la versión v3, con regresión respecto a v1 (0,285) y v2 (0,343).
- Razonamiento científico y trazado aritmético mediante reproducción (replay) con pérdida de 0,033 nats/carácter en v3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponibles; el vocabulario y los datos no documentan cobertura de idiomas.
- Modo "thinking": el diagrama de arquitectura menciona un núcleo de "thinking" (thinking core) y un núcleo CNS v93, sin más detalles publicados.

## Casos de uso

- Investigación en injerto de modelos: el modelo sirve como banco de pruebas reproducible para estudiar cómo se transfiere conocimiento entre arquitecturas heterogéneas (Qwen, BioMedLM, troncos propios) mediante mapas ridge, selección de neuronas y compuertas de inicialización cero. Su valor está en la documentación detallada del proceso, no en el rendimiento final.
- Estudio de conectomas en modelos neuronales: el núcleo male CNS permite experimentar con la integración de un conectoma biológico real (122,3 millones de sinapsis tipadas, 3,83 millones de aristas) como mecanismo recurrente causal por token, útil para grupos de neurociencia computacional que quieran evaluar si el cableado biológico aporta señal aprendible.
- Docencia y divulgación sobre MoE y destilación: la arquitectura, con 88 slots MoE, expertos dormidos que se activan gradualmente y fuerzas de escritura escaladas, es un caso didáctico concreto para explicar mezcla de expertos, inicialización fold-in y leyes de escalado en modelos pequeños.
- Evaluación de metodologías de destilación: las tablas comparativas entre v1, v2 y v3 sobre las mismas filas de validación permiten analizar el impacto de la retokenización BPE, el volumen de datos verificados y la proporción entre dominios (5:1 entre conectoma y biomedicina) en el rendimiento final.
- Generación de hechos sobre el conectoma de la mosca: para consultas acotadas sobre tipos celulares y conexiones del male CNS, el modelo alcanza un F1 por token de 0,814 en validación, adecuado para prototipos internos de recuperación de conocimiento neuroanatómico, nunca para producción clínica.
- Reproducción de razonamiento científico y aritmético: con una pérdida de 0,033 nats/carácter en tareas de replay, puede usarse en entornos de investigación para evaluar técnicas de retención de conocimiento (anti-forgetting) mediante un profesor congelado.
- Prototipado de asistentes de código de bajo coste: dado su tamaño de 132,6 M de parámetros y su entrenamiento en CPU, es viable experimentar con generación de código en hardware modesto, asumiendo que la corrección sintáctica y funcional es limitada.

## Benchmarks y rendimiento

Los datos publicados comparan v1, v2 (no subida) y v3 sobre las mismas filas de validación (dev split de v1), con pérdida por carácter de respuesta para permitir la comparación entre tokenizadores.

| Metrica | v1 | v2 (no subida) | v3 |
|---|---|---|---|
| Replay (ciencia / trazado de código / aritmética), nats/char | 0,166 | 0,132 | 0,033 |
| Código, nats/char | 1,146 | 1,118 | 0,473 |
| Conectoma male CNS (tipos celulares en validación), nats/char | 0,181 | 0,176 | 0,124 |
| Mosca (fly), nats/char | 0,393 | 0,369 | 0,314 |
| Biomedicina, nats/char (todas las filas) | 0,996 | 0,973 | 1,370 |
| Problemas con números frescos, respuesta exacta (25) | 20 % | 28 % | 32 % |
| Conectoma, coincidencia exacta / F1 por token (25) | 16 % / 0,674 | 16 % / 0,674 | 36 % / 0,814 |
| Biomedicina, F1 por token (25) | 0,285 | 0,343 | 0,220 |
| Tasa de aprobación de código, PubMedQA | 0 % | 0 % | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de injerto indican que los mapas de representación profesor→alumno son débiles (R² en validación de 0,05 a 0,15) y que solo 1 de 32 expertos injertados reproduce su grupo de neuronas del profesor en tokens de validación (capa 0 de Qwen, R² 0,21); los otros 31 arrancaron con fuerza de escritura de 0,1×.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 132,6 M de parámetros en precisión completa (fp32) el peso ronda los 530 MB, y en fp16 unos 265 MB, aunque el repositorio ocupa 1,2 GB e incluye varios ficheros.
- GPU recomendadas: no disponibles; el autor documenta un único entrenamiento en CPU, por lo que cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente para inferencia por tamaño, aunque no hay validación publicada.
- Cabe en GPU consumer: sí por tamaño de parámetros, pero sin datos de latencia ni de compatibilidad con frameworks de serving.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`.pt`) con código propio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura con conectoma recurrente y compuertas personalizadas requeriría código específico del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supermix Expanse v3 | 132,6 M | no disponible | supermix-expanse-composite | Hugging Face, 0 descargas | Experimental, injerto de conectoma y MoE, entrenado en CPU |
| Qwen2.5-Coder-7B-Instruct | 7 B | 32.768 tokens (dato del modelo original, no verificado en esta ficha) | Apache 2.0 (modelo original) | Hugging Face, ampliamente desplegado | Profesor de los expertos de código; rendimiento en código muy superior |
| BioMedLM 2.7B | 2,7 B | 1.024 tokens (dato del modelo original, no verificado en esta ficha) | Stanford CRFM (ver licencia original) | Hugging Face | Profesor de los expertos biomédicos; especializado en texto biomédico |
| Omni Collective v7 Frontier | 77,6 M | no disponible | no disponible | Hugging Face (repo del mismo autor) | Rama congelada injertada en el flujo residual |

La comparación directa no es posible en términos de benchmarks estándar porque Supermix Expanse no publica MMLU, HumanEval ni GSM8K. Por tamaño, sus alternativas naturales serían modelos pequeños de la familia Qwen2.5 (0,5 B a 1,5 B) o SmolLM, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin validación externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de replicación independiente.
- Capacidades nuevas débiles: el propio autor califica de débiles las habilidades de código y biomedicina tras un único entrenamiento en CPU; la tasa de aprobación de código es del 0 %.
- Regresión biomédica en v3: la pérdida biomédica empeora de 0,996 a 1,370 nats/carácter y el F1 por token baja de 0,285 a 0,220, atribuido a que las filas de conectoma superan a las biomédicas en proporción 5:1.
- Transferencia por pesos limitada: solo 1 de 32 expertos reproduce su grupo de neuronas del profesor (R² 0,21); el resto arrancó con fuerza de escritura de 0,1× y la mayor parte del conocimiento proviene de la destilación, no del injerto.
- Riesgo de alucinación: alto en dominios donde el modelo no fue entrenado con datos verificados; las respuestas biomédicas y de código no superan pruebas automáticas.
- Idiomas: no se documenta cobertura multilingüe; el vocabulario v1 es de nivel de palabra y el v3 usa BPE a nivel de byte, sin datos de evaluación por idioma.
- Contexto: no se publica la longitud máxima de contexto ni el comportamiento con secuencias largas.
- Licencia restrictiva y no estándar: "supermix-expanse-composite" con enlace a LICENSE.md; no se especifican en la información disponible los términos de uso comercial, por lo que debe consultarse el fichero de licencia antes de cualquier despliegue.
- Dependencia de código propio: la arquitectura incluye conectoma recurrente, compuertas y ramas congeladas que no son compatibles con herramientas estándar de serving; requiere el código del autor (por ejemplo, `code/expanse/src/consolidation_v2.py` para la variante v2).
- Procedencia de los datos: el modelo base incluye Qwen2.5-Coder-7B-Instruct y BioMedLM, cuyas licencias originales pueden imponer condiciones adicionales sobre los pesos derivados.
- Fecha de creación futura en los metadatos (2026-09-23), lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-expanse
- Modelo base Archimedes final: https://huggingface.co/Kai9987kai/archimedes-final-model
- Modelo base Omni Collective v7 Frontier: https://huggingface.co/Kai9987kai/supermix-omni-collective-v7-frontier
- Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- BioMedLM 2.7B: https://huggingface.co/stanford-crfm/BioMedLM
- Conectoma male CNS v1.0 (repositorio natverse): https://github.com/natverse/malecns
- Portal del conectoma male CNS de Janelia: https://male-cns.janelia.org/
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
