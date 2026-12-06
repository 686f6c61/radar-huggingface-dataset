# Johneeee/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-oQ5e

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-oQ5e es una cuantizacion de 5 bits de un modelo de la familia Qwen 3.5, publicada por el usuario Johneeee en Hugging Face. El repositorio no contiene un modelo entrenado desde cero, sino una conversion de pesos a formato MLX safetensors realizada con la herramienta oQ (oMLX v0.7.0.dev2), que aplica cuantizacion de precision mixta con grupo de tamano 64. El nombre comercial acumula etiquetas de modificacion (TWIN-TURBO, Fable, Cold-Fusion, ULTRA-HERETIC, Uncensored) que no vienen acompanadas de documentacion tecnica en la model card.

El dato objetivo disponible es el recuento de parametros en safetensors: 26.895.998.464 (aproximadamente 26,9 mil millones), lo que concuerda con la denominacion "27B" del nombre. El repositorio ocupa 19,2 GB, coherente con pesos de 5 bits mas metadatos. La libreria declarada es mlx, lo que restringe el uso practico a hardware Apple Silicon.

La relevancia de esta ficha es fundamentalmente critica: se trata de un artefacto con muy poca trazabilidad (90 descargas, 2 likes, sin licencia declarada, sin idiomas declarados, sin pipeline definido y sin model card tecnica mas alla de los parametros de cuantizacion). Cualquier evaluacion de sus capacidades reales requiere inspeccion directa de los pesos y validacion empirica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (declarada en la model card); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, grupo de tamano 64, precision mixta (oQ / oMLX v0.7.0.dev2) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card solo declara el tipo de modelo como qwen3_5 y describe el proceso de cuantizacion: 5 bits con grupo de 64, generado con oQ (oMLX v0.7.0.dev2) en formato MLX safetensors. No se especifica si el modelo base emplea atencion completa, atencion lineal, mezcla de expertos o una combinacion hibrida, ni se detalla el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco hay informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otro ajuste por preferencias. Las etiquetas del nombre sugieren fusion de modelos o ajustes adicionales (TWIN, Fable, Cold-Fusion), pero no existe documentacion que explique que tecnicas se aplicaron ni con que datos. La unica innovacion verificable es el propio esquema de cuantizacion de precision mixta de oQ, que asigna bits de forma no uniforme segun la sensibilidad de cada capa.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable por herencia del modelo base Qwen 3.5, no verificada en este repositorio.
- Razonamiento y matematicas: no disponible como dato verificado; el nombre no documenta modos de pensamiento ni etiquetas think.
- Generacion de codigo: no disponible como dato verificado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Efecto de la cuantizacion: la conversion a 5 bits con grupo de 64 puede degradar tareas sensibles a precision numerica (aritmetica, generacion de codigo largo), pero no hay evaluacion publicada en el repositorio.

## Casos de uso

- Prototipado local en Apple Silicon: cargar los pesos con MLX en un Mac con memoria unificada suficiente para experimentar con un modelo de ~27 B a 5 bits, sin depender de GPUs dedicadas.
- Investigacion sobre cuantizacion: comparar la salida del modelo a 5 bits/grupo 64 frente al modelo base en tareas controladas, para medir la perdida de calidad introducida por oQ.
- Auditoria de artefactos no documentados: usar este repositorio como caso de estudio de riesgos de supply chain en Hugging Face (nombres no descriptivos, licencia ausente, autor unico con bajo historial).
- Generacion de texto offline en estaciones de trabajo macOS: inferencia por lotes de borradores o resumenes en entornos sin conexion, siempre que se valide antes la calidad real del modelo.
- Evaluacion comparativa de formatos: contrastar MLX safetensors frente a GGUF del mismo modelo base para medir throughput y consumo de memoria en hardware Apple.
- Filtrado y clasificacion de texto en pipelines internos: uso como componente de bajo coste en tareas simples, con validacion previa de sesgos y alucinaciones por la ausencia de evaluacion publicada.
- Base para ajuste fino experimental: punto de partida para LoRA en MLX, asumiendo que la licencia del modelo base lo permita (dato no disponible en este repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor no aporta comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 19,2 GB, por lo que se necesita al menos ~20 GB libres para cargar los pesos; con overhead de contexto y cache KV, un minimo practico de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon exclusivamente (libreria mlx). Equipos viables: Mac Studio o MacBook Pro con M3/M4 Max o Ultra de 36 GB o mas; los modelos de 16-18 GB no son suficientes.
- GPU NVIDIA/AMD: no soportadas directamente por este repositorio al estar en formato MLX; requeriria conversion a otro formato.
- Consumer GPU: no cabe en RTX 4090 (24 GB) sin conversion de formato y posiblemente cuantizacion adicional; el formato MLX no es compatible con CUDA.
- Opciones de despliegue: MLX (mlx-lm) como via nativa; llama.cpp, Ollama, vLLM o TGI requeririan conversion previa a GGUF o safetensors estandar, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-27B oQ5e) | ~26,9 B | no disponible | MLX safetensors 5-bit | no disponible | 90 descargas |
| Modelo base Qwen 3.5 (27B aprox.) | ~27 B (inferido del nombre) | no disponible | safetensors | no disponible en esta ficha | repositorio oficial de Qwen |
| Otras cuantizaciones del mismo base (GGUF Q5_K_M) | ~27 B | segun base | GGUF | segun base | amplia en Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial; hay que verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Trazabilidad insuficiente: autor unico, 90 descargas, 2 likes y model card sin informacion sobre datos, evaluacion ni cambios respecto al base.
- Nombre no descriptivo: las etiquetas TWIN-TURBO, Fable, Cold-Fusion, ULTRA-HERETIC y Uncensored no tienen documentacion tecnica asociada; "Uncensored" implica posible ausencia de filtros de seguridad, con riesgo de contenido inapropiado o danino.
- Riesgo de alucinacion: no evaluado; la cuantizacion a 5 bits puede incrementar errores en tareas de razonamiento y calculo.
- Sesgos: desconocidos; no hay evaluacion de sesgos ni de comportamiento multilingue.
- Restriccion de plataforma: formato MLX limita el uso a Apple Silicon; no es portable a CUDA sin conversion manual.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o RAG sin determinar empiricamente la ventana efectiva.
- Riesgo de supply chain: pesos publicados por un tercero sin verificacion; conviene inspeccionar los tensores y comparar con el modelo base antes de ejecutarlos en entornos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Johneeee/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-oQ5e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelos base Qwen: no disponible en la informacion proporcionada (no se enlaza el repositorio oficial del modelo original).
