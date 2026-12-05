# Harsha001/flint-v1.1-ROCmFPX

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI, orientado especificamente a agentes de programacion y tareas de codigo. El modelo cuenta con 39.785 millones de parametros totales distribuidos en 256 expertos, de los cuales 6 estan activos por token, resultando en aproximadamente 2.500 millones de parametros activos por token. Esta ficha describe la cuantizacion ROCmFPX publicada por el usuario Harsha001, que adapta el modelo base a tipos de peso de baja precision optimizados para GPUs AMD mediante Vulkan y HIP/ROCm.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parametros en equipos con 32-64 GB de memoria, algo impensable con los cuantizados convencionales de llama.cpp. El autor reporta que su cuantizado Q4 de 23,3 GB presenta una divergencia KL de 0,568 frente a BF16, claramente mejor que el Q4_K_M estandar (0,752) y con 0,9 GB menos de tamano. El cuantizado Q8 de 41,1 GB tambien supera al Q8_0 convencional (0,256 frente a 0,282).

Es importante senalar que estos archivos requieren un fork especifico de llama.cpp (ROCmFPX, rama `qwen4`) y no cargan en llama.cpp estandar, LM Studio ni Ollama. Ademas, el autor indica que los archivos solo se verificaron en CPU y no se han probado aun en GPUs AMD reales, lo que constituye una limitacion critica para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 256 expertos con 6 activos por token |
| Parametros totales | 39.785.323.895 (aproximadamente 39,8 mil millones) |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX, Q4_0_ROCMFP4 (con base Q8 en capas sensibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX para Vulkan y HIP/ROCm) |

## Arquitectura y entrenamiento

Flint v1.1 es un transformer de tipo mezcla de expertos con 256 expertos enrutados y 6 activos por token, lo que da lugar a unos 2.500 millones de parametros activos sobre un total de 39,8 mil millones. Los pesos enrutados de los expertos concentran aproximadamente el 95 % del total; el resto (atencion, experto compartido, las dos capas densas iniciales y la capa de salida) es pequeno pero sensible a la cuantizacion, por lo que todas las variantes publicadas lo mantienen en 8 bits. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no esta en el modelo base sino en el proceso de cuantizacion. El autor utiliza el fork ROCmFPX de llama.cpp, que anade tipos de peso de baja precision para GPUs AMD (Vulkan y HIP/ROCm), y aplica la opcion `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que multiplica cada tensor de pesos por una potencia de dos antes de cuantizar y almacena la inversa en un tensor `.scale` que el runtime aplica. Esto es necesario porque los pesos de Flint son muy pequenos y, sin este ajuste, el paso minimo fijo de la escala de bloque de ROCmFPX destruye buena parte de su precision. La matriz de importancia se calculo con 64 fragmentos de 2048 tokens de conversaciones agenticas y de tool calling renderizadas con la plantilla de chat propia de Flint, sobre una copia temporal en Q8_0 estandar.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion y edicion de codigo, incluida la resolucion de problemas de programacion (el autor verifico una funcion Python `merge_sorted(a, b)` y un one-liner de bash).
- Soporte de tool calling y function calling, segun la model card del modelo base y la composicion del dataset de calibracion.
- Capacidades agenticas y razonamiento multi-paso, orientadas a agentes de programacion.
- Modo de razonamiento previo a la respuesta (etiquetas think), confirmado en las pruebas del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de programacion autonoma: el modelo esta disenado especificamente para este escenario y su naturaleza MoE permite ejecutar 39,8 mil millones de parametros con solo unos 2.500 millones activos por token, reduciendo el coste computacional por paso en bucles agenticos largos.
- Asistente de codigo en estaciones de trabajo con GPU AMD: gracias a los cuantizados ROCmFPX, un equipo con 32-64 GB de memoria puede ejecutar el modelo en Vulkan o HIP/ROCm, algo que los cuantizados estandar no permiten con la misma calidad.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la plantilla de chat compatible con `llama-server` permiten integrarlo como servicio local de generacion y revision de parches.
- Prototipado e investigacion en hardware de consumo: el cuantizado Q4 de 23,3 GB hace viable experimentar con un MoE de 40.000 millones en GPUs de gama alta de consumo con suficiente VRAM o memoria unificada (por ejemplo, placas Strix Halo, mencionadas en las etiquetas).
- Automatizacion de tareas de shell y scripting: las pruebas del autor incluyen la generacion de un one-liner de bash para contar lineas de archivos `.py`, lo que sugiere utilidad en tareas de administracion y automatizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de divergencia KL y perplejidad publicados convierten este repositorio en una referencia util para investigadores que estudien el impacto de la cuantizacion de baja precision en modelos MoE.
- Asistencia conversacional tecnica: la plantilla de chat y el modo de razonamiento previo permiten desplegarlo como asistente local con contexto multi-turno, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de calidad de cuantizacion medidas sobre 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16, en CPU:

| Archivo | Tamano | Divergencia KL vs BF16 | Mismo token top que BF16 | Perplejidad |
|---|---:|---:|---:|---:|
| `flint-v1.1-Q8_0_ROCMFPX.gguf` | 41,1 GB | 0,256 | 88,0 % | 84,87 |
| `flint-v1.1-Q6_K_ROCMFPX.gguf` | 32,8 GB | 0,338 | 85,8 % | 85,69 |
| `flint-v1.1-Q4_0_ROCMFP4_Q8BASE.gguf` | 23,3 GB | 0,568 | 79,5 % | 85,73 |
| Q8_0 estandar (referencia, no publicado) | 42,4 GB | 0,282 | 87,1 % | no disponible |
| Q4_K_M estandar (referencia, no publicado) | 24,2 GB | 0,752 | 74,8 % | no disponible |

La perplejidad BF16 de referencia es 84,70. El autor advierte que estos valores son altos porque Flint 1.1 es mucho menos seguro sobre texto enciclopedico que la primera version de Flint (perplejidad 84,7 frente a 19,1), y que la divergencia KL crece con esa incertidumbre tanto en los cuantizados estandar como en los suyos; por ello recomienda comparar solo filas dentro de esta tabla.

## Requisitos de hardware

- VRAM estimada: 23,3 GB para el Q4, 32,8 GB para el Q6 y 41,1 GB para el Q8 (mas overhead de contexto y cache KV).
- GPUs recomendadas: el fork soporta Vulkan y HIP/ROCm; la model card menciona `gfx1151` (Strix Halo) y `gfx1100` (Radeon RX 7900) como objetivos de compilacion.
- GPU de consumo: el Q4 es viable en equipos con 32-64 GB de memoria; el autor lo recomienda como punto de partida en esas configuraciones. No se confirma compatibilidad con GPUs NVIDIA.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (rama `qwen4`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`. No funciona en llama.cpp estandar, LM Studio ni Ollama.
- Comando de ejemplo: `llama-server -m flint-v1.1-Q4_0_ROCMFP4_Q8BASE.gguf -ngl 999 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles; los archivos solo se han verificado en CPU, no en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Flint v1.1 (ROCmFPX, este repo) | 39,8 B / ~2,5 B | No disponible | Apache-2.0 | GGUF para fork ROCmFPX | Cuantizacion optimizada para AMD; sin probar en GPU |
| Flint v1.1 (base, RecursiveSI) | 39,8 B / ~2,5 B | No disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo de referencia sin cuantizar |
| Flint 1.0 (ROCmFPX, Harsha001) | No disponible | No disponible | Apache-2.0 | GGUF para fork ROCmFPX | Version anterior; perplejidad BF16 de 19,1 frente a 84,7 de 1.1 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Flint v1.1 con modelos de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los archivos requieren un fork no oficial de llama.cpp (ROCmFPX, rama `qwen4`); no cargan en llama.cpp estandar, LM Studio ni Ollama.
- El autor indica explicitamente que los archivos solo se verificaron en CPU y no se han probado aun en GPUs AMD, por lo que el rendimiento real en el hardware objetivo es desconocido.
- La perplejidad del modelo base sobre texto enciclopedico es alta (84,7), lo que sugiere menor fiabilidad en dominios generales frente a la primera version de Flint (19,1).
- Riesgo de alucinacion en tareas fuera del dominio de codigo y agentes, dado el enfoque del modelo base.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en produccion multilingue o con contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero el fork de llama.cpp necesario debe evaluarse por separado.
- El nombre del archivo Q6 usa `Q6_K` por conveniencia del panel de hardware del Hub, aunque los pesos de los expertos son `Q6_0_ROCMFPX`; conviene no confundirlo con un cuantizado estandar.
- La cuantizacion es una publicacion no oficial de Recursive; el credito del modelo corresponde a sus autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flint-v1.1-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio de la primera version de Flint (ROCmFPX): https://huggingface.co/Harsha001/flint-ROCmFPX
