# 1bit-MONSTER/Zamba2-1.2B-instruct-GGUF

## Resumen

Zamba2-1.2B-instruct-GGUF es una conversión a formato GGUF del modelo Zamba2-1.2B-instruct de Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de una arquitectura híbrida Mamba2/atención de 1.727.324.800 parámetros, orientada a uso conversacional y optimizada para su despliegue en el motor de inferencia propio de 1bit-MONSTER, que ejecuta archivos GGUF mediante rutas compatibles con llama.cpp.

La relevancia de esta publicación radica en la inclusión de un parche en el kernel Vulkan `SSM_SCAN` que corrige el manejo de `d_state = 64` en la familia Zamba2. Antes del parche, la velocidad de decodificación estaba limitada a 4,3 tok/s en el modelo de 2,7B y 2,1 tok/s en el de 7B; tras la corrección, esas cifras pasaron a 45 y 17 tok/s respectivamente en el mismo hardware. Este checkpoint de 1,2B se beneficia de la misma mejora.

El repositorio (1,8 GB) contiene exclusivamente una cuantización Q8_0 y está licenciado bajo Apache 2.0, heredada del modelo base. Los datos medidos en la model card corresponden a un backend Vulkan ya retirado del motor; las cifras de la ruta actual (HRX GPU) están pendientes de nueva medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2/atencion (Zamba2) |
| Parametros totales | 1.727.324.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Zamba2-1.2B-instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base, Zyphra/Zamba2-1.2B-instruct, emplea la arquitectura Zamba2 de Zyphra, que combina bloques Mamba2 (modelos de espacio de estados) con capas de atención. Esta conversión GGUF hereda dicha arquitectura y el soporte de llama.cpp para Zamba2 proviene del upstream `ggml-org#21412`. El proyecto 1bit-MONSTER añadió el parche Vulkan para `d_state = 64` en el kernel `SSM_SCAN`.

No se dispone de información detallada sobre el corpus de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF no documenta la receta de conversión (comando cuantizador ni sha256 de origen) ni una escalera de cuantizaciones vecinas; dicha omisión quedó registrada como excepción en la auditoría de publicación `engine#3723`. Tampoco existe una ruta Loom para el bloque híbrido Zamba2 en el pin usado, seguida en `engine#3741`.

## Capacidades

- Generación de texto de tipo conversacional (etiqueta `conversational` en el Hub).
- Modelo instruct, por lo que está orientado a seguir instrucciones.
- Ejecución mediante el motor 1bit-MONSTER y la ruta GGUF de llama.cpp.
- Compatible con endpoints (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modos de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local: el tamaño de 1,2B y la cuantización Q8_0 permiten ejecutarlo en equipos sin GPU dedicada, respondiendo a diálogos de usuario en entornos de desarrollo o pruebas personales.
- Prototipado de aplicaciones antes de pasar a un modelo mayor: sirve para validar prompts y flujos de integración con la API compatible con endpoints sin incurrir en el coste de un modelo de mayor tamaño.
- Experimentación con arquitecturas Mamba2: permite estudiar el comportamiento de un modelo híbrido estados-espacios/atención con pesos ligeros y reproducibles bajo Apache 2.0.
- Evaluación de motores de inferencia GGUF: sirve como caso de prueba para medir rendimiento (pp512 y tg128) y calidad (KLD frente a referencia BF16) en nuevas versiones del motor 1bit y de llama.cpp.
- Generación de texto en dispositivos con hardware integratorio (Strix Halo, Vulkan): gracias al parche de `d_state = 64`, el modelo puede alcanzar velocidades de decodificación de decenas de tokens por segundo en GPUs integradas.
- Investigación comparativa de cuantizaciones: la métrica KLD medida (0,001535 de media) ofrece una referencia para evaluar degradación al comparar futuras cuantizaciones de la familia Zamba2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas son de calidad de cuantización y velocidad de inferencia.

Calidad de cuantización Q8_0 frente a referencia BF16 (CPU, llama-perplexity, 16 ventanas de 512 tokens de wikitext-2):

| Metrica | Valor |
|---|---|
| Mean KLD | 0,001535 ± 0,000031 |
| Same top-1 | 97,843 ± 0,227 % (SE agrupada 0,175 %; 97,668 ≥ 95) |
| Max KLD | 0,050735 |

Velocidad medida (CPU, Q8_0, llama-bench, 3 repeticiones):

| Test | Tok/s |
|---|---|
| prefill (pp512) | 147,5 ± 22,9 |
| decode (tg128) | 27,7 ± 0,0 |

Velocidad medida en Strix Halo con backend Vulkan (septiembre 2026, backend ya retirado del motor; pendiente de remedición en ruta HRX):

| Test | Tok/s |
|---|---|
| pp512 | 3.302 |
| tg128 | 83,4 |

## Requisitos de hardware

- Con un archivo Q8_0 el peso ocupa aproximadamente 1,8 GB de memoria; se requieren al menos 2 GB libres de VRAM o RAM más el espacio de contexto y buffers de estado.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4060, 4070, 4090, entre otras) y en GPUs integradas con suficiente memoria compartida, como Halo (Ryzen AI MAX+ 395) con sus 16/32 GB configurables.
- Funciona en CPU con 4 hilos a 27,7 tok/s en decodificación y 147,5 tok/s en prefill (medido).
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-1.2B-instruct-Q8_0.gguf --device hrx`), llama.cpp y cualquier frontend compatible con GGUF.
- Advertencia del autor: en 1bit OS v2026.49-rc1 la ruta HRX GPU no puede servir esta arquitectura (error "Compute error", nodo no soportado de copia de estado, `engine#3491`). `llama-bench` sí funciona. El parche para esa clase de nodo (`llama.cpp#510`) está en el motor posterior a rc1, aunque no se ha re-probado con Zamba2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos en la información proporcionada para establecer una comparativa cuantitativa con alternativas. Las únicas referencias de la misma familia son las mediciones de rendimiento citadas en la model card (no comparativas de calidad):

| Modelo | Parametros | Velocidad decodificacion Vulkan antes del parche | Tras el parche | Licencia |
|---|---:|---:|---:|---|
| Zamba2-1.2B-instruct GGUF (este) | 1,2B | no medido con el kernel defectuoso | 83,4 tok/s (Strix Halo, Vulkan, ya retirado) | Apache 2.0 |
| Zamba2-2.7B-Instruct | 2,7B | 4,3 tok/s | 45 tok/s | Apache 2.0 |
| Zamba2-7B-Instruct | 7B | 2,1 tok/s | 17 tok/s | Apache 2.0 |

## Limitaciones y advertencias

- La ruta HRX GPU del motor 1bit falla con esta arquitectura en v2026.49-rc1 (error "Compute error", `engine#3491`); las cifras Vulkan de la model card corresponden a un backend ya eliminado.
- Solo se publica una cuantización (Q8_0) y la receta de conversión no está documentada (sin sha256 del modelo fuente ni comando cuantizador), lo que dificulta la reproducibilidad y el contraste con otros niveles de cuantización.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos; el modelo base no documenta en la model card información de corpus de entrenamiento.
- La ventana de contexto no está declarada en la información disponible.
- Al ser un modelo de 1,2B, la calidad de razonamiento y conocimiento factual es intrínsecamente limitada; presentará mayor riesgo de alucinación en tareas exigentes.
- Licencia Apache 2.0: permite uso comercial sin restricciones específicas, sujeto a las obligaciones de atribución de la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-1.2B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Issue de error HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- PR relacionado llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Auditoría de publicación: https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento de ruta Loom: https://github.com/1bit-MONSTER/engine/issues/3741
