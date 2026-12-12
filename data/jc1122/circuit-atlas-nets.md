# jc1122/circuit-atlas-nets

## Resumen

Circuit atlas networks es una coleccion de redes neuronales de pequeno tamano publicada por el usuario jc1122 como material de apoyo del Mechanistic Interpretability Circuit Atlas, un repositorio de investigacion sobre circuitos internos en redes neuronales. No se trata de un modelo de lenguaje generativo, sino de un banco de artefactos experimentales: una base transformer congelada construida a mano (denominada "m2", con nombres de parametros de GPT-NeoX) y un menu de codificaciones tambien escritas a mano, sobre las que se entrena un MLP de una capa oculta para resolver tareas aritmeticas y simbolicas concretas (suma modular, conversion de base, GCD, derivacion, automatas, DPLL, ajedrez basico, etc.).

El objetivo es el estudio de interpretabilidad mecanicista y de fenomenos como el grokking: cada entrada del atlas aisla una tarea con un formato de entrada/salida controlado y se entrena en varios "rungs" (HAND, PART, TRAIN) para poder analizar que circuitos emergen. El repositorio ocupa 40,2 GB e incluye cientos de redes entrenadas con multiples semillas y fracciones de entrenamiento, lo que lo convierte en un corpus de pesos para analisis, no en un modelo para desplegar en produccion.

La relevancia es acotada pero clara para quien investiga circuitos: ofrece pesos reproducibles y comparables entre tareas, con licencia permisiva (CC BY 4.0 para pesos y tarjetas, MIT para el codigo), algo poco habitual en este nicho. No hay pipeline declarado, ni idiomas soportados, ni datos de rendimiento publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer construido a mano (base "m2", nombres de parametros de GPT-NeoX) congelado, mas MLP de una capa oculta entrenado encima; tareas con layouts propios |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (las tareas son aritmeticas y simbolicas, no linguisticas) |
| Licencia | CC BY 4.0 (pesos y tarjetas); codigo del atlas bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La pieza base es "m2", un transformer construido a mano y congelado que emplea la nomenclatura de parametros de GPT-NeoX y se distribuye con su `config.json`. Sobre esa base y sobre un menu de codificaciones tambien escritas a mano se entrena un MLP de una unica capa oculta para cada tarea del atlas. Cada entrada define su propio layout de entrada/salida y sus "rungs": HAND (red construida a mano), PART (parcialmente entrenada) y TRAIN (entrenada). Algunas entradas anaden formatos alternativos, como respuesta directa (A), traza o scratchpad (T), mapa de estados (S) o variantes de orden de bits (MSB/LSB-first).

El entrenamiento se organiza por tareas con barridos de semillas y fracciones de entrenamiento (por ejemplo, 10 semillas con fraccion 0,4/0,6/0,8 en varias entradas), lo que permite estudiar la transicion de memorizacion a generalizacion (grokking). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion de datasets ni el uso de RLHF o DPO; el codigo para reconstruir m2 y el menu, entrenar y analizar esta en el directorio `code/` del repositorio del atlas.

## Capacidades

- Resolucion de tareas aritmeticas y simbolicas acotadas: suma modular (mod 59, mod 97), conversion de base (hex/binario/decimal), suma y resta en base 10 y 2, multiplicacion binaria, division larga y raiz cuadrada.
- Algebra simbolica: derivacion por regla de la cadena, diferenciacion e integracion de polinomios, suma y multiplicacion de polinomios, sistemas lineales sobre cuerpos finitos (F5, F7) y sobre GF(2).
- Automatas y teoria de la computacion: reconocimiento de Dyck-2/Dyck-3, automatas de grupo (paridad, Z3, S3), DPLL sobre 3-SAT y calculo de restos de CRC.
- Tareas de ajedrez basico: mate con rey y torre contra rey, mate en una y mapas de ataque de 64 bits.
- Formatos de razonamiento controlados: respuesta directa, traza o scratchpad, mapa de estados y ejecutores de registros (por ejemplo, STEP con ADD/SHL/REV).
- No se documenta soporte de tool calling, function calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento tipo etiquetas think.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: analizar que circuitos internos emergen en cada tarea comparando los rungs HAND, PART y TRAIN, gracias a que los pesos y las tarjetas son reproducibles.
- Estudio del grokking: usar los barridos de semillas y fracciones de entrenamiento (0,4/0,6/0,8) para medir la transicion de memorizacion a generalizacion en tareas como suma modular o conteo.
- Validacion de tecnicas de analisis de circuitos: probar metodos de atribucion, ablacion o probing sobre redes pequenas con ground truth construido a mano (m2 y el menu de codificaciones).
- Docencia en teoria de la computacion: ilustrar automatas, DPLL o aritmetica modular con redes entrenadas que exponen trazas y estados intermedios en formatos scratchpad.
- Benchmark de generalizacion en longitud: la entrada router-addition incluye generalizacion en longitud, util para estudiar extrapolacion fuera de distribucion.
- Reproduccion de experimentos: reconstruir m2 y el menu desde `code/` (MIT) y reentrenar las redes para verificar resultados del atlas.
- Comparacion de formatos de razonamiento: contrastar respuesta directa frente a scratchpad en tareas como derivacion o sistemas lineales para medir el efecto del formato en el aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 40,2 GB en total, pero corresponde a cientos de redes pequenas, no a un unico modelo grande.
- GPU recomendadas: no disponible. Por el tamano de las redes individuales (MLP de una capa oculta sobre una base transformer pequena), es probable que quepan en GPU consumer, pero no se documenta.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion). El uso previsto es carga directa de safetensors en el codigo de analisis del atlas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (bancos de redes pequenas para interpretabilidad mecanicista) con parametros, contexto y rendimiento documentados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no responde a prompts conversacionales y no debe evaluarse como LLM.
- Las tareas estan acotadas por diseno (por ejemplo, suma mod 59, matrices 3x3 sobre GF(2), mazas 6x6); el rendimiento fuera de esos rangos no esta documentado.
- El repositorio pesa 40,2 GB y contiene cientos de redes; el coste de almacenamiento y de gestion es alto para un uso ocasional.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las redes pueden producir salidas incorrectas fuera de la distribucion de entrenamiento sin senal de incertidumbre.
- Sesgos conocidos: no documentados; al ser tareas formales, el sesgo relevante seria el de los datos sinteticos de cada tarea.
- Licencia: pesos y tarjetas bajo CC BY 4.0 (permite uso comercial con atribucion); el codigo del atlas es MIT. Verificar la atribucion requerida antes de redistribuir.
- No hay pipeline declarado, ni idiomas soportados, ni datos de benchmarks, por lo que no es adecuado como componente de produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/jc1122/circuit-atlas-nets
- Repositorio del atlas: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas
