# ArifiLabs/Overtone-GGUF

## Resumen

Overtone 48 kHz (GGUF) es una conversión a formato GGUF realizada por Arifi Labs del modelo generativo de restauración de audio mrfakename/overtone, orientado a reconstruir contenido armónico de "aire" en el rango de 0 a 24 kHz para audio estéreo y mono, con salida a 48 kHz. El modelo original está publicado bajo licencia Apache-2.0 y esta versión GGUF está pensada específicamente para ejecutarse en el runtime nativo en C++20 `llama-voice.cpp`, acelerado mediante `ggml-vulkan`.

El repositorio incluye tres variantes: `overtone-base-f16.gguf` (58,8 MiB), `overtone-base-q8_0.gguf` (35,2 MiB, recomendada como opción por defecto para estudios) y `overtone-small-f16.gguf` (35,7 MiB). Los metadatos del Hub indican 30.780.998 parámetros de pesos completos y un tamaño total de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos muy ligeros aptos para ejecución local en GPU de consumo.

Su relevancia actual radica en que cubre una tarea de audio-to-audio (superresolución y masterización) con una huella de memoria mínima y con aceleración por Vulkan, lo que permite procesar audio en local sin depender de servicios en la nube. El autor advierte de que el runtime `llama-voice.cpp` será sustituido por un nuevo motor denominado Sada, por lo que las cuantizaciones Q8_0 y Q5_0 de este repositorio quedarán marcadas como históricas una vez se publique.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 30.780.998 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y F16 (se menciona Q5_0 como formato a deprecar) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 (pesos); MITNC-1.0 para el runtime y scripts de conversión de Arifi Labs |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original mrfakename/overtone (tipo de red, número de capas, mecanismo de atención o diseño de bloques de audio). Los metadatos del Hub indican 30.780.998 parámetros y la model card describe el modelo como un sistema generativo de restauración de audio a 48 kHz que reconstruye el rango completo de 0 a 24 kHz en audio estéreo o mono. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO, dado que se trata de un modelo de audio y no de lenguaje.

La contribución técnica de esta versión GGUF es la conversión a formato `ggml` nativo junto con optimizaciones de inferencia: cuatro fusiones personalizadas de kernels Vulkan que, según la model card, aportan una aceleración del 30,8 % en tiempo real (de 1,91x a 2,73x RT en un equipo SER7) con una correlación de 1,000000 respecto a la referencia. También se incluye un mecanismo `--overtone-pause-gate` para protección de silencios durante el procesado.

## Capacidades

- Restauración de audio generativa con reconstrucción del rango 0 a 24 kHz.
- Superresolución de audio: conversión de audio de 24 kHz a 48 kHz con contenido armónico reconstruido.
- Masterización de audio a 48 kHz con salida en WAV de 24 bits (opción `--pcm24`).
- Procesado de audio estéreo y mono.
- Protección de silencios mediante el flag `--overtone-pause-gate`.
- Ejecución offline sin Python mediante el CLI `llama-voice-cli`.
- Aceleración por GPU con Vulkan (`ggml-vulkan`).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Masterización de locuciones TTS: convertir una locución generada a 24 kHz en un WAV de 48 kHz a 24 bits para producción de audiolibros o piezas de vídeo, usando `--overtone-pause-gate` para no alterar los silencios entre frases.
- Producción de contenido para redes sociales: reelaborar audio grabado o generado a baja frecuencia de muestreo y entregarlo a 48 kHz con mayor presencia de armónicos en el rango agudo.
- Audiolibros y pódcast: restaurar y homogeneizar pistas de voz con ventanas de silencio protegidas, manteniendo coherencia en el tono y evitando artefactos en las pausas.
- Postproducción de voz en vídeo: integrar el modelo en un pipeline local que tome las pistas de voz y las devuelva masterizadas a 48 kHz antes de la mezcla final.
- Restauración de archivos con limitación de ancho de banda: recuperar contenido armónico ausente en grabaciones cuya frecuencia de muestreo original era de 24 kHz o inferior.
- Procesado local en estudios con GPU de consumo: ejecutar la variante Q8_0 en una GPU Vulkan doméstica para masterizar lotes de audio sin enviar datos a servicios externos.
- Comparación y selección de motores de restauración: usar el comparador público de Arifi Labs para evaluar Overtone frente a AP-BWE-GGUF (restauración determinista 12x más rápida) o LavaSR-v2-GGUF (311x RT para streaming en asistentes de voz).

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Aceleración con fusiones Vulkan | -30,8 % de tiempo de inferencia |
| Rendimiento en tiempo real (SER7, Vulkan) | 1,91x a 2,73x RT |
| Correlación con la referencia | 1,000000 |
| Arranque en frío / en caliente (v0.7.3) | 1,83x frío / 1,9 a 2,7x caliente en GPU |
| Tamaño Q8_0 recomendado | 35,2 MiB |

No se han publicado resultados de benchmarks de calidad objetiva (PESQ, STOI, MUSHRA ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ocupan entre 35,2 MiB (Q8_0) y 58,8 MiB (F16), por lo que la VRAM adicional corresponde a búferes de audio y al runtime Vulkan.
- GPU recomendadas: cualquier GPU compatible con Vulkan; la model card cita mediciones en un equipo SER7 con gráficos integrados.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas GPU integradas con soporte Vulkan.
- Opciones de despliegue: `llama-voice.cpp` v0.7.3 mediante `llama-voice-cli` (descarga de pack con `--download overtone-pack`); no se mencionan vLLM, llama.cpp estándar, Ollama ni TGI para este modelo.
- Latencia y throughput: 1,91x a 2,73x tiempo real en GPU Vulkan (SER7); 1,83x en arranque en frío y 1,9x a 2,7x en caliente según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Overtone-GGUF (este) | 30.780.998 | no disponible | 1,91x-2,73x RT en Vulkan; corr = 1,000000 | Apache-2.0 (pesos) / MITNC-1.0 (runtime) | Hugging Face, runtime llama-voice.cpp |
| AP-BWE-GGUF | no disponible | no disponible | 12x más rápido, restauración determinista sin siseo | no disponible | Repositorio GGUF de Arifi Labs |
| LavaSR-v2-GGUF | no disponible | no disponible | 311x RT | no disponible | Repositorio GGUF de Arifi Labs |

## Limitaciones y advertencias

- La model card indica que `llama-voice.cpp` será reemplazado por el motor Sada; las cuantizaciones Q8_0 y Q5_0 quedarán deprecadas y el repositorio pasará a ser un archivo histórico.
- El modelo es de audio-to-audio: no procesa texto, no admite tool calling ni razonamiento multi-paso.
- No se han publicado evaluaciones objetivas de calidad de audio (PESQ, STOI, MUSHRA) en la información disponible.
- No se detalla la arquitectura interna ni los datos de entrenamiento, lo que dificulta evaluar sesgos o comportamientos fuera de distribución.
- La licencia de los pesos es Apache-2.0, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, una licencia distinta que conviene revisar antes de uso comercial.
- Se recomienda usar `--overtone-pause-gate` para evitar artefactos en silencios; sin ese flag el comportamiento en pausas no está garantizado.
- El modelo está pensado para reconstruir contenido hasta 24 kHz a partir de audio de menor frecuencia de muestreo; no debe usarse para eliminar ruido determinista, tarea para la que el autor recomienda AP-BWE-GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Overtone-GGUF
- Modelo base: https://huggingface.co/mrfakename/overtone
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
