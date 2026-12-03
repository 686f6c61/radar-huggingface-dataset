# dennny123/numi

## Resumen

Numi es un modelo de lenguaje extremadamente pequeno (aproximadamente 3,6 millones de parametros) desarrollado por el usuario dennny123, disenado para ejecutarse integramente en una calculadora grafica NumWorks N0120 dentro de una aplicacion externa, sin necesidad de conexion a internet. Su proposito es responder preguntas matematicas en ingles sencillo apoyandose en una herramienta de calculadora: el modelo emite una expresion entre etiquetas calc, la aplicacion la evalua y devuelve el resultado, y el modelo explica la respuesta final.

Arquitectura de tipo decoder estilo Llama con 6 capas, anchura 224, 7 cabezas de atencion que comparten una unica cabeza clave/valor (GQA), feed-forward SwiGLU de 544, RoPE, RMSNorm y embeddings atados. La longitud de contexto es de 256 tokens en el checkpoint original y de 128 en la calculadora. Fue entrenado con aproximadamente 1500 millones de tokens, con un ultimo 30% del entrenamiento consciente de cuantizacion a 4 bits.

Su relevancia radica en demostrar que un modelo de lenguaje con soporte de tool calling y razonamiento aritmetico puede desplegarse en hardware con recursos minimos (una calculadora de gama educativa), lo que lo convierte en un caso practico de interes para investigacion en modelos on-device y en integracion de herramientas externas a muy baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (6 capas, anchura 224, 7 cabezas de atencion con 1 cabeza KV compartida, SwiGLU 544, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | ~3,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (128 en la calculadora) |
| Tipos de cuantizacion | 4 bits (formato propio de calculadora, `numi-q4.bin`, ~2,1 MB); checkpoint PyTorch en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`numi.pt`), binario 4-bit para motor C (`numi-q4.bin`), tokenizer SentencePiece (`tokenizer.model`), `config.json` |

## Arquitectura y entrenamiento

Numi es un transformer decoder de estilo Llama con 6 capas, dimension de modelo 224 y 7 cabezas de atencion que comparten una unica cabeza clave/valor (GQA con 1 cabeza KV). Usa feed-forward SwiGLU de dimension 544, codificacion posicional RoPE, normalizacion RMSNorm y embeddings atados entre entrada y salida. El contexto es de 256 tokens en el checkpoint PyTorch y se reduce a 128 tokens en la calculadora.

El entrenamiento utilizo aproximadamente 1500 millones de tokens, con entrenamiento consciente de cuantizacion a 4 bits durante el ultimo 30% del proceso. Los datos combinan problemas matematicos generados por LLM que se conservaron solo cuando sus pasos de calculadora reproducen la respuesta correcta, preguntas inventadas por LLM conservadas solo cuando una segunda resolucion independiente coincide, ejercicios con plantillas, conversacion corta y texto sencillo en ingles (TinyStories, Wikipedia en ingles simple). El tokenizer es SentencePiece BPE con 3072 tokens y separacion explicita de digitos, lo que facilita la aritmetica simbolica. La innovacion principal es el uso de una herramienta de calculadora externa mediante el protocolo de etiquetas calc y res, que delega el computo numerico al dispositivo y deja al modelo solo la formulacion y la explicacion.

## Capacidades

- Generacion de texto breve en ingles para preguntas matematicas y escolares basicas.
- Razonamiento aritmetico mediante tool calling: emite la expresion entre etiquetas calc, la aplicacion la evalua, inserta el resultado entre etiquetas res y el modelo continua la explicacion.
- Respuestas de conversacion corta y capacidad de indicar cuando una pregunta no es de matematicas.
- Uso de contexto limitado (128 tokens en calculadora) para mantener el hilo de una consulta.
- Capacidad multilingue: solo ingles.
- Sin soporte de vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistencia matematica en calculadora educativa: el modelo se integra en una aplicacion externa de la NumWorks N0120 y resuelve operaciones cotidianas (porcentajes, propinas, conversiones) delegando el calculo en la herramienta y explicando el resultado en lenguaje natural.
- Ensenanza de aritmetica basica: sirve como tutor de apoyo en el propio dispositivo, mostrando el paso de calculo y la explicacion final sin conexion a internet.
- Demostracion de tool calling en hardware minimo: util para investigadores que quieran estudiar protocolos de invocacion de herramientas (etiquetas calc y res) en modelos de pocos millones de parametros.
- Prototipado de modelos on-device: el checkpoint PyTorch y el motor C permiten experimentar con cuantizacion a 4 bits y despliegue en entornos con memoria muy restringida.
- Investigacion en entrenamiento consciente de cuantizacion: el modelo documenta un regimen de QAT en el ultimo 30% del entrenamiento, replicable en otros modelos pequenos.
- Filtrado de consultas no matematicas: el modelo detecta y declara cuando una pregunta queda fuera de su dominio, lo que puede usarse como capa de enrutamiento en asistentes educativos.
- Generacion de ejercicios escolares cortos: a partir de plantillas, puede producir problemas de aritmetica sencillos para practicas en el aula.

## Benchmarks y rendimiento

Resultados publicados por el autor con el motor C exacto a 4 bits sobre preguntas no vistas en entrenamiento:

| Test | Puntuacion |
|---|---|
| Problemas matematicos estandar | 92% |
| Preguntas variadas de la vida diaria y escolares | 67% |
| 30 preguntas cotidianas con redaccion no vista | 63% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cuantizacion 4 bits (archivo `numi-q4.bin` de ~2,1 MB mas tokenizer y estados de ejecucion); el checkpoint PyTorch completo ocupa unos pocos MB.
- GPU recomendadas: no requiere GPU; esta disenado para CPU de calculadora (NumWorks N0120) mediante un motor C.
- Cabe en cualquier GPU consumer e incluso en microcontroladores; no se necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: motor C propio del repositorio de GitHub (formato `numi.nwa` para la calculadora) y carga del checkpoint PyTorch con `train/model.py` para experimentacion en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Numi | ~3,6 M | 256 (128 en calculadora) | Matematicas con tool calling en dispositivo | MIT | Hugging Face y GitHub |
| TinyStories-style modelos | ~1-10 M | variable | Generacion de texto simple en ingles | variable | Hugging Face |
| Modelos de aritmetica simbolica (p. ej. calculadoras neuronales) | variable | no disponible | Calculo directo sin tool calling | variable | variable |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo muy pequeno: solo cubre matematicas y terminos escolares basicos, sin conocimiento general.
- Memoria corta: contexto de aproximadamente 128 tokens en la calculadora, lo que limita conversaciones multi-turno.
- Se confunde con preguntas largas o de redaccion inusual; el rendimiento cae del 92% en problemas estandar al 63% en redaccion no vista.
- Riesgo de alucinacion en la explicacion final aunque el calculo lo realice la herramienta externa.
- Solo soporta ingles; no hay capacidades multilingues.
- Licencia MIT: permite uso comercial, pero el autor no esta afiliado a NumWorks y no se ofrecen garantias.
- No apto para produccion en dominios fuera de la aritmetica basica ni como sustituto de un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/dennny123/numi
- Repositorio GitHub (codigo, app y compilacion): https://github.com/dennisimoo/numi
