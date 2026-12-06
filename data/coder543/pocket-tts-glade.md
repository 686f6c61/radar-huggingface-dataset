# coder543/pocket-tts-glade

## Resumen

Pocket TTS for Glade es una distribución de los pesos y la configuración de ejecución del modelo de síntesis de voz Kyutai Pocket TTS, empaquetada por el usuario coder543 para su uso en Glade, un runtime orientado a Apple Silicon (CPU y Neural Engine). No se trata de un modelo entrenado desde cero, sino de una conversión de los checkpoints originales de Kyutai a formato `.aimodel` de Core AI, junto con perfiles multilingües y variantes reducidas en inglés. El repositorio incluye tanto los perfiles multilingües originales (inglés, francés, alemán, portugués, italiano, español y neerlandés) como seis checkpoints pequeños en inglés (1,9M, 6,9M y 18,2M de parámetros, cada uno con su variante REFL ajustada con refuerzo).

El modelo resuelve el problema de generar voz sintética de forma local en hardware Apple, sin depender de servicios en la nube, con una arquitectura de dos etapas: un transformer autorregresivo que produce latentes de audio de 80 ms y un decodificador Mimi que convierte esos latentes en PCM mono a 24 kHz. La relevancia actual reside en su tamaño extremadamente reducido (desde 1,9M de parámetros en las variantes pequeñas), su capacidad multilingüe y su integración nativa con el Neural Engine de Apple, que permite síntesis en tiempo real en un MacBook Air M3 con 16 GB de RAM.

El contexto de lenguaje está limitado a 1.024 posiciones de caché (incluido el prefijo de la voz seleccionada), y el códec Mimi mantiene una ventana de atención causal de 250 posiciones. La licencia es CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (6 capas causales) con cabeza de flujo LSD de un paso + decodificador Mimi |
| Parametros totales | Multilingüe original: no disponible; variantes pequeñas: 1,9M / 6,9M / 18,2M (más ~9,8M del encoder de referencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 posiciones de caché de lenguaje; 250 posiciones de atención causal en Mimi |
| Tipos de cuantizacion | W8A16 (lenguaje, perfiles multilingües), FP16 (decodificador Mimi y encoder de referencia), FP16 en variantes pequeñas |
| Idiomas soportados | Inglés, francés, alemán, portugués, italiano, español, neerlandés |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.aimodel` (Core AI) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de Kyutai Pocket TTS: un transformer causal de seis capas que opera sobre un caché de lenguaje de 1.024 posiciones (incluyendo el prefijo de la voz seleccionada) y que, en cada paso autorregresivo, produce un latente de 80 ms mediante una cabeza de flujo LSD de un solo paso. Ese latente se decodifica con Mimi, un códec neuronal con atención causal de 250 posiciones y estado convolucional, que acepta 1, 2, 4 u 8 latentes consecutivos preservando el estado entre llamadas. El prefill utiliza 32 posiciones y el muestreo se realiza con un sampler de un paso (drifting o pointwise) y umbral EOS por checkpoint.

El modelo siempre utiliza condicionamiento por voz: si no se selecciona ninguna, se aplica el preset por defecto. Los perfiles multilingües incluyen presets oficiales (Alba y Anna para inglés, Estelle para francés, Juergen para alemán, Rafael para portugués, Giovanni para italiano, Lola para español y Daan para neerlandés), además de voces Reader A, Reader B, Kokoro Heart y Kokoro Adam precalculadas a partir de grabaciones LibriSpeech (CC BY 4.0) y ejemplos Kokoro. Las variantes pequeñas en inglés conservan las seis voces de condicionamiento (Alba, Anna, Reader A, Reader B, Kokoro Heart y Kokoro Adam) y el encoder nativo para condicionamiento por audio de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La variante REFL se describe como "reward-finetuned" según la model card, pero no se detallan los datos ni el procedimiento.

## Capacidades

- Síntesis de voz a partir de texto en siete idiomas (inglés, francés, alemán, portugués, italiano, español y neerlandés), con perfiles independientes descargables por idioma.
- Generación de audio PCM mono a 24 kHz, con interfaces de síntesis completa e incremental (streaming).
- Condicionamiento por voz: presets oficiales, voces adicionales (Reader A/B, Kokoro Heart/Adam) y encoder nativo para condicionamiento con audio de referencia.
- Streaming con paquetes de 640 ms disponibles tras 14–30 ms en comprobaciones nativas en caliente (medición de generación, no de búfer de reproducción del cliente).
- Ejecución en Apple Silicon con soporte de CPU y Neural Engine (ANE); en las variantes pequeñas se observa una predicción ANE por llamada de lenguaje/códec.
- Tokenización Unigram por checkpoint, preprocesamiento de texto, división de frases, objetivo de 50 tokens y fade-in corto.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada más allá del condicionamiento por referencia.

## Casos de uso

- Lectura por voz de artículos y documentos en un Mac: el modelo puede sintetizar texto en streaming con paquetes de 640 ms, lo que permite empezar a reproducir audio casi inmediatamente tras el prefill de 32 posiciones.
- Asistentes de voz locales sin conexión: al ejecutarse íntegramente en Apple Silicon (CPU o ANE) y con pesos de 26–70 MB en las variantes pequeñas, es adecuado para aplicaciones de escritorio que no pueden enviar texto a la nube.
- Audiolibros y contenido largo en inglés: la variante de 18,2M con caché de 1.024 posiciones y decodificación incremental permite narrar párrafos completos manteniendo coherencia de voz.
- Localización de contenido multilingüe: con perfiles separados por idioma (150 MB por perfil, 1,1 GB en total), se puede generar la misma locución en español, francés, alemán, etc., descargando solo los idiomas necesarios.
- Prototipado de interfaces de voz en apps iOS/macOS: la integración con Core AI y `.aimodel` facilita incrustar el modelo en aplicaciones Swift mediante Glade y SwiftModelHub para verificar checksums.
- Accesibilidad: lectura de pantalla de baja latencia para usuarios con discapacidad visual, con voces personalizables mediante audio de referencia gracias al encoder de condicionamiento.
- Generación de voces para demos y vídeos: las variantes REFL ofrecen un ajuste por recompensa que puede mejorar la naturalidad percibida en las seis voces incluidas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las tasas RTFx medidas en un MacBook Air M3 (16 GB, macOS 27.0.1) con la voz Alba, semilla 42 y temperatura 0.3, sobre el texto "Sunlight pours through the trees. A gentle breeze moves across the clearing. Welcome to Glade." (audio generado de 5,12–5,52 s).

| Modelo | Directorio | Descarga | RTFx CPU M3 | RTFx ANE M3 |
|---|---|---:|---:|---:|
| 1.9M | `small/2m/` | 26,3 MB | 70,36× | 29,92× |
| 1.9M REFL | `small/2m-refl/` | 26,3 MB | 70,19× | 21,87× |
| 6.9M | `small/7m/` | 38,9 MB | 39,56× | 18,80× |
| 6.9M REFL | `small/7m-refl/` | 38,9 MB | 34,30× | 21,21× |
| 18.2M | `small/18m/` | 70,1 MB | 44,79× | 16,71× |
| 18.2M REFL | `small/18m-refl/` | 70,1 MB | 44,56× | 14,91× |

En estas variantes pequeñas, la ejecución explícita en CPU resultó más rápida que en ANE en el M3. No se han publicado resultados de benchmarks de calidad (MOS, WER) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los perfiles multilingües ocupan ~150 MB por idioma (1,1 GB los siete); las variantes pequeñas, 26–70 MB. Cabe holgadamente en cualquier Mac con 8 GB o más.
- GPU recomendadas: no se requieren GPU dedicadas; el objetivo es Apple Silicon (CPU y Neural Engine). No hay datos de ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el sentido de que el modelo está pensado para CPU/ANE de Apple; no se documenta soporte CUDA.
- Opciones de despliegue: runtime Glade con Core AI (`.aimodel`), verificación de archivos con SwiftModelHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 14,91× a 70,36× según checkpoint y unidad de ejecución en M3; primeros paquetes de 640 ms tras 14–30 ms en streaming nativo en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS for Glade (esta ficha) | 1,9M–18,2M (pequeños); multilingüe no disponible | 1.024 posiciones | 7 | CC BY 4.0 | Hugging Face, formato `.aimodel` |
| Kyutai Pocket TTS (original) | no disponible | 1.024 posiciones | 7 | CC BY 4.0 | Hugging Face |
| Kokoro TTS | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- El contexto de lenguaje está limitado a 1.024 posiciones, incluido el prefijo de voz; textos muy largos deben dividirse en frases (objetivo de 50 tokens).
- La ventana de atención del códec Mimi es de 250 posiciones; las utterances independientes se procesan secuencialmente.
- La model card indica explícitamente que no se reclaman puntuaciones perceptuales ni cualificación en teléfono/Apple Watch para los nuevos perfiles pequeños.
- Las mediciones RTFx son de pasadas cortas en un M3; no sustituyen mediciones de formato largo ni de telefonía.
- Riesgo de alucinación y artefactos de pronunciación no cuantificado en la información disponible; no hay datos de sesgos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero las notas por variante conservan la atribución de presets y voces de ejemplo; es necesario revisarlas.
- No se documenta soporte para GPU NVIDIA ni para runtimes distintos de Glade/Core AI.
- El repositorio tiene 178 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coder543/pocket-tts-glade
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Implementación original (referencia en la model card): commit `da629e60b68fc141a790daa05630735966b68720` (MIT)
- Revisión de checkpoints, tokenizer y presets: commit `a72dba0d1a5f1387c104f9d3e17abb8ab60b4fae` en `kyutai/pocket-tts` (CC BY 4.0)
