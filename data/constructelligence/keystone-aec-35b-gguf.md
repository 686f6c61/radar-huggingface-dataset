# constructelligence/Keystone-AEC-35B-GGUF

## Resumen
Keystone-AEC-35B-GGUF es un modelo (o más bien una cuantización GGUF del modelo base Qwen3.6-35B-A3B) ajustado y empaquetado por Constructelligence para tareas de construcción, ingeniería y arquitectura (AEC) con ejecución local. Se distribuye como pesos GGUF para llama.cpp y Ollama con licencia Apache 2.0, y se apoya en herramientas externas de lectura de ficheros IFC, DXF, Excel y PDF para resolver tareas de medición, presupuestación, planificación y contratos.

El modelo tiene 34.660.610.688 parámetros totales y añade sobre el base Qwen capacidades de visión para planos y dibujos, tool calling y MCP combinadas con el denominado runtime Keystone, con el que el autor reporta 80 de 84 tareas expertas resueltas frente a 68 de 84 con un bucle de herramientas plano sobre los mismos pesos. Es relevante ahora porque permite que despachos y contratistas procesen información sensible de obra sin enviar datos a servicios en la nube, ejecutando Python para las comprobaciones aritméticas.

La versión publicada es una vista previa v0.1 y todos los resultados proceden de tareas sintéticas del autor sin validación de terceros, por lo que conviene tratarlos como datos declarados y no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la model card; derivado de Qwen/Qwen3.6-35B-A3B (nomenclatura de modelo MoE) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la información disponible) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es una cuantización en formato GGUF de `Qwen/Qwen3.6-35B-A3B`, etiquetada por el autor como `base_model_relation: quantized`. Los metadatos del Hub indican 34.660.610.688 parámetros en los pesos completos, aunque la model card no explicita cuántos parámetros activa cada token, por lo que no puede confirmarse el tamaño efectivo de activación pese al sufijo A3B. El repositorio ocupa 18,6 GB y ha utilizado optimizaciones de cuantización de tipo `imatrix`.

No se describen en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Sí se documenta el formato de trabajo: el modelo opera acompañado del helper MCP `keystone-aec-mcp` para IFC, DXF, Excel y PDF, y el denominado runtime Keystone eleva el rendimiento de 68/84 a 80/84 en la batería de tareas expertas. Como soporte de evaluación, el autor publica el dataset `constructelligence/ConstructBench` con 378 tareas públicas en 18 dominios y 248 reservadas. No se han detallado innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto técnico y razonamiento sobre tareas de construcción, arquitectura, ingeniería civil y MEP.
- Lectura y análisis de ficheros: PDF, Excel, IFC y DXF mediante las herramientas AEC correspondientes.
- Visión para planos y dibujos arquitectónicos (pipeline `image-text-to-text`).
- Tool calling / function calling mediante protocolo MCP.
- Escritura de código Python delegando en un sandbox el cálculo aritmético ("tool use" con verificación humana).
- Soporte de agentes y razonamiento multi-paso a través del runtime Keystone.
- Gestión de estimación de costes, mediciones (quantity takeoff), planificación de obra, contratos y control de costes.
- Gestión conversacional multi-turno de tareas de proyecto.
- Idiomas soportados: inglés únicamente.

## Casos de uso
- **Medición y takeoff desde planos**: el modelo combina las capacidades de visión y las herramientas DXF/IFC para extraer cantidades de materiales (por ejemplo, metros cuadrados de tabiquería), y devuelve el resultado con el script Python usado, auditable por un técnico.
- **Presupuestación y control de costes**: a partir de listados en Excel y de las mediciones previas, calcula partidas, márgenes y desviaciones, escribiendo el programa que produce la cifra para que quede como evidencia.
- **Gestión de contratos y modificaciones**: analiza PDF de pliegos y órdenes de cambio, comprueba cláusulas y retenciones y prepara un borrador de justificación con referencias a las páginas del contrato.
- **Programación de obra**: genera cronogramas y calcula camino crítico y holguras en Python, útil en planificadores de obra en entornos on-premise.
- **Revisión de aplicaciones de pago a subcontratistas**: aplica las comprobaciones habituales (retenciones, certificaciones, retenciones acumuladas) mediante tool calling, reduciendo errores manuales.
- **Asistencia técnica de instalaciones y estructuras**: dimensionamiento orientativo de vigas de madera, cálculo de movimiento de tierras por retícula y listas de comprobaciones, que el ingeniero valida antes de dar el resultado por bueno.
- **Despliegue en despacho con datos confidenciales**: todo el stack (GGUF + llama.cpp/Ollama + MCP) puede correr en una máquina con ~20 GB de memoria GPU o unificada, evitando enviar planos y costes a servicios en la nube.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados por terceros):

| Tarea | Dataset | Metrica | Valor | Motivacion |
|---|---|---|---|---|
| Expert construction tasks | ConstructBench expert, 84 tareas, con runtime Keystone | Accuracy | 95,2 % (80 de 84) | El propio autor lo declara sin verificación externa |
| File tasks (PDF, Excel, IFC, DXF) | ConstructBench files, 48 tareas, con runtime Keystone | Accuracy | 93,8 % (45 de 48) | El propio autor lo declara sin verificación externa |

Referencia del autor en la model card: frente al modelo de construcción de Flywheel 35B en el mismo runtime, 80 vs 69 de 84; en una batería anterior 78/84 frente a 82 de DeepSeek Flash y 84 de Claude Haiku 5.5. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: ~20 GB según el autor; el repo GGUF ocupa 18,6 GB.
- GPU recomendadas: no se específican GPU concretas por el autor; por tamaño encaja en tarjetas de 24 GB como RTX 4090 (si el GGUF cabe en memoria) y en GPU de datacenter (A100/H100) sin problemas.
- ¿Cabe en consumer GPU? Sí, es viable en GPUs de 24 GB como RTX 4090 o equivalentes Apple Silicon con memoria unificada ≥ 24 GB; en tarjetas de 12-16 GB habría que reducir cuantización.
- Opciones de despliegue: llama.cpp, Ollama, servidor MCP `keystone-aec-mcp`; también endpoints compatibles (`endpoints_compatible` en tags del Hub).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ConstructBench) | Licencia | Notas |
|---|---|---|---|---|---|
| Keystone-AEC-35B-GGUF | 34,66 B (totales, A3B en el sufijo) | no disponible | 80/84 expert, 45/48 file (runtime Keystone) | Apache 2.0 | Vista previa v0.1, inglés |
| Flywheel construction 35B | 35 B (según autor) | no disponible | 69/84 (mismo runtime) | no disponible | Comparación declarada por el autor |
| DeepSeek Flash | no disponible | no disponible | 82/84 (batería anterior) | no disponible | Cerrado, modelo más grande |
| Claude Haiku 5.5 | no disponible | no disponible | 84/84 (batería anterior) | no disponible | API propietaria |

## Limitaciones y advertencias
- Todos los resultados son tareas sintéticas del autor, sin validación de terceros; los porcentajes son datos declarados y no verificados.
- Versión preview v0.1: la propia model card avisa de cobertura limitada; por ejemplo, en arquitectura solo se han probado IFC y DXF, no la calidad de diseño ni el cumplimiento de normativa de edificación.
- Sesgos: no se documentan sesgos específicos, aunque al ser un GGUF de Qwen hereda el comportamiento y sesgos del modelo base; no disponible información detallada.
- Riesgo de alucinación: al operar sobre ficheros y contratos conviene exigir siempre el script Python y la cita a fuentes, ya que el autor recomienda el uso de sandbox para verificar aritmética.
- Idioma: solo inglés declarado en el Hub; no hay soporte documentado para español.
- Contexto máximo no disponible: no consta la ventana real, lo que dificulta planificar casos con ficheros IFC o PDF muy grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.6-35B-A3B antes de producción, que también figura como Apache 2.0 en este Hub.
- Producción: el autor advierte que los resultados son de una sola pasada por configuración y que no existe validación de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Resultados publicados: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Repositorio MCP AEC: https://github.com/constructelligence-lab/keystone-aec-mcp
- Web del proyecto: https://constructelligence.co/keystone/?utm_source=huggingface&utm_medium=model_card&utm_campaign=keystone
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo hermano 27B: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
