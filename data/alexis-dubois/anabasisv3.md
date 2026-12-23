# Alexis-Dubois/Anabasisv3

## Resumen

Anabasis dwarf_v3 es un adaptador LoRA (QLoRA) desarrollado por Alexis-Dubois sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`. Su tarea concreta es la reconstruccion legible de funciones descompiladas por Ghidra en binarios sin simbolos de depuracion: a partir del pseudocodigo, el adaptador reescribe la funcion como si Ghidra hubiera dispuesto de informacion DWARF, recuperando nombre de funcion, nombres y tipos de parametros y variables locales, accesos a campos de estructuras y manteniendo el mismo flujo de control.

El adaptador tiene un tamano de 155 MB y se entreno con QLoRA (r = 16, alpha = 32) sobre todas las proyecciones (q, k, v, o, gate, up, down) durante 1 epoca, con un corpus ampliado que cubre gcc y clang, optimizaciones de -O0 a -Oz y codigo C y C++. El checkpoint seleccionado es el 1000, elegido por mejor perdida de validacion. El modelo base tiene 7B parametros y una ventana de contexto de 32K tokens (segun la arquitectura Qwen2.5-Coder-7B), aunque la evaluacion del adaptador ignora prompts de mas de 4288 tokens.

Es relevante porque aborda una tarea muy especifica de ingenieria inversa asistida por IA: mejorar la legibilidad del pseudocodigo de Ghidra sin alterar la semantica del codigo. Los resultados publicados muestran mejoras consistentes frente al modelo base y frente a iteraciones previas del proyecto (dwarf_full, dwarf_v2) en metricas de recuperacion de nombres, tipos y estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct (transformer decoder-only) |
| Parametros totales | 7B (modelo base) + 155 MB de adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (modelo base Qwen2.5-Coder-7B); evaluacion limitada a 4288 tokens de prompt |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en precision nativa |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones lineales del transformer Qwen2.5-Coder-7B-Instruct (q, k, v, o, gate, up, down). El modelo base se carga cuantizado en 4 bits mediante bitsandbytes, y el adaptador se entrena con QLoRA. El entrenamiento se realizo durante 1 epoca sobre el corpus `dataset/data_dwarf_v3/train.jsonl`, que incluye codigo compilado con gcc y clang en niveles de optimizacion de -O0 a -Oz, tanto en C como en C++. El checkpoint 1000 fue seleccionado por mejor perdida de validacion.

No se mencionan tecnicas como RLHF, DPO o decodificacion especulativa en la informacion disponible. La innovacion principal es el propio dataset y la tarea: pares de pseudocodigo Ghidra sin informacion de depuracion frente a la version que Ghidra mostraria con DWARF completa. El prompt de entrenamiento sigue un formato fijo (mensaje de sistema de ingeniero inverso experto y mensaje de usuario con compilador, optimizacion y pseudocodigo).

## Capacidades

- Reescritura de pseudocodigo Ghidra para recuperar nombres de funcion, parametros, variables locales, tipos y accesos a campos de estructuras.
- Mantenimiento del flujo de control y de las sentencias originales sin alterar la semantica del codigo.
- Soporte para C y C++ compilados con gcc y clang en optimizaciones de -O0 a -Oz.
- Generacion de codigo en bloques Markdown delimitados (```c).
- Inferencia determinista con decodificacion glotona y `repetition_penalty = 1.1`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Ingenieria inversa de binarios sin simbolos: el adaptador transforma el pseudocodigo de Ghidra en una version legible con nombres significativos, lo que acelera el analisis manual de funciones en proyectos de reversing.
- Analisis de malware: al recuperar nombres de parametros y campos de estructuras, se facilita la comprension de rutinas ofuscadas o sin depuracion en muestras compiladas con gcc o clang.
- Auditoria de seguridad de software propietario: permite revisar funciones descompiladas con mayor claridad sin necesidad de disponer de los simbolos originales.
- Reconstruccion de documentacion tecnica: a partir de binarios legacy sin codigo fuente, el modelo genera pseudocodigo legible que puede servir como base para documentar APIs internas.
- Formacion y docencia en reversing: el modelo produce ejemplos de pseudocodigo Ghidra con nombres y tipos coherentes, utiles para ensenar a interpretar salidas del descompilador.
- Integracion en pipelines de analisis automatizado: el adaptador puede invocarse desde scripts (transformers + peft o vLLM) para procesar lotes de funciones descompiladas y almacenar las versiones legibles.
- Comparacion de versiones de binarios: al normalizar nombres y tipos, se facilita la difusion entre dos compilaciones de la misma funcion.

## Benchmarks y rendimiento

Resultados publicados en la model card para el Test 2 (15 proyectos nunca vistos en entrenamiento), en porcentaje:

| Metrica | base Qwen | dwarf_full | dwarf_v3 |
|---|---|---|---|
| Nombre de funcion, tolerante / juez | no disponible | 43,1 / 45,2 | 45,4 / 48,3 |
| Parametros, tolerante | no disponible | 33,2 | 38,5 |
| Aridad correcta | no disponible | 67,2 | 71,0 |
| Campos de estructuras, tolerante | no disponible | 28,7 | 35,1 |
| Tipos y locales, tolerante | no disponible | 43,5 | 48,9 |
| Similitud estructural con el objetivo | no disponible | 69,1 | 71,1 |

En el test "fresh" (1296 ejemplos), dwarf_v3 supera a dwarf_full y dwarf_v2 en todas las metricas de nombres: nombre de funcion tolerante 30,0 frente a 25,8 y 25,5, con especial ventaja en C++ (27,1 frente a 20,3). En el banco DWARF anterior, el modelo base Qwen obtenia un 12,2 % de nombres tolerantes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB de GPU en cuantizacion de 4 bits (dato de la model card).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo base en 4 bits y el adaptador.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: transformers + peft (ejemplo oficial en la model card) y vLLM 0.27.1 (ultima version que soporta bitsandbytes), con una generacion aproximadamente 8 veces mas rapida que con transformers.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo indica la mejora relativa de vLLM (8x) y que la evaluacion usa decodificacion glotona con `repetition_penalty = 1.1` (sin ella, aproximadamente 4 puntos menos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (nombre funcion tolerante, Test 2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anabasis dwarf_v3 | 7B + LoRA 155 MB | 32K (evaluado a 4288) | 45,4 % | MIT | Hugging Face |
| Anabasis dwarf_full | 7B + LoRA | no disponible | 43,1 % | no disponible | proyecto del mismo autor |
| Anabasis dwarf_v2 | 7B + LoRA | no disponible | no disponible en Test 2; 25,5 % en test fresh | no disponible | proyecto del mismo autor |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32K | 12,2 % en banco DWARF anterior | Apache 2.0 (modelo base) | Hugging Face |

No se dispone de comparativas con otros adaptadores de reversing o modelos especializados en descompilacion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo hace el codigo legible, pero no garantiza que recompile ni que se comporte de forma identica al binario original (limitacion explicita del autor).
- La evaluacion ignora prompts de mas de 4288 tokens, por lo que funciones muy largas pueden quedar fuera del regimen validado.
- El formato del prompt debe respetarse estrictamente (mensaje de sistema y mensaje de usuario con compilador, optimizacion e instruccion); desviarse de el puede degradar la calidad.
- El uso de decodificacion glotona con `repetition_penalty = 1.1` es parte de la configuracion de evaluacion; sin esa penalizacion se pierden aproximadamente 4 puntos.
- La licencia MIT aplica al adaptador; el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un adaptador de codigo, la generacion de nombres o tipos incorrectos es posible y debe validarse manualmente.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Alexis-Dubois/Anabasisv3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
