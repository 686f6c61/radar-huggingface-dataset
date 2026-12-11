# mradermacher/Nejtron-50M-Base-GGUF

## Resumen

Nejtron-50M-Base-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-50M-Base, un modelo de lenguaje de tipo base (no instruido) con 51.919.360 parametros, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo extremadamente pequeno, entrenado sobre el dataset TinyStories (roneneldan/TinyStories), un corpus sintetico de cuentos infantiles en ingles disenado para estudiar el aprendizaje de lenguaje en modelos de escala reducida.

El modelo emplea una arquitectura de tipo transformer decoder-only con tokenizador compatible con Llama (etiqueta "llama" en los metadatos), y esta pensado como modelo de investigacion y experimentacion, no como modelo de produccion. Su tamano de 50 millones de parametros lo situa en la categoria de modelos "tiny", utiles para pruebas de concepto, docencia, validacion de pipelines de cuantizacion y despliegue en hardware muy limitado.

La relevancia de esta ficha radica en que el repositorio ofrece 12 variantes de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite ejecutar el modelo en CPU o en GPUs de gama muy baja con un consumo de memoria inferior a 1 GB. Es un caso claro de modelo base de juguete para experimentar con llama.cpp y Ollama, sin expectativas de calidad conversacional real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta "llama" en metadatos; detalles no disponibles) |
| Parametros totales | 51.919.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Nejtron-50M-Base es un transformer decoder-only de 51,9 millones de parametros. La model card del repositorio cuantizado no detalla el numero de capas, dimensiones de atencion, numero de cabezas ni la funcion de activacion; solo se indica la etiqueta "llama" y el uso del dataset TinyStories. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; al ser un modelo base, lo mas probable es que no las incluya, pero no hay confirmacion en la informacion disponible.

El dataset TinyStories es un corpus sintetico de cuentos cortos en ingles generado con GPT-3.5 y GPT-4, pensado para que modelos pequenos aprendan gramatica, coherencia narrativa y vocabulario basico. El modelo, por tanto, esta entrenado para generar texto narrativo simple en ingles, no para razonamiento general ni para codigo. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto narrativo simple en ingles, limitado al dominio de cuentos infantiles de TinyStories.
- Modelo base (no instruido): no sigue instrucciones ni mantiene dialogos de forma fiable.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de razonamiento multi-paso ni comportamiento agentico.
- Capacidad multilingue practicamente nula: solo ingles.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.
- Util como banco de pruebas para pipelines de cuantizacion GGUF y para validar tooling de llama.cpp.

## Casos de uso

- Docencia y divulgacion: sirve para explicar como funciona un transformer decoder-only y como se generan tokens, ya que el modelo cabe en cualquier portatil y produce resultados rapidamente.
- Validacion de pipelines de cuantizacion: permite comparar la perplejidad y la calidad de salida entre Q2_K, Q4_K_M, Q8_0 y f16 con un coste de computo minimo, util para equipos que preparan flujos de cuantizacion para modelos mayores.
- Pruebas de integracion con llama.cpp y Ollama: al ser un GGUF de menos de 1 GB, es ideal para verificar que un entorno de inferencia local funciona antes de desplegar modelos mas grandes.
- Experimentos academicos sobre TinyStories: investigadores que estudian el aprendizaje de gramatica y coherencia en modelos pequenos pueden usar esta version cuantizada para reproducir experimentos con recursos limitados.
- Generacion de cuentos sinteticos de relleno: puede producir textos narrativos muy simples en ingles para poblar datasets de prueba o maquetas de interfaz.
- Benchmarking de hardware de bajo consumo: util para medir latencia y throughput en Raspberry Pi, CPUs antiguas o GPUs integradas, comparando variantes de cuantizacion.
- Educacion en seguridad de IA: permite ilustrar de forma controlada fenomenos como alucinacion, repeticion y perdida de coherencia en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; los ficheros Q2_K a Q6_K ocupan aproximadamente 0,1 GB y Q8_0/f16 aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; tambien funciona en CPU sin GPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050, una GPU integrada Intel/AMD o una Raspberry Pi 4/5 con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera generacion en tiempo real incluso en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nejtron-50M-Base-GGUF | 51,9 M | no disponible | Apache 2.0 | GGUF en HF | Modelo base TinyStories, solo ingles |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mucho mayor, entrenado en corpus general |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mayor, orientado a uso general en ingles |
| GPT-2 small | 124 M | 1.024 tokens | MIT | safetensors, GGUF | Referencia historica, uso general |

La comparativa es orientativa: Nejtron-50M es aproximadamente 20 veces mas pequeno que SmolLM-135M y no esta pensado para las mismas tareas. No hay datos de rendimiento publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones, no mantiene dialogos coherentes y puede repetir o divagar.
- Entrenado exclusivamente en TinyStories: su vocabulario y estilo estan limitados a cuentos infantiles en ingles; el rendimiento fuera de ese dominio sera muy pobre.
- Alto riesgo de alucinacion y de perder coherencia mas alla de unas pocas frases.
- Sin capacidades multilingues: no se debe esperar un uso correcto del castellano.
- Longitud de contexto no documentada: no se debe asumir una ventana larga.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real.
- Modelo de investigacion: no apto para atencion al cliente, generacion de codigo ni tareas que requieran fiabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-50M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de descargas del autor: https://hf.tst.eu/model#Nejtron-50M-Base-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
