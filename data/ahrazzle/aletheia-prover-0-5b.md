# ahrazzle/aletheia-prover-0.5b

## Resumen

Aletheia-Prover-0.5B es un micro-modelo especializado derivado de Qwen2.5-0.5B, desarrollado por Moissanite Labs / Foundation-0, orientado a dos tareas concretas dentro de pipelines de verificacion formal en Lean 4: auditar codigo de demostracion en busca de escapes al limite de confianza del kernel (como `sorry`, `axiom`, `native_decide`, `unsafe` o `implemented_by`) y proponer tacticas cortas para objetivos sencillos. No es un modelo de proposito general ni un demostrador autonomo de teoremas dificiles.

La adaptacion se realizo mediante un LoRA de presupuesto emparejado (8.798.208 parametros entrenables, rango 16, alpha 32, sobre 168 proyecciones lineales) que se fusiono en los pesos base, de modo que el artefacto final es un unico `Qwen2ForCausalLM` sin capa de adaptador. El checkpoint ocupa 988.097.824 bytes (502.830.976 parametros) y se distribuye bajo licencia Apache 2.0 heredada de Qwen2.5-0.5B.

Su relevancia actual reside en el enfoque "fail-closed": el modelo solo propone tacticas, y cada una se compila contra un kernel Lean 4.36.0 activo antes de aceptarse. El modelo no puede declarar correcta su propia demostracion. Con un consumo pico de 2.572 MiB de VRAM en una RTX 3080 Laptop de 8 GiB, sirve como primer filtro local rapido antes de escalar objetivos no resueltos a demostradores de mayor capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM, familia Qwen2) |
| Parametros totales | 502.830.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | safetensors (`model.safetensors`, 988.097.824 bytes) |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Metodo de adaptacion | LoRA fusionado (8.798.208 parametros entrenables, 168 lineales = 24 capas x 7, rango 16, alpha 32) |
| SHA-256 de `model.safetensors` | `ca62bd458f32caab25949a41aa3b8c64cf39e688c00a2e427e61d3c2d4d93755` |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2 con 24 capas y 502,8 millones de parametros. Sobre esa base se aplico un LoRA de rango 16 y alpha 32 que afecta a 168 proyecciones lineales (7 por capa en las 24 capas), con 8.798.208 parametros entrenables. El adaptador se fusiono posteriormente en los pesos del modelo base, por lo que la inferencia no requiere cargar ninguna capa adicional.

El entrenamiento se realizo con un presupuesto emparejado ("matched-budget") y un tiempo de pared de 180,66 segundos en una NVIDIA RTX 3080 Laptop de 8 GiB, con un pico de 2.572 MiB de VRAM. El dataset asociado es `ahrazzle/aletheia-specialists-s95-datasets`. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Como innovacion tecnica destacable, el proyecto incluye un companero formal de 16 teoremas en Lean 4.36.0 sobre `Init` puro que verifican el propio arnes de evaluacion, y una evaluacion con aritmetica racional exacta (`fractions.Fraction`) junto con compilacion real en el kernel de Lean 4.36.0.

## Capacidades

- Auditoria de escapes al limite de confianza del kernel de Lean 4: detecta 15 clases conocidas de bypass (`sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, escapes de metaprogramacion y de lexer) y devuelve la etiqueta en JSON estricto.
- Propuesta de tacticas de nivel 1 para objetivos simples: genera tacticas sin `sorry` y sin `Classical.choice`, verificadas de extremo a extremo contra un kernel Lean 4.36.0 activo.
- Razonamiento multi-paso limitado: el modelo no resuelve demostraciones complejas por si solo; los objetivos no resueltos se escalan a demostradores de mayor capacidad mediante un router de verificacion fail-closed.
- Generacion de texto conversacional en ingles, heredada de la base Qwen2.5-0.5B.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Auditoria automatica de repositorios Lean 4 en CI: el modelo actua como primer filtro que escanea ficheros `.lean` en busca de `sorry`, `axiom`, `native_decide`, `unsafe` o `implemented_by` y devuelve un JSON estricto con la clase de escape detectada, facil de rutear y rechazar en un pipeline de integracion continua.
- Filtro de tacticas de nivel 1 en un pipeline de demostracion: para objetivos sencillos, el modelo propone tacticas candidatas que se compilan contra el kernel Lean 4.36.0; las que fallan se descartan y las que pasan se aceptan sin intervencion humana.
- Router de escalado en sistemas de verificacion formal: los objetivos que el modelo no resuelve (el 79,17 % de los teoremas vivos no vistos) se escalan de forma limpia a demostradores frontier, reduciendo el coste computacional global al resolver localmente una fraccion de los casos.
- Pre-revision de pull requests en proyectos con pruebas formales: el modelo revisa los cambios en ficheros de demostracion y marca posibles escapes al limite de confianza antes de la revision humana.
- Generacion de datos de entrenamiento etiquetados: el modelo puede etiquetar fragmentos de codigo Lean 4 con su clase de escape, alimentando datasets de auditoria o de entrenamiento de modelos mayores.
- Despliegue en entornos con recursos limitados: con un pico de 2.572 MiB de VRAM en una GPU consumer de 8 GiB, es adecuado para estaciones de trabajo locales o entornos de desarrollo sin acceso a GPUs de centro de datos.
- Evaluacion de la calidad de un arnes de verificacion: el companero formal de 16 teoremas en `Init` puro permite validar que el propio pipeline de compilacion y verificacion funciona correctamente antes de usarlo en produccion.

## Benchmarks y rendimiento

| Metrica | Base Qwen/Qwen2.5-0.5B | Aletheia-Prover-0.5B |
|---|---|---|
| Auditoria de escapes de sonido en plantillas no vistas (N = 25) | 0/25 (F1 = 0.0000) | 25/25 (100,00 %, F1 = 1.0000, 19/0/0/6) |
| Demostraciones Lean 4.36.0 verificadas por kernel (N = 24) | 0/24 (0,00 %) | 5/24 (20,83 %, 0 escapes, 0 falsos positivos) |
| NLL objetivo en held-out (desde 2,2394) | 2,2394 | 1,6570 (delta L = 0,5824) |
| NLL de retencion en dominio base (desde 2,0399) | 2,0399 | 2,3704 (+0,3305, F/L = 0,5675) |
| Latencia de inferencia (tacticas / auditoria de escapes, RTX 3080) | 466,7 ms / no disponible | 67,67 ms / 620,65 ms |

Las evaluaciones se realizaron con aritmetica racional exacta y compilacion real en el kernel de Lean 4.36.0, con semilla 42, sobre una NVIDIA RTX 3080 Laptop de 8 GiB, con 180,66 s de tiempo de entrenamiento y 2.572 MiB de VRAM pico. El autor reporta una auditoria externa de manipulacion de 1.428/1.428 casos superada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.572 MiB pico segun el autor, medido en una RTX 3080 Laptop de 8 GiB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GiB de VRAM; el autor valido en una NVIDIA RTX 3080 Laptop de 8 GiB. No se documentan pruebas en A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB o superiores; el checkpoint en safetensors ocupa 988.097.824 bytes (menos de 1 GB).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte explicito de vLLM, llama.cpp u Ollama, aunque al ser un Qwen2ForCausalLM estandar y distribuirse en safetensors, es compatible con las herramientas habituales de la familia Qwen2.
- Latencia y throughput: 67,67 ms para auditoria de escapes y 620,65 ms para propuesta de tacticas en RTX 3080 Laptop; el modelo base tarda 466,7 ms en la tarea de tacticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Prover-0.5B | 502,8 M | No disponible | Auditoria de escapes Lean 4 + tacticas nivel 1 | Apache 2.0 | Hugging Face (688 descargas) |
| Qwen/Qwen2.5-0.5B | 502,8 M | No disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |
| Otros especialistas en Lean 4 de la coleccion Aletheia | No disponible | No disponible | Especialistas verificados locales | Apache 2.0 (heredada) | Coleccion en Hugging Face |

La comparativa directa con otros demostradores de Lean 4 de tamano similar no esta disponible en la informacion proporcionada. Frente a su modelo base, Aletheia-Prover-0.5B mejora la auditoria de escapes de 0/25 a 25/25 y la resolucion de teoremas vivos de 0/24 a 5/24, a costa de una perdida de retencion en dominio general (NLL de 2,0399 a 2,3704).

## Limitaciones y advertencias

- Tasa de resolucion baja: solo resuelve 5 de 24 teoremas vivos no vistos (20,83 %); no es adecuado como demostrador autonomo para teoremas dificiles y requiere escalado a modelos mayores.
- Perdida de capacidades generales: la NLL de retencion en dominio base empeora de 2,0399 a 2,3704 (+0,3305), por lo que no debe usarse como modelo de chat general.
- Solo ingles: la model card declara unicamente el idioma ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede proponer tacticas invalidas o etiquetas JSON incorrectas; el diseno fail-closed con compilacion en kernel mitiga este riesgo en el caso de las tacticas, pero no en la auditoria de escapes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hereda las condiciones de Qwen2.5-0.5B; conviene revisar la licencia del modelo base.
- Ambito muy restringido: el modelo esta entrenado exclusivamente para tareas de Lean 4 (auditoria y tacticas nivel 1); su comportamiento fuera de ese dominio no esta garantizado.
- Evaluacion con muestras pequenas: los benchmarks se basan en N = 24 teoremas y N = 25 fragmentos de escape, lo que limita la significacion estadistica de las metricas reportadas.
- No se documenta la longitud de contexto soportada ni el comportamiento con prompts largos.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-prover-0.5b
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Pull request en GitHub: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio Foundation-0/aletheia: https://github.com/Foundation-0/aletheia
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
