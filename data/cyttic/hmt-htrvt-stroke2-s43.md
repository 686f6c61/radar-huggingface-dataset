# cyttic/hmt-htrvt-stroke2-s43

## Resumen

`cyttic/hmt-htrvt-stroke2-s43` es un modelo de reconocimiento de escritura manuscrita (HTR, *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos («augmentation study») con el prefijo `htr-metrics-transfer`. El checkpoint corresponde a la variante de arquitectura `htrvt`, con la estrategia de augmentación `stroke2` y la semilla 43, tal como indica el autor en la model card.

Se trata de un modelo pequeño (alrededor de 13,8 millones de parámetros según los metadatos del Hub, con un repositorio de 0,1 GB) que usa cabecera CTC y está orientado a transcripción de líneas o textos manuscritos en hebreo (`he`). El autor informa de un CER de 0,0607 y un WER de 0,2775 sobre el conjunto de prueba HHD Option-B, con decodificación greedy y sin modelo de lenguaje.

Su relevancia es acotada y de nicho: sirve como referencia reproducible dentro de un barrido experimental (variantes `stroke2` con semilla fija) más que como modelo listo para producción. La licencia CC BY-NC-SA 4.0 restringe el uso comercial y obliga a compartir igual, lo que también condiciona su aplicación real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: htr, ctc; variante identificada como «htrvt») |
| Parametros totales | 13.821.574 |
| Parametros activos | no es MoE / no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de reconocimiento de texto manuscrito con salida Connectionist Temporal Classification (CTC), según las etiquetas de la model card (`htr`, `ctc`). El identificador interno «htrvt» y la etiqueta de augmentación «stroke2» no vienen acompañados de detalle arquitectónico en la información disponible, por lo que no se especifican número de capas, mecanismo de atención ni mecanismo de trazado de trazos. El número de parámetros (≈13,8 M) es coherente con un encoder de imagen de tamaño moderado seguido de un decodificador CTC.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo («train minus the dev writers»), con la semilla 43. La evaluación se hizo sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje. No se informa del número de tokens, tamaño del corpus, composición del dataset ni si hubo ajuste por RLHF o DPO; dado que es un modelo CTC supervisado, en principio no procede perfilado de preferencias, pero esto no se confirma en la documentación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de escritura, produciendo secuencias mediante decodificación CTC.
- Soporte lingüístico limitado al hebreo (`he`), según la model card.
- Decodificación greedy sin modelo de lenguaje (configuración declarada por el autor).
- Uso como punto de comparación en experimentos de transferencia de métricas de aumento de datos (stroke2, semilla 43).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general ni multimodalidad.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio experimental de augmentación de datos: el checkpoint sirve para medir el efecto de la estrategia `stroke2` con la semilla fija 43 sobre CER y WER en el conjunto HHD Option-B, y compararlo con otras semillas y variantes del mismo estudio.
- Investigación en reconocimiento de escritura manuscrita hebrea: como baseline reproductible con métricas publicadas (CER 0,0607 y WER 0,2775) para validar preprocesado de imágenes y flujos de evaluación CTC.
- Transparencia y replicabilidad en trabajos académicos: al fijar semilla y partición de datos, permite reproducir resultados de un experimento concreto dentro de un repositorio de investigación.
- Pruebas de decodificación CT: el autor declara evaluación con decodificación greedy y sin LM, por lo que puede usarse para cuantificar la ganancia o pérdida de añadir un modelo de lenguaje en el hebreo escrito a mano.
- Filtrado de conjuntos de datos históricos en un entorno no comercial: un HTR pequeño (≈13,8 M de parámetros) puede desplegarse en CPU para revisar y etiquetar imágenes de documentos manuscritos sin dependientes de GPU, siempre que el uso final cumpla la licencia CC BY-NC-SA 4.0.
- Enseñanza y formación técnica: es un caso práctico de pipeline completo de HTR con CTC (preprocesado, entrenamiento, decodificación y cálculo de CER/WER) dentro de un curso de visión por computador aplicada a documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto HHD Option-B, decodificación greedy, sin modelo de lenguaje):

| Modelo | Dataset | CER | WER | Decodificación | LM |
|---|---|---|---|---|---|
| hmt-htrvt-stroke2-s43 | HHD Option-B (test) | 0,0607 | 0,2775 | Greedy | No |
| Otro modelo | — | — | — | — | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de tarea única y no aplican benchmarks de razonamiento o generación de código.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 13,8 M de parámetros, el peso en safetensors ocupa del orden de decenas de megabytes; la VRAM real dependerá de la resolución de las imágenes de entrada y del batch, dato no disponible.
- GPU recomendadas: no se indica ninguna en la documentación. Por tamaño, cualquier GPU consumer contemporánea (por ejemplo RTX 3060, RTX 4060 o RTX 4090) sería sobrada en cuanto a pesos.
- Cabe en GPU consumer: sí, presumiblemente en cualquier GPU consumer, así como en CPU.
- Opciones de despliegue: no disponible. El repositorio solo incluye safetensors; no se referencia soporte para vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de visión con CTC las alternativas habituales serían cargarlo con PyTorch y un pipeline propio de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | CER (HHD Option-B) |
|---|---|---|---|---|---|
| hmt-htrvt-stroke2-s43 | 13,8 M | no disponible | hebreo | CC BY-NC-SA 4.0 | 0,0607 |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no disponible | hebreo | no disponible | no disponible |
| Modelos HTR raíz (p. ej. TrOCR, Kraken) | no disponible en la obtención | no disponible | multilingüe | variable | no disponible |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas; los modelos comparables dentro del mismo repositorio del autor (`cyttic`) u otras configuraciones de semilla no tienen métricas publicadas en la información facilitada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial, exige reconocimiento y obliga a compartir derivados con la misma licencia. Esto descarta su uso en productos que generen ingresos sin autorización adicional del autor.
- Nicho idiomático: solo hebreo (`he`). No es apto para transcripción de manuscritos en español, inglés ni otras lenguas sin reentrenamiento.
- Métricas modestas: un CER de 0,0607 y un WER de 0,2775 implican una tasa de errores por palabra del 27,8 %, insuficiente para transcripción automática de producción sin revisión humana o un modelo de lenguaje de rescoring.
- Evaluación con decodificación greedy y sin LM: los resultados combinan del mejor rendimiento posible solo si se mantienen esas condiciones; la comparación con otros sistemas debe hacerse controlando el decodificador.
- Riesgo de sesgo del escritor: el entrenamiento excluye los escritores del conjunto de desarrollo, lo que evita fuga de datos, pero puede reducir el rendimiento sobre estilos de escritura no vistos.
- Modelo pequeño y de tarea única: no dispone de capacidades de razonamiento, generación libre, tool calling ni agentes, por lo que no debe usarse como sustituto de modelos de lenguaje general.
- No se publican detalles de arquitectura, datos ni proceso de entrenamiento, lo que limita la auditoría técnica y la reproducibilidad fuera del propio estudio.
- Riesgo de alucinación: en un decodificador CTC sin LM el riesgo es de omisiones, inserciones y sustituciones de caracteres más que de contenido inventado, si bien secuencias recurrentes o mal calibradas pueden producir transcripciones plausibles pero incorrectas.
- Advertencia para producción: el modelo no incluye un pipeline de inferencia ni documentación de despliegue; requiere construir el preprocesado de imágenes y el postprocesado CTC.

## Enlaces

- [Hugging Face: cyttic/hmt-htrvt-stroke2-s43](https://huggingface.co/cyttic/hmt-htrvt-stroke2-s43)
- Dataset citado en la model card: `cyttic/hhd-optionb-split` (sin URL directa en la información disponible; se recomienda confirmar en el perfil del autor `https://huggingface.co/cyttic`)
- Resultados detallados: `results.json` (fichero del repositorio del modelo; no se ha facilitado URL directa)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la búsqueda web proporcionada.
