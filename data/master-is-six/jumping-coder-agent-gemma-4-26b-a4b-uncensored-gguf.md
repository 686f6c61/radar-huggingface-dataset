# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo base master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un modelo de arquitectura Mixture of Experts (MoE) derivado de la familia Gemma 4. El modelo cuenta con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y, segun la model card, activa solo unos 4 mil millones por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. Esta publicacion concreta la realiza el usuario master-is-six y su aportacion principal es ofrecer una linea de cuantizaciones calibradas con imatrix orientadas a hardware de consumo.

El modelo esta especializado en generacion de codigo y uso como agente con tool calling, y se presenta explicitamente como "uncensored", es decir, sin el alineamiento de rechazo tipico de los modelos comerciales. Segun los datos declarados por el autor, alcanza un 90,0% en Tool-Call JSON, un 97,0% en HumanEval y 0 de 12 rechazos en su bateria de pruebas de rechazo. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha radica en que combina tres factores poco habituales: arquitectura MoE con solo 4B activos, cuantizaciones que caben en GPUs de consumo (desde 11,54 GiB en IQ3_M hasta 25,02 GiB en Q8_0) y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. Todo ello con un enfoque declarado hacia agentes y codigo, lo que lo hace candidato para pipelines de automatizacion locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Gemma 4 |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2B) |
| Parametros activos | aproximadamente 4B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mmproj-F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix y mmproj separado para vision) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias.

La innovacion tecnica destacable de esta publicacion es el uso de calibracion imatrix para generar las cuantizaciones GGUF, un metodo que ajusta los pesos cuantizados usando estadisticas de activaciones sobre un corpus de calibracion, lo que suele mejorar la calidad respecto a cuantizaciones sin calibrar, especialmente en modelos MoE. Ademas, se incluye un fichero mmproj-F16 separado que actua como proyector multimodal, necesario para habilitar la entrada de imagenes en llama.cpp. La model card no aporta informacion sobre innovaciones arquitectonicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de codigo: la model card declara un 97,0% en HumanEval, lo que indica competencia alta en tareas de programacion.
- Tool calling y function calling: declarado un 90,0% en Tool-Call JSON, con salida estructurada en JSON para invocacion de herramientas.
- Comportamiento de agente: el nombre del modelo y las etiquetas "agent" y "tool-calling" indican orientacion a flujos multi-paso con uso de herramientas.
- Capacidad multimodal de entrada: pipeline image-text-to-text y fichero mmproj incluido, lo que permite procesar imagenes junto con texto.
- Modo "uncensored": el autor declara 0 de 12 rechazos en su bateria de pruebas, lo que implica menor tendencia a declinar peticiones.
- Razonamiento y matematicas: no se aportan datos especificos en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: con un 97,0% declarado en HumanEval, el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o sugerir parches, ejecutandose localmente en GGUF mediante llama.cpp.
- Agentes de automatizacion con tool calling: su 90,0% en Tool-Call JSON permite construir agentes que invoquen APIs, consulten bases de datos o ejecuten comandos de forma estructurada, con salida JSON parseable.
- Asistente de desarrollo en IDE local: al caber en GPUs de consumo en cuantizaciones IQ3_M o Q4_K_M (11,54 y 15,64 GiB), puede desplegarse en una estacion de trabajo para autocompletado y chat de codigo sin enviar datos a la nube.
- Procesamiento de documentacion tecnica con imagenes: gracias al pipeline image-text-to-text y al proyector mmproj, puede extraer informacion de capturas de pantalla, diagramas o documentacion escaneada junto con texto.
- Automatizacion de tareas de refactorizacion: con contexto de agente y capacidad de codigo, puede encadenar pasos de analisis, edicion y verificacion sobre repositorios, siempre que la ventana de contexto lo permita (dato no disponible).
- Despliegue en entornos con requisitos de privacidad: la licencia Apache 2.0 y el formato GGUF permiten ejecucion totalmente local en hardware propio, util en sectores regulados donde no se puede usar APIs externas.
- Escenarios que requieren baja tasa de rechazo: el caracter "uncensored" declarado lo hace adecuado para tareas creativas o de analisis donde los modelos alineados rechazan peticiones legitimas, aunque con las cautelas de la seccion de limitaciones.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y se refieren al modelo base, no a las cuantizaciones concretas:

| Benchmark | Resultado declarado |
|---|---|
| Tool-Call JSON | 90,0% |
| HumanEval | 97,0% |
| Tasa de rechazo (bateria del autor) | 0/12 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, MT-Bench u otros) en la informacion disponible, ni comparaciones con modelos de referencia. Los valores anteriores no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ3_M requiere aproximadamente 11,54 GiB de pesos mas overhead de contexto; IQ4_XS unos 12,96 GiB; Q4_K_M unos 15,64 GiB; Q5_K_M unos 17,82 GiB; Q6_K unos 21,08 GiB; Q8_0 unos 25,02 GiB. A ello hay que sumar el proyector mmproj-F16 (1,11 GiB) si se usa vision y la memoria para la cache KV.
- GPUs recomendadas: para Q4_K_M o superiores, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A100 40GB, H100). Para IQ3_M e IQ4_XS, GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080) pueden ser suficientes con contextos moderados.
- Cabe en GPU de consumo: si, en la mayoria de configuraciones modernas de 12 GB o mas, eligiendo la cuantizacion adecuada. En GPUs de 8 GB no cabe completo y requeriria offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF e imatrix. Para vision es necesario cargar el fichero mmproj-F16 junto con el modelo principal. vLLM y TGI no son opciones directas para GGUF sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con aproximadamente 4B activos, el throughput deberia ser superior al de un modelo denso de 25B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. Como referencia estructural, un modelo MoE de aproximadamente 25B totales y 4B activos se situa en la misma clase que otras propuestas MoE de rango 20-30B, pero no se han facilitado resultados de benchmarks cruzados ni especificaciones de contexto que permitan una comparacion rigurosa. Los datos de la model card (90,0% Tool-Call JSON, 97,0% HumanEval) no son directamente comparables con cifras publicadas de otros modelos sin conocer la metodologia exacta de evaluacion.

| Criterio | Este modelo | Alternativas |
|---|---|---|
| Parametros totales | 25,2B | no disponible |
| Parametros activos | aproximadamente 4B | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | GGUF cuantizado | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados (90,0% Tool-Call JSON, 97,0% HumanEval, 0/12 rechazos) provienen del autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El caracter "uncensored" implica que el modelo puede generar contenido que modelos alineados rechazarian; en produccion es necesario implementar filtros y politicas de uso propios.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas sin pruebas previas.
- No se especifican los idiomas soportados; el rendimiento en castellano u otras lenguas distintas del ingles no esta garantizado.
- Al ser una cuantizacion, existe degradacion de calidad respecto al modelo base, especialmente en IQ3_M e IQ4_XS; para tareas sensibles se recomienda Q5_K_M o superior.
- El modelo base es una derivacion de terceros (master-is-six) sobre la familia Gemma 4; la trazabilidad del entrenamiento y los datos originales no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde una API inexistente o una firma incorrecta puede pasar desapercibida.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de la familia Gemma 4 original por si existieran obligaciones adicionales no reflejadas en esta publicacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni retroalimentacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
