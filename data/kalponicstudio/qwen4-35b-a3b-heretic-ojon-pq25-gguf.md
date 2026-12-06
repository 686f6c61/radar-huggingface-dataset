# KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF es una recompresión experimental en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por KalponicStudio. Se trata de una variante derivada de la línea Heretic y recomprimida mediante una técnica propietaria denominada Ojon PQ25, que reduce el checkpoint a 24,94 GB frente a los 51,01 GB de un Q6_K local, es decir, un 51,1 % menos. El modelo base es un MoE de 39.037.959.340 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B.

La relevancia de esta ficha es doble. Por un lado, documenta un intento de llevar un modelo de casi 39 000 millones de parámetros a hardware de consumo mediante cuantización agresiva; por otro, advierte de una dependencia crítica: el autor indica que el modelo requiere un runtime propio (Twarok) compatible con PQ25, cuya release pública aún no está cualificada y que, en la versión actual, no soporta el checkpoint. El resto de motores de inferencia no han sido verificados.

La información disponible es limitada y proviene casi exclusivamente de la model card del autor. No hay datos sobre licencia, idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Las métricas publicadas corresponden a un conjunto de tareas propio y narrow, no reproducible de forma independiente. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen4-35B-A3B; detalles de capas, atención y expertos no disponibles |
| Parametros totales | 39.037.959.340 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con recompresión propietaria Ojon PQ25; comparador Q6_K local como referencia; no se documentan otros niveles (Q4, Q5, Q8) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo único Qwen4-35B-A3B-Heretic-Ojon-PQ25.gguf, 24.944.740.128 bytes, SHA-256 d27694bfdc383628071a2ca7c0e692a17623eb4a7062dc12c2d939cbd6091eb9) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Runtime requerido | Twarok (release PQ25 pendiente de cualificación) |
| Proyector multimodal | mmproj-Qwen4-35B-A3B-BF16.gguf (OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 39 037 959 340 parámetros totales y aproximadamente 3 000 millones activos por token. La model card no detalla el número de capas, la dimensión oculta, el número de expertos, el mecanismo de atención ni la estrategia de enrutamiento. Tampoco se especifica si el modelo base emplea atención lineal, decodificación especulativa o multi-token prediction.

Sobre el entrenamiento no hay información en la documentación proporcionada: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La variante Heretic procede de la línea de modelos Heretic, y el autor menciona que el hash Q6 upstream coincide exactamente con synthetic0x/Qwen4-35B-A3B-Heretic-GGUF, lo que sugiere que la recompresión se aplicó sobre ese checkpoint. La innovación técnica declarada es la recompresión Ojon PQ25, que reduce el tamaño un 28,8 % respecto a un intermedio Ojon de 35,02 GB y un 51,1 % respecto al Q6_K local, sin que se documente el método matemático de cuantización ni la pérdida de calidad asociada.

## Capacidades

- Generación de texto conversacional en formato GGUF, con pipeline text-generation.
- Generación de código: el autor reporta la ejecución de cuatro funciones Python generadas de forma independiente contra 18 casos originales, todas superadas.
- Razonamiento: puntuación de 5/5 en la categoría de razonamiento del conjunto de tareas propio del autor.
- Uso de herramientas (tool calling): puntuación de 5/5 en la categoría de tools del conjunto propio.
- Capacidades multimodales: requiere el proyector mmproj BF16; el autor reporta 10/10 respuestas recibidas en un lote de imagen/vídeo, aunque no 10/10 de precisión, con algunas salidas truncadas y un error en descripción de vídeo.
- Soporte multilingüe: se evalúa bengalí con 5/5 en el conjunto propio; no se documenta la lista completa de idiomas.
- Desarrollo de juegos y gráficos: demostraciones con Three.js (11/11 comprobaciones funcionales independientes) y Blender (script ejecutado sin modificaciones, exportación a BLEND y GLB).
- Modo agente y razonamiento multi-paso: el autor menciona un agente con salida no cero en la demostración de Three.js, sin detallar el protocolo.

## Casos de uso

- Evaluación de cuantizaciones agresivas en hardware de consumo: el checkpoint permite medir hasta qué punto un MoE de 39 000 millones de parámetros puede ejecutarse en una RTX 4060 Ti de 16 GB con 48 GB de RAM del sistema, usando el runtime Twarok. Es adecuado para investigación sobre compresión, no para producción estable.
- Generación de código en entornos controlados: el autor valida funciones Python ejecutadas contra casos de prueba; puede usarse en pipelines internos de generación de scripts donde se revise y ejecute el resultado antes de integrarlo.
- Prototipado de experiencias 3D: la demostración con Three.js sugiere utilidad para generar escenas y comprobaciones funcionales básicas en prototipos web interactivos.
- Automatización de scripts en Blender: la generación de scripts ejecutables con exportación a BLEND y GLB es aplicable a tareas de assets y automatización de DCC, siempre con revisión humana de la calidad artística.
- Descripción de imágenes y vídeo en local: con el proyector mmproj BF16, el modelo puede procesar entradas multimodales; útil para etiquetado o descripción en entornos con requisitos de privacidad, asumiendo errores ocasionales y truncamientos.
- Investigación sobre modelos derivados Heretic: sirve como referencia para estudiar el efecto de la recompresión PQ25 frente al Q6_K y al intermedio Ojon de 35,02 GB en tareas concretas de código, razonamiento y herramientas.
- Pruebas de tool calling en agentes locales: el modelo obtiene 5/5 en la categoría de tools del conjunto propio, lo que permite experimentar con flujos de function calling en local, aunque sin garantías de soporte en motores estándar.

## Benchmarks y rendimiento

El autor publica un conjunto de tareas propio (25 puntos, cinco categorías) ejecutado el 5 de diciembre de 2026 en Linux con RTX 4060 Ti 16 GB y 48 GB de RAM. No es un benchmark estándar ni reproducible de forma independiente.

| Modelo | Código | Razonamiento | Bengalí | Herramientas | Desarrollo de juegos | Total |
|---|---:|---:|---:|---:|---:|---:|
| Inkling 2 Mini (histórico) | 5 | 5 | 3 | 5 | 5 | 23/25 |
| Ornith 1.5 35B (histórico) | 5 | 5 | 4 | 5 | 5 | 24/25 |
| Qwen 3.8 27B (histórico) | 5 | 5 | 5 | 5 | 5 | 25/25 |
| Qwen 4 Ojon PQ25 | 5 | 5 | 5 | 5 | 5 | 25/25 |

Métricas adicionales reportadas por el autor:

| Métrica | Valor |
|---|---|
| Checkpoint subido | 25/25, 152,578 s de tiempo total, 2.613 tokens de completion |
| Lote de visión | 7.302 tokens de salida, 565,3 s de tiempo de petición, ~20,4 tokens/s de decodificación agregada (excluye prefill y codificación de medios) |
| Diagnóstico de desarrollo narrow | 58/64 contenido frente a 55/64 referencia; estricto 40/64 frente a 41/64 |
| Comparación de tamaño | 51,1 % menor que Q6_K local; 28,8 % menor que el intermedio Ojon |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados históricos usan hardware y checkpoints distintos, y el propio autor advierte que no hay comparación de velocidad emparejada ni reproducción de benchmarks de proveedor.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 24,94 GB; el autor probó en una RTX 4060 Ti de 16 GB con 48 GB de RAM del sistema y advierte explícitamente que no todos los pesos caben en VRAM, por lo que parte del modelo se descarga a memoria del sistema.
- GPU recomendadas: RTX 4060 Ti 16 GB es la única configuración verificada por el autor. Para mantener el checkpoint completo en VRAM se necesitaría una GPU con al menos 24-32 GB (RTX 3090, RTX 4090, A100 40 GB, H100), aunque no hay pruebas publicadas en esas configuraciones.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 16 GB, pero con descarga parcial a RAM del sistema y rendimiento condicionado por el ancho de banda de memoria.
- Opciones de despliegue: el autor exige el runtime Twarok con soporte PQ25, cuya release pública aún no está cualificada. Otros motores (llama.cpp, Ollama, vLLM, TGI) no han sido verificados y es probable que no lean el formato PQ25.
- Latencia y throughput: ~20,4 tokens/s de decodificación agregada en el lote de visión; 2.613 tokens de completion en 152,578 s en la prueba de 25/25. No hay datos de latencia por token en texto puro ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Ojon-PQ25 | 39,04 B totales / ~3 B activos | No disponible | GGUF PQ25 | No disponible | Runtime Twarok pendiente |
| Qwen/Qwen4-35B-A3B (base) | 39,04 B totales / ~3 B activos | No disponible | Pesos originales | No disponible | Hugging Face oficial |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF | 39,04 B totales | No disponible | GGUF Q6 | No disponible | Hugging Face |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 39,04 B totales | No disponible | GGUF + proyector | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento estándar que permitan contrastar con alternativas de otros fabricantes. Los modelos históricos citados en el benchmark del autor (Inkling 2 Mini, Ornith 1.5 35B, Qwen 3.8 27B) no tienen ficha técnica disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica de runtime: el modelo requiere Twarok con soporte PQ25; la release pública actual no lo soporta y el resto de motores no está verificado. Sin ese runtime, el checkpoint es inutilizable.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Al derivar de Qwen4-35B-A3B, habría que verificar la licencia del modelo base y de la línea Heretic.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones independientes. Las métricas publicadas son de un conjunto narrow propio del autor.
- Sin garantía de equivalencia con BF16: el autor indica explícitamente que no reclama equivalencia amplia con BF16 ni retención universal de calidad; el diagnóstico narrow da 58/64 frente a 55/64 en contenido y 40/64 frente a 41/64 en estricto.
- Riesgo de alucinación: no cuantificado. La demostración de catálogo de assets generó un hash personalizado etiquetado incorrectamente como SHA-256, lo que evidencia errores factuales en salidas.
- Multimodalidad con precisión limitada: 10/10 respuestas recibidas no equivale a 10/10 de precisión; se observaron truncamientos y un error en descripción de vídeo.
- Idiomas no documentados: solo se evalúa bengalí en el conjunto propio; se desconoce la cobertura real multilingüe.
- Contexto no documentado: no se especifica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay validación comunitaria ni informes de terceros.
- Fecha de creación futura (2026-12-06) y benchmarks con fecha de diciembre de 2026: los datos deben tratarse con cautela hasta verificación independiente.
- Calidad artística no evaluada: en la demostración de Blender el autor aclara que la calidad artística no se calificó.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Heretic Q6 de referencia: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Proyector multimodal probado: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Releases del runtime Twarok: https://github.com/jony100200/Twarok/releases
