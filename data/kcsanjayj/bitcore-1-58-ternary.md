# kcsanjayj/bitcore-1.58-ternary

## Resumen

bitcore-1.58-ternary es un decodificador de texto a nivel de byte con pesos ternarios (W1.58) y activaciones cuantizadas a int8, desarrollado por kcsanjayj y publicado bajo licencia MIT. Se trata de un modelo tiny entrenado desde cero para una unica tarea: function calling, es decir, transformar una peticion en lenguaje natural junto con un esquema de herramientas en una llamada JSON valida. Su relevancia no reside en capacidades generales, sino en ser una implementacion de referencia de la familia BitNet (pesos ternarios empaquetados a 2 bits) sobre una arquitectura transformer minima de 3 capas y 96 dimensiones.

El modelo forma parte de un ecosistema mas amplio denominado bitcore, que incluye un runtime propio escrito en Rust para consumir los pesos exportados en `model.safetensors`. La model card menciona que se entrenaron tres formatos de pesos en paralelo (presumiblemente FP32, int8 y ternario) para comparar su comportamiento bajo el mismo protocolo, y que este repositorio contiene la variante ternaria.

Con 358.848 parametros, un vocabulario de 260 tokens de byte y una longitud de contexto de 640 bytes, el modelo esta pensado para experimentacion en hardware de consumo y para validar kernels ternarios, no para produccion. Los resultados de evaluacion proceden de un split sintetico y el propio autor advierte que no constituyen una garantia de calidad en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder byte-level (3 capas, 3 cabezas, d_model 96, d_ff 384) |
| Parametros totales | 358.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 640 bytes |
| Tipos de cuantizacion | Pesos ternarios W1.58 empaquetados a 2 bits (`2bit_le;code=w+1`); activaciones int8 (A8); embeddings en FP32 atados a la LM head |
| Idiomas soportados | no disponible (vocabulario de 260 tokens de byte, sin idiomas declarados) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 0,26 MiB) mas `config.json` y `size_report.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de 3 capas con 3 cabezas de atencion, dimension de modelo 96 y dimension feed-forward 384. El vocabulario es de 260 tokens de byte, lo que implica tokenizacion a nivel de byte sin vocabulario subword. Los pesos son ternarios en el rango {-1, 0, +1} con un factor de escala por bloque (formato W1.58), empaquetados a 2 bits por peso con codificacion little-endian y desplazamiento `w+1`. Las activaciones se cuantizan a int8, mientras que los embeddings y la LM head (atados) permanecen en FP32. La distribucion ternaria aprendida es equilibrada: -1 en el 33,4% de los pesos, 0 en el 33,1% y +1 en el 33,5%.

El entrenamiento se realizo sobre datos sinteticos de function calling siguiendo el esquema xLAM, con 5.271 ejemplos de entrenamiento y 313 de validacion. Se ejecutaron 20.000 pasos por formato de pesos con batch 8, optimizador AdamW, learning rate 2e-3, warmup de 30 pasos, weight decay 0,05 y decaimiento coseno. Todo el entrenamiento se llevo a cabo en la CPU de un portatil (Intel i7-13620H de 13ª generacion, 16 CPUs logicas), con los tres formatos entrenados en paralelo. El paso de exportacion fue el 20.000. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de llamadas a funciones: dado un esquema de herramientas y una peticion, emite una llamada JSON con nombre de herramienta y argumentos.
- Salida estructurada JSON validada contra el esquema de herramientas en el 100% de los casos del split de test.
- Procesamiento a nivel de byte, sin tokenizador subword, lo que evita problemas de vocabulario fuera de dominio.
- Inferencia sobre CPU de consumo gracias al empaquetado ternario de 2 bits y al runtime Rust.
- No dispone de modo thinking, vision, audio, tool calling dinamico ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el vocabulario de byte permite en teoria cualquier codificacion, pero no hay evaluacion al respecto.

## Casos de uso

- Validacion de kernels ternarios: sirve como banco de pruebas minimo para verificar implementaciones de multiplicacion matricial ternaria (W1.58) en CPU o GPU antes de escalar a modelos mayores.
- Prototipado de pipelines de function calling: permite iterar sobre esquemas de herramientas y prompts en un entorno de bajisimo coste computacional antes de migrar a un modelo de produccion.
- Educacion e investigacion: modelo didactico para estudiar cuantizacion ternaria, empaquetado a 2 bits y el efecto de la distribucion de pesos en la calidad de salida.
- Benchmarking de runtimes: comparar el rendimiento del runtime Rust de bitcore frente a otras implementaciones (llama.cpp, etc.) en tareas de generacion corta y estructurada.
- Pruebas de integracion en CI: al ocupar 0,26 MiB y ejecutarse en CPU, puede incorporarse a tests automatizados que verifiquen la validez de esquemas JSON sin dependencias de GPU.
- Demostraciones de modelos tiny: escenario de divulgacion para mostrar como un modelo de 358.848 parametros puede resolver una tarea acotada con calidad aceptable en un split sintetico.

## Benchmarks y rendimiento

Evaluacion sobre split de test retenido (271 ejemplos) con decodificacion greedy, segun la model card:

| Metrica | Resultado |
|---|---:|
| JSON valido | 100,0% |
| Nombres de herramienta correctos | 100,0% |
| Llamada exacta | 86,7% |
| F1 de argumentos | 0,946 |

El autor advierte explicitamente que son cifras de modelo pequeno sobre datos sinteticos, destinadas a comparar formatos de pesos y no a reclamar calidad de produccion. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MiB para los pesos (0,26 MiB en safetensors); el coste dominante es el estado de activaciones y el buffer de contexto, despreciable en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte de operaciones int8 puede ejecutarlo, pero el runtime documentado es de CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de portatil; el entrenamiento se realizo en un i7-13620H.
- Opciones de despliegue: runtime Rust propio de bitcore (`./rust/target/release/bitcore generate ...`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitcore-1.58-ternary | 358.848 | 640 bytes | Function calling | MIT | Hugging Face, runtime Rust propio |
| BitNet b1.58 (Microsoft) | 700M / 1.3B / 3B (variantes) | 2.048 tokens aprox. | Lenguaje general | MIT (referencia) | Repositorio de investigacion |
| Modelos tiny de function calling (p. ej. variantes xLAM pequenas) | millones a decenas de millones | miles de tokens | Function calling | variable | Hugging Face |

La comparativa con BitNet b1.58 es la mas pertinente por compartir el paradigma ternario, pero las diferencias de escala (3 ordenes de magnitud) y de proposito (lenguaje general frente a function calling) son enormes. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion entrenado sobre datos sinteticos: puede emitir JSON invalido o argumentos incorrectos fuera del split de evaluacion.
- Contexto de solo 640 bytes, insuficiente para esquemas de herramientas grandes o conversaciones multi-turno.
- Vocabulario de 260 tokens de byte: sin capacidades multilingues evaluadas ni garantia de manejo correcto de texto no ASCII.
- Sin modo thinking, sin razonamiento multi-paso y sin soporte de agentes; la tarea se limita a una unica llamada.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias de calidad ni de idoneidad para produccion.
- Dependencia de un runtime propietario (bitcore en Rust) para consumir los pesos; no hay integracion documentada con ecosistemas estandar.
- Los resultados de evaluacion (100% JSON valido, 86,7% llamada exacta) proceden de datos sinteticos y no deben extrapolarse a trafico real.
- Riesgo de sesgo no evaluado; el dataset xLAM sintetico puede reflejar sesgos de su generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kcsanjayj/bitcore-1.58-ternary
- Repositorio de codigo del runtime Rust: no disponible en la informacion proporcionada (la model card lo menciona como "accompanying code repository" sin URL)
- Paper de BitNet b1.58 (referencia del paradigma ternario): no disponible en la informacion proporcionada
- Esquema xLAM usado para los datos: no disponible en la informacion proporcionada
