# 4ltena/combu-v4-1.3m

## Resumen

Combu v4-1.3M es un modelo de generacion de texto de la familia Combu v4 (DeltaStream v2), desarrollado por el autor independiente 4ltena. Se trata de una arquitectura de secuencia densa al 100% (sin MoE) que prescinde por completo de atencion, cache KV y softmax, disenada para escalar de forma estrictamente lineal en CPU desde el nivel de 1,3M de parametros hasta mas de 1B. El modelo esta orientado al dominio de la conversion de entrada japonesa (IME, *Input Method Editor*), con un tokenizador especifico llamado `kototok-ime-8k`.

El repositorio se encuentra en estado de andamiaje (*scaffold*): contiene la configuracion de `transformers`, la implementacion del modelado DeltaStream v2, el tokenizador y la model card, pero los pesos entrenados en `safetensors` y `Q8_0` aun no se han subido. Por tanto, no es posible ejecutar inferencia real con pesos preentrenados en el momento de redactar esta ficha.

Su relevancia radica en la propuesta arquitectonica: sustituye la atencion por un mecanismo de estado recurrente (DeltaNet) con transporte de estado matricial entre capas (`StateFlow`), una compuerta convolucional basada en la transformada rapida de Walsh-Hadamard (`FWHT-ConvGate`) y una FFN modulada por estado (`DeltaFFN`). El objetivo declarado es la inferencia en dispositivos de borde (*edge AI*) con coste de memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream v2 (densa 100%, zero-attention, zero-MoE, zero-KV-cache, zero-softmax) |
| Parametros totales | 1.266.513 (1,27M), con factorizacion atada 8.704 x 40 -> 160 |
| Parametros activos | No aplica (modelo denso, sin MoE); tronco denso de 860.241 parametros |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 anunciada (pesos aun no publicados); FP32 para el estado recurrente |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` y `Q8_0` (anunciados, pendientes de subida); configuracion `transformers` con `trust_remote_code` |

## Arquitectura y entrenamiento

DeltaStream v2 es una arquitectura de secuencia puramente recurrente basada en DeltaNet. Consta de 4 capas con 2 BiLoop, lo que da 8 capas DeltaNet efectivas, todas densas y activas. La innovacion `StateFlow` permite que cada capa DeltaNet lea tanto su propia matriz asociativa como el estado causal de la capa anterior mediante una compuerta aprendida por cabeza, con equivalencia exacta al esquema Chunk-Parallel WY y sin fugas entre documentos. `FWHT-ConvGate` sustituye la compuerta convolucional densa d x d por una transformada ortonormal de Walsh-Hadamard de 32 puntos sin parametros, mas un adaptador diagonal y de bajo rango (rango 16), liberando presupuesto para aplicar DeltaNet en todas las capas. `DeltaFFN` modula las activaciones SwiGLU densas (`dense_ff=288`) con la lectura asociativa de cada capa. Ademas, la capa 0 incorpora una memoria lexica de bigramas mediante 3 funciones hash (1.024 x 16 x 3, 1,07B de direcciones virtuales). El estado recurrente es constante: 84,0 KB en FP32 y 0 B de cache KV.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos se subiran tras completar el entrenamiento y la verificacion, por lo que no hay datos de entrenamiento publicados.

## Capacidades

- Generacion de texto autoregresiva con arquitectura recurrente de coste lineal.
- Conversion de entrada japonesa (IME): el tokenizador `kototok-ime-8k` y el enfoque del modelo apuntan a la prediccion y conversion de texto en teclados japoneses.
- Inferencia en CPU con escalado lineal, orientada a dispositivos de borde.
- Memoria de estado constante (84 KB FP32) independiente de la longitud de secuencia, sin cache KV.
- Soporte de `trust_remote_code` en `transformers` para cargar la implementacion personalizada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al japones segun la metadata del repositorio.

## Casos de uso

- Conversion de entrada japonesa en teclados moviles: el modelo esta disenado especificamente para IME, de modo que podria integrarse en un teclado japones para predecir y convertir candidatos de texto con un coste de memoria constante de 84 KB, adecuado para telefonos de gama baja.
- Autocompletado en dispositivos de borde: gracias a su tamano de 1,27M de parametros y a la ausencia de cache KV, podria ejecutarse en microcontroladores o navegadores para sugerir texto mientras el usuario escribe, sin depender de la nube.
- Filtrado y normalizacion de texto japones en pipelines locales: el modelo podria emplearse para tareas ligeras de limpieza o normalizacion de cadenas en entornos con recursos limitados, aunque requiere pesos entrenados para ser util.
- Prototipado e investigacion de arquitecturas recurrentes: sirve como banco de pruebas reproducible para estudiar DeltaNet, `StateFlow` y `FWHT-ConvGate` en un modelo pequeno antes de escalar a los niveles de 10M, 30M o 1B.
- Demostracion de inferencia CPU-only en entornos educativos: su implementacion en `transformers` con `trust_remote_code` permite estudiar el flujo completo de un modelo sin atencion en un portatil convencional.
- Evaluacion comparativa de eficiencia de estado: util para medir el coste real de un estado recurrente constante frente a modelos con cache KV en tareas de generacion corta en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion de IME, y los pesos aun no estan subidos, por lo que no es posible medir rendimiento real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los 1,27M de parametros, mas 84 KB de estado recurrente; en Q8_0, en torno a 1,3 MB de pesos.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para CPU. Cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060) lo ejecutaria con holgura, pero no es su objetivo.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU de gama baja o microcontroladores.
- Opciones de despliegue: `transformers` con `trust_remote_code` (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera adaptaciones para esos motores.
- Latencia y throughput: no disponibles; la model card afirma escalado lineal en CPU mediante GEMM AVX-512 VNNI y DeltaNet paralelo por cabezas, pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia y tamano con arquitectura DeltaStream v2, y la informacion proporcionada no incluye alternativas. Como referencia cualitativa, modelos recurrentes lineales de la literatura (por ejemplo, variantes de DeltaNet o Mamba) comparten la idea de estado constante, pero no se dispone de datos de rendimiento de este modelo para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los pesos entrenados no estan publicados: el repositorio es un andamiaje y no permite inferencia real con parametros entrenados.
- El modelo solo declara soporte de japones; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con secuencias largas.
- Riesgo de alucinacion inherente a cualquier modelo generativo, agravado por la ausencia de benchmarks que validen su calidad.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio japones podria reflejar sesgos del corpus de entrenamiento, del cual no hay informacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar la implementacion antes de usarla en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni evaluacion, no se recomienda su uso en produccion hasta que se publiquen y verifiquen.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v4-1.3m
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
