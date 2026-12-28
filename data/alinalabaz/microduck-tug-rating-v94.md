# alinalabaz/microduck-tug-rating-v94

## Resumen

`microduck-tug-rating-v94` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, pensada exclusivamente como entrada para la competición Tug of War del espacio Microduck Arena (Pollen Robotics). No es un modelo de lenguaje: es una red neuronal pequeña exportada a ONNX que recibe 61 observaciones del entorno y emite 14 acciones de control conjunto a partir de las cuales decide cómo tirar de la cuerda en un simulador. La model card es explícita al respecto: "simulation only, not a controller for a real robot".

El modelo es el resultado de un proceso de mezcla (merge) y ajuste fino acumulativo sobre decenas de checkpoints intermedios de otros autores (jrubiosainz, DenRakEiw, rumezhak), lo que lo convierte en un artefacto de investigación muy específico del ecosistema Microduck. Su relevancia es acotada: sirve como referencia de cómo se encadenan búsquedas locales y remixes en competiciones de robótica simulada, y como ejemplo de despliegue ONNX de políticas de baja dimensionalidad.

La ficha se redacta con la información disponible en la model card y los metadatos de Hugging Face; muchos campos técnicos clásicos (parámetros totales, longitud de contexto, idiomas) no aplican o no están publicados, y se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada en ONNX (61 observaciones de entrada, 14 acciones de salida) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control por paso, sin ventana de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

El artefacto es un único fichero ONNX que implementa una política de control de 61 entradas y 14 salidas. Internamente la model card menciona cuatro capas cuyos pesos fueron ajustados durante el fine-tuning final, con una variación máxima de 0,09 por peso; el normalizador de observaciones permanece sin cambios. La política tiene dos modos: en los cinco combates de rating (rating bouts) reconoce la pose inicial por los ángulos de articulación y reproduce una cinta de acciones en bucle abierto; en cualquier otro combate, incluidos los de copa, actúa la red ajustada desde el primer paso.

El entrenamiento es un linaje acumulativo. El punto de partida del modo red es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. Sobre esa base se aplicó aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones secuenciales, siendo esta v94 la séptima. Los cinco combates de rating provienen de cintas publicadas por jrubiosainz y mejoradas sucesivamente por búsquedas locales de alinalabaz y DenRakEiw, con ganancias declaradas entre 0,00000 y 0,0001 cm. No se documentan volúmenes de tokens, composición de datasets ni técnicas de RLHF o DPO, porque no aplican a este tipo de modelo.

## Capacidades

- Control de un agente (pato) en el entorno simulado Tug of War de Microduck Arena.
- Reconocimiento de poses iniciales de combate de rating y reproducción de cintas de acciones en bucle abierto.
- Política reactiva por paso para combates de copa con semilla aleatoria secreta, sin cinta predefinida.
- Inferencia mediante ONNX, con 61 observaciones de entrada y 14 acciones de salida.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni soporte de agentes conversacionales.
- No dispone de capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades especiales como modo de razonamiento, audio o etiquetas think.

## Casos de uso

- Participación en la competición Tug of War de Microduck Arena: el modelo se sube como entrada al espacio de Pollen Robotics y compite directamente en los combates de rating y de copa.
- Referencia para investigación en búsqueda local sobre políticas: sirve como punto de partida para medir cuánto mejora una búsqueda local adicional sobre una política ya ajustada.
- Estudio de linajes de merge en competiciones simuladas: permite reconstruir cómo se encadenan merges y fine-tunings entre autores (jrubiosainz, DenRakEiw, rumezhak) hasta llegar a esta versión.
- Evaluación de despliegue ONNX de baja latencia: al ser un fichero ONNX de 61 entradas y 14 salidas, es útil como banco de pruebas de pipelines de inferencia ONNX Runtime en entornos de simulación.
- Comparación de políticas en condiciones de semilla aleatoria: el modo de red ajustada se puede usar para medir robustez frente a posiciones iniciales no vistas.
- Docencia sobre control por refuerzo aplicado a robótica simulada: el caso ilustra cómo se combinan cintas en bucle abierto con políticas reactivas en un mismo artefacto.

## Benchmarks y rendimiento

La model card proporciona una única métrica de rendimiento: la puntuación de rating del modelo, expresada en centímetros de distancia tirada.

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v94` | 169,090413 |
| `alinalabaz/microduck-tug-rating-v93` | 169,088870 |
| `jrubiosainz/microduck-tug-r556 search remix` | 169,090401 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB según los metadatos de Hugging Face, lo que sugiere un fichero ONNX muy pequeño, pero no se publica el tamaño exacto del fichero.
- GPU recomendadas: no disponible. Al ser una política ONNX de 61 entradas y 14 salidas, es previsible que funcione en CPU, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque no está documentado.
- Opciones de despliegue: ONNX Runtime (formato del artefacto). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX Microduck | No aplica | 169,090413 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v93` | Política ONNX Microduck | No aplica | 169,088870 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r556 search remix` | Política ONNX Microduck | No aplica | 169,090401 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX Microduck (base del modo red) | No aplica | No disponible | No disponible | Hugging Face |

Las diferencias de rating entre los tres primeros son del orden de 0,001 cm, lo que indica que las mejoras marginales de las búsquedas locales están cerca del límite de resolución de la métrica.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente "Simulation only. Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se publica licencia, por lo que no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sesgos conocidos: no disponibles. Al ser un modelo de control en un simulador concreto, su comportamiento está sobreajustado al campo de la copa de Microduck Arena.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de comportamiento fuera de distribución si se evalúa en entornos distintos al simulador de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Dependencia de linaje: el modo red depende de la revisión exacta `916771bdb7e9273f943ec581f8b6783e2aa2d125` de `rumezhak/microduck-tug-cup7-tug14-search-own`; cambios en ese checkpoint base pueden alterar el comportamiento.
- Modo de cintas en bucle abierto: en los combates de rating, la política reproduce cintas fijas reconocidas por la pose inicial; fuera de esas poses no hay garantía de comportamiento equivalente.
- Ganancia marginal mínima: las mejoras declaradas frente a la base son de 0,00000 a 0,0001 cm, lo que limita su utilidad práctica frente a versiones anteriores.
- Sin métricas de robustez: no se publican evaluaciones frente a perturbaciones, ruido de observación ni cambios en la física del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base del modo red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base del modo red (revisión): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- Modelo base del linaje: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo de referencia del rating: https://huggingface.co/jrubiosainz/microduck-tug-r556/
