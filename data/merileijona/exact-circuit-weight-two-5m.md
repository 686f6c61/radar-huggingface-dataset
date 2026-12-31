# merileijona/exact-circuit-weight-two-5m

## Resumen

`merileijona/exact-circuit-weight-two-5m` es un modelo de lenguaje de tipo GPT-2 decoder desarrollado por Juhan Merilehto (usuario `merileijona`) como parte del proyecto Exact Circuit Specialists. Se trata de un especialista de 5,25 millones de parámetros entrenado desde cero (seed 41003) para una unica tarea: generar un programa completo en OpenQASM 2.0 que prepare un estado cuantico de peso de Hamming dos sobre cuatro o cinco qubits, con fases especificas por cable.

El modelo recibe un prompt que define el contrato del estado (numero de qubits, conjunto de pares con amplitud no nula y fases firmadas) y emite todas las puertas, cables y parametros del circuito sin mediciones. El interes es investigador: demuestra que un transformer muy pequeno entrenado solo con datos sinteticos puede resolver un contrato de sintesis cuantica exacta con alta tasa de acierto en el formato visto durante el entrenamiento, aunque falla por completo cuando se reformula la descripcion del mismo estado.

Es una research preview alojada en Hugging Face con 0 descargas y 0 likes, publicada el 30 de diciembre de 2026. Por sus limitaciones de formato y la ausencia de licencia declarada, debe considerarse un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder (transformer causal), 6 capas, 4 cabezas, ancho oculto 256, ancho feed-forward 1.024 |
| Parametros totales | 5.253.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones maximas; presupuesto de entrada de 256 tokens incluyendo marcadores y hasta 256 tokens de salida |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; pesos en `safetensors` susceptibles de cuantizar a FP16/BF16/INT8/INT4 con herramientas estandar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible (no declarada en el Hub ni en la model card) |
| Formato de pesos | `safetensors` (libreria `transformers`, pipeline `text-generation`) |

Otros metadatos del Hub: tokenizador BPE a nivel de byte con 1.497 tokens, tamano del repo 0,0 GB, SHA-256 de los pesos `9b3f724bdb824835a5d518f9ce74da3d58bd23a2c9e0487cfb78114387934c93`.

## Arquitectura y entrenamiento

El modelo es un transformer causal estilo GPT-2 con 6 capas, 4 cabezas de atencion, dimension oculta de 256 y capa feed-forward de 1.024 posiciones. Reutiliza el tokenizador BPE de byte del proyecto (1.497 tokens) y decodifica de forma greedy con prefijo BOS, sufijo SEP y parada en EOS. Usa posiciones secuenciales, por lo que las utilidades genericas de generacion de texto pueden alterar los resultados si modifican los marcadores o el formato de entrada.

El entrenamiento partio de pesos aleatorios (seed 41003) y se realizo exclusivamente con datos sinteticos: 8.000 ejemplos del dataset `merileijona/exact-circuit-specialists-gen2-training`, 64.000 sorteos, batch size 32 y 2.000 actualizaciones con AdamW. La funcion de perdida cubre el programa completo y el token EOS. No se documenta RLHF, DPO, SFT adicional ni uso de datos humanos. El verulo de evaluacion es un simulador ideal de statevector que comprueba el primer resultado sin retoques hasta fase global. La card afirma que el runner forma parte del repositorio `juhanimerilehto/exact-circuit-specialists` (etiqueta `v2.0.0-preview.1`) y que el manifiesto `release.json` fija los pesos y las entradas del verificador.

## Capacidades

- Generacion de un programa OpenQASM 2.0 completo con `qelib1.inc`, sin cables extra, sin bits clasicos y sin mediciones, para estados de peso de Hamming dos sobre 4 o 5 qubits.
- Amplitudes uniformes en magnitud para cada par de cables activos; las fases suman sobre los cables ocupados y el primer cable tiene fase cero.
- Fases firmadas con magnitud entre 0,10 y 3,00 radianes y dos decimales.
- Razonamiento de un solo paso, sin cadena de pensamiento declarada ni etiquetas think.
- Generacion de codigo especifico de dominio (cuantico), no codigo generalista.
- Idiomas: ingles unicamente.
- Tool calling y function calling: no disponibles.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Generacion de estados de peso dos como fixture de pruebas unitarias en bibliotecas de simulacion: el modelo puede producir un circuito completo para pares y fases arbitrarias, ahorrando escribir a mano los bloques de puertas y evaluando el parser de la libreria con entradas reales.
- Verificacion de pipelines de sintesis cuantica: usar el modelo como generador de circuitos de referencia y comparar el statevector resultante frente al simulado por el verificador, siempre que el prompt use el formato exacto del contrato.
- Prototipado rapido en entornos docentes de OpenQASM: estudiantes pueden explorar la forma de un programa valido para un contrato concreto y luego examinar manualmente las puertas, cables y fases generados.
- Regresion automatizada de un runner cuantico: los circuitos generados sirven como casos de prueba repetibles para validar que un simulador sigue obteniendo el mismo statevector hasta fase global tras refactorizaciones.
- Investigacion sobre especializacion de LLM por contrato: usar el modelo como linea base de lo que consigue un GPT-2 de 5M entrenado con datos sinteticos exactos frente a modelos mucho mayores con prompting, para medir la brecha entre especializacion y generalizacion.
- Comparacion de estrategias de evaluacion: contrastar la tasa 200/200 de la evaluacion con formato exacto frente a 0/200 con redacciones alternativas para estudiar la robustez a variaciones de prompt en tareas de generacion de codigo.
- Base de experimentos de destilacion o escalado: replicar el entrenamiento con mas datos sinteticos y comparar tasas de exito en los sorteos de confirmacion bloqueados (384/384, 96/96, 96/96 en la card).

## Benchmarks y rendimiento

No hay benchmarks publicos al uso (MMLU, HumanEval, GSM8K). La model card reporta evaluaciones sinteticas de la tarea exacta del modelo:

| Prueba sintetica independiente | Circuitos correctos (primer intento) |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redaccion alternativa sobre los mismos estados | 0/200 |
| Confirmacion independiente bloqueada, formato exacto | 384/384 |
| Primer sorteo posterior (exacto) | 96/96 |
| Segundo sorteo posterior (exacto) | 96/96 |
| Primer sorteo con tres descripciones alternativas y familia indicada | 0/288 |

La card tambien reporta, para el segundo sorteo, un flujo asistido separado con Qwen3.5-9B y revision simulada que alcanzo 288/288 en estilos establecidos, 96/96 en formas previamente probadas y 94/96 en una forma nueva de esta familia, con 39/480 controles nuevos que llegaron a revision entre las diez familias. La confirmacion humana independiente estaba pendiente en el momento de escribir la card. Estos resultados no son comparables con benchmarks estandar y no se han publicado metricas de latencia, throughput ni coste energetico.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en FP16/BF16 (5,25M parametros) y unos 20-30 MB en INT8; la memoria dominante sera la del simulador de statevector para 4-5 qubits (trivial, 2^4 o 2^5 amplitudes complejas).
- GPU recomendadas: ninguna en particular; el modelo cabe sobradamente en cualquier GPU consumer, integrada o incluso en CPU.
- GPU consumer: si, en cualquier tarjeta moderna o embebida; tambien corre en CPU sin problemas.
- Opciones de despliegue: `transformers` (libreria declarada), servidor de inferencia de texto compatible con el pipeline `text-generation` del Hub, y despliegue en CPU o GPU pequena con `llama.cpp` solo si se convierte el modelo a GGUF, cosa no documentada por el autor.
- Latencia y throughput estimados: no disponibles; con 5,25M parametros se espera una generacion de pocos milisegundos a decenas de milisegundos por peticion en GPU consumer, pero el autor no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merileijona/exact-circuit-weight-two-5m | 5,25M | 512 | OpenQASM 2.0 para estados de peso 2 en 4-5 qubits | no disponible | Hub, fecha 2026-12-30 |
| Qwen3.5-9B (usado en flujo asistido de la card) | aprox. 9B (no verificado en detalle aqui) | no disponible | Generacion de codigo general, asistida con revision | no disponible en esta ficha | Hub |
| GPT-2 pequeno (117M) | 117M | 1.024 | Texto generico | MIT (licencia estandar del modelo GPT-2 original) | Hub |
| Modelos de sintesis de circuitos cuanticos basados en optimizacion (p. ej. compiladores con SAT/SMT) | no aplica | no aplica | OpenQASM exacto por busqueda | depende del proyecto | no disponible |

No se han identificado en la informacion proporcionada otros especialistas comparables del mismo rango de parametros ni benchmarks comunes con alternativas. La comparativa con Qwen3.5-9B solo es valida dentro del parrafo asistido del flujo descrito por el autor y no implica paridad funcional.

## Limitaciones y advertencias

- Rigidez de formato: la evaluacion con redacciones alternativas arrojo 0/200 y 0/288, por lo que cualquier cambio en el prompt, los marcadores o el tokenizador puede llevar a fallos sistematicos.
- Sesgo de dominio: entrenado solo con datos sinteticos de un contrato muy estrecho (4-5 qubits, peso 2, fases en rangos concretos); fuera de ese dominio no hay garantia ni evidencia de comportamiento util.
- Riesgo de alucinacion y de circuitos invalidos: el modelo puede generar programas sintacticamente plausibles que no cumplan el contrato; el autor recomienda usar el resultado solo si el estado del verificador es `verified`.
- Paneles finitos: la propia card advierte que los paneles de evaluacion no garantizan exito en otras entradas.
- Licencia no declarada en el Hub ni en la model card: no se puede asumir uso comercial libre sin contactar al autor.
- Uso de decodificacion greedy y posiciones secuenciales: decodificadores alternativos (muestreo, temperaturas altas, reordenacion de tokens) invalidan los resultados.
- Idiomas: solo ingles; los prompts en castellano no estan soportados por la evaluacion publicada.
- Contexto limitado a 512 posiciones: prompts largos o contratos con mas fases se truncaran o fallaran.
- Resultados del flujo asistido con Qwen3.5-9B pendientes de confirmacion humana independiente y basados en un revisor simulado que conoce el objetivo: no deben tomarse como evidencia de calidad de produccion.
- Dependencia de un runner y un manifiesto externos (`release.json` y version `v2.0.0-preview.1`): cambios de entorno pueden romper la reproducibilidad; el autor indica que el entorno de referencia es Windows con CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/merileijona/exact-circuit-weight-two-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (tag `v2.0.0-preview.1`, carpeta `gen2`): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe de resultados y limitaciones (`REPORT.md`): https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
