# HeewoongNoh/Llama-3.1-8B-CondMSP-adapters

## Resumen

Llama-3.1-8B-CondMSP-adapters es un conjunto de adaptadores LoRA publicados por HeewoongNoh sobre el modelo base meta-llama/Meta-Llama-3.1-8B-Instruct. Forma parte del trabajo *CondMSP: Condition-Informed and Resource-Aware Inorganic Materials Synthesis Planning*, orientado a la planificacion de sintesis de materiales inorganicos. El repositorio incluye una unica carpeta, `sop/`, con el adaptador para la tarea de prediccion de operaciones de sintesis condicionada por condiciones de reaccion (SOP, synthesis operation prediction).

El problema que aborda es la generacion de secuencias de operaciones de sintesis a partir de un material objetivo, sus precursores y las condiciones de sintesis predichas. Es un dominio muy especializado dentro de la quimica computacional y la ciencia de materiales, donde los modelos generalistas rinden peor sin ajuste. El adaptador se entrena con QLoRA sobre el modelo base en 4 bits y no distribuye pesos del modelo base: solo los pesos del adaptador en formato safetensors, con un tamano de repositorio de 0,1 GB.

Su relevancia es acotada pero clara: demuestra como un modelo de lenguaje de 8.000 millones de parametros puede especializarse en una tarea cientifica estructurada mediante LoRA de bajo rango, manteniendo el coste de entrenamiento y de despliegue muy contenido. La ventana de contexto y el resto de especificaciones heredan las del modelo base, que no se detallan en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptadores LoRA sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 8.000 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Base entrenado con QLoRA en 4 bits; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License, con Acceptable Use Policy |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); no incluye pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se construye sobre meta-llama/Meta-Llama-3.1-8B-Instruct, un transformer decoder-only de la familia Llama 3.1. El ajuste se realiza mediante QLoRA con el modelo base cuantizado en 4 bits. Los hiperparametros declarados son rango LoRA 16, alpha 32, dropout 0,1, proyecciones objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`, tasa de aprendizaje 2e-4, batch efectivo 2 y 3 epocas.

En cuanto a la decodificacion, la model card indica 30 beams sin muestreo, un maximo de 256 tokens nuevos y parada cuando se completa la lista de operaciones. El entrenamiento se apoya en recetas de sintesis extraidas mediante mineria de texto de la literatura de materiales, por lo que la cobertura del adaptador depende de la composicion de ese corpus. No se indica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en el adaptador. Los datos de entrenamiento tampoco se detallan mas alla de esa descripcion de origen.

## Capacidades

- Prediccion de secuencias de operaciones de sintesis (SOP) a partir de un material objetivo, sus precursores y las condiciones de sintesis predichas.
- Generacion de texto en formato de lista estructurada, con parada al completarse la secuencia.
- Especializacion en quimica inorganica y planificacion de sintesis de materiales.
- Hereda las capacidades generales de instrucciones y generacion de Llama 3.1 8B Instruct, aunque el adaptador esta ajustado para la tarea SOP.
- No se documentan tool calling, function calling, modo de razonamiento explicito ni capacidades de vision o audio.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Planificacion de rutas de sintesis en investigacion: dado un material inorganico objetivo y sus precursores, el adaptador genera la secuencia de operaciones de sintesis para su validacion por un experto.
- Generacion de borradores de protocolos experimentales: los quimicos pueden obtener una secuencia candidata como punto de partida antes de disenar el experimento real.
- Asistencia a la mineria de literatura: permite contrastar recetas extraidas de articulos con predicciones del modelo para detectar propuestas atipicas.
- Filtrado previo de candidatos en pipelines de descubrimiento de materiales: descarta combinaciones de precurssores y condiciones que no generan una secuencia de operaciones plausible.
- Ciencia de datos sobre recetas de sintesis: generar variables etiquetadas (secuencia de operaciones) sobre conjuntos de materiales para analisis estadistico.
- Formacion y demostracion de ajuste LoRA en dominio cientifico: sirve como ejemplo reproducible de adaptacion de bajo rango de un modelo de 8B a una tarea tecnica concreta.
- Integracion en entornos de investigacion con recursos limitados: al usar solo el adaptador y un base de 8B cuantizable, es viable desplegarlo en una unica GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa 0,1 GB; el coste real depende del modelo base Llama 3.1 8B. En FP16 serian aproximadamente 16 GB; en 8 bits unos 8-9 GB; en 4 bits (GGUF Q4) del orden de 5-6 GB, sin contar la cache KV.
- GPU recomendadas: A100 o H100 para cargas con multiples peticiones y decodificacion por lotes; RTX 4090 o similares con 24 GB para FP16 o cuantizacion 8/4 bits.
- Uso en GPU de consumo: cabe en GPUs con 16 GB o mas en cuantizacion 4/8 bits; en 8 GB es posible solo con cuantizaciones bajas y contextos cortos.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; vLLM, TGI, llama.cpp y Ollama para servir el modelo base mergado o con adaptador segun soporte. La model card usa un script propio (`scripts/predict.py`) con decodificacion por haz de 30.
- Latencia y throughput estimados: no disponibles. La configuracion de 30 beams sin muestreo y hasta 256 tokens nuevos implica mas coste que decodificacion greedy, por lo que conviene medirla en el entorno objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-CondMSP-adapters | Adaptador LoRA sobre 8B | No disponible | Prediccion de operaciones de sintesis (SOP) | Llama 3.1 Community License | Hugging Face, 0 descargas, 0 likes |
| Meta-Llama-3.1-8B-Instruct (base) | 8.000 millones | No disponible | Instrucciones generales | Llama 3.1 Community License | Amplia, modelo base requerido |
| Adaptadores LoRA de dominio quimico/materials publicados en HF | Variable | No disponible | Tareas especificas de quimica | Depende del autor | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo para esta ficha; la comparacion se limita a especificaciones declaradas.

## Limitaciones y advertencias

- Las salidas son predicciones del modelo y no protocolos experimentales validados; requieren revision por expertos antes de cualquier uso de laboratorio.
- La cobertura depende del corpus de recetas de sintesis extraidas de la literatura de materiales, con los sesgos propios de esa fuente.
- El adaptador esta etiquetado solo para ingles; no se garantiza su comportamiento en otros idiomas.
- Requiere aceptar la licencia y autenticacion en Hugging Face para acceder al modelo base meta-llama/Meta-Llama-3.1-8B-Instruct.
- La licencia Llama 3.1 Community License impone condiciones y una Acceptable Use Policy; no es una licencia de uso comercial sin restricciones.
- No se documentan longitudes de contexto propias del adaptador ni pruebas de robustez frente a entradas mal formadas.
- El repositorio tiene 0 descargas y 0 likes y una fecha de actualizacion muy reciente, por lo que no existe evidencia publica de uso en produccion.
- La decodificacion declarada (30 beams, hasta 256 tokens) puede producir salidas mas costosas y menos diversas que un muestreo controlado.

## Enlaces

- Hugging Face: https://huggingface.co/HeewoongNoh/Llama-3.1-8B-CondMSP-adapters
- Codigo y scripts del proyecto: https://github.com/HeewoongNoh/CondMSP-Official
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Paper y demos adicionales: no disponibles en la informacion proporcionada.
