# mradermacher/Nejtron-25M-Instruct-GGUF

## Resumen

Nejtron-25M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-25M-Instruct, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje extremadamente pequeno, con aproximadamente 24,6 millones de parametros, disenado para tareas de chat e instrucciones en ingles y entrenado sobre datos de TinyStories, lo que lo orienta a generar texto narrativo sencillo y coherente en lugar de conocimiento factual amplio.

Su relevancia radica en su huella minima: el repositorio completo ocupa unos 0,2 GB y los ficheros cuantizados rondan los 0,1 GB, lo que permite ejecutarlo en practicamente cualquier dispositivo, incluidos moviles, Raspberry Pi o CPUs sin GPU. Es un ejemplo de modelo "tiny language model" util para experimentacion, prototipado rapido, educacion en tecnicas de cuantizacion e inferencia local en entornos con recursos muy limitados.

La ficha se centra en la version GGUF distribuidora por mradermacher, que ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta f16) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el repositorio); detalles internos no disponibles |
| Parametros totales | 24.648.192 (~24,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `llama`, por lo que se trata de una arquitectura transformer autoregresiva con la nomenclatura habitual de la familia Llama, aunque no se detallan numero de capas, dimensiones de atencion ni cabezas. El tamano de 24,6 millones de parametros lo situa en la categoria de modelos ultraligeros, muy por debajo de los modelos de miles de millones de parametros.

El entrenamiento se asocia a TinyStories (etiqueta `tinystories`), un corpus de historias cortas y simples generadas para ensenar a modelos pequenos a producir texto gramaticalmente correcto y narrativamente coherente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT especificas para la version Instruct. La model card de esta version GGUF no aporta detalles adicionales sobre el proceso de ajuste por instrucciones.

## Capacidades

- Generacion de texto narrativo sencillo y coherente en ingles, orientada a historias cortas.
- Seguimiento basico de instrucciones conversacionales (etiquetas `chat`, `instruct`, `conversational`).
- Generacion de texto en un unico idioma: ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Capacidad multilingue: no disponible; solo ingles segun la model card.

## Casos de uso

- Prototipado de pipelines de inferencia local: por su tamano de ~0,1 GB en Q4_K_M, permite validar rapidamente integraciones con llama.cpp, Ollama o librerias GGUF en cualquier maquina antes de pasar a modelos mayores.
- Educacion y docencia sobre cuantizacion: los distintos niveles (Q2_K a f16) permiten comparar visualmente el impacto de la cuantizacion en calidad y tamano en un entorno controlado y con recursos minimos.
- Generacion de micro-relatos y texto creativo simple en ingles: el modelo esta entrenado con TinyStories, por lo que es adecuado para producir historias cortas coherentes en aplicaciones de demostracion.
- Inferencia en dispositivos de borde: al caber en unos 100 MB, puede ejecutarse en Raspberry Pi, moviles o CPUs sin GPU para tareas de generacion de texto muy ligera.
- Pruebas de regresion en herramientas de cuantizacion: util como caso de prueba para validar conversiones GGUF, scripts de carga y compatibilidad de runtimes.
- Chatbot de demostracion con fines educativos: la variante Instruct permite mostrar un flujo conversacional basico en talleres y tutoriales sin requerir hardware especializado.
- Benchmarking de latencia en CPU: su reducido coste computacional permite medir throughput y latencia en entornos sin acelerador grafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en todas las cuantizaciones; los ficheros Q4_K_M y similares ocupan ~0,1 GB, y f16 ~0,05 GB de pesos (mas overhead de contexto y runtime).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090) es sobrada y probablemente el cuello de botella sea el propio runtime.
- Cabe en GPU consumer: si, en practicamente cualquier GPU e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-25M-Instruct-GGUF | ~24,6 M | No disponible | Ingles | Apache 2.0 | GGUF |
| Modelos TinyStories tipicos (p. ej. variantes de ~1-33 M) | ~1-33 M | No disponible | Ingles | Variable | PyTorch / GGUF |
| SmolLM-135M-Instruct | ~135 M | No disponible en esta ficha | Ingles | Apache 2.0 | Safetensors / GGUF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los modelos de la tabla se citan como referencias de categoria (modelos ultraligeros para texto en ingles) y sus cifras deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Capacidad de conocimiento factual muy limitada: con ~24,6 M de parametros entrenados sobre TinyStories, el modelo no es fiable para preguntas de cultura general, matematicas complejas ni codigo.
- Riesgo elevado de alucinacion en dominios fuera de su distribucion de entrenamiento (narrativa simple en ingles).
- Solo ingles; no hay soporte multilingue documentado.
- Longitud de contexto no disponible; se recomienda asumir contextos cortos y validar experimentalmente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Jadro-ML/Nejtron-25M-Instruct) por si anade restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S, Q4_K_M u Q8_0.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, segun indica el autor de la cuantizacion.
- No apto para produccion en tareas que requieran razonamiento, tool calling, agentes o precision factual.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Nejtron-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nejtron-25M-Instruct-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
