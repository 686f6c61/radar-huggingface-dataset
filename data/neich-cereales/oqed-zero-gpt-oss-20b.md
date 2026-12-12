# neich-cereales/oqed-zero-gpt-oss-20b

## Resumen

oqed-zero gpt-oss-20b es un ajuste fino del modelo gpt-oss-20b de OpenAI (en su version BF16 publicada por Unsloth) orientado a una tarea muy concreta: generar ensamblador x86-64 que supere en velocidad a `clang -O3 -march=x86-64-v3` para una funcion C dada. Lo desarrolla el usuario neich-cereales como participacion en la competicion White Circle Halo, y se entrena mediante aprendizaje por refuerzo con GRPO dentro del entorno Halo, usando como recompensa el verificador del proyecto oqed.

El modelo parte de una arquitectura transformer de tipo MoE (gpt_oss) con 20.914.757.184 parametros totales segun los pesos en safetensors. El ajuste consiste en una LoRA de rango 64 entrenada durante solo 42 pasos y fusionada posteriormente en BF16, por lo que conserva integramente las capacidades del modelo base y anade una especializacion en generacion de codigo ensamblador verificado.

Su relevancia es acotada pero interesante: demuestra que un ciclo de RL corto con una recompensa verificable y estricta (el codigo debe ensamblar, respetar la convencion de llamadas y coincidir con la funcion C en todas las entradas de prueba) puede mejorar de forma medible una capacidad muy especializada. Sobre 401 funciones reservadas, la correccion pasa del 42,4 % del base al 55,8 %, y la proporcion de casos que superan a clang -O3 en al menos un 5 % sube del 8,8 % al 11,1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt_oss) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merge BF16 de una LoRA de rango 64) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt_oss del base gpt-oss-20b, un transformer con mezcla de expertos (MoE) del que no se detallan en la informacion disponible el numero de expertos, los parametros activos por token ni la longitud de contexto nativa. El ajuste no modifica la arquitectura: se entrena una LoRA de rango 64 sobre `unsloth/gpt-oss-20b-BF16` durante 42 pasos y se fusiona en un checkpoint BF16.

El entrenamiento usa aprendizaje por refuerzo con GRPO en el entorno Halo, con el verificador de oqed como funcion de recompensa. La recompensa exige que la respuesta ensamble correctamente, respete la convencion de llamadas x86-64 y coincida con la funcion C en todas las entradas de prueba; ademas, otorga mas puntos cuanto mas rapido se ejecuta el codigo generado en comparacion con clang. El modelo se entreno con una herramienta `check`, 4 comprobaciones y 6 turnos, a esfuerzo de razonamiento medio, y segun el autor rinde mejor en esa configuracion. Las respuestas terminan con un bloque `<asm>`. El dataset de entrenamiento es `neich-cereales/oqed-zero-asm`, y la receta, el entorno y la evaluacion estan en la carpeta `oqed_zero/` del repositorio IgnacioSearles/halo.

## Capacidades

- Generacion de ensamblador x86-64 a partir de funciones C, con el objetivo de superar a `clang -O3 -march=x86-64-v3` en velocidad.
- Razonamiento multi-turno con herramienta: el modelo esta entrenado para usar una herramienta `check` hasta 4 veces a lo largo de 6 turnos.
- Modo de razonamiento configurable (se entreno y evalua a esfuerzo medio).
- Salida estructurada: las respuestas finalizan con un bloque `<asm>` que contiene el codigo ensamblador.
- Capacidades generales del base gpt-oss-20b (generacion de texto, codigo y razonamiento), no evaluadas de forma especifica en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Optimizacion de kernels criticos: dada una funcion C de un bucle interno, el modelo propone una version en ensamblador que se verifica con oqed y se compara contra clang; es adecuado porque su recompensa de entrenamiento es exactamente esa metrica.
- Generacion de candidatos para autotuning: se pueden producir varias propuestas de ensamblador por funcion y filtrarlas con el verificador, ya que el modelo fue entrenado para autocorregirse usando la herramienta `check`.
- Investigacion en RL con recompensas verificables: sirve como caso de estudio reproducible de GRPO con un verificador estricto (ensamblado, convencion de llamadas y equivalencia funcional) para estudiar senales de recompensa densas.
- Docencia y analisis de codegen: permite comparar el ensamblador generado por el modelo con el de clang -O3 para ilustrar tecnicas de optimizacion a nivel de instruccion.
- Prototipado de microoptimizaciones en pipelines de compilacion: integrado en un paso previo a la compilacion, puede generar candidatos que un ingeniero revise antes de adoptarlos.
- Evaluacion de modelos en tareas de codigo de bajo nivel: util como referencia en benchmarks de generacion de ensamblador con verificacion formal de correccion.

## Benchmarks y rendimiento

Resultados sobre las 401 funciones reservadas de `neich-cereales/oqed-zero-asm` (3 semillas):

| Metrica | oqed-zero gpt-oss-20b | gpt-oss-20b base |
|---|---|---|
| Correccion (ensambla, convencion correcta y coincide con la C) | 55,8 % | 42,4 % |
| Supera a clang -O3 en al menos un 5 % | 11,1 % | 8,8 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 42 GB solo para pesos (el repositorio ocupa 41,9 GB), mas overhead de contexto y cache KV; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cuantizaciones de 8 y 4 bits reducirian el requisito aproximadamente a 21 GB y 11 GB respectivamente, pero no se han publicado conversiones oficiales (GGUF, AWQ, GPTQ) en la informacion disponible.
- GPU consumer: en BF16 no cabe en tarjetas de 24 GB (RTX 4090); con cuantizacion de 4 bits podria ser viable en RTX 4090 o similares, sin datos publicados de calidad o latencia.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo gpt_oss en safetensors, es compatible con los runners habituales de ese formato (vLLM, TGI), aunque no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oqed-zero gpt-oss-20b | 20,9 mil millones | no disponible | Ensamblador x86-64 verificado | Apache 2.0 | Hugging Face (23 descargas) |
| gpt-oss-20b (base) | 20,9 mil millones | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| clang -O3 -march=x86-64-v3 | no aplica | no aplica | Compilador C a x86-64 | LLVM (Apache 2.0 con excepciones) | Estandar |

La comparacion relevante es contra el base y contra clang como referencia de rendimiento del codigo generado; no se dispone de otros modelos especializados en generacion de ensamblador con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que cualquier ensamblador generado debe tratarse como no fiable hasta que oqed o pruebas propias lo verifiquen; la tasa de correccion es del 55,8 %, es decir, casi la mitad de las salidas fallan en el conjunto de evaluacion.
- Solo supera a clang -O3 en al menos un 5 % en el 11,1 % de los casos, por lo que la mejora de rendimiento es la excepcion y no la norma.
- El ajuste es muy corto (42 pasos, LoRA de rango 64); es probable que el modelo haya perdido parte del alineamiento o de las capacidades generales del base, aunque no hay datos publicados al respecto.
- Entrenado con una configuracion concreta (herramienta `check`, 4 comprobaciones, 6 turnos, esfuerzo de razonamiento medio); usarlo fuera de esa configuracion puede degradar el rendimiento segun el autor.
- No hay informacion sobre sesgos, comportamiento multilingue ni riesgos de alucinacion mas alla de la naturaleza no fiable del codigo generado.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base gpt-oss-20b, que conviene revisar.
- El modelo esta pensado para funciones C y x86-64; no se ha validado para otras arquitecturas ni lenguajes.
- Comunidad muy reducida (23 descargas, 0 likes) y sin validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neich-cereales/oqed-zero-gpt-oss-20b
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/neich-cereales/oqed-zero-asm
- Writeup del proyecto: https://huggingface.co/spaces/neich-cereales/oqed-zero
- Repositorio Halo (receta y entorno): https://github.com/IgnacioSearles/halo/tree/work/oqed_zero
- Repositorio Halo (principal): https://github.com/whitecircle/halo
- Verificador oqed: https://github.com/IgnacioSearles/oqed
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
