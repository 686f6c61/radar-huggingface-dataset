# merileijona/exact-circuit-single-excitation-5m

## Resumen

`merileijona/exact-circuit-single-excitation-5m` es un modelo de generación de texto de tipo GPT-2 decoder, entrenado desde cero con 5.253.376 parámetros, especializado en una única tarea: escribir programas OpenQASM 2.0 completos y sin mediciones que preparen un estado cuántico de excitación única sobre tres a cinco qubits. El autor es `merileijona` (usuario del Hub asociado al repositorio GitHub `juhanimerilehto/exact-circuit-specialists`) y lo publica como research preview, concretamente como «Slot 8 · Fit 1» de una familia de especialistas de circuitos exactos.

El modelo resuelve un contrato de preparación de estado muy acotado: recibe ángulos polares y fases en décimas de radián (polares entre 0,4 y 2,9; fases absolutas entre 0,1 y 3,0), y genera todas las puertas, hilos y parámetros del circuito. La primera respuesta, sin modificar, se verifica mediante simulación ideal de vector de estado salvo fase global. El interés actual reside en que es un caso extremo de especialización por contrato: un modelo de 5 M de parámetros que alcanza exactitud total en formatos y redacciones fijados, pero cae a 0 % cuando se reformula la descripción del mismo estado, lo que lo convierte en una referencia útil para estudiar generalización sintáctica frente a semántica en modelos pequeños.

El modelo está etiquetado con los tags `quantum-computing`, `openqasm`, `trained-from-scratch`, `research-preview`, `endpoints_compatible` y `region:us`, con licencia no disponible y un registro de 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder (transformer causal), inicializado con pesos aleatorios |
| Parametros totales | 5.253.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones; presupuesto de entrada de 256 tokens (incluidos marcadores) y hasta 256 tokens de salida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Capas / cabezas / dimensión | 6 capas, 4 cabezas, hidden width 256, feed-forward width 1.024 |
| Tokenizador | BPE a nivel de byte propio del proyecto, 1.497 tokens |
| Tarea del pipeline | `text-generation` |
| Tamaño del repositorio | 0,0 GB (según metadatos del Hub) |
| SHA-256 de los pesos | `033a01d3beed8f790509f2f36b0ca0fcfb8da37b6913b2a0215ec8e1c8a334d0` |
| Semilla de inicialización | 41003 |
| Dataset de entrenamiento | `merileijona/exact-circuit-specialists-gen2-training` |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo GPT-2 con 6 capas, 4 cabezas de atención, anchura oculta de 256 y anchura de feed-forward de 1.024, lo que suma 5.253.376 parámetros. Se entrenó desde cero —sin inicialización desde un modelo preentrenado— con semilla 41003 y reutilizando el tokenizador BPE a nivel de byte del proyecto (1.497 tokens). Según la model card, el entrenamiento empleó 8.000 ejemplos sintéticos, 64.000 extracciones (draws), tamaño de lote 32 y 2.000 actualizaciones de AdamW; la pérdida cubre el programa completo y el token EOS. El detalle del optimizador y el orden exacto de extracción se remiten a la ficha del dataset.

El proceso de inferencia forma parte del contrato del modelo: el runner antepone BOS, añade SEP y decodifica de forma codiciosa hasta EOS, con un presupuesto de 256 tokens de entrada (incluidos marcadores) y hasta 256 tokens de salida dentro de 512 posiciones. La model card advierte explícitamente de que este especialista usa posiciones secuenciales y de que los valores por defecto genéricos de `text-generation` pueden alterar las entradas y, con ello, los resultados. No se documenta uso de RLHF, DPO ni búsqueda especulativa; tampoco se describe ninguna innovación arquitectónica más allá de la especialización por contrato y el protocolo de verificación por simulación ideal de vector de estado.

## Capacidades

- Generación de programas OpenQASM 2.0 completos con `qelib1.inc`, sin hilos extra, sin bits clásicos y sin mediciones, para un contrato de excitación única.
- Preparación exacta de estados sobre 3 a 5 qubits con una excitación, recibiendo un par polar/fase (en décimas de radián) por paso; el último hilo recibe la amplitud restante.
- Ángulos polares admitidos en el rango 0,4–2,9 y fases absolutas en 0,1–3,0.
- Salida determinista mediante decodificación codiciosa con BOS/SEP/EOS gestionados por el runner.
- Emisión de puertas, hilos y parámetros numéricos: el modelo no solo describe el circuito, sino que lo escribe entero.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Generación automática de circuitos de preparación de estado en flujos de investigación: el modelo escribe el programa OpenQASM 2.0 completo a partir de la especificación numérica del estado, y el runner valida el resultado con simulación ideal de vector de estado antes de usarlo. Es adecuado porque el contrato de entrada-simulación elimina la ambigüedad en la salida.
- Fixture de regresión en pipelines de CI: la model card incluye un ejemplo público (`single-excitation-example`) pensado como smoke fixture, de modo que cualquier cambio en el entorno de ejecución o en el tokenizador puede detectarse comparando el estado `verified` del resultado.
- Banco de pruebas para estudiar generalización sintáctica: con 200/200 aciertos en formato exacto y 0/200 en redacciones alternativas del mismo estado, el modelo sirve para medir cuánto de una especialización es memorización de plantilla y cuánto es comprensión de la tarea.
- Evaluación de verificación por simulación: al tratarse de un estado de excitación única en 3–5 qubits, la simulación de vector de estado es tratable, por lo que el modelo puede integrarse como caso de prueba en herramientas de validación de compiladores cuánticos.
- Generación de datos sintéticos de entrenamiento para modelos mayores: la familia incluye un dataset sintético asociado (`exact-circuit-specialists-gen2-training`), y este especialista puede actuar como generador de pares petición-circuito para otros modelos.
- Estudio de protocolos asistidos con revisión simulada: la model card reporta un flujo asistido separado con Qwen3.5-9B y revisión simulada, lo que permite usar este especialista como componente de referencia al comparar arquitecturas de verificación.

## Benchmarks y rendimiento

Los resultados publicados corresponden a pruebas sintéticas independientes de generación de circuitos, no a benchmarks generales de lenguaje.

| Prueba sintetica independiente | Circuitos correctos en el primer intento |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redaccion alternativa de los mismos estados | 0/200 |
| Confirmacion independiente bloqueada, formato exacto | 384/384 |
| Primera extraccion exacta posterior | 96/96 |
| Segunda extraccion exacta posterior | 96/96 |
| Primera extraccion con tres descripciones alternativas y la familia proporcionada | 0/288 |

Cada extracción posterior usó 96 estados numéricos nuevos con exclusiones de grupo locales. La model card advierte de que los paneles finitos no garantizan el éxito en otras entradas.

En la segunda extracción, el flujo asistido separado con Qwen3.5-9B y revisión simulada reportó 287/288 en estilos establecidos, 92/96 en formas previamente probadas y 30/96 en una forma nueva para esta familia; el revisor simulado conocía el objetivo. En las diez familias, 39 de 480 controles nuevos llegaron a revisión. La confirmación humana independiente está pendiente. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño de los pesos (5,25 M de parámetros, en el orden de decenas de MB en precisión de 16 bits); no se publican cifras de memoria pico ni de cuantización.
- GPU recomendadas: el repositorio de referencia proporciona un entorno «Windows CUDA» para la versión `v2.0.0-preview.1`, de donde se deduce ejecución en GPU NVIDIA con CUDA; no se especifica modelo de GPU mínimo ni recomendado.
- Cabe en cualquier GPU de consumo de los últimos años, e incluso en CPU, por el reducido tamaño del modelo; no hay datos oficiales de ejecución en consumer GPU concretas.
- Opciones de despliegue: `transformers` (librería declarada) y el runner propio del repositorio (`python -m gen2.run`), que gestiona BOS/SEP/EOS y la decodificación codiciosa. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, pero la model card advierte de que los valores por defecto genéricos de generación de texto pueden cambiar las entradas y los resultados, por lo que se desaconseja usarlo sin el protocolo del runner. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `merileijona/exact-circuit-single-excitation-5m` | 5.253.376 | 512 posiciones (entrada 256 + salida 256) | Especialista en un contrato de circuito cuántico; formato exacto, muy sensible a la redacción | no disponible | Hugging Face, repo GitHub con preview |
| Qwen3.5-9B (usado como asistente en el flujo descrito) | ~9.000 M | no disponible | LLM generalista de propósito amplio; en el flujo reportado actúa como componente asistido de generación/revisión | no disponible en la información proporcionada | Modelo externo citado en la model card |
| Otros especialistas de la familia «exact-circuit-specialists» (los diez familias se mencionan en el reporte) | no disponible | no disponible | Mismo enfoque de especialista por contrato, con rendimientos distintos por familia | no disponible | Repositorio GitHub, etiqueta `v2.0.0-preview.1` |

No se han encontrado en la búsqueda web modelos comparables de la misma categoría (generación de circuitos OpenQASM con modelos de 5 M de parámetros); la única referencia adicional localizada es un artículo de benchmarking de funciones hash ZK-friendly y sistemas de prueba SNARK (`arXiv:2409.01976`), que no es un modelo comparable en parámetros ni en tarea.

## Limitaciones y advertencias

- Fragilidad ante reformulaciones: con 0/200 aciertos en redacciones alternativas de los mismos estados y 0/288 con tres descripciones alternativas, el modelo solo funciona con el formato exacto de la plantilla, por lo que no debe integrarse en interfaces de lenguaje natural sin un reescritor previo al formato canónico.
- El runner es parte del contrato: decodificación codiciosa, BOS/SEP/EOS, presupuesto de 256 tokens de entrada y posiciones secuenciales. Los valores por defecto genéricos de `text-generation` pueden degradar los resultados.
- Los paneles de evaluación son finitos y no garantizan éxito en entradas fuera de ese dominio; la confirmación humana independiente del flujo asistido está pendiente.
- Sesgos conocidos: no se documentan sesgos de contenido, pero el modelo está entrenado exclusivamente con ejemplos sintéticos de un contrato matemático acotado, por lo que no tiene conocimiento general ni capacidades fuera de ese dominio.
- Riesgo de alucinación: puede emitir programas con sintaxis plausible pero estado no equivalente para entradas fuera del dominio de entrenamiento; la model card indica usar el resultado solo cuando el estado es `verified`.
- Limitación de contexto e idioma: 512 posiciones totales y únicamente inglés.
- Restricciones de licencia: la licencia no está disponible, lo que impide asumir permisos de uso comercial o redistribución en producción sin consultar al autor.
- Tamaño del repositorio reportado como 0,0 GB en los metadatos del Hub: conviene verificar la integridad de los archivos frente al SHA-256 publicado antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/merileijona/exact-circuit-single-excitation-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio GitHub (etiqueta `v2.0.0-preview.1`, directorio `gen2`): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe y limitaciones (`REPORT.md`): https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de publicación: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
- Referencia web adicional localizada (no relacionada directamente con el modelo): https://arxiv.org/pdf/2409.01976
