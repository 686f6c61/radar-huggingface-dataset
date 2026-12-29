# jrubiosainz/microduck-tug-r1402-a2b00bf1

## Resumen

`microduck-tug-r1402-a2b00bf1` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face. Se trata de un modelo de la familia Microduck, orientado a la competición Tug of War de la Microduck Arena de Pollen Robotics, y se distribuye en formato ONNX bajo la librería `microduck` con etiqueta de pipeline `robotics`. No es un modelo de lenguaje: es una política de acciones que controla al robot simulado durante un episodio de tirar de la cuerda.

El modelo es un remix construido mediante fusión (`base_model_relation: merge`) de veinte políticas previas publicadas por distintos autores (jrubiosainz, DenRakEiw, alinalabaz, rumezhak, alexhegit). Su aportación propia se concentra en una búsqueda local que modifica unas pocas acciones al final de cada episodio de rating, manteniendo intactas las primeras 26 acciones. La media de las cinco rondas de rating publicadas es de 169,755512 cm.

Su relevancia es acotada pero clara en el contexto de la investigación en robótica simulada y optimización de políticas: documenta de forma reproducible una mejora marginal sobre las políticas líderes publicadas, con verificación mediante dos procesos independientes en Linux x86_64 sobre el runner de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX para el simulador de la Microduck Arena) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del simulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible (los orígenes declaran ausencia de licencia salvo el trabajo de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal: se describe únicamente como una política ONNX ejecutable en el runner de la Microduck Arena, con inferencia verificada bajo ONNX Runtime 1.24.4 y simulación con MuJoCo 3.10.0. No se publican capas, dimensiones de entrada o salida, ni número de parámetros.

El proceso de construcción es una fusión de veinte políticas base, seguida de una búsqueda de acciones propia. Según la model card, cada ronda de rating parte de la mejor ronda publicada para esa semilla, y la búsqueda modifica unas pocas acciones cerca del final del episodio, reejecutando la simulación con el código de la Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada episodio permanecen sin tocar. El resto de rondas (todas las de copa) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio. No se menciona RLHF, DPO ni datos de entrenamiento en términos de tokens.

## Capacidades

- Generación de acciones de control para el robot simulado Microduck en la tarea Tug of War de la Microduck Arena.
- Ejecución de políticas de rating para cinco semillas concretas (Seed 1 a Seed 5), con resultados de 169,76876 cm, 169,23400 cm, 170,02024 cm, 170,34457 cm y 169,40999 cm respectivamente.
- Ejecución de episodios de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Inferencia en ONNX Runtime sobre CPU x86_64, sin dependencia de GPU según el entorno de verificación descrito.
- Búsqueda local de acciones al final de episodio con validación en el propio código de la Arena.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: sirve como entrada de rating para la competición Tug of War, donde se mide la distancia en centímetros obtenida por el robot simulado en cada semilla.
- Reproducción de resultados de investigación en optimización de políticas: el repositorio incluye el recibo `x86-replay-receipt.json` y el SHA-256 de la política (`a2b00bf1de5a614d27613c24ebc7b88bd1ba8dd0cb3984b6f185aa8fe6cce25c`), lo que permite a otros grupos validar los cinco resultados en su propio entorno Linux x86_64.
- Punto de partida para búsquedas locales posteriores: otros autores pueden tomar esta política como base y aplicar su propia búsqueda de acciones al final del episodio, ya que el método descrito es incremental y conserva las primeras 26 acciones.
- Benchmarking de infraestructura de simulación: comparar tiempos y resultados de MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en distintos runners permite evaluar la estabilidad de la plataforma de la Arena.
- Estudio de fusiones de políticas (`base_model_relation: merge`): este modelo es un caso documentado de mezcla de veinte políticas con procedencia detallada en el archivo `NOTICE`, útil para analizar cómo se combinan políticas heterogéneas de una misma tarea.
- Docencia y divulgación sobre robótica simulada: el modelo ilustra el ciclo completo de política, simulación, evaluación por semillas y mejora local verificada, con trazabilidad de créditos y revisiones.

## Benchmarks y rendimiento

| Ronda de rating | Resultado (cm) | Origen de la base | Aportación de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,76876 | `jrubiosainz/microduck-tug-r1397-6a398781` (169,76876 cm) | sin cambios |
| Seed 2 | 169,23400 | `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02024 | `DenRakEiw/microduck-git-pull-force-v17zw-169727862` (170,02024 cm) | sin cambios |
| Seed 4 | 170,34457 | `DenRakEiw/microduck-git-pull-force-v18-169737883` (170,34457 cm) | sin cambios |
| Seed 5 | 169,40999 | `alinalabaz/microduck-tug-rating-v145` (169,32176 cm) | +0,088233 cm |
| Media | 169,755512 | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de estas cinco rondas de rating. No se aportan datos de MMLU, HumanEval, GSM8K ni de ninguna otra métrica estándar, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; la verificación se realizó en CPU Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el entorno de referencia es CPU x86_64.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con el simulador MuJoCo (versión verificada 3.10.0) y el código de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo por episodio.
- Plataformas verificadas: dos procesos independientes en el runner 5 de la Arena, Linux x86_64, con numpy 2.4.1.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado/característica destacada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1402-a2b00bf1` (este) | Política ONNX, fusión de 20 bases | Media de rating 169,755512 cm; mejora de +0,088233 cm en Seed 5 | no disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX | Base para todas las rondas de copa de este modelo; no se publican cifras propias en la información disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v145` | Política ONNX | Base de Seed 5 con 169,32176 cm | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v18-169737883` | Política ONNX | Base de Seed 4 con 170,34457 cm | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política ONNX | Autor con licencia declarada Apache-2.0 | Apache-2.0 | Hugging Face |

No se dispone de datos de arquitectura, número de parámetros ni de otros benchmarks para realizar una comparación técnica más profunda; la comparativa se limita a resultados de rating publicados y a la procedencia de cada política.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo es solo para simulación y que no es un controlador para un robot real.
- La mejora sobre las políticas base es marginal y se limita a Seed 5 (+0,088233 cm); en las otras cuatro semillas el resultado es idéntico al de la fuente.
- La búsqueda solo modifica acciones cerca del final del episodio y deja intactas las primeras 26 acciones, por lo que el margen de mejora estructural es reducido.
- Riesgo de sobreajuste a las semillas concretas de rating: no se reportan resultados en semillas no vistas.
- Licencias: los orígenes declaran ausencia de licencia, salvo el trabajo de alexhegit bajo Apache-2.0; la model card aclara que no se relicencia el trabajo de terceros y que no se pidió permiso previo a los autores, ofreciendo abrir una discusión si alguno objeta. Esto implica incertidumbre legal para uso comercial o redistribución.
- La licencia del propio repositorio figura como "no disponible" en Hugging Face.
- Sin información sobre sesgos, idiomas ni alucinación, ya que no es un modelo de lenguaje.
- Dependencia estricta de versiones concretas del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) para reproducir los resultados; cambios de versión podrían alterar las trayectorias.
- Sin métricas de latencia ni de consumo de recursos publicadas, lo que dificulta planificar despliegues en entornos con restricciones de tiempo real.
- El repositorio no tiene descargas ni likes registrados, lo que reduce la evidencia externa de uso y validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1402-a2b00bf1
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de Seed 1: https://huggingface.co/jrubiosainz/microduck-tug-r1397-6a398781
- Base de Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Base de Seed 3: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zw-169727862
- Base de Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v18-169737883
- Base de Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Red para rondas de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Origen de la red de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
