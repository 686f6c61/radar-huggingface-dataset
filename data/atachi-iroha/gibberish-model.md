# atachi-iroha/gibberish-model

## Resumen

Gibberish Model es un modelo de lenguaje de caracteres (character-level GPT) entrenado desde cero por el usuario atachi-iroha. Su proposito es deliberadamente generar texto incoherente con apariencia formal en chino: el corpus de entrenamiento consiste en 200.000 frases de pseudo-chino generadas por programa, con bloques de palabras desordenados y sintaxis destruida. El modelo no conoce ningun hecho real y su salida es enteramente alucinada, lo cual constituye su unica funcionalidad declarada.

Arquitectonicamente es un transformer decoder-only de 6 capas, 6 cabezas de atencion y dimension de modelo de 384, con una ventana de contexto de 256 tokens y un vocabulario de 134 caracteres. El entrenamiento se realizo en Kaggle con dos GPU Tesla T4 durante 30.000 pasos (aproximadamente 41 minutos), alcanzando una perdida final de 0,631.

Su relevancia es mas educativa o experimental que practica: sirve como ejemplo minimo reproducible de un pipeline completo de entrenamiento de un GPT a nivel de caracter, incluyendo generacion sintetica de corpus y scripts de entrenamiento e inferencia. No es un modelo apto para tareas de comprension, generacion factual ni produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, character-level GPT |
| Parametros totales | no disponible (pesos de 42 MB en `gibberish.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (pseudo-chino generado sinteticamente); no disponible para otros idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch (`gibberish.pt`, 42 MB, incluye vocabulario y configuracion) |

Otros datos declarados: 6 capas, 6 cabezas de atencion, dimension 384, vocabulario de 134 simbolos.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica de 6 capas y 6 cabezas con dimension oculta de 384, operando a nivel de caracter con un vocabulario de 134 simbolos y una ventana de contexto de 256. No se han documentado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, MoE u otras).

El entrenamiento se llevo a cabo sobre un corpus generado programaticamente de 200.000 frases de pseudo-chino, construidas mediante la mezcla aleatoria de bloques de palabras y la destruccion de la sintaxis. Se ejecuto en Kaggle con dos Tesla T4 durante 30.000 pasos, aproximadamente 41 minutos, con una perdida final de 0,631. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; el objetivo del entrenamiento es precisamente producir texto formalmente plausible pero factualmente vacio.

## Capacidades

- Generacion de texto a nivel de caracter en pseudo-chino con apariencia de oracion formal.
- Produccion deliberada de contenido alucinado e incoherente (funcionalidad principal declarada).
- Generacion condicionada por prefijo mediante el script `generate.py`.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de vision, audio o modo de razonamiento.
- No dispone de etiquetas think ni de modos especiales de inferencia.

## Casos de uso

- Demostracion educativa de un pipeline completo de entrenamiento de un GPT a nivel de caracter: el repositorio incluye `train_gibberish.py` con generacion de corpus y bucle de entrenamiento, util para ensenar los fundamentos de un transformer sin depender de modelos preentrenados.
- Generacion de texto de relleno o "lorem ipsum" en chino para maquetas de interfaz: el modelo produce cadenas con apariencia de texto chino formal que no contienen informacion real, adecuadas para prototipos visuales.
- Pruebas de robustez de pipelines de procesamiento de lenguaje: util para verificar como se comportan tokenizadores, filtros de calidad o clasificadores de contenido ante entradas sin sentido pero formalmente bien formadas.
- Investigacion sobre deteccion de alucinaciones: al generar sistematicamente texto factualmente vacio, sirve como caso de control negativo en experimentos de evaluacion de veracidad.
- Benchmarking de infraestructura de inferencia ligera: con 42 MB de pesos y contexto de 256, permite medir latencia y throughput de frameworks en un modelo minimo sin coste de GPU.
- Generacion de datos sinteticos negativos para entrenar clasificadores de spam, ruido o contenido de baja calidad en chino.
- Ejercicios de interpretabilidad a pequena escala: la combinacion de 6 capas, vocabulario de 134 simbolos y corpus sintetico controlado facilita analisis de atencion y representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida final de entrenamiento (aproximadamente 0,631 tras 30.000 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 42 MB en `gibberish.pt` y el contexto maximo es de 256 caracteres.
- GPU recomendadas: cualquier GPU consumer es sobrada; el entrenamiento se realizo en dos Tesla T4 en Kaggle.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas) y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `generate.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato de pesos es `gibberish.pt`, no GGUF ni safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible. Como referencia de categoria, se trata de un modelo de juguete de 42 MB y contexto 256, muy por debajo de cualquier LLM de proposito general.

## Limitaciones y advertencias

- El modelo no conoce ningun hecho real: toda su salida es alucinada por diseno.
- El corpus de entrenamiento es pseudo-chino generado por programa con sintaxis destruida; el modelo no produce chino gramatical ni significativo.
- Contexto muy limitado (256 caracteres), lo que impide conversaciones multi-turno o documentos largos.
- Vocabulario de 134 simbolos: no cubre el chino real ni otros idiomas.
- No se documentan sesgos especificos, pero al derivar de un corpus sintetico no existe control de sesgo alguno.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente de que no debe tomarse en serio ("拿去玩，别拿它当真").
- No es apto para produccion, atencion al cliente, generacion de codigo ni ninguna tarea que requiera fiabilidad factual.
- No se documenta cuantizacion ni formatos alternativos de pesos para despliegue optimizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atachi-iroha/gibberish-model
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
