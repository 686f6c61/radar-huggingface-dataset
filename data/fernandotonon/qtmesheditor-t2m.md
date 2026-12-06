# fernandotonon/QtMeshEditor-t2m

## Resumen

QtMesh T2M es un modelo de generación de movimiento 3D a partir de texto (text-to-motion) desarrollado por el proyecto QtMeshEditor. Convierte una frase descriptiva, como "a person waves with the right hand", en una animación esquelética aplicable a un personaje 3D con rig, que después puede exportarse como glTF/GLB o FBX. No es una versión cuantizada ni destilada de otros modelos: está entrenado desde cero por el autor.

El sistema se compone de dos piezas que se cargan por separado. Un codificador de texto Qwen3-Embedding-0.6B (0,6 B de parámetros, GGUF Q8_0, ejecutado con llama.cpp) produce un embedding de frase de 1024 dimensiones y norma L2. Un transformer de flow matching de 22,6 M de parámetros, ejecutado con ONNX Runtime, muestrea la animación condicionada por ese embedding. En total, el repositorio suma unos 595,8 millones de parámetros contando el codificador, y ocupa aproximadamente 0,9 GB.

Su relevancia práctica está en el consumo de recursos: alrededor de 740 MB de descarga y un pico por debajo de 1 GB de memoria residente, con inferencia íntegra en CPU y sin Python en tiempo de ejecución dentro de QtMeshEditor (todo en C++). Está marcado como experimental por el propio autor, que mantiene NVIDIA Kimodo como opción por defecto para calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (generador de movimiento) + codificador de texto Qwen3-Embedding-0.6B |
| Parametros totales | 595.776.512 (conjunto del repositorio); generador de movimiento: 22,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 en el codificador de texto (GGUF); pesos ONNX del generador sin detalle de cuantizacion |
| Idiomas soportados | Ingles |
| Licencia | Otra (mixed-per-file), con detalle por fichero en LICENSES.md |
| Formato de pesos | ONNX (generador), GGUF (codificador de texto) |

## Arquitectura y entrenamiento

El generador es un transformer de flow matching de 22,6 M de parámetros que opera sobre el embedding de frase de 1024 dimensiones producido por Qwen3-Embedding-0.6B. El muestreo se realiza en 24 pasos de flow, frente a los 100 pasos de difusión que emplea Kimodo en la comparación del autor. El condicionamiento textual transporta información semántica fina, como la lateralidad: el modelo distingue "right hand" de "left hand" en la animación resultante. La inferencia se ejecuta con ONNX Runtime sobre el proveedor de CPU, y el codificador de texto con llama.cpp.

El modelo se entrenó desde cero con el corpus fernandotonon/QtMeshEditor-motion-corpus. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. La integración con QtMeshEditor permite mapear la salida al rig del personaje, añadir desplazamiento de raíz (root motion) y exportar el resultado.

## Capacidades

- Generación de animación esquelética 3D a partir de una descripción textual en inglés.
- Control de lateralidad: distingue acciones con el lado derecho o izquierdo del cuerpo.
- Movimiento de raíz (root motion) por defecto, derivado del apoyo de los pies.
- Retargeting al rig del personaje destino dentro de QtMeshEditor.
- Exportación del resultado en glTF/GLB y FBX.
- Ejecución en CPU sin dependencias de Python en el flujo nativo en C++.
- Integración como backend alternativo en la CLI de QtMeshEditor (`--backend qtmesh_t2m`).
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Prototipado rápido de animaciones en desarrollo de videojuegos: generar ciclos de caminar, correr o saltar desde una frase y revisarlos en el editor antes de pasar a animación manual o captura de movimiento.
- Equipos con hardware modesto: sustituir un pipeline que requiere 8 GB de memoria por uno que cabe en menos de 1 GB, por ejemplo en portátiles o en máquinas de integración continua.
- Generación por lotes en pipelines de CI/CD: la CLI permite invocar la generación con semilla fija y exportar FBX, lo que facilita pruebas automatizadas de assets de animación.
- Previsualización de ideas en diseño de personajes: el animador escribe la acción deseada, obtiene varias variantes con semillas distintas y elige la mejor como referencia.
- Educación y demostraciones de text-to-motion: el bajo coste de despliegue permite montar demos interactivas en CPU sin GPU dedicada.
- Herramientas de autoría integradas en editores 3D: al ejecutarse de forma nativa en C++ con ONNX Runtime, puede embeberse en aplicaciones de escritorio sin arrastrar un entorno Python.
- Generación de variantes para selección artística: dada la sensibilidad a la semilla, conviene generar varias muestras por prompt y conservar la más convincente.

## Benchmarks y rendimiento

Las cifras proceden de mediciones del propio proyecto QtMeshEditor, no de un benchmark independiente. Se generó un clip de 3 segundos por prompt, con cuatro prompts (caminar, correr, saludar con la mano derecha, saltar), sobre un Apple M5 con 24 GB de memoria unificada y macOS, usando ONNX Runtime 1.31.1 en CPU.

| Metrica | QtMesh T2M | NVIDIA Kimodo (runtime nativo) |
|---|---|---|
| Descarga | ~740 MB | ~9,2 GB |
| Codificador de texto | Qwen3-Embedding-0.6B (Q8_0) | Llama-3-LLM2Vec-8B (Q8_0) |
| Codificacion de texto | ~0,2–0,4 s | ~1,1 s, mas carga del codificador de 8 B |
| Muestreo de movimiento | ~2,7 s (24 pasos de flow) | ~14 s (100 pasos de difusion) |
| Ejecucion completa de CLI | ~5 s | ~18–21 s |
| Memoria residente maxima | ~0,87 GB | ~7,6–8,2 GB |

El autor advierte que menor tamano y latencia no implican calidad equivalente: Kimodo produce movimientos claramente mas detallados y fiables. Ademas, la comparacion no controlo la temperatura de cache de ficheros ni la carga de fondo, y cada cifra proviene de una unica ejecucion por prompt. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- Memoria: pico de aproximadamente 0,87 GB de memoria residente; descarga de unos 740 MB (repositorio de 0,9 GB).
- Inferencia en CPU: ONNX Runtime con el proveedor de CPU para el generador y llama.cpp para el codificador; en Apple Silicon, llama.cpp se ejecuta de forma nativa.
- GPU: no se requiere GPU; la model card no documenta aceleracion por GPU ni cifras para A100, H100 o RTX 4090.
- Cabe en cualquier equipo de consumo con al menos 1 GB de memoria disponible para el proceso; el hardware medido es un Apple M5 con 24 GB.
- Despliegue: integrado en QtMeshEditor (C++ nativo) y accesible por su CLI con `--backend qtmesh_t2m`; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp para el generador de movimiento.
- Latencia observada: ~0,2–0,4 s de codificacion de texto, ~2,7 s de muestreo y ~5 s de ejecucion completa de CLI para un clip de 3 segundos (una ejecucion por prompt, sin repeticiones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QtMesh T2M | 22,6 M (generador) + 0,6 B (codificador) | No disponible | ~5 s por clip de 3 s en CPU; calidad inferior a Kimodo segun el autor | Otra (mixed-per-file) | Hugging Face, integrado en QtMeshEditor |
| NVIDIA Kimodo (Kimodo-SOMA-RP-v1.2) | No disponible en la informacion | No disponible | ~18–21 s por clip de 3 s; mayor detalle y fiabilidad | No disponible en la informacion | Repositorio nv-tlabs/kimodo; opcion por defecto en QtMeshEditor |

No se dispone de datos de otros modelos comparables de text-to-motion en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor reconoce que la calidad del movimiento esta claramente por debajo de NVIDIA Kimodo.
- Alta sensibilidad a la semilla: en diez semillas del prompt "a person jumps", cuatro flexionaron las rodillas entre 70 y 86 grados en un salto claro y cuatro apenas se movieron. Conviene generar varias variantes y elegir la mejor.
- Los clips comparativos publicados no son una muestra estadisticamente representativa; uno de ellos usa una semilla distinta (seed 2) para el modelo.
- Solo admite ingles como idioma de prompt.
- La licencia es "mixed-per-file" con condiciones por fichero; es imprescindible revisar LICENSES.md antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto; esos datos figuran como no disponibles.
- La comparacion de rendimiento procede del propio proyecto, sin control de cache ni repeticiones, y con diferencias en el tratamiento del root motion entre ambos backends.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fernandotonon/QtMeshEditor-t2m
- Licencias por fichero: https://huggingface.co/fernandotonon/QtMeshEditor-t2m/blob/main/LICENSES.md
- Dataset de entrenamiento: https://huggingface.co/datasets/fernandotonon/QtMeshEditor-motion-corpus
- Repositorio QtMeshEditor: https://github.com/fernandotonon/QtMeshEditor
- NVIDIA Kimodo: https://github.com/nv-tlabs/kimodo
