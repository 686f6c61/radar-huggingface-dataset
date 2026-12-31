# merileijona/exact-circuit-weighted-branch-5m

## Resumen

`merileijona/exact-circuit-weighted-branch-5m` es un modelo de lenguaje de tipo GPT-2 decoder de 5.253.376 parametros, entrenado desde cero por el autor `merileijona` (proyecto exact-circuit-specialists) y publicado como research preview. Su tarea es muy concreta: dado un contrato de preparacion de estado cuantico con dos amplitudes positivas sobre cadenas de bits distintas en tres a cinco qubits, el modelo genera un programa OpenQASM 2.0 completo y sin mediciones que un runner externo verifica mediante simulacion ideal de statevector hasta fase global.

El modelo no es un asistente generalista: es un especialista sintetico entrenado sobre un unico dataset generado (4.000 ejemplos, 64.000 draws) para una familia de circuitos ("unequal two-branch", slot 5, fit 6 de la generacion 2). Emplea un tokenizador BPE propio de 1.497 tokens y convenciones posicionales personalizadas (alineacion a la derecha de runs binarios de tres a cinco digitos), lo que lo hace incompatible con decodificacion estandar sin el runner del proyecto.

Su relevancia es de investigacion: demuestra que un transformer pequeno entrenado con datos sinteticos puede resolver de forma exacta una tarea verificable de sintesis de circuitos cuanticos, con 384/384 aciertos en una confirmacion bloqueada, aunque con una fragilidad notable ante reformulaciones del prompt (0/200 con redaccion alternativa). Es un caso de estudio sobre especializacion, verificacion automatica y limites de generalizacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder (transformer causal), 6 capas, 4 cabezas, hidden width 256, feed-forward 1.024 |
| Parametros totales | 5.253.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones (presupuesto de entrada de 256 tokens incluyendo marcadores; hasta 256 tokens de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers); el repo no publica GGUF ni otras variantes |
| Tokenizador | BPE propio de 1.497 tokens (byte BPE) |
| Dataset de entrenamiento | merileijona/exact-circuit-specialists-gen2-training (sintetico) |
| Semilla de inicializacion | 41003 |
| SHA-256 de pesos | 52f07a1bc521cda70ad0956c47325eadedb835f1d1a4d6d1326706f2f331d622 |

## Arquitectura y entrenamiento

Se trata de un transformer decoder estilo GPT-2 con 6 capas, 4 cabezas de atencion, anchura oculta de 256 y anchura de feed-forward de 1.024, lo que da un total de 5.253.376 parametros. El modelo parte de pesos aleatorios (seed 41003) y se entrena desde cero, sin fine-tuning sobre ningun modelo base preexistente; el autor indica explicitamente que no se incluyen pesos de Qwen.

El entrenamiento usa 4.000 ejemplos sinteticos del dataset `merileijona/exact-circuit-specialists-gen2-training`, 64.000 draws, batch size 32 y 2.000 actualizaciones de AdamW. La perdida cubre el programa OpenQASM completo mas el token EOS. No se menciona RLHF ni DPO: es entrenamiento supervisado puro sobre datos generados. La innovacion tecnica no esta en la arquitectura, sino en el flujo de verificacion: el prompt se codifica con BOS inicial, SEP final y posiciones personalizadas que alinean a la derecha los runs binarios de tres a cinco digitos (correspondientes a los bit strings de estado), y el runner decodifica de forma gulosa hasta EOS y valida la primera respuesta mediante simulacion ideal de statevector hasta fase global.

La tarea cubre de tres a cinco qubits, dos amplitudes positivas sobre cadenas de bits distintas ordenadas por valor entero, con diferencia en al menos dos wires, y angulos coseno/seno usando la mitad de un angulo k*pi/12 con k de 1 a 11 excepto 6. Qubit 0 es el bit mas a la derecha.

## Capacidades

- Generacion de programas OpenQASM 2.0 completos para una familia concreta de estados cuanticos de dos amplitudes (QASM con `qelib1.inc`, sin cables, bits clasicos ni mediciones adicionales).
- Sintesis de circuitos para 3, 4 y 5 qubits dentro del contrato "unequal two-branch" con parametros k*pi/12 (k en 1..11, excluyendo 6).
- Generacion de todas las puertas, wires y parametros del programa, partiendo del estado cero.
- Cumplimiento estricto de formato cuando el prompt coincide con la redaccion exacta de entrenamiento (200/200 en desarrollo, 384/384 en confirmacion bloqueada).
- Decodificacion determinista (greedy) alineada con las convenciones posicionales custom (runs binarios alineados a la derecha).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Soporte linguistico limitado a ingles y a plantillas concretas; no hay capacidad multilingue demostrada.
- No hay evidencia de generalizacion a reformulaciones del prompt (0/200 con redaccion alternativa en desarrollo; 0/288 en tres descripciones alternativas con la familia indicada).

## Casos de uso

- Generacion de circuitos de preparacion de estado en investigacion cuantica: el modelo sintetiza el programa OpenQASM 2.0 completo para estados de dos amplitudes en 3-5 qubits, que luego se valida con simulacion ideal de statevector hasta fase global antes de usarse.
- Integracion en pipelines de CI para validacion de sintetizadores cuanticos: el runner `gen2.run` ejecuta el modelo y acepta el programa solo si el estado `verified` aparece en `results.json`, lo que permite pruebas automaticas de regresion sobre fixtures publicos.
- Fijacion de referencias (fixtures) en benchmarks de sintesis cuantica: el ejemplo publico `weighted-branch-example` sirve como smoke fixture para comprobar que una instalacion reproduce los resultados esperados.
- Estudio de especializacion estrecha en transformers pequenos: con 5,2 M de parametros y entrenamiento sintetico se puede analizar el equilibrio entre exactitud en distribucion y fragilidad fuera de distribucion (0/200 con redaccion alternativa).
- Evaluacion de tecnicas de prompting estructurado: el caso es util para medir cuanto afectan las convenciones posicionales (alineacion a la derecha de runs binarios) y los marcadores BOS/SEP al rendimiento de un modelo que depende de la plantilla exacta.
- Flujo asistido con un modelo grande: segun el informe del autor, un flujo separado con Qwen3.5-9B y revision simulada alcanzo 288/288 en estilos establecidos y 96/96 en formas ya probadas, lo que sugiere su uso como componente de un sistema de generacion-revision para circuitos cuanticos, pendiente de confirmacion humana independiente.

## Benchmarks y rendimiento

| Prueba sintetica independiente | Circuitos correctos en la primera respuesta |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redaccion alternativa sobre los mismos estados | 0/200 |
| Confirmacion bloqueada independiente, exacta | 384/384 |
| Primer draw posterior exacto | 96/96 |
| Segundo draw posterior exacto | 96/96 |
| Primer draw, tres descripciones alternativas con la familia indicada | 0/288 |

Los dos draws posteriores de 96 estados usaron nuevas combinaciones de anchura o mezcla sobre soportes conocidos a cuatro y cinco wires. Los chequeos extra de tres wires reutilizaron estados conocidos con lenguaje nuevo. El autor advierte que estos paneles finitos no garantizan exito en otras entradas. En el segundo draw, un flujo separado asistido con Qwen3.5-9B y revision simulada obtuvo 288/288 en estilos establecidos, 96/96 en formas ya probadas y 95/96 en una forma nueva de esta familia; de los 480 controles nuevos en diez familias, 39 llegaron a revision. La confirmacion humana independiente esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa: alrededor de 21 MB solo para pesos en fp32 (5.253.376 x 4 bytes), mas overhead de runtime; cuantizado a 8 o 4 bits cabria por debajo de 10 MB, aunque no se publican ficheros GGUF ni cuantizaciones.
- GPU recomendadas: cualquier GPU consumer o incluso CPU domestica es suficiente por tamano; no se especifican A100, H100 ni RTX 4090 porque el modelo es minusculo.
- Cabe en cualquier GPU consumer (GTX, RTX, incluso integradas) y en CPU sin problema; el cuello de botella no es el modelo sino el entorno del runner.
- Opciones de despliegue: el autor distribuye el runner `gen2.download` / `gen2.run` con entorno Windows CUDA para la etiqueta `v2.0.0-preview.1`; el repo declara compatibilidad con `text-generation-inference` y `endpoints_compatible`, pero advierte que los defaults genericos de text-generation pueden alterar las entradas y los resultados por las convenciones posicionales custom.
- Latencia y throughput estimados: no disponibles; el modelo es lo bastante pequeno como para que la latencia dominante sea la del runner y la simulacion de statevector de verificacion, no la decodificacion.

## Comparativa con modelos similares

No hay modelos comparables publicados en la informacion disponible: los especialistas de sintesis OpenQASM con verificacion exacta son una categoria muy nicho y creada ad hoc por este proyecto. Como referencia contextual del propio autor, en el flujo asistido se uso Qwen3.5-9B como modelo revisor/generador de apoyo, pero no es una alternativa equivalente ni se dispone de datos comparativos de parametros, contexto o rendimiento de esa variante en la informacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| exact-circuit-weighted-branch-5m | 5,25 M | 512 | OpenQASM 2.0, familia unequal two-branch | no disponible | Hugging Face, research preview |
| Alternativas de sintesis cuantica generales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fragilidad linguistica severa: con redaccion alternativa del prompt se obtuvo 0/200 en desarrollo y 0/288 con tres descripciones alternativas con la familia indicada; solo funciona con la plantilla exacta de entrenamiento.
- Dependencia de convenciones custom: las posiciones alinean a la derecha los runs binarios de tres a cinco digitos; una decodificacion secuencial estandar omite esa convencion y los defaults genericos de text-generation pueden cambiar resultados.
- Universalidad no demostrada: el autor indica que los paneles finitos (200, 384 y 96 estados) no garantizan exito en otras entradas.
- Alcance muy restringido: solo 3-5 qubits, dos amplitudes positivas en cadenas de bits distintas con al menos dos wires de diferencia, ordenadas por valor entero y angulos k*pi/12 con k de 1 a 11 excepto 6.
- Idioma: solo ingles y plantillas especificas; no hay capacidad multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar con el autor o el repositorio antes de usarlo en produccion.
- Confirmacion humana independiente pendiente en el flujo asistido; parte de los resultados del informe son en revision simulada y no equivalen a validacion humana.
- Naturaleza research preview (v2.0.0-preview.1): sin garantias de estabilidad de API, formato de prompt ni pesos (aunque si se publica un SHA-256 de pesos y un manifiesto de release).
- Riesgo de alucinacion formal: el modelo puede generar programas OpenQASM sintacticamente validos pero incorrectos; por eso el flujo solo acepta el programa cuando la verificacion devuelve estado `verified`.
- Entorno especifico: el runner y su entorno estan publicados para Windows CUDA; otras plataformas pueden requerir adaptacion.
- No incluye pesos de Qwen ni de otros modelos pese a que el informe menciona un flujo asistido con Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/merileijona/exact-circuit-weighted-branch-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (etiqueta de la gen 2): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe y limitaciones: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
