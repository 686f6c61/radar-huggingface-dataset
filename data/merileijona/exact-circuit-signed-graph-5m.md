# merileijona/exact-circuit-signed-graph-5m

## Resumen

`exact-circuit-signed-graph-5m` es un modelo de lenguaje decoder-only de tipo GPT-2, entrenado desde cero por el desarrollador independente merileijona (Juhani Merilehto), especializado en una unica tarea: generar programas completos en OpenQASM 2.0 que preparan un estado grafo (graph state) firmado sobre cinco qubits inicializados en |0>. El modelo recibe una especificacion textual con aristas no dirigidas y vertices con signo estabilizador negativo, y emite todas las puertas, hilos y parametros del circuito sin mediciones.

Se trata de un experimento de investigacion ("research preview", slot 4, fit 1) de 5.253.376 parametros, con seis capas, cuatro cabezas de atencion, ancho oculto de 256 y capa feed-forward de 1.024. Su relevancia no radica en el rendimiento generalista sino en la verificacion formal: el runner del proyecto valida la primera respuesta mediante simulacion ideal de statevector hasta fase global, de modo que el modelo actua como un generador de circuitos comprobables por contrato.

El modelo emplea un tokenizador BPE de bytes propio de 1.497 tokens, presupuesto de 256 tokens de entrada (BOS + prompt + SEP) y hasta 256 tokens de salida dentro de 512 posiciones. Su utilidad practica esta acotada al nicho de sintesis de circuitos cuanticos pequenos y a la investigacion sobre especializacion estricta de LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer denso), 6 capas, 4 cabezas, hidden 256, FFN 1024 |
| Parametros totales | 5.253.376 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 posiciones (hasta 256 tokens de entrada y 256 de salida) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; no se documentan variantes GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura GPT-2 densa con seis capas, cuatro cabezas de atencion, anchura oculta de 256 y capa feed-forward de 1.024, lo que da 5.253.376 parametros. Se inicializo con pesos aleatorios (semilla 41003) y reutiliza el tokenizador BPE de bytes de 1.497 tokens del proyecto, con posiciones secuenciales y sin variantes de atencion acelerada documentadas.

El entrenamiento se realizo sobre 7.998 ejemplos sinteticos del dataset `merileijona/exact-circuit-specialists-gen2-training`, con 64.000 draws, tamano de lote 32 y 2.000 actualizaciones de AdamW. La funcion de perdida cubre el programa completo junto con el token EOS. No se documenta RLHF, DPO ni ajuste por preferencias; el consumo de formato y contrato se aprende directamente de la distribucion sintetica. La innovacion diferencial no esta en el modelado, sino en el protocolo de evaluacion: la salida de primera generacion se valida por simulacion exacta de statevector hasta fase global, lo que convierte la correccion en un criterio binario verificable.

## Capacidades

- Generacion de programas OpenQASM 2.0 completos (con `qelib1.inc`, sin mediciones ni hilos extra) para estados grafo firmados sobre cinco qubits.
- Interpretacion de descripciones en ingles con aristas no dirigidas en orden canonico y vertices con signo estabilizador negativo (3 a 7 aristas).
- Generacion de puertas, parametros e hilos a partir de la especificacion textual, sin copia literal de plantillas en los casos evaluados.
- Decodificacion greedy a traves de EOS, con BOS antepuesto y separador SEP, disenada para ser reproducible.
- Capacidad muy limitada de generalizacion linguistica: funciona con formulaciones exactas de plantilla.
- No soporta tool calling, function calling, razonamiento multi-paso general, vision, audio ni idiomas distintos del ingles.

## Casos de uso

- Verificacion de compiladores cuanticos: el modelo sirve de generador de referencia; el runner contrasta la primera respuesta con simulacion exacta de statevector, de modo que cualquier discrepancia delata un fallo en el pipeline de sintesis.
- Generacion de fixtures de regresion para frameworks de simulacion: permite producir circuitos de estado grafo conocidos y pequeños que se pueden usar como casos de prueba deterministas en CI.
- Investigacion sobre especializacion estricta de LLMs: con 5 millones de parametros demuestra hasta donde se puede comprimir una tarea sintactica con contrato exacto, util para estudiar generalizacion frente a memorizacion de plantilla.
- Prototipado de contratos de especificacion a circuito: sugiere un diseno de DSL textual (aristas + signos) que puede trasladarse a modelos mas grandes para tareas de sintesis cuantica.
- Docencia de computacion cuantica: la salida OpenQASM 2.0 comentada y verificada sirve como ejemplo autocontenido de preparacion de estado grafo en cinco qubits.
- Evaluacion de workflows asistidos: el proyecto documenta un flujo con Qwen3.5-9B y revisor simulado que eleva la tasa de aciertos; el modelo actua como pieza verificable en cadenas de razonamiento asistido.

## Benchmarks y rendimiento

Los resultados disponibles provienen de pruebas sinteticas internas del proyecto, no de benchmarks publicos estandar. La metrica es "circuitos correctos en la primera respuesta", verificados por simulacion exacta de statevector hasta fase global.

| Prueba | Aciertos |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, formulaciones alternativas de los mismos estados | 0/200 |
| Confirmacion independiente bloqueada, exacta | 384/384 |
| Primer draw exacto posterior | 96/96 |
| Segundo draw exacto posterior | 96/96 |
| Primer draw con tres descripciones alternativas (familia facilitada) | 0/288 |
| Flujo asistido separado con Qwen3.5-9B y revision simulada (estilos establecidos) | 288/288 |
| Flujo asistido, formas previamente probadas | 96/96 |
| Flujo asistido, forma nueva de la familia | 96/96 |

En los diez conjuntos de familias, 39 de 480 controles nuevos alcanzaron la revision. La confirmacion humana independiente estaba pendiente en el momento de la publicacion.

## Requisitos de hardware

- Inferencia en CPU o GPU de gama de entrada suficiente: 5,25 millones de parametros ocupan aproximadamente 21 MB en fp32 y unos 10,5 MB en fp16; ademas hay que sumar el vocabulario de 1.497 tokens, practicamente despreciable.
- VRAM estimada: inferior a 1 GB en cualquier precision habitual, sensiblemente por debajo de 100 MB con fp16.
- GPU recomendadas: ninguna en particular; cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, A100, H100). Se documento una instalacion de entorno Windows CUDA para el runner del proyecto.
- Despliegue: el proyecto usa el runner propio `python -m gen2.run`; el repo es compatible con endpoints y text-generation-inference, aunque los defaults genericos de transformers pueden alterar la tokenizacion y romper el contrato (hay que anteponer BOS, anadir SEP, decodificar de forma greedy y ajustar la longitud).
- Latencia y throughput: no disponibles de forma explicita; con 5,25 millones de parametros y contexto de 512 posiciones, la generacion greedy de 256 tokens es del orden de decenas a centenas de milisegundos en GPU y de segundos en CPU, cifras no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exact-circuit-signed-graph-5m | 5.253.376 | 512 posiciones | Generacion de OpenQASM 2.0 para estados grafo firmados de 5 qubits | no disponible | HF + repo GitHub, research preview |
| GPT-2 small | 124.000.000 | 1.024 tokens | Generacion de texto generalista en ingles | MIT (modelo original) | HF, ampliamente disponible |
| Qwen3.5-9B (usado en el flujo asistido del proyecto) | ~9.000.000.000 | no disponible | Razonamiento y generacion general; pieza de revision en ese flujo | no disponible | no disponible en la informacion |

La comparativa no es homogenea: los modelos generalistas no resuelven el contrato exacto sin asistencia externa, y no se conocen alternativas de tamano comparable dedicadas a sintesis de circuitos. En catalogos publicos no se documentan modelos comparables en la misma tarea.

## Limitaciones y advertencias

- Generalizacion linguistica practicamente nula: con reformulaciones alternativas de la misma especificacion los aciertos caen a 0/200 y 0/288. Depende de la plantilla exacta de entrada.
- Los paneles finitos de evaluacion no garantizan exito en entradas distintas; los draws posteriores usaron signos nuevos sobre estructuras ya probadas.
- Riesgo de alucinacion estructural: el modelo puede emitir OpenQASM sintacticamente valido pero semanticamente incorrecto, por lo que es imprescindible aplicar la verificacion por simulacion antes de usar la salida.
- Contrato rigido de inferencia: BOS, SEP, decoding greedy, presupuesto de 256 tokens de entrada y 256 de salida. Los defaults de text-generation de transformers pueden invalidar resultados.
- Licencia no disponible: no se puede confirmar el uso comercial. Antes de integrarlo en producto hay que contactar con el autor.
- Dominio restringido a cinco qubits, entre 3 y 7 aristas y signos estabilizadores; no cubre otros tamanos de registro ni circuitos con medicion.
- Idioma unico: ingles; las entradas en otros idiomas no estan soportadas.
- Estado de investigacion: version preview 2.0.0-preview.1, 0 descargas y 0 likes en el Hub, sin confirmacion humana independiente completa en el momento del informe.
- Hash de pesos SHA-256 documentado: `cbe4232aaab5ce52229983734ae1f9d2b23b22799e75281b8fbabebf10226d26`. No incluye pesos de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/exact-circuit-signed-graph-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (etiqueta v2.0.0-preview.1, carpeta gen2): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe y limitaciones (REPORT.md): https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release (release.json): https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
