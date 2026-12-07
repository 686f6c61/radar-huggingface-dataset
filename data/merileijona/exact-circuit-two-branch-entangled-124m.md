# merileijona/exact-circuit-two-branch-entangled-124m

## Resumen

El modelo `merileijona/exact-circuit-two-branch-entangled-124m` es un decodificador de estilo GPT-2 con 124.428.416 parametros, entrenado desde cero por el autor independiente merileijona (Juhani Merilehto). Su unica funcion es transformar una peticion en ingles completamente especificada en un programa OpenQASM 2.0 completo y sin mediciones, para circuitos cuanticos de dos a cinco qubits con dos ramas de base explicitamente ordenadas y una fase relativa en la segunda rama. No es un modelo de proposito general: es un especialista de dominio entrenado sobre datos sinteticos y pensado para integrarse en un harness de verificacion concreto.

El modelo pertenece a una linea de "especialistas de circuito exacto" que parte de inicializacion aleatoria (no de un modelo preentrenado) y se libera como candidato 21 de esa familia. La relevancia practica es limitada pero clara: demuestra que un transformer pequeno puede aprender a emitir texto estructurado de un DSL tecnico (OpenQASM) con alta exactitud cuando el formato de entrada y el vocabulario estan fijados, y que la verificacion externa del resultado es parte del diseno, no un anadido.

La model card es muy explicita sobre el alcance: las metricas (797/800 en el panel sintetico emparejado, 13.789/13.800 en el panel compartido fijo, 1.094/1.100 en el panel de layout final) corresponden a paneles sinteticos de desarrollo y confirmacion, y la puerta original de cero errores no se supero. El checkpoint se acepto con su rendimiento medido, no con el objetivo inicial. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo GPT-2 (segun tags y model card) |
| Parametros totales | 124.428.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor recomienda decodificacion greedy en CUDA) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 0.5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | merileijona/exact-circuit-specialists-training |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

La model card describe el modelo como un "GPT-style decoder" de 124M parametros, lo que encaja con la familia GPT-2 (vocabulario BPE, atencion causal, capas pre-norm). El autor menciona "native byte-BPE transport", es decir, que la entrada y la salida se transportan como bytes BPE nativos dentro del harness de referencia, y que la decodificacion recomendada es greedy sobre CUDA. No se detallan el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, por lo que esos datos quedan como no disponibles.

El entrenamiento parte de inicializacion aleatoria (no hay preentrenamiento general previo) y se realiza sobre el dataset sintetico `merileijona/exact-circuit-specialists-training`, en la rama `two-branch-entangled`. No se especifica el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF, DPO o ajuste por preferencias; dado el caracter determinista del dominio, es plausible que el entrenamiento sea puramente supervisado sobre pares peticion-respuesta, pero la model card no lo confirma. La innovacion tecnica destacable no esta en la arquitectura sino en el contrato de uso: el harness compara el primer circuito generado con el estado ideal solicitado salvo fase global, y solo devuelve el circuito si la verificacion pasa; en caso contrario lo retiene.

## Capacidades

- Generacion de programas OpenQASM 2.0 completos y sin mediciones a partir de una peticion en ingles plenamente especificada.
- Manejo de circuitos de dos a cinco qubits con dos ramas de base explicitamente ordenadas y una fase relativa en la segunda rama.
- Restricciones estructurales aprendidas: las ramas deben diferir en al menos dos cables, no compartir bits a uno, y usar el qubit 0 como menos significativo.
- Todos los qubits parten de cero; el modelo asume radianes y la inclusion de `qelib1.inc`.
- Transporte byte-BPE nativo y decodificacion greedy recomendada por el autor.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento general fuera del dominio.
- No tiene capacidades de vision, audio ni thinking mode.
- Multilingue: solo ingles.

## Casos de uso

- Generacion de circuitos de referencia para tests de simuladores cuanticos: el modelo produce un OpenQASM 2.0 que el harness verifica contra el estado ideal, lo que permite usarlo como generador de casos de prueba controlados en pipelines de CI de librerias como Qiskit o Cirq.
- Docencia de computacion cuantica: dado un enunciado en ingles con dos ramas y una fase relativa, el modelo devuelve el circuito correspondiente, util para material didactico donde el estudiante compara su solucion con la generada y verificada.
- Prototipado rapido de circuitos de entanglement de dos ramas: para experimentos que requieren preparar estados concretos con fase relativa en la segunda rama, el modelo evita escribir el QASM a mano.
- Generacion de datasets sinteticos etiquetados: el par peticion-circuito verificado puede servir para entrenar o evaluar otros modelos o heuristicas de sintesis de circuitos.
- Verificacion de herramientas de traduccion lenguaje natural a QASM: el modelo actua como oraculo de referencia en el subconjunto de dos ramas entrelazadas, comparando la salida de la herramienta con la del especialista.
- Integracion en el harness del autor: el flujo recomendado es usar el repositorio `exact-circuit-specialists`, que aporta el formato de entrada aceptado, el transporte byte-BPE y la verificacion; el modelo no esta pensado para usarse con un pipeline generico de transformers sin ese contrato.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre paneles sinteticos propios:

| Panel | Resultado | Notas |
|---|---|---|
| Panel sintetico emparejado fresco | 797/800 | Evaluacion de desarrollo |
| Panel compartido fijo | 13.789/13.800 | Evaluacion de confirmacion |
| Panel de layout final | 1.094/1.100 | Evaluacion de cierre |
| Puerta original de cero errores | fallida | El checkpoint se acepto con su rendimiento medido |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son especificas del dominio y de los paneles del autor; no son comparables con benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones y cache KV; en fp16 o bf16 baja a unos 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en CPU para inferencia puntual.
- El autor recomienda decodificacion greedy en CUDA; no se documentan requisitos especificos de GPU de datacenter (A100, H100) porque el modelo no los necesita.
- Opciones de despliegue: transformers con el harness del autor; llama.cpp u Ollama requeririan conversion a GGUF, no documentada. El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, pero el formato de entrada del harness no es el de un pipeline generico.
- Latencia y throughput: no disponibles. Por tamano, la inferencia es de milisegundos a decimas de segundo por peticion en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: se trata de un especialista de dominio entrenado desde cero sobre un DSL concreto, sin equivalentes publicos conocidos en el mismo subconjunto (OpenQASM 2.0, dos ramas entrelazadas, dos a cinco qubits). Como referencia de categoria, se puede comparar con modelos de generacion de codigo de tamano similar, pero la tarea no es la misma.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| exact-circuit-two-branch-entangled-124m | 124,4M | no disponible | OpenQASM 2.0 de dos ramas | no disponible |
| GPT-2 124M | 124M | 1.024 tokens | Texto general | MIT (upstream) |
| Modelos de generacion de codigo de ~100-200M | ~100-200M | variable | Codigo general | variable |

La comparacion con GPT-2 solo sirve para situar el tamano y la arquitectura; el especialista no compite en capacidades generales.

## Limitaciones y advertencias

- Dominio muy restringido: solo dos a cinco qubits, dos ramas de base explicitamente ordenadas, fase relativa en la segunda rama, ramas que difieren en al menos dos cables y sin bits a uno compartidos.
- Solo acepta el formato de entrada exacto del harness; un pipeline generico de transformers puede producir una respuesta distinta o incorrecta.
- Solo ingles.
- Las metricas son sobre paneles sinteticos del autor; el propio autor advierte que hardware y peticiones arbitrarias en lenguaje natural necesitan su propia evaluacion.
- La puerta original de cero errores no se supero: hay una tasa de fallo residual de aproximadamente 0,4 % en el panel emparejado y 0,08 % en el panel compartido, que en produccion debe cubrirse con la verificacion del harness.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinacion estructural: fuera del subconjunto soportado el modelo puede emitir QASM sintacticamente valido pero incorrecto; la verificacion contra el estado ideal es imprescindible.
- Sin datos de sesgos, contexto maximo ni comportamiento fuera de distribucion.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/merileijona/exact-circuit-two-branch-entangled-124m
- Repositorio del harness: https://github.com/juhanimerilehto/exact-circuit-specialists
- Informe tecnico: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/main/REPORT.md
- Dataset de entrenamiento (rama two-branch-entangled): https://huggingface.co/datasets/merileijona/exact-circuit-specialists-training/tree/de570d29e3ceb2c8b729151ed14e082ce9762aa3/two-branch-entangled
- Benchmark publico de reproducibilidad: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-benchmark
