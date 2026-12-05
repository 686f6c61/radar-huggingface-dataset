# chrisuser/neuro-compiler

## Resumen

Neuro Compiler 0.3.0 es un sistema híbrido experimental desarrollado por el usuario chrisuser que traduce funciones C++ compactas directamente a código máquina x86-64 System V. No es un modelo de lenguaje al uso ni un compilador completamente neuronal: combina un backbone Qwen2.5-Coder-0.5B congelado (del que retiene el embedding y seis bloques) con un conjunto de parámetros especializados de 2.765.990 pesos que implementan selección de instrucciones, scoring de asignación de registros y emisión binaria. El pipeline pasa por AST, SSA, MIR virtual y MIR físico antes de generar los bytes finales.

El proyecto se centra en escenarios C++ donde LLVM no optimiza bien, según el autor, y se distribuye como un paquete Python (`neuro_compiler`) con pesos en safetensors. Su alcance es deliberadamente estrecho: funciones `unsigned f(unsigned a, unsigned b, unsigned c)` con entre una y ocho operaciones binarias (`+`, `-`, `*`, `^`, `&`, `|`), literales de `1u` a `63u`, un máximo de 105 caracteres y 96 tokens. Cualquier entrada fuera de ese dominio se rechaza sin truncar.

Es relevante ahora como pieza de investigación sobre compiladores neuronales híbridos, no como herramienta de producción: el propio autor advierte que produce salidas incorrectas conocidas y que la serialización correcta no garantiza corrección semántica. La versión 0.3.0 congela los checkpoints upstream de ocho operaciones y sustituye las etapas anteriores de asignación de registros y emisión binaria por un backend nuevo denominado 15E.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone transformer Qwen2.5-Coder-0.5B congelado (embedding + 6 bloques, norm final sustituida por Identity) + parámetros especializados neuronales y lógica explícita de lifetime/resource/ABI |
| Parametros totales | 2.765.990 especializados + 225.608.960 retenidos del backbone Qwen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de entrada: 105 caracteres / 96 tokens del tokenizer) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (la entrada es código C++, no lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos especializados) |
| Formato de pesos | safetensors (11.089.998 bytes en total) |

## Arquitectura y entrenamiento

El sistema no es un transformer end-to-end entrenable. El backbone es Qwen2.5-Coder-0.5B, del que se conservan el embedding y seis bloques congelados; la normalización final se reemplaza por una Identity para preservar las features de la capa intermedia original. Sobre esas features actúan los 2.765.990 parámetros especializados, que cubren la selección de instrucciones, el scoring aprendido de asignación y un encoder de instrucciones aprendido. La lógica de lifetime, recursos y ABI es explícita, no neuronal.

El flujo declarado es: fuente neuronal → AST → SSA → selección de instrucciones, seguido de la lógica exacta de estado y la emisión binaria del backend 15E. La versión 0.3.0 congela los checkpoints upstream de ocho operaciones y reemplaza las etapas de asignación de registros y emisión binaria de versiones anteriores. No se publican estados de optimizador, cachés de entrenamiento ni checkpoints pickle; el `manifest.json` registra hashes de exportación, precisión y la revisión inmutable de Qwen. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Compilación de funciones C++ compactas a cuerpo de función x86-64 System V con tres argumentos uint32 y resultado uint32.
- Soporte de expresiones totalmente parentetizadas con una a ocho operaciones binarias: `+`, `-`, `*`, `^`, `&`, `|`.
- Manejo de literales unsigned de `1u` a `63u` y de los argumentos `a`, `b`, `c`.
- Aritmética unsigned de 32 bits.
- Compilación por lotes mediante `compile_batch(sources, batch_size=16)`, con `strict=False` para conservar filas rechazadas como `None`.
- Retorno de intermedios (AST, SSA, MIR virtual, MIR físico y diagnósticos) con `return_intermediates=True`.
- Verificación por muestreo con el helper `verify(source, machine_code, samples=32)`, que emula los bytes sin ejecutarlos nativamente.
- Ejecución en CPU y CUDA (`device="auto"`).
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-step general; no es un modelo conversacional.

## Casos de uso

- Investigación en compiladores neuronales: usar el modelo como banco de pruebas para estudiar la división entre componentes aprendidos (selección de instrucciones, scoring de asignación) y lógica explícita (ABI, lifetime), comparando resultados con el pipeline de referencia.
- Generación de cuerpos de función para microbenchmarks: compilar expresiones aritméticas unsigned de hasta ocho operaciones y medir los bytes emitidos frente a la salida de LLVM en escenarios concretos.
- Validación de pipelines de serialización: el export a safetensors tiene paridad declarada de 600/600 en AST, SSA, ISEL y bytes finales, lo que permite probar herramientas de carga y exportación de pesos.
- Docencia sobre fases de compilación: los intermedios expuestos (AST, SSA, MIR virtual, MIR físico) sirven para ilustrar el descenso desde fuente hasta código máquina en un entorno controlado.
- Evaluación de robustez de modelos pequeños: el límite estricto de 105 caracteres y 96 tokens permite estudiar el comportamiento en el borde del dominio soportado y el rechazo de entradas fuera de alcance.
- Pruebas de verificación semántica por muestreo: el helper `verify` con 32 triples de entrada por programa (19.200 ejecuciones emuladas en la cualificación) es un caso práctico para construir arneses de equivalencia acotada.
- Integración en entornos de investigación con GPU modesta: el pico de memoria de tensor medido en una pasada CUDA fue de 506,9 MiB, lo que permite desplegarlo en hardware de gama media para experimentación.

## Benchmarks y rendimiento

Los datos publicados son resultados de validación y regresión del propio proyecto, no un test held-out nuevo. Se presentan tal cual:

| Medida | Resultado |
|---|---:|
| Validación serializada / válida / ABI | 400 / 400 en cada categoría |
| Corrección semántica muestreada en validación | 397 / 400 (99,25%) |
| Subconjunto más difícil de validación | 48 / 50 (96%) |
| Corrección semántica muestreada en regresión | 200 / 200 (100%) |
| Paridad de exportación SafeTensors (AST, SSA, ISEL, bytes) | 600 / 600 en cada categoría |

La cualificación fuente-a-bytes usó 32 triples de entrada por programa, es decir, 19.200 ejecuciones emuladas acotadas. Persisten tres errores de validación en la selección de instrucciones upstream (IDs de fila 16023, 16063, 16125). En una pasada CUDA original (600 funciones, batch 16) se midieron 7,15 s de arranque, 9,09 s de inferencia fuente-a-bytes y 66,0 funciones/s, con 506,9 MiB de memoria de tensor asignada en pico; son observaciones de una sola ejecución y no una comparación con LLVM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pico medido en la pasada CUDA de referencia fue de 506,9 MiB de memoria de tensor asignada; el backbone Qwen de 0,5B retenido parcialmente domina el consumo.
- GPU recomendadas: no se especifican modelos concretos; el autor solo indica soporte de CPU y CUDA. Cualquier GPU con al menos 1-2 GB de VRAM libre debería bastar para el caso medido.
- Cabe en GPU de consumo: sí, con amplio margen, dado el pico inferior a 1 GB observado.
- Opciones de despliegue: paquete Python `neuro_compiler` instalado desde el wheel `dist/neuro_compiler-0.3.0-py3-none-any.whl[evaluation]` o desde el repositorio etiquetado, con `NeuralCompiler.from_pretrained(..., revision="0.3.0", device="auto")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,0 funciones/s en la pasada CUDA de 600 funciones (batch 16); el arranque añade 7,15 s en esa misma medición.
- Nota: la primera carga descarga el backbone y tokenizer de Qwen fijados y cachea un prefijo exacto de seis bloques; los pesos upstream no se incluyen en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro Compiler 0.3.0 | 2,77 M especializados + 225,6 M retenidos | 105 caracteres / 96 tokens; funciones unsigned de hasta 8 operaciones | 99,25% corrección muestreada en validación; 66,0 funciones/s en CUDA | Apache-2.0 | Hugging Face, 215 descargas |
| Qwen2.5-Coder-0.5B (base) | 0,5 B | 32.768 tokens (según especificación del modelo base) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| LLVM (compilador clásico) | no aplica | C/C++ general | no disponible como benchmark comparable en esta ficha | Apache-2.0 con excepciones | Distribución estándar |

No se dispone de otros compiladores neuronales comparables en la información proporcionada; la comparación con LLVM que sugiere el autor no incluye métricas publicadas.

## Limitaciones y advertencias

- El propio autor declara que es un compilador de investigación con salidas incorrectas conocidas; la serialización correcta no garantiza corrección.
- La ejecución muestreada no prueba equivalencia ni optimalidad; la verificación emula los bytes y nunca los ejecuta de forma nativa.
- Alcance muy restringido: solo funciones `unsigned f(unsigned a,unsigned b,unsigned c)`, una a ocho operaciones binarias, literales `1u` a `63u`, máximo 105 caracteres y 96 tokens; las entradas fuera de alcance se rechazan sin truncar.
- La salida es un cuerpo de función x86-64 System V, no una ABI Windows x64, ni un ejecutable ELF o PE, ni un compilador C/C++ general.
- Solo idioma inglés declarado; la entrada es código, no lenguaje natural, por lo que no hay capacidades multilingües.
- No es un modelo conversacional: carece de tool calling, agentes, visión o audio.
- Los resultados de validación no son un test held-out nuevo; la puntuación held-out de la versión 0.2.0 no describe esta release.
- Las mediciones de rendimiento son observaciones de una sola ejecución, no benchmarks robustos.
- Licencia Apache-2.0 para código y pesos especializados, pero las dependencias externas se rigen por los términos de `THIRD_PARTY_NOTICES.md`; conviene revisarlos antes de uso comercial.
- No se publican estados de optimizador ni cachés de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/chrisuser/neuro-compiler
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Documentación de arquitectura: ARCHITECTURE.md (en el repositorio de Hugging Face)
- Reproducibilidad: REPRODUCIBILITY.md (en el repositorio de Hugging Face)
- Avisos de terceros: THIRD_PARTY_NOTICES.md (en el repositorio de Hugging Face)
- Evidencias y casos reproducibles: directorio evaluation/ (en el repositorio de Hugging Face)
- Wheel de instalación: dist/neuro_compiler-0.3.0-py3-none-any.whl (tag 0.3.0 del repositorio)
