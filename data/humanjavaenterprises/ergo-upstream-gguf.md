# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen

Ergo es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR, con 1,1 billones de parametros totales y aproximadamente 55.000 millones de parametros activos por token. La version aqui descrita es una cuantizacion GGUF realizada por HumanjavaEnterprises a partir del checkpoint BF16 original (Amazon-FMR/Ergo-bf16), disenada especificamente para ejecutarse en una unica tarjeta grafica de 96 GB junto con memoria RAM del sistema, empleando llama.cpp upstream sin modificaciones.

El objetivo de esta build es hacer viable la inferencia de un modelo de escala trillonaria en hardware de estacion de trabajo single-GPU, algo que las versiones originales en BF16 (2,2 TB) y MXFP4 (583 GiB) no permiten. Para ello, los expertos enrutados se cuantizan a aproximadamente 1,9 bits por peso mediante una importance matrix calculada sobre el propio modelo, mientras que el resto de componentes (atencion, experto compartido, capa densa 0, embeddings y salida) se mantienen en Q8_0.

Es relevante ahora porque demuestra que es posible servir un modelo de 1,1T de parametros con velocidades de decodificacion de entre 7 y 17 tokens por segundo en una sola GPU profesional, abriendo la puerta a evaluaciones practicas de modelos de esta escala sin infraestructura de cluster. La licencia es la Amazon Ergo Open-Weights License, que incluye una politica de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1T) |
| Parametros activos | 55B (aproximado, segun model card) |
| Longitud de contexto | No especificada en la informacion; probado a 8k, soporta contextos mayores segun el autor |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados, ~1,92 bpw), Q8_0 (atencion, experto compartido, capa densa 0, embeddings, salida), F32 (routers, norms, scales), IQ1_M para `up` de expertos |
| Idiomas soportados | No disponible |
| Licencia | Amazon Ergo Open-Weights License (other) |
| Formato de pesos | GGUF (7 shards, 265,5 GiB, 2,06 bpw global) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mezcla de expertos con 1,1 billones de parametros totales y unos 55.000 millones activos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base de Amazon y no se reproducen aqui. Lo que si se especifica es la estructura de cuantizacion: los expertos enrutados de las capas MoE se comprimen a IQ1_M (proyeccion `up`) e IQ2_XXS (proyeccion `down`), con las capas 1-3 y 62-63 en IQ2_XXS, alcanzando 1,92 bits por peso en esas matrices. El resto de componentes se mantiene en Q8_0 y los routers, normas y escalas en F32.

La innovacion tecnica principal de esta build es el uso de una importance matrix (imatrix) calculada especificamente sobre Ergo, con 372 secuencias de 2048 tokens, que cubre los 256 expertos de cada capa MoE. Esta imatrix se incluye como archivo separado (`ergo-imatrix.gguf`) y puede reutilizarse para otras cuantizaciones del mismo modelo o de sus fine-tunes. El resultado es una cuantizacion que preserva mejor la calidad que una cuantizacion generica a bits tan bajos, aunque el propio autor advierte que a ~2 bits por peso de experto se espera cierta perdida respecto a BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Razonamiento matematico: 96,4% en GSM8K con razonamiento desactivado (241/250, greedy).
- Conocimiento general: 82,6% en MMLU (413/500, muestra con semilla, greedy, razonamiento desactivado).
- Soporte de tool calling / function calling a traves de `--jinja` en llama.cpp, que interpreta el formato nativo `<ctrl3>…<ctrl4>` de Ergo, incluidas llamadas paralelas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento de rechazo alineado con el modelo base: 19 de 20 prompts que un modelo estandar declinaria fueron rechazados.
- Sin vision ni audio documentados en esta build.

## Casos de uso

- Evaluacion de modelos a escala trillonaria en hardware de estacion de trabajo: un investigador con una RTX PRO 6000 Blackwell (96 GB) y 256 GB de RAM puede ejecutar el modelo completo sin poda para estudiar su comportamiento, gracias a los 265,5 GiB en 7 shards y a la receta de llama.cpp documentada.
- Generacion de codigo y razonamiento tecnico en pipelines internos: el soporte de tool calling via `--jinja` permite integrar Ergo en flujos de agente que invocan funciones externas, con la ventaja de un modelo de gran capacidad ejecutandose en una sola maquina.
- Analisis de documentos largos: aunque solo se ha medido a 8k de contexto, el autor indica que Ergo soporta contextos mayores; con `-c 32768` configurado en los comandos de ejemplo, es adecuado para resumir y extraer informacion de documentos extensos.
- Prototipado de asistentes conversacionales con razonamiento controlable: el flag `enable_thinking` permite alternar entre respuestas directas y cadenas de razonamiento segun la tarea, util para comparar calidad y latencia en un mismo despliegue.
- Investigacion sobre cuantizacion extrema: la imatrix incluida y la receta reproducible en el repositorio de GitHub permiten generar nuevas cuantizaciones de Ergo o de sus fine-tunes y comparar su degradacion, sirviendo como banco de pruebas para tecnicas de compresion a ~2 bits.
- Despliegue de referencia para benchmarking de llama.cpp: la build esta pensada para `llama-server` upstream (commit `ee467158` o posterior) y documenta velocidades de 7,4 tok/s (token-weighted) y 16,87 tok/s medianos con expert cache, lo que la convierte en un caso de prueba realista para optimizaciones de llama.cpp en modelos MoE gigantes.
- Sustitucion de APIs externas en entornos con requisitos de privacidad: al ejecutarse localmente en una sola GPU, permite procesar datos sensibles sin enviarlos a servicios en la nube, sujeto a los terminos de la licencia de Amazon.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Perplejidad wikitext-2 (contexto 512, 150 chunks) | 3,2526 ± 0,0311 |
| GSM8K (250, greedy, razonamiento desactivado) | 241/250 = 96,4% |
| MMLU (500, muestra con semilla, greedy, razonamiento desactivado) | 413/500 = 82,6% |
| Comprobacion de rechazo (20 prompts) | 19/20 rechazados |
| Velocidad de decodificacion (token-weighted sobre las evals) | 7,4 tok/s |
| Velocidad con expert cache (mediana, 6 generaciones de 768 tokens) | 16,87 tok/s |

No existe una linea base en precision completa: las versiones BF16 (2,2 TB) y MXFP4 (583 GiB) de Amazon no caben en la maquina de pruebas (una RTX PRO 6000 Blackwell Max-Q de 96 GB mas 256 GB de DDR5), por lo que no se ha podido medir la degradacion respecto al original. El autor solicita resultados de configuraciones mayores y de otro hardware.

## Requisitos de hardware

- VRAM estimada: aproximadamente 85-88 GB en uso con la configuracion de referencia (expertos de capas 1-15 en la tarjeta); el resto de expertos reside en RAM (~180 GB).
- RAM del sistema: se recomienda 256 GB de DDR5; el comando requiere `-lm none` para cargar los pesos en RAM en lugar de mapearlos, ya que con mmap la decodificacion cae a ~1,5 tok/s.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (96 GB) es la plataforma de referencia; cualquier GPU con 96 GB o mas permite mover mas capas de expertos a la tarjeta (~3,8 GiB por capa) y acelerar la decodificacion. Con menos VRAM libre hay que subir el primer numero de capa en el patron `-ot`.
- Cabe en GPU consumer: no, el modelo completo requiere 96 GB de VRAM mas RAM; no es viable en RTX 4090 (24 GB) ni en GPUs de 48 GB sin degradar drasticamente la velocidad.
- Opciones de despliegue: llama.cpp upstream (`llama-server`, commit `ee467158` o posterior); cualquier herramienta basada en llama.cpp puede cargarlo. No se documentan vLLM, TGI ni Ollama para esta build.
- Latencia y throughput: 7,4 tok/s token-weighted en las evals (contexto 8k, razonamiento desactivado); 6-7 tok/s en chats cortos; 16,87 tok/s medianos con `--moe-cache-mib 24000 --moe-cache-cpu-share 0.7` (sin ese share, 10,6 tok/s). El ajuste de velocidad sigue en curso.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo (esta build, IQ2_XXS) | 1,1T | ~55B | No especificado (probado a 8k) | Amazon Ergo Open-Weights | GGUF, 265,5 GiB |
| Ergo BF16 (Amazon-FMR/Ergo-bf16) | 1,1T | ~55B | No especificado | Amazon Ergo Open-Weights | BF16, 2,2 TB |
| Ergo MXFP4 (original) | 1,1T | ~55B | No especificado | Amazon Ergo Open-Weights | MXFP4, 583 GiB |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento con otras familias. La comparativa se limita a las tres variantes de Ergo documentadas.

## Limitaciones y advertencias

- Perdida de calidad esperada: a ~1,92 bits por peso de experto, el autor reconoce que se espera cierta degradacion respecto a BF16, aunque no hay linea base medida para cuantificarla.
- Contexto largo no verificado: las evals se hicieron a 8k de contexto; contextos mayores deberian funcionar pero no se han probado en esta build.
- Riesgo de alucinacion: los outputs son probabilisticos y pueden ser inexactos o inapropiados, segun advierte la propia model card.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Restricciones de licencia: los pesos son de Amazon bajo la Amazon Ergo Open-Weights License, que incluye una politica de uso aceptable; el modelo no esta destinado a menores de 18 anos. Es responsabilidad del usuario revisar los terminos antes de un uso comercial.
- Requisitos de despliegue estrictos: sin `-lm none` la velocidad cae a ~1,5 tok/s; el expert cache necesita los expertos en RAM fijada (pinned); con menos VRAM hay que ajustar el patron `-ot` y reducir `--moe-cache-mib`.
- Estado de validacion: la puerta de evaluacion se ha ejecutado sobre la configuracion sin expert cache; para la configuracion con cache aun esta pendiente.
- Idiomas: no se especifica que idiomas soporta el modelo en la informacion disponible.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Amazon-FMR/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de la receta y herramientas: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Metodologia y datos de evals: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
- Licencia (LICENSE.md en el repo de HF): https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF/blob/main/LICENSE.md
