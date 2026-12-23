# EmogheneAkpomedaye/Qwen3-4B-GGUF-GSQ

## Resumen

Qwen3-4B-GGUF-GSQ es una coleccion de checkpoints GGUF K-Quant del modelo Qwen/Qwen3-4B en los que las asignaciones a la rejilla discreta de cuantizacion se han refinado mediante GSQ (Gumbel-Softmax Quantization). El autor del repositorio es EmogheneAkpomedaye, mientras que la metodologia GSQ procede del laboratorio IST-DASLab (Instituto de Ciencia y Tecnologia de Austria, grupo de Dan Alistarh) y se describe en el articulo arXiv:2604.18556.

El interes practico reside en que GSQ no altera la estructura de bloques ni las escalas del formato K-Quant: solo reoptimiza los valores de los pesos cuantizados dentro de cada bloque. Por tanto, los ficheros son intercambiables por los K-Quant estandar de Qwen3-4B y se ejecutan sin cambios en llama.cpp, Ollama, LM Studio o cualquier runtime que consuma GGUF, con el mismo tamano en disco que el equivalente K-Quant de origen.

El modelo base Qwen3-4B tiene 4.022.468.096 parametros y el repositorio ocupa 3.7 GB. La relevancia actual es que ofrece una via de mejora de precision en cuantizacion de bajo bit (Q2_K, Q4_K, Q6_K) sin necesidad de reentrenar ni de cambiar el stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF K-Quant refinado con GSQ (niveles Q2_K, Q4_K, Q6_K mencionados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (K-Quant estandar en disco) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B, un transformer de 4.022.468.096 parametros. La model card no detalla el numero de capas, dimensiones de atencion, tipo de atencion ni datos de preentrenamiento del modelo base, por lo que esos datos quedan como no disponibles.

El proceso de cuantizacion es un pipeline de post-training quantization (PTQ) en tres fases: se parte de una inicializacion GGUF K-Quant publica, se aplica un refinamiento GSQ con muestreo Gumbel-Softmax sobre las asignaciones discretas de la rejilla y finalmente se reempaqueta el resultado en el mismo formato K-Quant. GSQ relee las asignaciones de rejilla dentro de cada bloque K-Quant, pero no modifica la estructura de bloques, las escalas ni el layout de superbloques. Esto implica que el tamano de fichero coincide con el del K-Quant upstream para el mismo nivel de cuantizacion y que los tipos de bloque que muestra la interfaz de Hugging Face (Q2_K, Q4_K, Q6_K) describen la codificacion en disco, no la precision de ningun estado de optimizador.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen3-4B, aunque la model card no las detalla explicitamente.
- Etiquetas think: el modelo base Qwen3 incorpora modo de razonamiento con etiquetas think; no se confirma en la informacion proporcionada si esta cuantizacion las conserva intactas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible).
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Despliegue en equipos de sobremesa con llama.cpp: los ficheros Q4_K o Q6_K se cargan con el mismo comando que un K-Quant estandar (`./llama-cli -m Qwen3-4B-Q4_K.gguf -p "..."`), lo que permite ejecutar un modelo de 4B en CPU o GPU consumer sin adaptar el pipeline existente.
- Servicio local con Ollama: mediante `ollama run hf.co/ISTA-DASLab/Qwen3-4B-GGUF-GSQ:Q2_K` se obtiene un modelo conversacional de bajo consumo de memoria para prototipos y asistentes personales.
- Evaluacion comparativa de metodos de cuantizacion: al ser un drop-in replacement bit-for-bit compatible con K-Quant, sirve para medir la ganancia de GSQ frente a la cuantizacion estandar en tareas de generacion de texto con el mismo runtime y los mismos hiperparametros.
- Integracion en LM Studio o interfaces graficas GGUF: cualquier aplicacion que consuma GGUF puede cargar estos ficheros sin cambios, lo que facilita pruebas de usuario final en entornos de escritorio.
- Generacion de codigo y asistencia de desarrollo en local: el modelo base Qwen3-4B esta orientado a tareas de codigo y razonamiento; la version GSQ permite mantener esa funcionalidad en equipos con VRAM limitada seleccionando el nivel Q4_K o Q6_K.
- Experimentacion academica con PTQ: el repositorio y el codigo de IST-DASLab permiten reproducir el pipeline GGUF K-Quant init, refinamiento GSQ y reempaquetado para otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repositorio completo ocupa 3.7 GB y los pesos tienen 4.022.468.096 parametros; el nivel Q2_K reduce el peso en disco por debajo del Q4_K y el Q6_K lo aumenta, pero la model card no publica cifras de VRAM por nivel.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: los ficheros GGUF K-Quant de un modelo de 4B son compatibles con GPU consumer de gama media-alta y con inferencia en CPU, pero no se aportan modelos concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime que consuma GGUF. La model card incluye ejemplos de uso con `llama-cli` y con `ollama run`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF-GSQ (este) | 4.022.468.096 | no disponible | GGUF K-Quant refinado con GSQ | apache-2.0 | Drop-in replacement de K-Quant estandar; refinamiento Gumbel-Softmax |
| Qwen/Qwen3-4B | 4.022.468.096 | no disponible | safetensors (modelo base) | apache-2.0 | Modelo original sin cuantizar |
| K-Quant estandar de Qwen3-4B | 4.022.468.096 | no disponible | GGUF K-Quant | apache-2.0 | Misma estructura de bloques, sin refinamiento GSQ |
| Otros modelos de 4B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion proporcionada |

No se dispone de comparativas de rendimiento numerico entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; dependen del modelo base Qwen3-4B y de sus datos de entrenamiento, no documentados en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es una caracteristica comun de los modelos de lenguaje de 4B.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial con atribucion y aviso de licencia; conviene revisar tambien la licencia del modelo base Qwen/Qwen3-4B.
- Caveat de cuantizacion: GSQ solo modifica los valores de los pesos cuantizados; la precision efectiva depende del nivel K-Quant elegido (Q2_K es mucho mas agresivo que Q6_K). Los tipos de bloque mostrados por la interfaz de Hugging Face no indican la precision de ningun estado de optimizador.
- Caveat de identificacion: la model card cita rutas de descarga bajo el espacio ISTA-DASLab, mientras que el repositorio consultado pertenece a EmogheneAkpomedaye; conviene verificar el origen exacto de los ficheros antes de usarlos en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EmogheneAkpomedaye/Qwen3-4B-GGUF-GSQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2604.18556
- Codigo de GSQ: https://github.com/IST-DASLab/GSQ
- Coleccion GSQ: https://huggingface.co/collections/ISTA-DASLab/gsq
