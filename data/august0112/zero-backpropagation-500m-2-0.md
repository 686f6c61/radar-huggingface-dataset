# August0112/Zero-backpropagation-500m-2.0

## Resumen

Zero-backpropagation-500m 2.0 es un modelo de generacion de texto en ingles desarrollado por el usuario August0112, distribuido como una aplicacion de escritorio para Windows x64 que incluye el propio modelo, un cliente de chat y un cliente de terminal. El proyecto se presenta como una aplicacion de chat offline que no requiere instalar Python ni configurar claves de API, y que puede ejecutarse tanto en CPU como en GPU (el autor lo probo en una AMD Radeon AI PRO R9700).

El nombre historico "500m" no describe el numero de parametros densos de esta version: el autor indica que el conteo sigue una convencion propia de 5.691.372 entradas almacenadas entre valores numericos, enlaces, vocabulario, datos de control y metadatos, con anchos distintos. El modelo no utiliza backpropagation en su nombre y se distribuye en ficheros NPZ que solo pueden cargarse con el runtime personalizado incluido, no con Transformers, llama.cpp ni lectores GGUF.

La relevancia de esta ficha es limitada pero informativa: se trata de un experimento independiente con evaluaciones publicadas por el propio autor (bAbI, GSM8K, SVAMP, ASDiv, MATH-500, ARC) y un enfoque poco habitual de despliegue (runtime propio + app de escritorio). No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime personalizado; no se especifica transformer, MoE ni SSM) |
| Parametros totales | No disponible como parametros densos; el autor reporta 5.691.372 entradas almacenadas en NPZ (valores numericos, enlaces, vocabulario, control y metadatos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 100.000 tokens de entrada con recuperacion selectiva (segun el autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | NPZ (Param-Min-2.0.npz y Agent-2.0.npz); no compatible con Transformers, GGUF ni llama.cpp |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. El autor no describe si se trata de un transformer, un modelo recurrentes, un SSM o un diseno hibrido, ni detalla el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset o si hubo tecnicas de alineacion como RLHF o DPO. El nombre del proyecto ("Zero-backpropagation") sugiere un enfoque de entrenamiento sin retropropagacion, pero la model card no lo confirma ni lo detalla.

El unico dato tecnico relevante sobre el diseno es el mecanismo de contexto largo: el autor afirma que la entrada admite hasta 100.000 tokens con "recuperacion selectiva" y que las nueve pruebas de recuperacion construidas a esa longitud pasaron. El modelo se distribuye junto a un runtime propietario que gestiona la inferencia, el calculo de confianza (`:confidence`) y la verificacion cruzada (`:verify`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento sobre historias cortas con hechos explicitos, listas y lineas temporales (tareas tipo bAbI).
- Aritmetica basica y problemas de matematicas de primaria (GSM8K, SVAMP, ASDiv).
- Generacion de codigo Python limitada: el autor reporta 2.630 ejercicios superados de familias de funciones conocidas sobre 44.882 llamadas, y 5 de 154 tareas HumanEval elegibles y 15 de 401 tareas MBPP saneadas elegibles.
- Soporte de herramientas opcionales: calculadora local, comprobaciones de sintaxis y exportacion de proyectos (modo Studio), y busqueda en Wikipedia con un espacio de trabajo de ejemplo (modo Tools).
- Comandos de control en el chat: `:confidence`, `:verify`, `:new`, `:quit`, `:nn`, `:export`.
- Capacidad de recuperacion selectiva en contextos de hasta 100.000 tokens.
- No se mencionan capacidades de vision, audio, tool calling estandar (function calling) ni agentes multi-paso fuera de los modos Studio y Tools descritos.

## Casos de uso

- Chat offline en escritorio Windows: el paquete incluye ejecutable y clientes de escritorio y terminal, por lo que puede usarse sin conexion y sin instalar Python ni configurar claves de API, adecuado para entornos con restricciones de red.
- Resolucion de puzles de lectura y seguimiento de estado: el modelo responde correctamente a preguntas de tipo "donde buscara Sol la gorra primero" y "donde esta realmente", lo que permite usarlo en demos educativas de teoria de la mente y seguimiento de creencias.
- Practica de aritmetica y problemas verbales sencillos: con un 20,02% en GSM8K y un 43,50% en SVAMP, es util como asistente de refuerzo en problemas de primaria, no como calculadora fiable.
- Generacion y verificacion de codigo Python para aprendizaje: el modo Studio permite construir un MLP en Python puro, verificar sintaxis y exportar el proyecto como ZIP, lo que sirve para prototipos docentes.
- Recuperacion sobre documentos largos: la ventana de 100.000 tokens con recuperacion selectiva permite hacer preguntas sobre textos extensos, aunque el autor advierte que la muestra de pruebas es pequena.
- Evaluacion de tecnicas de inferencia sin backpropagation: investigadores interesados en enfoques alternativos de entrenamiento pueden usar el modelo y sus resultados publicados como referencia reproducible.
- Busqueda asistida con Wikipedia: el modo Tools permite consultar temas y mantener un espacio de trabajo en memoria, util para exploracion rapida de conceptos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mediciones del desarrollador, con herramientas desactivadas, una respuesta por pregunta y sobre conjuntos previamente usados):

| Evaluacion | Version 1.7 | Version 2.0 | Aciertos en 2.0 |
|---|---:|---:|---:|
| bAbI English reading sample | 53,00% | 68,00% | 1.360 / 2.000 |
| GSM8K | 18,50% | 20,02% | 264 / 1.319 |
| SVAMP | 42,40% | 43,50% | 435 / 1.000 |
| ASDiv numeric subset | 51,15% | 50,91% | 1.065 / 2.092 |
| MATH-500 | 7,40% | 7,60% | 38 / 500 |
| ARC Easy | 45,33% | 45,33% | 1.077 / 2.376 |
| ARC Challenge | 29,69% | 29,69% | 348 / 1.172 |

Notas del autor: la muestra de bAbI usa 100 preguntas de cada una de 20 tareas sinteticas; ASDiv incluye solo preguntas con respuesta numerica soportada; GSM8K gano 35 respuestas correctas y perdio 15; ASDiv perdio cinco respuestas correctas en total.

En codigo Python, el autor reporta 2.630 ejercicios superados de familias de funciones conocidas sobre 44.882 llamadas, y en tareas mas amplias solo 5 de 154 tareas HumanEval elegibles y 15 de 401 tareas MBPP saneadas elegibles, cifras sin cambios respecto a 1.7. El evaluador restringido acepta solo un subconjunto de Python y aserciones, por lo que estas cifras no son comparables con pass@1 oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo pesa 14.358.877 bytes entre los dos ficheros NPZ, por lo que el requisito de memoria es muy bajo en comparacion con modelos densos de cientos de millones de parametros.
- GPU recomendadas: el autor probo la version acelerada en una AMD Radeon AI PRO R9700; no se indican requisitos minimos ni compatibilidad con NVIDIA.
- Cabe en GPU de consumo: si, dado el tamano de los pesos (unos 14 MB), aunque no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente el runtime personalizado incluido en el ZIP de Windows x64 (ejecutables `Run-Param-Min-2.0-Window.cmd`, `Run-Param-Min-2.0.cmd`, `Run-Studio-2.0-Window.cmd`, `Run-Tools-2.0-Window.cmd`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada. El autor solo compara la version 2.0 con su propia version 1.0 (ver tabla de benchmarks). Como referencia estructural, los modelos de ~500M parametros en ingles (por ejemplo, la familia Qwen2.5-0.5B o SmolLM2-360M) ofrecen despliegue estandar en Transformers y GGUF, pero no se han encontrado datos que permitan una comparacion directa con este modelo.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zero-backpropagation-500m 2.0 | 5.691.372 entradas NPZ (convencion propia) | Hasta 100.000 tokens (recuperacion selectiva) | No disponible | NPZ + runtime propio | Hugging Face, ZIP Windows x64 |
| Alternativas de ~500M en ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles.
- El rendimiento en matematicas y programacion es bajo: 20,02% en GSM8K, 7,60% en MATH-500 y 5 de 154 tareas HumanEval elegibles. El propio autor advierte que los problemas verbales y las peticiones de programacion no familiares siguen siendo dificiles.
- Riesgo de alucinacion: el autor indica que la aplicacion "puede seguir equivocandose" aunque describa las comprobaciones que puede hacer.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- Los ficheros NPZ no pueden cargarse con Transformers, GGUF ni llama.cpp: el modelo queda ligado a un runtime propietario y a Windows x64.
- El ejecutable de Windows no esta firmado; el autor recomienda verificar el SHA-256 con `Get-FileHash`.
- El modo Tools puede enviar consultas de busqueda fuera del dispositivo; el autor recomienda no incluir informacion privada.
- El codigo generado en modo Studio debe revisarse antes de ejecutarse; el ejemplo del MLP no tiene significado predictivo aprendido.
- La evaluacion de contexto largo se basa en nueve pruebas construidas, muestra insuficiente para inferir razonamiento sobre libros completos.
- El nombre "500m" es historico y no refleja el numero de parametros densos de esta version.
- No hay descargas ni likes registrados en Hugging Face en el momento de la consulta, lo que limita la validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0
- Descarga Windows x64: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/resolve/main/Zero-backpropagation-500m-2.0-Windows-x64.zip?download=true
- Ejemplos (22 turnos): https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/blob/main/EXAMPLES.md
- Resultados completos: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/blob/main/RESULTS.md
- Checksums SHA-256: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/blob/main/SHA256SUMS.txt
- Pesos Param-Min-2.0.npz: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/resolve/main/Param-Min-2.0.npz
- Pesos Agent-2.0.npz: https://huggingface.co/August0112/Zero-backpropagation-500m-2.0/resolve/main/Agent-2.0.npz
- Version anterior 1.0: https://huggingface.co/August0112/Zero-backpropagation-500m-1.0
