# FranJAndreo/picaro-8192-minigolfo-s101

## Resumen

Pícaro (exportación `FranJAndreo/picaro-8192-minigolfo-s101`) es un modelo de lenguaje causal de 97.516.759 parámetros desarrollado originalmente por ArthurOstapenko dentro del proyecto colectivo `parametro-golfo`. Esta variante concreta, publicada por FranJAndreo, no reentrena los pesos: toma sin cambios los cinco ficheros safetensors del modelo base `Mindcraft/picaro-minigolfo-s101` y añade código de lector para evaluar con una ventana de contexto ampliada a 8.192 posiciones, frente a las 1.000 utilizadas durante el entrenamiento.

El problema que aborda es de evaluación, no de capacidad bruta del modelo: se trata de un ejercicio declarado de "benchmaxing" en el que se mide el mismo examen (600 muestras del benchmark v1.2) con dos ventanas distintas, obteniendo 1,025575 BPB a 1.000 tokens y 0,990754 BPB a 8.192 tokens. La relevancia actual es metodológica: el autor advierte de que las cifras no son comparables con las de otros participantes porque cambia el historial disponible y el reparto de ventanas de lm-eval, y remite a la PR 99 del repositorio `cervanteslabs/parametro-golfo` para fijar de forma explícita la condición de 1.000 tokens.

El modelo está orientado a lenguas iberorromances (español, catalán, gallego y euskera), se distribuye bajo Apache-2.0 y su tamaño de repositorio es de 2,0 GB, coherente con cinco checkpoints en safetensors y precisión FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LM) con capas de atención de alcance limitado; cada capa de atención usa hasta 1.000 posiciones |
| Parametros totales | 97.516.759 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.000 tokens en entrenamiento y en la ventana por capa de atención; la evaluación descrita usa prefijo observable de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible (la evaluación publicada se hizo en FP32) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cinco carpetas de checkpoint: cortes del 10, 25, 50, 75 y 100 %) |

Datos adicionales de la ficha de Hugging Face: ID `FranJAndreo/picaro-8192-minigolfo-s101`, modelo base `Mindcraft/picaro-minigolfo-s101`, etiquetas `parametro-golfo`, `minigolfo`, `causal-lm` y `benchmaxing`, región `us`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Pícaro es un modelo causal tipo transformer con 97.516.759 parámetros, sin mezcla de expertos. La particularidad arquitectónica de esta exportación es la gestión de memoria durante la inferencia: cada capa de atención solo atiende hasta 1.000 posiciones, pero el lector implementado por FranciscoAndreo permite que la "copia neural" y las continuaciones de sufijos accedan al prefijo observado dentro de una ventana de 8.192 tokens, reiniciando la memoria al cambiar de documento. Adicionalmente se citan el cálculo por grupos de consultas y el aislamiento de la clave tras el token EOS.

No se realizó entrenamiento adicional en esta exportación: los cinco ficheros de pesos safetensors provienen sin modificar de la revisión `8c7d3943719edc44598d0414ba0fd42aed7cffb4` del repositorio `Mindcraft/picaro-minigolfo-s101`. El entrenamiento original correspondió a Pícaro (PR 82) en `cervanteslabs/parametro-golfo`, con código en el repositorio de ArthurOstapenko. Los detalles sobre volumen de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Sí se indica que el entrenamiento usó una ventana de 1.000 tokens, lo que limita la utilidad real de la ampliación a 8.192 más allá de la evaluación.

El autor conserva las atribuciones a ArthurOstapenko y a los antecedentes Cauce Léxico (EduardGilM), NorMuon V4 (maarcoscuesta18) y Brétema (rubenfb23); FranciscoAndreo aporta la extensión de contexto en inferencia, el cálculo por grupos de consultas, el aislamiento de la clave tras EOS y la evaluación comparativa.

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Modelado de lenguaje causal (LM): apto para tareas de continuación y perplejidad/BPB.
- Evaluación con ventana ampliada a 8.192 tokens en inferencia sobre un modelo entrenado a 1.000, mediante el lector incluido.
- Reanudación de memoria por documento (la memoria se reinicia al cambiar de documento), útil en procesamiento de corpus largos.
- Reproducción de checkpoints intermedios: cinco cortes (10, 25, 50, 75 y 100 %) permiten evaluar la evolución del entrenamiento.
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de benchmarking reproducible: el repositorio incluye el código del lector, la exportación y las pruebas, de modo que un investigador puede reproducir la medición de BPB con lm-eval 0.4.13, Transformers 4.57.6, FP32, lote 1 y prefijo EOS 1 sobre las mismas 600 muestras del examen v1.2.
- Investigación sobre extensión de contexto en inferencia: permite estudiar hasta qué punto un modelo entrenado a 1.000 posiciones obtiene ganancias cuando el lector expone 8.192 posiciones de prefijo, lo que es directamente aplicable al diseño de decodificación especulativa y cachés fragmentadas.
- Análisis intermedio del entrenamiento: los cinco cortes permiten medir la curva de convergencia (10, 25, 50, 75 y 100 %) sin coste de reentrenamiento, útil para decidir cuándo parar un run propio.
- Modelado de lengua iberorromance en corpus históricos o regionales: el soporte declarado de es, ca, gl y eu lo hace candidato para perplejidad comparativa entre variedades peninsulares sobre textos normalizados.
- Prototipado de tokenización y de flujos de evaluación en entornos con recursos limitados: con ~97,5M de parámetros y repositorio de 2,0 GB en FP32, cabe en un único acelerador de gama media para pruebas de pipeline.
- Investigación metodológica sobre reglas de benchmark: el documento señala que los demás participantes deberían mantener 1.000 tokens al entrenar y evaluar los cinco cortes, y la PR 99 propone hacer explícita esa condición; el modelo sirve como caso de estudio de por qué la ventana de evaluación debe fijarse.
- Validación de infraestructura de inferencia: al requerir un módulo Python local específico y un tokenizador oficial, sirve para probar parches de atención y compatibilidad de versiones de Transformers en pipelines propios.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Examen v1.2 (600 muestras), corte final semilla 101 | Ventana de 1.000 tokens | 1,025575 BPB |
| Examen v1.2 (600 muestras), corte final semilla 101 | Ventana de 8.192 tokens | 0,990754 BPB |

Condiciones declaradas de evaluación: lm-eval 0.4.13, Transformers 4.57.6, FP32, lote 1, prefijo EOS 1. El autor califica la medición como experimental y sujeta a revisión de las reglas del benchmark, y advierte de que las cifras obtenidas a 8.192 no son directamente comparables con las obtenidas a 1.000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32: ligeramente por encima de 0,39 GB solo para pesos (97.516.759 parámetros × 4 bytes, ≈ 390 MB), sin contar cachés de atención ni activaciones; la evaluación publicada se realizó en FP32 con lote 1.
- Huella en disco: el repositorio ocupa 2,0 GB porque contiene los cinco checkpoints en safetensors.
- GPU recomendadas: no hay datos concretos de despliegue publicados; por tamaño, cualquier GPU consumer con 8 GB o más es suficiente para FP32 en lote 1, y una GPU de 16 GB permite evaluar con más margen de activaciones.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.), ya que el peso del modelo es inferior a 0,4 GB en FP32; no se han documentado pruebas sobre GPUs concretas.
- Opciones de despliegue: la carga recomendada es mediante el módulo Python local incluido en cada subdirectorio de checkpoint, usando el tokenizador oficial con Transformers 4.57.6. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no permite su uso directo en llama.cpp sin conversión a GGUF.
- Latencia y throughput estimados: no disponible; la evaluación usó lote 1 en FP32, lo que implica un régimen de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FranJAndreo/picaro-8192-minigolfo-s101 | 97.516.759 | 1.000 en atención; 8.192 en evaluación | 0,990754 BPB (8.192) y 1,025575 BPB (1.000) en examen v1.2 | Apache-2.0 | Hugging Face, 0 descargas |
| Mindcraft/picaro-minigolfo-s101 (modelo base) | 97.516.759 | 1.000 | No disponible en esta ficha | Apache-2.0 (según el modelo derivado) | Hugging Face, revisión `8c7d3943719edc44598d0414ba0fd42aed7cffb4` |
| Cauce Léxico (EduardGilM) | No disponible | No disponible | No disponible | No disponible | Antecedente citado en la model card |
| NorMuon V4 (maarcoscuesta18) | No disponible | No disponible | No disponible | No disponible | Antecedente citado en la model card |
| Brétema (rubenfb23) | No disponible | No disponible | No disponible | No disponible | Antecedente citado en la model card |

No se dispone de datos de parámetros, contexto, licencia ni benchmarks de los modelos comparables más allá de su mención como antecedentes del proyecto.

## Limitaciones y advertencias

- Ejercicio de benchmaxing declarado: el propio autor advierte de que la ventana de evaluación no estaba fijada en 1.000 tokens en la rama principal al publicar, por lo que las cifras a 8.192 no son directamente comparables con las de otros participantes.
- La ventana de atención de cada capa sigue siendo de 1.000 posiciones; la ampliación a 8.192 afecta al prefijo observable por la copia neural y las continuaciones de sufijos, no a la capacidad de atención nativa. El modelo no fue entrenado para 8.192 posiciones.
- Requiere cargar el módulo Python local de cada checkpoint; no es un modelo directamente desplegable con las herramientas estándar sin trabajo adicional.
- Riesgo de alucinación: no se documenta, pero el modelo no incluye etapas de alineación (RLHF o DPO) descritas en la información disponible.
- Sesgos conocidos: no disponible. Al estar centrado en es, ca, gl y eu, el rendimiento en inglés y en lenguas no peninsulares la lengua peninsular no está acreditado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero conlleva obligaciones de atribución y conservación del aviso de licencia; deben respetarse también las atribuciones a ArthurOstapenko, EduardGilM, maarcoscuesta18 y rubenfb23.
- Ausencia de datos de benchmarking estándar (MMLU, HumanEval, GSM8K): no hay evidencia publicada de capacidades de razonamiento, código o matemáticas.
- No hay capacidades documentadas de tool calling, function calling, agentes ni multimodalidad.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que dificulta estimar su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FranJAndreo/picaro-8192-minigolfo-s101
- Modelo base: https://huggingface.co/Mindcraft/picaro-minigolfo-s101
- Revisión original de pesos: https://huggingface.co/Mindcraft/picaro-minigolfo-s101/tree/8c7d3943719edc44598d0414ba0fd42aed7cffb4
- Reglas del proyecto parametro-golfo: https://github.com/cervanteslabs/parametro-golfo/blob/5e52bbb0f08154569ff429aef1d2dcb3fa1eed3a/README.md#reglas
- PR 99 (condición de ventana de evaluación): https://github.com/cervanteslabs/parametro-golfo/pull/99
- Entrenamiento Pícaro, PR 82: https://github.com/cervanteslabs/parametro-golfo/pull/82
- Código original de Pícaro: https://github.com/ArthurOstapenko/parametro-golfo/tree/b42cb26496d2ceb914bff5284b5f1b9d731e8392/experimentos/picaro
- Commit del lector, exportación y pruebas: https://github.com/FranciscoAndreo/parametro-golfo/commit/68588000e5ed182e872b0eec7c615a24e6c846e2
