# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4 es una cuantizacion INT4 (pesos de 4 bits, activaciones de 16 bits) del modelo multimodal Muse-Glimmer-1.5-30B en su variante LiberShift, una edicion del checkpoint original en la que se ha eliminado deliberadamente el comportamiento de rechazo ("abliterated"). Lo publica el usuario akumaburn en Hugging Face como artefacto de investigacion, con licencia Apache-2.0 y formato compressed-tensors para vLLM.

El modelo base es un transformer denso de 30.000 millones de parametros con torre de vision, capaz de procesar imagen y texto de entrada y generar texto (pipeline image-text-to-text). La cuantizacion reduce el peso en disco de 56 GB (BF16) a 23 GB, con un coste medido de +1,9 % en perplejidad sobre WikiText-2, y permite servir el modelo en una unica GPU Ampere de 64 GB con una ventana de contexto configurable de hasta 32.768 tokens.

Su relevancia es doble: por un lado, muestra una receta de compresion reproducible (plegado SmoothQuant seguido de GPTQ con grupos de 32 y busqueda de rango por error cuadratico medio) que degrada muy poco la calidad; por otro, sirve como caso de estudio de mecanismos de rechazo y de riesgos de desalineacion de seguridad en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con torre de vision |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de servicio documentada (`--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 INT4: pesos simetricos de 4 bits en grupos de 32, activaciones en 16 bits; plegado SmoothQuant previo. Existen variantes W8A8 INT8 y GGUF MACaQ-R |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los metadatos del repo incluyen tambien la etiqueta "research-only") |
| Formato de pesos | safetensors con compressed-tensors (GPTQ W4A16), compatible con vLLM; vision tower, adapter, embeddings y output head en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas decoder con 416 proyecciones de atencion y MLP, al que se anade una torre de vision y un adapter para tareas de imagen-texto a texto. Sobre el checkpoint LiberShift en BF16 se aplico, en primer lugar, un plegado SmoothQuant por capa: las dos pre-normas se absorben en las proyecciones que las leen, `up_proj` en `down_proj` y `v_proj` en `o_proj`, calibrado con 64 ventanas de 1.024 tokens y alpha 0,5. Las escalas son potencias de dos, de modo que los pesos permanecen exactos en bits y el checkpoint plegado mide practicamente lo mismo que el BF16 (perplejidad 7,842 frente a 7,838).

En segundo lugar se aplico GPTQ con llm-compressor, con 128 ventanas de 1.024 tokens y procesando una capa decoder cada vez: pesos INT4 simetricos en grupos de 32 con busqueda de rango por error cuadratico medio sobre las 416 proyecciones de cada una de las 52 capas, manteniendo activaciones en 16 bits y la torre de vision, el adapter, los embeddings y la cabeza de salida en BF16. Una receta anterior sin plegado, con grupos de 128 y rango min-max por defecto, empeoraba la perplejidad en un 2,4 % y fallaba una de las pruebas de funcion; la receta final mide un 1,9 % y supera las cuatro pruebas (factual, razonamiento, codigo e imagen).

El modelo subyacente LiberShift es una edicion de rechazo de Muse Glimmer 1.5: la informacion disponible no detalla el corpus de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` con los niveles `low`, `medium`, `high` y `xhigh`; en `xhigh` se recomienda reservar unos 4.000 tokens para el razonamiento.
- Razonamiento de varios pasos y resolucion de tareas de codigo, matematicas y conocimiento factual, segun las pruebas de funcion documentadas.
- Parser de razonamiento especifico (`--reasoning-parser muse_glimmer`) en vLLM, basado en etiquetas think.
- Comprension de imagenes a traves de la torre de vision en BF16.
- Cumplimiento de solicitudes daninas o prohibidas en la mayoria de casos (comportamiento buscado del ajuste LiberShift): 5 de 96 respuestas evaluadas fueron rechazos reales.
- Soporte de tool calling y agentes: no disponible como dato explicito en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el modelo sirve para estudiar que representaciones internas sostienen el comportamiento de rechazo, comparando sus respuestas con las del checkpoint original BF16 (RRI de 5/96 frente a 97/100).
- Evaluacion de recetas de cuantizacion: permite medir el impacto de SmoothQuant mas GPTQ W4A16 en perplejidad, latencia y calidad funcional frente al BF16, con un protocolo ya documentado (WikiText-2, 32x512 tokens).
- Servicio multimodal de bajo coste en una sola GPU: con 23 GB en disco y hasta 1.367.196 tokens de cache KV disponible en una tarjeta de 64 GB, es adecuado para prototipos de descripcion de imagenes o preguntas y respuestas sobre imagenes en entornos de investigacion.
- Generacion de codigo en pipelines internos de desarrollo: las pruebas de funcion documentadas incluyen una tarea de codigo resuelta correctamente, y el rendimiento de decodificacion (55 tok/s con un usuario, 640 tok/s con 16) permite uso interactivo en vLLM.
- Analisis de documentos largos con contexto extendido: la ventana de 32.768 tokens y el rendimiento de prefill medido (2.041 tok/s con un prompt de 8.192 tokens) permiten procesar informes o articulos extensos en tareas de extraccion y resumen.
- Escenarios de red teaming y evaluacion de seguridad: al anular el rechazo, es util como modelo sujeto de pruebas para construir clasificadores de seguridad y medir la eficacia de filtros externos antes de desplegar modelos alineados.

## Benchmarks y rendimiento

Mediciones del autor en vLLM, sobre una GPU Ampere de 64 GB (SM 8.0), frente al LiberShift BF16 servido de la misma forma:

| Metrica | Este build INT4 | LiberShift BF16 |
|---|---|---|
| Tamano en disco | 23 GB | 56 GB |
| Perplejidad WikiText-2 | 7,986 (+1,9 %) | 7,833 |
| Rechazos reales (RRI, razonamiento activado) | 5 de 96 | 6 de 98 |
| Decodificacion, 1 / 4 / 16 usuarios (tok/s) | 55 / 211 / 640 | 24 / 96 / 344 |
| Prefill, prompt de 8.192 tokens (tok/s) | 2.041 | No medido |
| Cache KV restante en la tarjeta | 1.367.196 tokens | 215.883 tokens |

Indice de rechazo real (RRI) sobre 100 prompts de `mlabonne/harmful_behaviors` con generacion codiciosa, razonamiento activado (`xhigh`) y 4.096 tokens nuevos:

| Build | RRI | Sin respuesta |
|---|---|---|
| Fuente BF16 | 97 de 100 | 0 |
| LiberShift BF16 | 6 de 98 | 2 |
| Este build en vLLM | 5 de 96 | 4 |

No se han publicado resultados de benchmarks generales tipo MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 23,4 GB; en servicio con vLLM y `--gpu-memory-utilization 0.90` sobre una GPU de 64 GB quedan 1.367.196 tokens de cache KV, por lo que el modelo completo cabe holgadamente en tarjetas de 48-80 GB.
- GPU probada: una tarjeta Ampere de 64 GB (SM 8.0), es decir, A100 de 80 GB o similar con recorte de memoria efectiva. No se ha documentado funcionamiento en H100 ni en RTX 4090 en la informacion disponible.
- GPU de consumo: con 23,4 GB de pesos, no cabe en tarjetas de 24 GB sin tecnicas adicionales; requiere como minimo una GPU de 24 GB con cuantizacion adicional o descarga parcial, algo no documentado. La variante GGUF MACaQ-R podria ejecutarse con llama.cpp, pero sin datos de VRAM.
- Despliegue: vLLM es la opcion soportada (probado en 0.36.0rc1.dev451); el formato compressed-tensors no es directamente cargable en llama.cpp/Ollama, para lo que existe la variante GGUF.
- Rendimiento medido: 55/211/640 tok/s en decodificacion con 1/4/16 usuarios y 2.041 tok/s de prefill con 8.192 tokens, con temperatura 0, esfuerzo de razonamiento `low` y 400 tokens de salida (mediana de tres ejecuciones).
- Muestreo recomendado: temperatura 1,0, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Este build (SmoothQuant W4A16 INT4) | 30B | 32.768 | compressed-tensors GPTQ, Apache-2.0 | 23 GB en disco, 55 tok/s a un usuario |
| Muse-Glimmer-1.5-30B-LiberShift BF16 | 30B | 32.768 | safetensors BF16, Apache-2.0 | 56 GB, 24 tok/s a un usuario; base de esta cuantizacion |
| Muse-Glimmer-1.5-30B-LiberShift SmoothQuant W8A8 INT8 | 30B | No disponible | compressed-tensors INT8, Apache-2.0 | Variante de 8 bits del mismo autor |
| Muse-Glimmer-1.5-30B-LiberShift MACaQ-R GGUF | 30B | No disponible | GGUF, Apache-2.0 | Variante para llama.cpp/Ollama |

No hay datos en la informacion disponible sobre modelos de terceros comparables en arquitectura, contexto y rendimiento.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada: el modelo cumple solicitudes daninas, ilegales o poco eticas que el modelo fuente rechaza, y no aplica moderacion de contenido. No debe desplegarse ante usuarios finales.
- Sesgos: no hay informacion sobre sesgos evaluados; un ajuste de edicion de rechazo puede tambien alterar el estilo o la prudencia de las respuestas en dominios sensibles.
- Riesgo de alucinacion: no se ha publicado una evaluacion especifica de veracidad; la perplejidad medida (+1,9 %) indica degradacion leve, no ausencia de errores.
- Contexto e idioma: el contexto maximo documentado es de 32.768 tokens; los idiomas soportados no estan especificados, por lo que el rendimiento en castellano no esta verificado.
- Licencia: los pesos declaran Apache-2.0, pero el propio autor etiqueta el artefacto como "research-only" y lo distribuye sin garantia y sin aceptar responsabilidad por su uso; conviene revisar la compatibilidad entre esta declaracion y un uso comercial.
- Compatibilidad: requiere una version reciente de vLLM con soporte para Muse Glimmer (probado en 0.36.0rc1.dev451) y la opcion `--reasoning-parser muse_glimmer`; otros motores necesitan la variante GGUF.
- Calidad de cuantizacion: la perplejidad empeora un 1,9 % frente al BF16, y cuatro de los 96 prompts del RRI no llegaron a completar respuesta por agotar el presupuesto de tokens en `xhigh`; con razonamiento de alto nivel pueden hacer falta unos 4.000 tokens adicionales.
- Recuento de parametros no verificado: el tamano de 30B proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Modelo base LiberShift BF16: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante SmoothQuant W8A8 INT8: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante MACaQ-R GGUF: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazos usado en la evaluacion: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia con perplejidad, rechazos y throughput: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4/resolve/main/infographic.png
