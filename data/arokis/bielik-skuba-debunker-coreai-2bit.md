# Arokis/bielik-skuba-debunker-coreai-2bit

## Resumen

Arokis/bielik-skuba-debunker-coreai-2bit es una exportación cuantizada a 2 bits del checkpoint fusionado `Arokis/bielik-skuba-debunker`, que a su vez combina el adaptador PEFT Skuba Debunker (revisión `90dd851fa62c7543fae60d86992cb5e6464881d6`) sobre el modelo base `speakleash/Bielik-11B-v3.2-Instruct`. El resultado se ha convertido al formato Apple Core AI (`.aimodel`, biblioteca `coreai`) para ejecutarse en el runtime Core AI de iOS y macOS 27 o superior mediante el bundle `CoreAILM`.

No se trata de un modelo de propósito general ni de un checkpoint utilizable en `transformers`, llama.cpp, MLX, vLLM u Ollama: los ficheros son bytecode de programa Core AI. El autor lo declara explícitamente como artefacto de investigación para experimentos de tamaño y carga, sin paridad numérica verificada frente al checkpoint fusionado en BF16, sin evaluación de calidad en dos fases y sin evidencia de preparación o generación en dispositivo.

Su interés ahora es doble: documenta un flujo completo de fusión de adaptador más exportación con palettización k-means de 2 bits y grupo 64, y sirve como referencia negativa sobre los límites prácticos de comprimir un modelo de 11B parámetros a unos 2,2 bits por parámetro en el ecosistema Apple. El tamaño del repositorio es de 3,0 GB y la ventana de contexto declarada es de 16384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Bielik-11B-v3.2-Instruct; grafo dinámico con programas `main` y `prefill` en Core AI |
| Parametros totales | ~11 000 millones (heredados del checkpoint fusionado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16384 tokens (cache KV de traza: 256) |
| Tipos de cuantizacion | Palettización k-means de 2 bits, por canal agrupado, grupo de tamaño 64; embeddings sin comprimir en FP16; tasa efectiva de ~2,2 bits por parámetro |
| Idiomas soportados | polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (`main.mlirb`, `main.hash`, `metadata.json`) con tokenizador propio (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `added_tokens.json`, `chat_template.jinja`) |

Detalles adicionales del bundle: `metadata_version 0.3`, `kind llm`, `vocab_size=32128`, tokenizador embebido y `eos_token_ids=[32001, 2]`. El fichero `main.mlirb` ocupa 3 024 134 857 bytes, con sha256 `14694335ebde42f9041bd41dcb7fe267130b878b481240842204d2e2748098b9`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Bielik-11B-v3.2-Instruct, un transformer de alrededor de 11 000 millones de parámetros desarrollado por SpeakLeash y ACC Cyfronet AGH, sobre el que se aplicó el adaptador PEFT Skuba Debunker publicado por Arokis. El adaptador se fusionó en el checkpoint base para producir el checkpoint BF16 intermedio `hf-fused-90dd851f`, y de ahí se exportó a Core AI.

La cadena de proceso es: checkpoint base → adaptador Skuba Debunker → fusión BF16 → exportación con el exportador `coreai-models` de Apple → palettización k-means de 2 bits. La exportación se ejecutó con el driver `export_dynamic_skuba_2bit.py` (sha256 `54c47a27552e7b940f274eb4f129b77ad828493ba73b2ed8432267f0eeb106d2`), con estado registrado `STAGED_UNBUNDLED_DESCRIPTOR_VERIFIED` (solo verificación de forma del descriptor). El preset de 2 bits con grupo 64 no existe en la tabla upstream fijada de Apple (`presets.py` solo incluye 4 bits con grupos 8 y 32): se inyectó mediante la ruta `KMeansPalettizerConfig` sin modificar el código fuente de Apple. Se palettizaron 251 de 251 tensores en 16 minutos 55 segundos en una máquina Apple M1 de 8 GB. No hay datos disponibles sobre el número de tokens de entrenamiento del adaptador ni sobre el uso de RLHF o DPO.

El contrato de bundle omite deliberadamente `language.function_map` y el runtime resuelve los dos programas (`main`, `prefill`) por convención; el autor advierte de que el `metadata.json` se escribió a mano y su corrección no está demostrada hasta que un dispositivo lo cargue.

## Capacidades

- Generación de texto en polaco e inglés, orientada temáticamente a *debunking* y verificación de hechos por el adaptador Skuba Debunker fusionado.
- Ventana de contexto de 16384 tokens con decodificación de dos programas (`prefill` y `main`).
- Soporte de plantilla de chat (`chat_template.jinja`) y tokenizador propio embebido en el bundle.
- Formato nativo para el runtime Core AI de Apple en iOS y macOS 27 o superior.
- Ausencia declarada de *function calling* o *tool calling* verificado: el contrato de bundle omite `language.function_map`, por lo que no hay evidencia de soporte de llamadas a herramientas.
- Capacidad de razonamiento multietapa, modo de pensamiento, visión, audio y agentes: no disponible (no documentada en la información).
- Capacidad como modelo de propósito general: limitada; el autor subraya que no es un checkpoint generalista ni está cualificado para fact-checking.

## Casos de uso

- Pruebas de tamaño y carga en Core AI: el artefacto sirve para medir cuánto ocupa un modelo de 11B comprimido a ~2,2 bits por parámetro (3,0 GB de repositorio, 3 024 134 857 bytes de `main.mlirb`) y para validar el proceso de carga del bundle en dispositivos y simuladores Apple.
- Validación de un flujo de exportación personalizado: útil para reproducir la inyección de `KMeansPalettizerConfig` con grupo 64 dentro del exportador `coreai-models` sin tocar las fuentes fijadas de Apple.
- Experimentos de degradación cuantitativa: comparar la salida fluida pero poco fiable de 2 bits frente a exportaciones de 4 bits (grupo 8 o 32) del mismo modelo fusionado para calibrar el punto de corte de calidad.
- Banco de pruebas de contratos de bundle: el `metadata.json` escrito a mano y la resolución por convención de `main` y `prefill` permiten ensayar el manejo de errores del runtime Core AI en iOS y macOS 27 o superior.
- Referencia para investigadores de fact-checking en polaco: pese a no estar cualificado, permite inspeccionar qué hace la fusión del adaptador Skuba Debunker sobre Bielik-11B-v3.2-Instruct antes de entrenar o exportar una versión de mayor precisión.
- Evaluación de reutilización de embeddings sin comprimir: el export deja los embeddings en FP16 (exclusión análoga al preset de iOS de Apple), lo que sirve para estudiar el coste de mantener esa parte sin palettizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no existe paridad numérica frente al checkpoint fusionado en PyTorch, ni evaluación de calidad en dos fases, ni adjudicación humana, ni evidencia de preparación o generación en dispositivo. Tampoco hay datos de latencia o *throughput*.

Lo único medido y documentado es el coste de la palettización: 251 de 251 tensores procesados en 16 minutos 55 segundos en un trabajador Apple M1 de 8 GB.

## Requisitos de hardware

- Almacenamiento: aproximadamente 3,0 GB de repositorio, con `main.mlirb` de 3 024 134 857 bytes.
- Cómputo: FP16 para el grafo; la memoria de trabajo debe acomodar la ventana de contexto de 16384 tokens y una cache KV de traza de 256.
- Plataforma obligatoria: runtime Apple Core AI en iOS o macOS 27 o superior; no hay soporte para GPU NVIDIA ni para entornos Linux.
- GPU recomendadas: no disponible; el artefacto está pensado para Apple Silicon y dispositivos Apple, no para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible como dato verificado; el autor indica que las exportaciones previas de 4 bits del mismo modelo fallaron la preparación completa del activo en los dispositivos y simuladores disponibles para el proyecto.
- Opciones de despliegue: exclusivamente Core AI (`CoreAILM`); no es cargable en vLLM, llama.cpp, Ollama, TGI, MLX ni `transformers`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos / runtime | Calidad documentada | Licencia | Estado |
|---|---|---|---|---|---|---|
| Arokis/bielik-skuba-debunker-coreai-2bit | ~11B | 16384 | Apple Core AI `.aimodel` | Sin paridad numérica ni evaluación en dispositivo | Apache-2.0 | Artefacto de investigación |
| Arokis/bielik-skuba-debunker (adaptador PEFT) | ~11B (base) + adaptador | no disponible en la información | PEFT / `transformers` con el base | no disponible | Apache-2.0 | Modelo base del export |
| speakleash/Bielik-11B-v3.2-Instruct | ~11B | no disponible en la información | safetensors y similares para `transformers` | no disponible | Apache-2.0 | Checkpoint de producción del que deriva |
| Exportaciones a 4 bits del mismo modelo (grupo 8 y 32) | ~11B | no disponible | Apple Core AI | Preparación del activo fallida en dispositivos y simuladores del proyecto | Apache-2.0 | No funcionales según el autor |

## Limitaciones y advertencias

- El artefacto no está cualificado: no hay paridad numérica frente al checkpoint BF16 fusionado, ni evaluación de calidad en dos fases, ni adjudicación humana.
- No hay evidencia de preparación o generación en dispositivo; las exportaciones de 4 bits del mismo modelo fallaron la preparación completa del activo en las máquinas y simuladores probados.
- La palettización de 2 bits aplicada a un modelo de 11B degrada sustancialmente la salida: cabe esperar texto fluido en polaco e inglés pero poco fiable, muy por debajo de la calidad de un export a 4 bits.
- No es un checkpoint de propósito general ni un modelo cualificado de fact-checking, pese a proceder de un adaptador orientado a *debunking*.
- Incompatibilidad total con los ecosistemas convencionales: los ficheros son bytes de programa Core AI y no cargan en `transformers`, llama.cpp, MLX, vLLM ni Ollama.
- El `metadata.json` se escribió a mano y omite `language.function_map`; el autor advierte de que la corrección del contrato no se puede dar por probada hasta que un dispositivo lo cargue. La resolución de los programas `main` y `prefill` depende de una convención no verificada.
- El preset de 2 bits con grupo 64 se inyectó fuera de la tabla de presets fijada de Apple, por lo que el proceso de exportación no es estándar ni está respaldado por upstream.
- Idiomas limitados a polaco e inglés; el rendimiento en cualquier otro idioma está sin documentar.
- Riesgo de alucinación no evaluado formalmente y, dado el nivel de compresión, presumiblemente elevado en tareas de verificación factual.
- Licencia Apache-2.0 heredada de SpeakLeash, ACC Cyfronet AGH y del adaptador de Arokis; no hay cláusulas adicionales documentadas, pero tampoco soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Arokis/bielik-skuba-debunker-coreai-2bit
- Modelo base del export (repositorio referido en el pipeline): https://huggingface.co/Arokis/bielik-skuba-debunker
- Checkpoint Bielik-11B-v3.2-Instruct: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
