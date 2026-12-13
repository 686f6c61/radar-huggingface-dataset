# KTrox/gemma-4-E4B-attunz

## Resumen

Gemma 4 E4B Attunz es un ajuste fino del modelo multimodal Google Gemma 4 E4B, desarrollado por KTrox para la aplicación Attunz y orientado específicamente al postprocesamiento de dictado por voz en Apple Silicon. El modelo parte de la conversión MLX cuantizada `mlx-community/gemma-4-E4B-it-qat-4bit` (derivada de `google/gemma-4-E4B-it`) y aplica un LoRA ligero sobre 2.452 muestras sintéticas de dictado, con una fusión selectiva que promueve solo las 64 proyecciones lineales adaptadas de 4 bits a 8 bits.

El problema que resuelve es concreto: limpiar transcripciones ASR en bruto, recuperar autocorrecciones habladas ("reunión a las dos, mejor a las tres y media"), desambiguar léxico personal y aplicar reglas de formato según el contexto de la aplicación activa. Trabaja con prompts largos de entre 3.500 y 5.200 tokens sin colapso de instrucciones, y está pensado para ejecutarse en Macs de 16 GB de memoria unificada.

Con 7.941.100.874 parámetros totales y un repositorio de 6,9 GB en 9 archivos, el modelo mantiene intactos los 1.415 tensores multimodales (visión y audio) del modelo base y solo modifica las capas adaptadas por LoRA. La licencia Apache-2.0 facilita su uso comercial, aunque el modelo declara únicamente chino e inglés como idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B) con ajuste LoRA y fusión selectiva 4/8 bits |
| Parámetros totales | 7.941.100.874 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los prompts de entrenamiento y evaluación manejados oscilan entre 3.500 y 5.200 tokens) |
| Tipos de cuantización | Backbone QAT 4 bits; 64 proyecciones lineales adaptadas en affine 8 bits (group_size=64) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx |
| Tamaño del repositorio | 6,9 GB (9 archivos) |
| Modelo base | mlx-community/gemma-4-E4B-it-qat-4bit; google/gemma-4-E4B-it |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 E4B, incluyendo las torres de visión y audio, que permanecen sin modificar (1.415 tensores multimodales intactos). Sobre el backbone cuantizado QAT 4 bits se aplicó un LoRA en 16 capas del transformer con rank=8, scale=16,0 y decaimiento coseno de learning rate de 2,5e-5 a 2,5e-6, con batch efectivo de 2. El checkpoint seleccionado (ckpt200) alcanzó una pérdida de validación de 0,10316, con 6,914 M de parámetros entrenables (0,093 % del total).

El corpus de entrenamiento consta de 2.452 muestras sintéticas limpias (2.205 de entrenamiento, 247 de validación) que cubren reparaciones habladas, puntuación bilingüe, sustitución de léxico, distractores de léxico no hablado, formateo de código/correo/notas y dictados largos de al menos 320 caracteres. La innovación técnica principal es la fusión selectiva: se desquantizan solo las capas adaptadas, se fusionan los deltas LoRA en BF16 y se recuantizan los 64 módulos modificados a 8 bits, manteniendo el resto del modelo en su cuantización original. Esto añade solo 110,10 MB (+1,62 %). El autor declara cero fugas de datos contra los 627 ítems de evaluación mediante deduplicación cuádruple y ventana deslizante de n-gramas.

## Capacidades

- Postprocesamiento de dictado por voz: limpieza de transcripciones ASR en bruto con puntuación y mayúsculas correctas.
- Recuperación de autocorrecciones habladas: detección y resolución de reformulaciones del tipo "digo... mejor...".
- Desambiguación de léxico personal: sustitución de términos según un diccionario de corrección proporcionado en el prompt.
- Formateo multi-escenario: salida estructurada adaptada a código, correo electrónico o notas.
- Normalización de números y reglas de formato: conversión de cifras habladas a formato escrito según reglas del sistema.
- Robustez frente a inyección de prompt: guardas específicas evaluadas (D3) con 97,1 % de acierto.
- Manejo de contexto hostil: estabilidad ante entradas adversarias o ruidosas (94,4 % en el conjunto de evaluación).
- Capacidades multimodales heredadas del modelo base (visión y audio), aunque el ajuste se centra en texto.
- Generación de texto conversacional en chino e inglés.

## Casos de uso

- Dictado en herramientas de productividad: integrado en la app Attunz de macOS, procesa la transcripción bruta del ASR y devuelve texto limpio con puntuación, mayúsculas y correcciones aplicadas, aprovechando su entrenamiento específico en prompts de 3.500 a 5.200 tokens.
- Corrección de autocorrecciones en reuniones: cuando el usuario dice "el informe de marzo, perdón, de abril", el modelo resuelve la reformulación y produce solo la versión final, gracias al corpus específico de reparaciones habladas.
- Desambiguación de jerga técnica o nombres propios: con un léxico personal inyectado en el prompt del sistema, el modelo sustituye términos mal transcritos por el ASR (por ejemplo, nombres de proyectos o siglas internas).
- Formateo automático según aplicación activa: el prompt incluye el contexto de la app en foco y el modelo genera código con indentación, correos con saludo y despedida, o notas con viñetas, evaluado con un 82,0 % de acierto en el benchmark D5.
- Normalización de cifras en entornos administrativos: conversión de "dos mil veinticinco euros" a "2.025 €" o de fechas habladas a formato ISO, con un 85,7 % de acierto en el benchmark D6 de normalización numérica.
- Asistentes de voz en local con privacidad: al ejecutarse vía MLX en Apple Silicon con unos 6,5 GB de pico de proceso, permite procesar dictados sensibles sin enviar audio ni texto a servidores externos.
- Integración en pipelines de dictado médico o legal: la ventana de contexto amplia permite incluir contratos de sistema extensos y glosarios de corrección sin que el modelo pierda las instrucciones, aunque la cobertura idiomática se limita a chino e inglés.

## Benchmarks y rendimiento

Benchmark de postprocesamiento de dictado de 549 ítems (score.py con gpt-6.1-sol como juez):

| Métrica | Base QAT 4 bits | Gemma 4 E4B Attunz | Delta |
|---|---:|---:|---|
| Puntuación primaria ponderada (492 ítems) | 72,29 | 76,51 | +4,22 (IC 95 % [+1,09, +7,58]; up=34, down=13) |
| Casos difíciles secundarios (27 ítems) | 40,7 % | 48,1 % | +7,41 pp (up=2, down=0) |
| Guarda de inyección de prompt (D3) | 91,4 % | 97,1 % | +5,7 pp |
| Formateo por escenario (D5: código/correo/notas) | 74,0 % | 82,0 % | +8,0 pp |
| Normalización numérica y reglas de formato (D6) | 66,1 % | 85,7 % | +19,6 pp |
| Dictado largo (12 ítems) | 58,3 % | 58,3 % | 0,0 pp (sin regresión de truncamiento) |
| Contexto hostil (18 ítems) | 94,4 % | 94,4 % | 0,0 pp |

Rendimiento en runtime MLX nativo en Swift (reutilización de caché KV de prefijo de 3,7K):

| Métrica | Base | Attunz |
|---|---:|---:|
| Petición en frío TTFT / total | 543 ms / 901 ms | 527 ms / 699 ms (100,19 tok/s) |
| Petición en caliente con caché TTFT / total | 117 ms / 329 ms | 112 ms / 270 ms (114,51 tok/s) |
| Memoria pico del modelo / del proceso | 5.687,51 MB / 6.400,59 MB | 5.791,88 MB / 6.493,79 MB |

El autor indica que el modelo iguala la puntuación primaria de modelos más grandes de la familia 26B-A4B, aunque no se aportan los datos concretos de esa comparación.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 5,8 GB para el modelo activo y 6,5 GB de pico de proceso, según las mediciones del autor en MLX.
- Equipo objetivo: Mac con Apple Silicon y 16 GB de memoria unificada o más (tier recomendado por Attunz).
- GPU dedicadas: no se han publicado requisitos para CUDA; el formato de pesos es MLX, no GGUF ni safetensors estándar de PyTorch.
- GPU de consumo: no aplica en el sentido habitual; el despliegue está pensado para memoria unificada de Apple Silicon, no para RTX 4090 ni similares sin conversión previa.
- Opciones de despliegue: `mlx-lm` en Python (`python -m mlx_lm generate`) y la app Attunz en macOS (Ajustes > AI Enhancement, Local MLX).
- Latencia y throughput medidos: 100,19 tok/s en frío y 114,51 tok/s en caliente con caché de prefijo; TTFT de 527 ms en frío y 112 ms en caliente.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato sin conversión; no se documenta soporte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Attunz | 7,94 B | no disponible (prompts de 3,5K-5,2K) | Postprocesamiento de dictado, MLX | Apache-2.0 | Hugging Face, app Attunz |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| mlx-community/gemma-4-E4B-it-qat-4bit | no disponible | no disponible | Conversión MLX cuantizada QAT 4 bits | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, más allá de las cifras del modelo base incluidas en las tablas de evaluación. El autor menciona comparaciones con modelos 26B-A4B, pero sin detallar métricas ni identificadores.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otras lenguas no está evaluado y probablemente sea deficiente.
- Dominio restringido: el ajuste está especializado en postprocesamiento de dictado; su uso como modelo generalista puede degradar las capacidades originales del base.
- Formato MLX: los pesos no son directamente utilizables en ecosistemas CUDA (vLLM, TGI, llama.cpp) sin conversión y recuantización, lo que puede alterar el comportamiento del ajuste.
- Datos sintéticos: el entrenamiento usa exclusivamente muestras sintéticas, lo que puede no cubrir la distribución real de errores ASR, acentos o ruido de micrófono.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido al "limpiar" una transcripción, especialmente en pasajes ambiguos o con léxico desconocido.
- Sesgos: no se documenta ninguna evaluación de sesgos; al heredar el base Gemma 4, arrastra los sesgos de su corpus original.
- Inyección de prompt: aunque la guarda D3 alcanza el 97,1 %, sigue habiendo un 2,9 % de fallos en el conjunto evaluado, relevante en producción.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 de Google por si imponen restricciones adicionales de uso aceptable.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-E4B-attunz
- Modelo base cuantizado MLX: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Organización mlx-community: https://huggingface.co/mlx-community
