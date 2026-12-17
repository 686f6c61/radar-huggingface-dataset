# 1bit-MONSTER/Zamba2-VL-1.2B-GGUF

## Resumen

Zamba2-VL-1.2B-GGUF es la conversion a formato GGUF del modelo multimodal Zamba2-VL-1.2B de Zyphra, realizada por el proyecto 1bit-MONSTER. Combina el modelo de lenguaje hibrido Zamba2 (arquitectura Mamba2 + atencion) con una torre de vision derivada de Qwen2.5-VL, lo que permite procesar simultaneamente texto e imagenes. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de vision en F16.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo multimodal en hardware de consumo mediante llama.cpp o el motor 1bit, algo poco habitual en modelos con torre de vision. El modelo base tiene aproximadamente 1.727 millones de parametros segun los metadatos del Hub y se distribuye bajo licencia Apache 2.0.

La model card documenta validaciones tecnicas concretas (similitud coseno de 0.99989 en CPU y 0.99944 en Vulkan para los embeddings de vision) y advierte de problemas conocidos en el motor 1bit OS v2026.49-rc1 con la GPU HRX, tanto para la arquitectura Zamba2 como para las peticiones de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Zamba2 (Mamba2 + atencion) con torre de vision Qwen2.5-VL |
| Parametros totales | 1.727.455.872 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: LLM y mmproj) |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-1.2B de Zyphra combina el bloque hibrido Zamba2 (que integra capas Mamba2 de espacio de estados con capas de atencion) con una torre de vision basada en Qwen2.5-VL. Esta combinacion busca reducir el coste computacional del procesamiento de secuencias largas respecto a un transformer puro, manteniendo capacidad multimodal.

La conversion a GGUF ha sido realizada por 1bit-MONSTER mediante su propio conversor, integrado en un fork de llama.cpp (PRs #16 y #17), que incluye una plantilla de chat que coloca las imagenes del mismo modo que el modelo original de Zyphra. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes: descripcion de formas, colores, disposicion espacial y lectura de texto en imagenes (validado con una imagen sintetica con un cuadrado rojo, un circulo azul y el texto "HELLO 42", leido como "HElo 42").
- Procesamiento multimodal texto + imagen mediante la torre de vision Qwen2.5-VL.
- Ejecucion local en CPU y en GPU via Vulkan con llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, modo de razonamiento explicito ni soporte multilingue especifico.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede analizar capturas, diagramas o fotos y generar descripciones textuales sin depender de APIs externas, gracias a su torre de vision ejecutable en CPU o Vulkan.
- Lectura de texto en imagenes (OCR ligero): util para extraer texto de capturas o documentos escaneados sencillos, aunque la validacion documentada muestra errores de mayusculas ("HElo" en lugar de "HELLO"), por lo que es adecuado solo para tareas no criticas.
- Asistente conversacional multimodal en dispositivos con recursos limitados: con ~1.7B de parametros y cuantizacion Q8_0, cabe en equipos de consumo y permite conversaciones con imagenes intercaladas.
- Prototipado e investigacion de arquitecturas hibridas: sirve para experimentar con modelos Mamba2+atencion en tareas de vision-lenguaje sin requerir GPU de datacenter.
- Clasificacion y verificacion visual de bajo coste: comprobacion de presencia de elementos (formas, colores, layout) en imagenes sinteticas o controladas, como demuestra la validacion del autor.
- Integracion en pipelines locales de llama.cpp: al usar el formato GGUF estandar con fichero mmproj separado, puede integrarse en herramientas existentes del ecosistema llama.cpp para flujos de procesamiento de imagen y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es tecnica: similitud coseno por token de 0.99989 (CPU) y 0.99944 (Vulkan) frente a transformers para los embeddings de vision, y una prueba cualitativa con una imagen sintetica.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3.2 GB en total; el fichero Q8_0 del LLM de ~1.7B parametros ronda los 1.8-2 GB y la torre de vision F16 anade aproximadamente 1 GB adicional.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090), y tambien en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona rutas CPU y Vulkan, y la GPU HRX del motor 1bit OS v2026.49-rc1 presenta errores conocidos con esta arquitectura ("Compute error" por un nodo de copia de estado no soportado, issue engine#3491) y con peticiones de imagen (issue engine#3549).
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-VL-1.2B-Q8_0.gguf --mmproj mmproj-Zamba2-VL-1.2B-F16.gguf --device hrx`), llama.cpp (fork de 1bit-MONSTER, con `--jinja` para usar la plantilla de chat embebida). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba2-VL-1.2B-GGUF (este) | ~1.73B | no disponible | Si (vision) | Apache 2.0 | GGUF (LLM + mmproj) |
| Zyphra/Zamba2-VL-1.2B (base) | ~1.73B | no disponible | Si (vision) | Apache 2.0 | Pesos originales en HF |
| Zamba2-2.7B-Instruct | no disponible | no disponible | No | no disponible | Mencionado en la model card (solo texto) |
| Qwen2.5-VL (torre de vision) | no disponible | no disponible | Si (vision) | no disponible | Usado como componente de la torre de vision |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La GPU HRX del motor 1bit OS v2026.49-rc1 no puede servir esta arquitectura: toda peticion devuelve "Compute error" por un nodo de copia de estado no soportado (engine#3491); existe un fix en el motor posterior a rc1 pero no se ha re-testeado con Zamba2.
- Las peticiones de imagen fallan en la GPU HRX en 1bit OS v2026.49-rc1 (engine#3549); las imagenes solo funcionan en la ruta CPU (`--device cpu`). El texto no se ve afectado.
- La validacion de lectura de texto en imagenes muestra errores (lee "HELLO 42" como "HElo 42"), por lo que no es fiable para OCR preciso.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, heredada del modelo base, pero el autor no documenta restricciones adicionales.
- La publicacion tiene una exencion de gate (`gate-waived`): no existe una referencia GGUF a precision completa de Zamba2 para verificar recetas de cuantizacion ni numeros de same-top-1.
- No existe ruta Loom para el bloque hibrido Zamba2 en el pin actual del motor (seguimiento en engine#3741).
- Para usar la plantilla de chat embebida en llama.cpp es necesario pasar `--jinja`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-VL-1.2B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-1.2B
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR conversor #16: https://github.com/1bit-MONSTER/llama.cpp/pull/16
- PR conversor #17: https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue engine#3491 (error HRX): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue engine#3549 (imagenes en HRX): https://github.com/1bit-MONSTER/engine/issues/3549
- Issue engine#3723 (auditoria de publicacion): https://github.com/1bit-MONSTER/engine/issues/3723
- Issue engine#3741 (port Loom Zamba2): https://github.com/1bit-MONSTER/engine/issues/3741
- PR llama.cpp#510 (fix nodo de copia de estado): https://github.com/1bit-MONSTER/llama.cpp/pull/510
