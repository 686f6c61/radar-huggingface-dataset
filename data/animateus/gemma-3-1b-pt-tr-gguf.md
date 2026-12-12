# Animateus/gemma-3-1b-pt-tr-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-tr-GGUF` es una versión cuantizada y modificada del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. Se distribuye en formato GGUF (cuantización Q6_K con matriz de importancia) para su uso con llama.cpp, y su principal particularidad es que el vocabulario original de 262.144 tokens se ha recortado a 39.601 entradas, conservando únicamente los tokens relevantes para el idioma turco. El resultado es un archivo de 0,73 GB frente a los 1,01 GB de la versión sin recortar.

El modelo no está ajustado por instrucciones: es un checkpoint base pensado para continuar texto, no para seguir instrucciones en formato de chat. Fue creado específicamente para las sugerencias de texto en dispositivo de TypeSeer, de ahí el recorte agresivo del vocabulario y la orientación al turco.

Aunque se trata de un modelo pequeño (743.516.416 parámetros reales en safetensors según los metadatos), su interés radica en la técnica de poda de vocabulario y en el impacto medible que esta tiene sobre el rendimiento por idioma, con datos concretos de ahorro de caracteres y precisión en la primera palabra. Es relevante como ejemplo de optimización de modelos para despliegue en el borde, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), checkpoint base |
| Parametros totales | 743.516.416 (dato real en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); un único archivo publicado |
| Idiomas soportados | Turco (optimizado); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un checkpoint base de la familia Gemma 3, con arquitectura transformer decoder-only. No se ha reentrenado: los pesos de las capas son idénticos a los de `google/gemma-3-1b-pt`. La única modificación es la poda del vocabulario: de los 262.144 tokens originales se conservan 39.601, correspondientes a los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), más los tokens necesarios para construir esos tokens, todos los de control, los de byte y los ASCII imprimibles. Se eliminan las filas sobrantes de `token_embd` y las entradas correspondientes del tokenizador (y las fusiones cuando existen), con renumeración de IDs y remapeo de los IDs de tokens especiales.

El proceso de conversión se hizo con `convert_hf_to_gguf.py` de llama.cpp (build b11115) a bf16, seguido del recorte con scripts propios de TypeSeer y la cuantización a Q6_K usando la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`. No hay información sobre el número de tokens de entrenamiento original ni sobre fases de RLHF o DPO, ya que se parte del checkpoint base de Google. La innovación técnica destacable es precisamente la poda de vocabulario guiada por frecuencia de uso, que reduce el tamaño del archivo y el uso de memoria a costa de degradar idiomas distintos del turco.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no ajustado por instrucciones).
- Predicción de siguiente token optimizada para turco, con un vocabulario recortado a 39.601 entradas.
- Sugerencias de texto en dispositivo para entradas de teclado (caso de uso original de TypeSeer).
- Soporte de otros idiomas mediante la descomposición en tokens más cortos o bytes, con rendimiento notablemente inferior.
- No dispone de tool calling ni function calling (es un checkpoint base).
- No dispone de modo de razonamiento ni de etiquetas think.
- No dispone de capacidades de visión ni de audio en esta versión.
- No está pensado para razonamiento multi-paso ni para uso como agente.

## Casos de uso

- Sugerencias de texto en dispositivo para turco: el modelo predice la continuación de lo que el usuario escribe con una ventana de contexto corta y bajo consumo de memoria (235 MB de pico en la prueba de 120 pulsaciones), lo que lo hace apto para integrarse en teclados móviles o de escritorio.
- Autocompletado en editores ligeros: al ser un modelo base de 0,73 GB, puede ejecutarse en CPU y ofrecer continuaciones de línea en herramientas de escritura, con un tiempo de 2,3 s para 120 pulsaciones según las mediciones del autor.
- Prototipado de pipelines de generación de texto en llama.cpp: sirve como modelo de referencia para probar integraciones con `llama-cli` o `llama-server` sin necesidad de descargar checkpoints grandes.
- Filtrado y normalización de texto en turco: la poda del vocabulario reduce el número de tokens necesarios para representar palabras turcas frecuentes, lo que puede simplificar tareas de conteo y segmentación.
- Investigación sobre poda de vocabulario: el repositorio incluye métricas comparativas (tokens idénticos, sugerencias idénticas, caracteres ahorrados, precisión de la primera palabra) que permiten estudiar el impacto del recorte en distintos idiomas.
- Despliegue en entornos con recursos muy limitados: con 0,73 GB y ejecución en CPU, cabe en dispositivos con poca memoria o en contenedores sin GPU.
- Evaluación comparativa de cuantizaciones: al existir una versión sin recortar del mismo autor, permite medir el efecto de la poda del vocabulario frente a la cuantización sola.

## Benchmarks y rendimiento

El autor publica mediciones propias comparando la versión recortada con la versión completa (`Animateus/gemma-3-1b-pt-GGUF`). No son benchmarks estándar (MMLU, HumanEval, GSM8K), sino pruebas de continuación de texto de TypeSeer.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| tr | sí | 97,6% | 91,7% | 1,00 → 1,00 | 30,3% → 30,8% |
| en | no | 2,4% | 38,2% | 2,26 → 1,89 | 55,3% → 48,1% |

Mediciones de rendimiento en la prueba de 120 pulsaciones: versión completa 2,0 s de tiempo total, 0,6 s de CPU y 336 MB de pico de memoria; versión recortada 2,3 s, 0,3 s de CPU y 235 MB de pico.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q6_K ocupa 0,73 GB y la prueba del autor se ejecutó en CPU con 235 MB de pico de memoria.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU.
- Cabe en cualquier GPU de consumo con al menos 1 GB de memoria libre, aunque no es su objetivo principal.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con compatibilidad de endpoints indicada en los tags; también puede usarse con herramientas que consuman GGUF.
- Latencia y throughput: 2,3 s para 120 pulsaciones y 0,3 s de CPU en la prueba del autor, en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-tr-GGUF | 743.516.416 | no disponible | 39.601 | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | no disponible | no disponible | 262.144 | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | no disponible | no disponible | 262.144 | Gemma Terms of Use | safetensors |

No se dispone de datos de benchmarks estándar para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El recorte del vocabulario degrada notablemente el rendimiento en idiomas distintos del turco: en inglés solo el 2,4% de las líneas se tokenizan igual y la precisión de la primera palabra baja del 55,3% al 48,1%.
- Riesgo de alucinación inherente a un modelo base de 743 millones de parámetros; no se han publicado evaluaciones de fidelidad.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset original de Gemma 3.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy de la sección 3.2; es necesario revisarlas antes de cualquier uso comercial.
- El repositorio no está afiliado, respaldado ni patrocinado por Google; "Gemma" es una marca de Google LLC.
- No hay información sobre la longitud de contexto soportada en esta versión.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-tr-GGUF
- Versión sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
