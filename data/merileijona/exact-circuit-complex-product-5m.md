# merileijona/exact-circuit-complex-product-5m

## Resumen

`exact-circuit-complex-product-5m` es un modelo de generacion de texto de arquitectura GPT-2 decoder-only, desarrollado por el usuario de Hugging Face merileijona dentro del proyecto `exact-circuit-specialists` (gen2, "slot 6 · fit 1"). Con 5.253.376 parametros, esta entrenado desde cero para una unica tarea: generar un programa OpenQASM 2.0 completo y sin mediciones que prepare un estado cuantico producto complejo sobre dos o tres qubits independientes, a partir de una descripcion textual del contrato.

El problema que resuelve es la sintesis exacta de circuitos de preparacion de estado: dado un objetivo descrito en lenguaje natural (angulos polares y fases absolutas en milirradianes), el modelo emite todas las puertas, cables y parametros, y un runner externo verifica la primera respuesta mediante simulacion ideal de vector de estado salvo fase global. Es relevante como caso de estudio de especializacion extrema de un LLM pequeno: en lugar de razonamiento general, se prioriza exactitud verificable en un dominio cerrado.

Se trata de una research preview, no de un modelo de proposito general. Los resultados publicados en la model card muestran 200/200 y 384/384 en paneles sinteticos con formato exacto, pero 0/200 cuando se reformula el enunciado, lo que delimita con precision su regimen de uso valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer autoregresivo) |
| Parametros totales | 5.253.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones en el runner (256 de entrada + hasta 256 de salida); el modelo es de contexto corto |
| Tipos de cuantizacion | no disponible; pesos publicados como safetensors (tamano del repo: 0,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Capas y dimensiones segun la model card: 6 capas, 4 cabezas de atencion, ancho oculto 256 y ancho feed-forward 1024. Tokenizador BPE de bytes propio del proyecto con 1497 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT-2 de 6 capas y 4 cabezas, con ancho oculto 256 y feed-forward de 1024, inicializado desde pesos aleatorios con semilla 41003. La generacion es codiciosa (greedy) a traves de EOS, con BOS prefijado y SEP anadido por el runner, y el especialista opera con posiciones secuenciales (no usa esquemas de posicionamiento sofisticados ni decodificacion especulativa).

El entrenamiento utiliza 8.000 ejemplos sinteticos del dataset `merileijona/exact-circuit-specialists-gen2-training`, sobre 64.000 extracciones (draws), con batch de 32 y 2.000 pasos de AdamW. La funcion de perdida cubre el programa completo mas el token EOS. El dominio de entrenamiento esta estrictamente acotado: dos o tres qubits independientes, angulos polares en 0,100-1,500 o 1,640-3,040 radianes, fases absolutas en 0,100-3,000 radianes, precision en milirradianes. El SHA-256 de los pesos publicados es `af10a7d7614c3708c8df4df6e917bca95e6ecf363e66482016374d94cc6e00cf`.

## Capacidades

- Generacion de programas OpenQASM 2.0 completos con `qelib1.inc`, sin cables extra, bits clasicos ni mediciones, para contratos de estado producto complejo de 2 o 3 qubits.
- Salida estrictamente adherida al formato exacto del enunciado de entrenamiento (enunciados alternativos producen 0/200 de exito segun la model card).
- Especializacion de dominio: sintesis de circuitos con verificacion externa por simulacion ideal de vector de estado salvo fase global.
- Generacion de texto en ingles unicamente; no hay soporte multilingue documentado.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de vision o audio.
- No se documenta un modo de pensamiento dedicado ni etiquetas think en la model card.

## Casos de uso

- Verificacion automatica de contratos de preparacion de estado: el modelo emite el circuito y el runner del proyecto comprueba la salida para decidir si la respuesta es valida; encaja en pipelines de validacion de bibliotecas cuanticas donde se necesita un generador determinista y auditable.
- Generacion de fixtures sinteticos para test de compiladores QASM: al operar sobre 2-3 qubits con precision en milirradianes, permite producir casos de prueba reproducibles y pequenos.
- Investigacion en especializacion de modelos diminutos: 5,25 M de parametros entrenados desde cero sobre 8.000 ejemplos sirven de linea base para estudiar sobreajuste y generalizacion de dominio cerrado.
- Integracion en workflows asistidos con revisores: la model card describe un flujo con Qwen3.5-9B que alcanza 288/288 en estilos establecidos y 95/96 en una forma nueva para esta familia; el especialista puede actuar como generador candidato supervisado por un revisor.
- Educacion y demos de QASM: ejemplo minimo para ensenar la relacion entre angulos polares, fases y puertas en circuitos de 2 y 3 qubits.
- Benchmarking de verificacion formal: comparar tasas de acierto en paneles sinteticos (200/200, 384/384, 96/96) frente a modelos generales de mayor tamano en tareas acotadas.

## Benchmarks y rendimiento

| Prueba sintetica independiente | Circuitos correctos en primera respuesta |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redaccion alternativa sobre los mismos estados | 0/200 |
| Confirmacion independiente bloqueada, exacta | 384/384 |
| Primera extraccion exacta posterior | 96/96 |
| Segunda extraccion exacta posterior | 96/96 |
| Primera extraccion, tres descripciones alternativas con la familia dada | 0/288 |

Los paneles finitos no garantizan exito en otras entradas. En la segunda extraccion, un flujo asistido separado con Qwen3.5-9B y revision simulada obtuvo 288/288 en estilos establecidos, 96/96 en formas ya probadas y 95/96 en una forma nueva de esta familia; de los diez familias, 39/480 controles nuevos llegaron a revision. La confirmacion humana independiente estaba pendiente en el momento de publicar la tarjeta.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 para 5,25 M de parametros, y del orden de decenas de MB en fp16/bf16; el runner exige sin embargo un entorno Windows CUDA propio del proyecto `gen2`.
- GPU recomendadas: cualquier GPU consumer NVIDIA con CUDA (las series RTX 20/30/40 y superiores son suficientes); tambien A100, H100 o L4 por exceso de capacidad.
- Cabe en GPU consumer: si, con amplio margen. La limitacion practica no es la memoria sino el entorno del runner.
- Opciones de despliegue: el flujo principal documentado es el runner del repositorio (`python -m gen2.download` y `python -m gen2.run`). No se documentan recetas de vLLM, llama.cpp, Ollama ni TGI, aunque la tarjeta indica compatibilidad con text-generation-inference y endpoints compatibles por etiquetas del pipeline.
- Latencia y throughput: no disponible. El modelo es de 5,25 M de parametros y 512 posiciones, por lo que la latencia deberia ser muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exact-circuit-complex-product-5m` | 5.253.376 | 512 pos. (runner) | 200/200 y 384/384 en paneles exactos; 0/200 ante reformulaciones | no disponible | Hugging Face, research preview |
| Qwen3.5-9B (asistido, revision simulada) | no disponible | no disponible | 288/288 en estilos establecidos, 95/96 en forma nueva | no disponible | usado como revisor en el proyecto, no distribuido en este repo |
| Modelos GPT-2 pequenos de proposito general | ~5-124 M | 1024 pos. tipico | no disponible para esta tarea | no disponible | ampliamente disponibles |

No hay datos publicados que comparen este especialista con otros generadores de QASM de la misma categoria; la comparativa con Qwen3.5-9B proviene del flujo asistido descrito en la model card y no de una evaluacion directa del especialista solo.

## Limitaciones y advertencias

- Sensibilidad extrema al enunciado: 0/200 con redaccion alternativa y 0/288 con descripciones alternativas de la familia; solo funciona con el formato de prompt exacto de entrenamiento.
- Generalizacion desconocida: la model card advierte que los paneles finitos no garantizan exito en otras entradas; el espacio cubierto se limita a 2-3 qubits y rangos angulares concretos.
- Riesgo de alucinacion en circuitos: el modelo puede producir sintaxis QASM valida pero fisicamente incorrecta; por eso el runner verifica por simulacion de vector de estado salvo fase global. No debe usarse la salida sin verificacion.
- Licencia no disponible: no se puede asumir uso comercial; el repo no declara permisos.
- Solo ingles y sin soporte multilingue documentado; los defaults genericos de text-generation pueden alterar los resultados, ya que el runner requiere BOS/SEP y decodificacion greedy.
- Confirmacion humana independiente pendiente en las mediciones del flujo asistido.
- El entorno de ejecucion documentado es Windows CUDA; la portabilidad a Linux no esta contrastada.
- Entrenamiento sintetico de dominio cerrado con 8.000 ejemplos: no presenta capacidades fuera del contrato de estado producto complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/exact-circuit-complex-product-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (tag v2.0.0-preview.1, directorio gen2): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe y limitaciones: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
