# Dazamma/NitroForge-9B

## Resumen

NitroForge-9B es un modelo de lenguaje de 9.000 millones de parámetros derivado de Ornith-1.5-9B (MIT) mediante QLoRA, especializado en la descompilación y recompilación de código para Nintendo DS usando el compilador Metrowerks CodeWarrior (mwccarm). Su objetivo es reconstruir C/C++ compilable a partir de ensamblador ARM/Thumb, orientado a investigación en ingeniería inversa e interoperabilidad.

El modelo conserva las capacidades agénticas nativas de su base (tool calling y razonamiento) mientras añade conocimiento específico de CodeWarrior. Se distribuye en formato GGUF (Q4_K_M) y está pensado para su uso con llama.cpp mediante una API compatible con OpenAI. Es una versión experimental v1, entrenada parcialmente (90% de una época) sobre pares función a función de ensamblador a C.

Su relevancia radica en cubrir una tarea muy nicho —la reconstrucción de código de Nintendo DS con un compilador concreto— dentro de un ecosistema de modelos abiertos, con licencia MIT y sin incluir ROMs ni activos de juegos en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 32 capas (24 de atención lineal y 8 de atención completa), basada en Qwen3.5 |
| Parametros totales | 9B (según nombre del modelo y model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65.536 tokens en configuración de llama-server; optimizado para funciones de hasta 1024 tokens |
| Tipos de cuantizacion | Q4_K_M (5,07 BPW) en el archivo GGUF publicado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `NitroForge-9B-Q4_K_M.gguf`); repo de 5,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-9B, un transformer denso de 9B construido sobre Qwen3.5 con 32 capas, de las cuales 24 usan atención lineal y 8 atención completa. Sobre esa base se aplicó un ajuste QLoRA en precisión NF4 con BF16, rango r=16, alpha=32 y tasa de aprendizaje 5e-5.

Los datos de entrenamiento consisten en pares de ensamblador a C de CodeWarrior a nivel de función, extraídos de proyectos de descompilación de Nintendo DS (código CC0) y pseudo-C reconstruido mediante m2c, junto con trayectorias de uso de herramientas y correcciones tras fallos de recompilación. La composición aproximada es 91% descompilación ensamblador→C, 8% llamadas a herramientas y 0,4% correcciones. Los pares son de calidad "silver": compilados con CodeWarrior pero no verificados byte a byte contra las ROMs. La pérdida descendió de 2,37 a 0,277, lo que indica convergencia. No se especifica el número total de tokens de entrenamiento.

## Capacidades

- Descompilación de ensamblador ARM/Thumb de Nintendo DS a C/C++ compilable con mwccarm 2.0/sp1p5 (arm946e, flags típicas como -O4,p).
- Llamada a herramientas nativa con funciones como `claim_function`, `inspect_function`, `read_file`, `search_code`, `edit_file`, `compile_and_diff` y `release_function`.
- Razonamiento previo a la respuesta mediante el campo `reasoning_content` en formato Ornith.
- Generación de código en general, heredada del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito más allá del razonamiento descrito.

## Casos de uso

- Descompilación de funciones de juegos de Nintendo DS: el modelo recibe ensamblador ARM/Thumb de una función y devuelve C compilable con CodeWarrior, útil en proyectos de decompilación comunitaria que buscan reconstruir el código fuente original.
- Verificación de recompilación en pipelines de ingeniería inversa: mediante la herramienta `compile_and_diff`, el modelo puede integrarse en un bucle que compila el C generado y compara el binario resultante, corrigiendo discrepancias de forma iterativa.
- Análisis de interoperabilidad y preservación: investigadores que necesitan entender el comportamiento de binarios antiguos pueden usar el modelo para obtener una aproximación legible en C de rutinas concretas.
- Asistencia en herramientas de decompilación: el modelo puede actuar como agente que inspecciona funciones (`inspect_function`), busca código relacionado (`search_code`) y edita archivos (`edit_file`) dentro de un flujo automatizado.
- Generación de pseudocódigo documentado: para funciones cortas o medianas (hasta 1024 tokens), el modelo produce C semánticamente equivalente que sirve como documentación técnica de rutinas sin fuente original.
- Educación y formación en ensamblador ARM: el modelo puede mostrar la correspondencia entre instrucciones ARM/Thumb y construcciones C, aunque con la advertencia de que la equivalencia byte a byte no está garantizada.
- Prototipado de herramientas de análisis binario: desarrolladores que construyen decompiladores o recompiladores pueden usar el modelo como componente de referencia para comparar salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo será evaluado en DecompDecomp, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M pesa aproximadamente 5,07 BPW sobre 9B parámetros, lo que sitúa el peso en torno a 5,7 GB; con overhead de contexto (hasta 65.536 tokens) se recomienda al menos 8-10 GB de VRAM para uso cómodo.
- GPU recomendadas: no se especifican en la información; por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, con cuantización Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp mediante `llama-server` con API compatible con OpenAI, flag `--jinja`, `--parallel 4`, `--ctx-size 65536`, `--n-gpu-layers 999` y `--cont-batching`. También es compatible con transformers según los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitroForge-9B | 9B (denso) | 65.536 tokens (optimizado ≤1024) | Descompilación Nintendo DS / CodeWarrior | MIT | GGUF en Hugging Face |
| Ornith-1.5-9B | 9B (denso) | No disponible | Modelo base generalista con tool calling | MIT | Hugging Face |
| Qwen3.5 (base arquitectónica) | No disponible | No disponible | Modelo generalista | No disponible | No disponible |

La comparativa se limita al modelo base y a su linaje arquitectónico, ya que no se han identificado en la información proporcionada otros modelos especializados en descompilación de Nintendo DS con CodeWarrior.

## Limitaciones y advertencias

- Entrenamiento parcial: solo se completó el 90% de una época, por lo que es una versión experimental v1.
- La coincidencia byte a byte no está garantizada: el modelo produce C semánticamente equivalente, no necesariamente idéntico al binario original.
- El bucle agéntico de llamada a herramientas está parcialmente degradado por la mezcla de entrenamiento rica en prosa; el modelo a veces responde con texto en lugar de invocar herramientas. Está previsto un reequilibrado.
- Optimizado para funciones cortas o medianas (contexto ≤ 1024 tokens); el rendimiento en funciones largas no está documentado.
- Los pares de entrenamiento son de calidad "silver": compilados con CodeWarrior pero no verificados contra las ROMs.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; al ser un modelo de generación de código, puede producir C plausible pero incorrecto.
- Restricciones de licencia: MIT para el modelo, pero los juegos de Nintendo DS y su código pertenecen a sus respectivos propietarios; el modelo no contiene ROMs ni activos.
- Idiomas soportados no documentados; la model card está en inglés y francés, pero no se especifica cobertura multilingüe del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Dazamma/NitroForge-9B
- GitHub: https://github.com/Twyx22/NitroForge-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
