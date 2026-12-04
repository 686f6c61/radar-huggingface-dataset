# chrisuser/NeuroCC_0.4.0

## Resumen

NeuroCC 0.4.0 es un compilador experimental desarrollado por el usuario chrisuser que transforma una clase restringida de funciones C/C++ en bytes de codigo maquina x86-64. Combina modelos neuronales congelados, transformaciones tensoriales deterministas y comprobaciones propias de un compilador convencional. El paquete devuelve los bytes como datos y nunca los ensambla, enlaza ni ejecuta, lo que lo situa como una herramienta de investigacion y no como un sustituto de Clang, GCC o LLVM.

La version 0.4.0 es una release de investigacion reproducible: el compilador por defecto usa pesos, vocabularios y reglas de validacion fijos, de modo que los resultados reportados pueden repetirse sin descargar modelos ni usar un checkout de desarrollo. El ambito de entrada se limita a funciones aisladas de enteros sin signo, y el pipeline se organiza en etapas tensoriales que van desde el empaquetado lexico del codigo fuente hasta la seleccion de instrucciones y la codificacion aprendida.

El modelo es relevante para quienes estudian pipelines de compilacion asistidos por redes neuronales o quieren reproducir la evaluacion de 598 programas incluida en la release. No es un compilador C/C++ general ni un compilador totalmente neuronal, y no reclama equivalencia ni optimalidad respecto a compiladores clasicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: modelos neuronales congelados, transformaciones tensoriales deterministas y comprobaciones de compilador |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | SafeTensors (checkpoints congelados incluidos en el wheel y el arbol fuente) |

## Arquitectura y entrenamiento

La compilacion ordinaria sigue una ruta "tensor-first" en cinco etapas: empaquetado lexico solo del fuente y validacion del wrapper; reconocimiento sintactico neuronal congelado con comprobaciones deterministas de legalidad y orden de reparacion (etapa denominada C5 en los informes); empaquetado semantico masivo y enrutado de literales; construccion de una representacion intermedia tipada con seleccion de instrucciones tensorial, analisis de vivacidad compacto, puntuacion de asignacion aprendida y codificacion de instrucciones aprendida; y, por ultimo, tensores de funcion alineados por carril con carriles invalidos a cero.

El modo opcional H7 inserta generacion de candidatos con guardas antes de las mismas etapas de lowering y codificacion. Captura la SSA del fuente y consulta una memoria de transformaciones aprendidas (H4/H5), que se ordenan con un retriever neuronal congelado H7 y un modelo de coste aprendido; cualquier candidato aceptado pasa por el backend existente. Si el fuente queda fuera de la cobertura de plantillas de expresion de H7, si una guarda rechaza todas las transformaciones o si falla la compilacion del candidato, se devuelve el resultado del compilador ordinario y el campo `result.record` informa del modo, el tipo de candidato y los diagnosticos de fallback.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Los nombres internos de los informes (D5A, Round16B, D5B3, D5-Final, H4-H7) son etiquetas de procedencia: D5A es la ruta ordinaria cualificada y modo por defecto, Round16B es el corpus fijo de 598 programas, D5B3 es la linea base de comparacion de ensamblado tensorial retenida, D5-Final es una configuracion experimental de planificador y H7 es el hiperoptimizador congelado incluido.

## Capacidades

- Compilacion de un subconjunto restringido de funciones C/C++ aisladas de enteros sin signo, devolviendo bytes candidatos de funcion x86-64 System V y diagnosticos.
- Validacion de wrappers y comprobaciones de legalidad deterministas sobre el codigo fuente.
- Construccion de representacion intermedia tipada, seleccion de instrucciones y asignacion de registros puntuada por modelos aprendidos.
- Inferencia por lotes que preserva el orden de los carriles de entrada y marca los carriles invalidos con `valid=False` y bytes vacios.
- Hiperoptimizacion opcional mediante recuperacion de alternativas con guardas, ordenacion con retriever neuronal y modelo de coste, con fallback al compilador ordinario.
- Seleccion explicita de un planificador experimental mediante `implementation="d5-final"`.
- Interfaz de linea de comandos que emite JSON alineado por carril con `valid`, `size`, `code_hex` y diagnosticos.
- Soporte de ejecucion en CPU para reproducibilidad y en CUDA para las mediciones de throughput reportadas.

## Casos de uso

- Estudio de pipelines de compilacion neuronal: el modo por defecto con pesos fijos permite analizar cada etapa tensorial (empaquetado, reconocimiento sintactico, seleccion de instrucciones, codificacion) sin variabilidad entre ejecuciones, lo que facilita la investigacion academica.
- Reproduccion de la evaluacion de 598 programas: el corpus fijo Round16B y las reglas de validacion congeladas permiten repetir las mediciones reportadas sin descargar modelos ni usar un checkout de desarrollo.
- Experimentacion con hiperoptimizacion: activando `hyperopt=True` en CUDA se puede evaluar como el retriever H7 y el modelo de coste seleccionan transformaciones con guardas sobre plantillas de expresion estrechas, comparando el resultado con el compilador ordinario.
- Generacion de bytes de codigo maquina para entornos de analisis: al devolver los bytes como datos sin ensamblar ni ejecutar, el modelo sirve para estudiar la forma del codigo generado en herramientas de analisis estatico o de visualizacion de codigo.
- Integracion en pipelines de investigacion sobre compiladores: la API `NeuroCompiler` y la CLI con salida JSON alineada por carril permiten incorporar el compilador a scripts de evaluacion automatizada y comparacion de configuraciones (d5a, d5-final).
- Docencia sobre compilacion hibrida: el ejemplo incluido (`kernel` con `seed + 195u + n * 5u`) y la separacion entre compilacion ordinaria e hiperoptimizada facilitan explicar la diferencia entre etapas deterministas y etapas aprendidas.
- Pruebas de robustez de guardas: el fallback documentado ante fuentes fuera de cobertura o candidatos fallidos permite estudiar el comportamiento del sistema en los limites de su subconjunto de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de 598 programas (corpus Round16B) y mediciones de throughput en CUDA, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas equivalentes de compilacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; la model card solo indica que CUDA es recomendable para las mediciones de throughput reportadas.
- CPU: soportada para reproducibilidad, con Python 3.11+, PyTorch 2.13.x, NumPy 1.26+ y SafeTensors 0.4+.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python `neuro_compiler` (wheel autocontenido), API `NeuroCompiler` y CLI `neuro-compiler`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; la unica referencia interna es la release anterior NeuroCC 0.3.0, con backend hibrido congelado y un subconjunto mas compacto de funciones sin signo, preservada como etiqueta en el repositorio.

| Modelo | Implementacion por defecto | Ambito | Referencia |
|---|---|---|---|
| NeuroCC 0.3.0 | Backend hibrido congelado | Subconjunto compacto anterior de funciones sin signo | Etiqueta 0.3.0 del repositorio |
| NeuroCC 0.4.0 | Compilador por defecto cualificado (D5A) | Subconjunto restringido de funciones aisladas | Esta release |

## Limitaciones y advertencias

- No es un compilador C/C++ general: solo acepta un conjunto restringido de funciones aisladas de enteros sin signo.
- No es un compilador totalmente neuronal ni reclama equivalencia u optimalidad frente a compiladores clasicos como Clang, GCC o LLVM.
- Los bytes generados se devuelven como datos y nunca se ensamblan, enlazan ni ejecutan dentro del paquete; la ejecucion queda fuera del mismo.
- El modo de hiperoptimizacion H7 tiene una cobertura estrecha de plantillas de expresion y puede rechazar todas las transformaciones, cayendo al resultado ordinario.
- El modelo esta etiquetado unicamente para ingles (`en`), lo que limita su uso en otros idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido habitual de los modelos de lenguaje ni sobre el comportamiento fuera del subconjunto soportado.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una release de investigacion no se ofrecen garantias de idoneidad para produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chrisuser/NeuroCC_0.4.0
- Etiqueta de la release anterior: https://huggingface.co/chrisuser/neuro-compiler/tree/0.3.0
