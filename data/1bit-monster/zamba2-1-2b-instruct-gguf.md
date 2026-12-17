# 1bit-MONSTER/Zamba2-1.2B-instruct-GGUF

## Resumen

Zamba2-1.2B-instruct-GGUF es una conversión a formato GGUF del modelo Zamba2-1.2B-instruct de Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo conversacional de arquitectura híbrida Mamba2/atención con 1.727.324.800 parámetros en los pesos completos, pensado para ejecutarse mediante el motor 1bit y la ruta GGUF de llama.cpp.

El modelo base, Zamba2-1.2B-instruct, es un modelo de instrucciones de Zyphra que combina capas de espacio de estados (Mamba2) con capas de atención, una arquitectura que busca reducir el coste de inferencia en contextos largos frente a un transformer puro. Esta conversión concreta está orientada a despliegue local y en hardware de consumo, e incluye una corrección propia del proyecto en el kernel Vulkan `SSM_SCAN` para el parámetro `d_state = 64`.

La relevancia de esta ficha radica en que documenta una cuantización Q8_0 de un modelo híbrido SSM/atención de tamaño pequeño, con métricas de rendimiento medidas en hardware Strix Halo, y con advertencias explícitas del autor sobre incompatibilidades actuales en la ruta GPU HRX del motor 1bit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / atención (Zamba2) |
| Parámetros totales | 1.727.324.800 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (único archivo publicado: `Zamba2-1.2B-instruct-Q8_0.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Zamba2-1.2B-instruct emplea una arquitectura híbrida que alterna bloques Mamba2 (modelos de espacio de estados) con bloques de atención. Esta combinación permite mantener la capacidad de modelado de secuencias de un transformer mientras reduce el coste computacional y de memoria asociado a la atención completa, lo que resulta especialmente relevante en ventanas de contexto largas. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La conversión a GGUF fue realizada por 1bit-MONSTER y el soporte de la arquitectura Zamba2 en llama.cpp se heredó de la contribución upstream `ggml-org#21412`. El proyecto añadió una corrección en el kernel Vulkan `SSM_SCAN` para manejar correctamente `d_state = 64`; según el autor, antes de la corrección se medían 4,3 tok/s en el modelo de 2.7B y 2,1 tok/s en el de 7B, y después de la corrección esas cifras pasaron a 45 y 17 tok/s respectivamente en el mismo hardware. El checkpoint de 1.2B se beneficia de la misma corrección.

## Capacidades

- Generación de texto conversacional en formato instruct (el modelo base es `-instruct`).
- Razonamiento y respuesta a instrucciones en un solo turno o multi-turno, sujeto a la longitud de contexto del modelo base (no disponible en la información proporcionada).
- Ejecución local mediante llama.cpp y el motor 1bit.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Soporte de arquitectura híbrida SSM/atención, con inferencia más eficiente en secuencias largas que un transformer equivalente.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa o portátiles: el modelo cabe en memoria de GPU de consumo gracias a su tamaño de 1.7B parámetros y a la cuantización Q8_0, lo que permite desplegar un chatbot privado sin depender de la nube.
- Prototipado de aplicaciones con arquitecturas SSM: investigadores que quieran evaluar el comportamiento de un modelo híbrido Mamba2/atención en tareas de generación de texto pueden usar este GGUF como punto de partida sin necesidad de convertir pesos ellos mismos.
- Evaluación de rendimiento en hardware heterogéneo: el autor publica métricas en Strix Halo con backend Vulkan (pp512: 3302 tok/s, tg128: 83,4 tok/s), lo que permite comparar el rendimiento de la ruta GGUF frente a otras alternativas en el mismo equipo.
- Integración en pipelines de generación de texto de bajo coste: al ser un modelo de 1.2B con licencia Apache 2.0, puede incrustarse en servicios de resumen, clasificación o generación de borradores donde no se requiere un modelo de gran tamaño.
- Experimentación con llama.cpp y motores compatibles: el archivo GGUF se puede cargar en llama.cpp, Ollama u otros runners que soporten la arquitectura Zamba2, lo que facilita pruebas de integración y benchmarking.
- Docencia y formación: el tamaño reducido y la licencia permisiva lo hacen adecuado para demostraciones de inferencia local y para explicar el funcionamiento de arquitecturas híbridas SSM/atención en cursos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en hardware Strix Halo con backend Vulkan y cuantización Q8_0:

| Métrica | Valor |
|---|---|
| pp512 (prefill, 512 tokens) | 3302 tok/s |
| tg128 (generación, 128 tokens) | 83,4 tok/s |
| Hardware | Strix Halo, Vulkan, Q8_0 |
| Fecha de medición | 2026-09 (backend Vulkan, posteriormente retirado) |

El autor indica que estas cifras se midieron con el backend Vulkan del motor, que ya ha sido eliminado, y que las mediciones en la ruta GPU HRX están pendientes de repetirse.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,8 GB y el único archivo es Q8_0, por lo que se necesita aproximadamente 1,8-2 GB de memoria para cargar los pesos, más el espacio de trabajo del contexto.
- GPU recomendadas: el autor reporta mediciones en Strix Halo (APU con GPU integrada). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (1,7B parámetros en Q8_0) es apto para GPUs de consumo con al menos 2-3 GB de VRAM libre, aunque no se han publicado mediciones específicas en esas tarjetas.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-1.2B-instruct-Q8_0.gguf --device hrx`), llama.cpp (soporte Zamba2 heredado de `ggml-org#21412`) y cualquier runner compatible con GGUF que soporte la arquitectura.
- Latencia y throughput estimados: 83,4 tok/s de generación y 3302 tok/s de prefill en Strix Halo con Vulkan y Q8_0 (medición de 2026-09, backend ya retirado).
- Advertencia de hardware: según el autor, en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura y devuelve "Compute error" por un nodo de copia de estado no soportado (`engine#3491`); `llama-bench` sí funciona. Existe una corrección en el motor posterior a rc1, pero no se ha vuelto a probar con Zamba2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales frente a alternativas de tamaño similar.

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct-GGUF (esta ficha) | 1,73B | Híbrida Mamba2/atención | No disponible | Apache 2.0 | GGUF (Q8_0) |
| Zyphra/Zamba2-1.2B-instruct (base) | 1,73B | Híbrida Mamba2/atención | No disponible | Apache 2.0 | Pesos originales (no detallado) |
| Alternativas de ~1-2B transformer | No disponible | Transformer | No disponible | Variable | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La model card advierte de que en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura y devuelve "Compute error" por un nodo de copia de estado no soportado (`engine#3491`); la corrección existe en el motor posterior a rc1 pero no se ha revalidado con Zamba2.
- Las métricas de rendimiento publicadas (83,4 tok/s tg128, 3302 tok/s pp512) se midieron con el backend Vulkan, que el autor indica que ya ha sido retirado; las cifras en la ruta HRX están pendientes de re-medición.
- No hay información sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no es posible evaluar su rendimiento frente a alternativas.
- El autor registra en `engine#3723` que la publicación se aprobó con una exención (`gate-waived`) porque ningún conversor produce un GGUF de precisión completa de Zamba2 contra el que medir; tampoco existe ruta Loom para el bloque híbrido Zamba2 (`no-loom-yet: zamba2`, seguimiento en `engine#3741`).
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Zyphra.
- El modelo tiene solo 577 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un modelo de 1,2B, es razonable esperar una capacidad de razonamiento inferior a modelos de mayor tamaño, aunque no se aportan datos que lo confirmen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-1.2B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue del motor sobre el error en GPU HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request de llama.cpp con la corrección del nodo: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Auditoría de publicación: https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento del port Loom para Zamba2: https://github.com/1bit-MONSTER/engine/issues/3741
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
