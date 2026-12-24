# cyttic/optionb-kraken-hhdonly-s44

## Resumen

`optionb-kraken-hhdonly-s44` es un modelo de reconocimiento de líneas de texto manuscrito (line recognizer) entrenado con Kraken 7.3 mediante `ketos train` sobre la red VGSL por defecto. El autor, el usuario `cyttic`, lo entrena íntegramente desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), un conjunto de 3.872 líneas de entrenamiento con 949 líneas de validación y 955 líneas de test disjuntas tanto por escritor como por párrafo.

Es relevante en el contexto de evaluación de sistemas de reconocimiento de escritura manuscrita histórica: la model card lo presenta explícitamente como "baseline for review item #12", es decir, una línea base reproducible para revisar resultados previos con un protocolo de partición estricto (selección de parada temprana sobre el 20% de los escritores de entrenamiento, semilla 42, y evaluación única sobre test). El resultado publicado es un CER de 0,0783 y un WER de 0,3205 calculados con `jiwer` sobre texto en bruto.

Publicado bajo licencia CC BY-NC-SA 4.0, no permite uso comercial. La información técnica disponible se limita a la descripción del entrenamiento, por lo que buena parte de las especificaciones no están publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal VGSL (Variable-size Graph Specification Language) por defecto de Kraken 7.3; topología concreta de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de reconocimiento de línea de imagen a texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dataset HHD, presumiblemente escritura latina histórica; no confirmado en la ficha) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | formato nativo de Kraken (`.mlmodel`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL por defecto de Kraken 7.3, invocada con `ketos train` y un tamaño de lote de 16. Kraken es un motor de OCR/HTR basado en redes neuronales recurrentes con capa de alineamiento CTC para la salida de secuencias; la model card no detalla la configuración exacta de capas, dimensiones ocultas ni el número de parámetros.

El entrenamiento parte de pesos iniciales aleatorios ("from scratch") sobre el split `cyttic/hhd-optionb-split`: 3.872 líneas de entrenamiento, 949 líneas de desarrollo y 955 de test. La parada temprana se realiza sobre las 949 líneas de development, asegurando que el 20% de los escritores de entrenamiento quede fuera. La semilla del entrenamiento es 44 y la del split es 42. El mejor modelo se evalúa una única vez sobre test, con partición disjunta por escritor y por párrafo para evitar fuga de datos. El autor reporta CER 0,0783 y WER 0,3205 medidos con `jiwer` sobre texto sin normalizar.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en imagen, salida a texto plano con alineamiento CTC.
- Reconocimiento de escritura histórica o manuscrita de una colección concreta (HHD), no plurilingüe de propósito general.
- Funciona como modelo de línea; para página completa es necesario segmentar previamente las líneas (por ejemplo con `kraken segment`).
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión generales más allá de la transcripción.
- Entrenamiento con parada temprana integrada: al ser un checkpoint final, no requiere reentrenamiento para inferencia directa con `kraken -m`.

## Casos de uso

- Transcripción de colecciones manuscritas históricas: integrar el modelo en un pipeline `kraken segment` + `kraken recognize` para digitalizar líneas de documentos del dominio HHD, con CER en torno al 7,8% en test, lo que permite revisión humana posterior centrada en errores.
- Línea base de comparación para experimentos de HTR: el modelo está diseñado como referencia ("review item #12") frente a la cual medir nuevos modelos o cambios de arquitectura con el mismo split y semillas fijas (42/44).
- Pipeline de investigación reproducible: replicar `ketos train` con las semillas documentadas para validar resultados y estudiar el efecto de cambios en optimización o datos sin alterar la partición.
- Generación de texto de entrenamiento para modelos de lenguaje: transcribir conjuntos de líneas para crear corpus históricos o de dominio que alimenten etapas posteriores de normalización o indexación.
- Evaluación de calidad de digitalizaciones: comparar el CER del modelo sobre lotes concretos de una colección para detectar documentos con escritura anómala o deteriorada que requieran reentrenamiento o ajuste.
- Prototipos de búsqueda en archivos: transcripción aproximada para indexación y búsqueda semántica, donde un WER del 32% es tolerable para recuperación y la revisión humana se concentra en resultados relevantes.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Metodo |
|---|---|---|---|
| CER | 0,0783 | 955 lineas de test (disjuntas por escritor y parrafo) | `jiwer`, texto en bruto |
| WER | 0,3205 | 955 lineas de test (disjuntas por escritor y parrafo) | `jiwer`, texto en bruto |

No se han publicado en la información disponible resultados adicionales de benchmarks ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; al ser una red VGSL de Kraken, el consumo de memoria suele ser de cientos de MB a pocos GB según el modelo, pero no se publican datos concretos.
- GPU recomendadas: no disponible; no se indica modelo de GPU usado en entrenamiento ni en inferencia.
- Encaje en GPU de consumo: no disponible; sin datos de tamaño de pesos ni de memoria no puede confirmarse.
- Opciones de despliegue: Kraken 7.3 mediante CLI (`kraken -m`), API Python de Kraken, y posible exportación a otros formatos propia del ecosistema Kraken; no se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-kraken-hhdonly-s44 | no disponible | Tarea de linea de imagen a texto | CER 0,0783 / WER 0,3205 en test HHD | CC BY-NC-SA 4.0 | Hugging Face (`cyttic/optionb-kraken-hhdonly-s44`) |
| Otros modelos Kraken de HTR | no disponible | no disponible | no disponible | variadas | no disponible |
| Modelos generales de OCR/HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier redistribución derivada debe compartirse con la misma licencia y atribución.
- Dominio muy restringido: entrenado sobre el split HHD concreto (3.872 líneas) y un único tipo de escritura; el rendimiento fuera de ese dominio no está caracterizado.
- WER del 32% en test: la salida requiere corrección humana o normalización posterior, especialmente para palabras largas o datos ruidosos.
- Los resultados se obtienen sobre test disjunto por escritor y párrafo, pero con semillas y partición fijadas por el autor; reproducibilidad depende de acceso exacto al split.
- Repositorio de tamaño 0,0 GB y 0 descargas/me gusta: la model card no detalla el contenido del repo ni el formato exacto de los archivos de pesos distribuidos.
- No se especifican idiomas ni alfabetos soportados; no debe asumirse cobertura plurilingüe.
- Riesgo de sesgo derivado de los escritores y documentos del conjunto HHD: el modelo puede penalizar estilos de escritura ausentes en el entrenamiento.
- Al ser un modelo de línea, los errores de segmentación previa se propagan directamente al resultado final.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-s44
- Split de datos referenciado: `cyttic/hhd-optionb-split` (repositorio de Hugging Face del mismo autor)
- Kraken 7.3 (herramienta de entrenamiento e inferencia): no se incluye enlace en la información proporcionada
- No se encontraron papers, blogs, repositorios de código ni demos adicionales en la información disponible.
