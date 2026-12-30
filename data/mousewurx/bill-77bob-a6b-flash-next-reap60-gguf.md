# MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF

## Resumen
Bill 77Bob A6B Flash-Next REAP60 GGUF es una versión podada y cuantizada del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario MouseWurX dentro del proyecto Bob, un asistente personal que se ejecuta de forma local. El autor elimina 204 de los 512 expertos de cada una de las 48 capas del modelo original (se conservan 308, el 60%), lo que reduce los parámetros de 125B a aproximadamente 76,8B, sin reentrenamiento ni recuperación posterior de los pesos. Los archivos se distribuyen en formato GGUF mediante las cuantizaciones IQ2_M, IQ4_XS, Q3_K_M y Q4_K_M, y se basan en la cuantización Q8_0 de Unsloth y no en BF16. El modelo conserva además la arquitectura de mezcla de expertos (MoE) y la capa MTP del modelo original, pero el proceso de poda conlleva pérdidas de capacidad que no se han evaluado con benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) heredada de Qwen/Qwen3.8-Flash-Next, con 48 capas, 512 expertos por capa antes de la poda y capa MTP |
| Parametros totales | 76,8B tras la poda (frente a 125B del modelo base, sin contar el embedding de n-gramas ni la capa MTP); metadatos del Hub: 128.789.193.600 |
| Parametros activos | A6B (aproximadamente 6B, según la nomenclatura del modelo); no se detalla el número exacto de expertos activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M (53,6 GB), IQ4_XS (71,3 GB), Q3_K_M (69,2 GB), Q4_K_M (87,0 GB) |
| Idiomas soportados | no disponible (heredados del modelo base, no especificados) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el repositorio) |
| Formato de pesos | GGUF (llama.cpp), con matriz de importancia imatrix.gguf incluida |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen3.8-Flash-Next: un transformer MoE con 48 capas y 512 expertos por capa, más una capa MTP (multi-token prediction) y un embedding de n-gramas de 51B parámetros. La poda se realiza con una puntuación tipo REAP (router-weighted expert activation pruning, Lasby et al. 2025), que combina la frecuencia con la que el router selecciona cada experto, el peso asignado y el tamaño de su salida, registrados durante 153 ejecuciones limpias de tareas reales del asistente (correo, archivos de oficina y código). Se conservan los 308 expertos con mayor puntuación en cada capa, con una salvedad en la capa 47, donde el resto de la lista se completa por número de experto. La capa MTP mantiene los expertos seleccionados con mayor frecuencia en las demás capas. El proceso no incluye reentrenamiento ni recuperación de los pesos podados.

La construcción de los archivos parte de la cuantización Q8_0 del repositorio unsloth/Qwen3.8-Flash-Next-GGUF, de la que se extraen los expertos completos con gguf_cut_experts.py. Después se recuantiza con llama-quantize usando la imatrix.gguf generada a partir de los chats de entrenamiento propios del autor, no de las tareas usadas para evaluar. Dos peculiaridades explican que los archivos sean más grandes de lo esperado: la proyección descendente de cada experto tiene filas de 640 elementos y el embedding de n-gramas de 160, anchos que los k-quants e i-quants de llama.cpp no admiten con bloques de 256. En IQ2_M la proyección usa Q2_0 (2,25 bits en grupos de 64), mientras que en el resto se aplica un tipo de 4 a 5 bits con bloques de 32; el embedding de n-gramas ocupa unos 29 GB en todos los archivos y, con memory mapping, se lee del disco sin ocupar RAM ni VRAM.

## Capacidades
- Generación de texto conversacional en un entorno de asistente personal con acceso a herramientas.
- Razonamiento y gestión de tareas en varios pasos, orientado a correo, archivos de oficina y proyectos de código.
- Integración con bucles de herramientas (tool calling) mediante llama.cpp, aunque el autor no documenta el soporte formal de function calling.
- Capacidades multilingües heredadas del modelo base; no se especifican idiomas concretos.
- Capa MTP para predicción multi-token, que puede facilitar la decodificación especulativa si el servidor de llama.cpp la soporta.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y ejecución en builds de llama.cpp que soportan Qwen3.8-Flash-Next.
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso
- Asistente personal local: el modelo se ha evaluado en tareas de correo, archivos de oficina y código del proyecto Bob, por lo que encaja en un asistente que gestiona esas tareas en el propio ordenador sin enviar datos a la nube.
- Atención al cliente automatizada: la arquitectura MoE con aproximadamente 6B parámetros activos mantiene el coste de inferencia por token moderado, lo que permite servir conversaciones multi-turno en hardware de gama media.
- Generación y edición de código en producción: el autor lo prueba sobre proyectos de código y la poda se deriva de ejecuciones reales de tareas de programación; puede integrarse en pipelines locales siempre que se validen las salidas.
- Procesamiento local de documentos de oficina: la selección de expertos basada en tareas de archivos de oficina favorece la generación y edición de documentos sin salida de red.
- Investigación sobre poda de MoE: la lista de expertos conservados (keep.json) y la imatrix permiten reproducir el recorte y medir el impacto de distintos porcentajes (80%, 70% y 60%).
- Despliegue en estaciones de trabajo con un solo disco y GPU de 16 GB: la versión IQ2_M de 53,6 GB es la única que se acerca al requisito objetivo del autor (GPU de 16 GB y 32 GB de RAM), aunque con memory mapping del embedding.
- Evaluación de cuantizaciones extremas: sirve para comparar IQ2_M, Q3_K_M, IQ4_XS y Q4_K_M sobre la misma poda y estudiar el equilibrio calidad/tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica que las tareas de evaluación se mantuvieron separadas de las usadas para seleccionar expertos y que no se realizó reentrenamiento ni evaluación cuantitativa pública.

## Requisitos de hardware
- VRAM estimada para inferencia: los archivos ocupan entre 53,6 GB (IQ2_M) y 87,0 GB (Q4_K_M); con memoria activa del modelo, la mayor parte o toda debe caber en memoria (GPU o RAM).
- GPU recomendadas: para Q4_K_M, configuraciones de 80 GB o más (A100 80 GB, H100, múltiples RTX 4090); para IQ2_M, cerca de 56-60 GB en GPU y RAM combinadas.
- GPU de consumo: el objetivo declarado del autor es una GPU de 16 GB y 32 GB de RAM, lo que exige memory mapping (el embedding de n-gramas se lee del disco) y probablemente un tamaño todavía grande para ese objetivo; no se garantiza que quepa.
- Opciones de despliegue: llama.cpp en las compilaciones que soportan Qwen3.8-Flash-Next; no se mencionan otros servidores (vLLM, TGI u Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bill 77Bob A6B Flash-Next REAP60 (este) | 76,8B tras poda (A6B activos) | no disponible | sin benchmarks públicos | qwen-community-1.0 | GGUF en HF (5.468 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B (A6B activos) | no disponible | referencia sin poda | qwen-community-1.0 | HF |
| Bobert (poda 80%) | no disponible (80% expertos) | no disponible | no disponible | no disponible | no disponible |
| Riker (poda 70%) | no disponible (70% expertos) | no disponible | no disponible | no disponible | no disponible |

Bobert y Riker son las otras dos variantes del proyecto Bob mencionadas por el autor, con porcentajes de expertos conservados del 80% y el 70%, respectivamente. Los datos de parámetros, contexto y rendimiento no están disponibles.

## Limitaciones y advertencias
- La poda elimina el 40% de los expertos sin reentrenamiento ni recuperación; el rendimiento real respecto al modelo base puede degradarse en tareas no representadas en las 153 ejecuciones usadas para puntuar.
- En la capa 47 la selección de expertos se completó por número de experto, no por puntuación, lo que introduce una degradación adicional en esa capa.
- Los archivos son más grandes que lo que sugieren sus nombres por el embedding de n-gramas (unos 29 GB en todos) y por los anchos de 640 y 160 que fuerzan tipos de 4-5 bits.
- La cuantización se hace desde Q8_0 y no desde BF16, lo que acumula pérdidas.
- No hay resultados de benchmarks públicos ni evaluaciones comparativas documentadas.
- No se especifican idiomas soportados; no se recomienda asumir un rendimiento homogéneo en español.
- Licencia qwen-community-1.0: revisar las restricciones del texto de licencia antes de uso comercial.
- No se documenta soporte de tool calling formal, contexto máximo ni servidores de despliegue aparte de llama.cpp.
- Riesgo de alucinación estándar en modelos MoE podados sin evaluación sobre seguridad o sesgo.

## Enlaces
- Repositorio: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Código del proyecto Bob: https://github.com/MouseWurX/Bob
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Dataset bob-lessons: https://huggingface.co/datasets/MouseWurX/bob-lessons-machine-gradable
- Licencia: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF/blob/main/LICENSE
