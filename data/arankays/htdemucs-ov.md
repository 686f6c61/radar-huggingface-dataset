# arankays/htdemucs-ov

## Resumen

HTDemucs OpenVINO IR es una exportación a formato OpenVINO Intermediate Representation (IR) del modelo HTDemucs de Facebook Research (demucs 4.1.0), un sistema de separación de fuentes musicales que divide una mezcla estéreo en pistas individuales (batería, bajo, otros, voces, y opcionalmente guitarra y piano). El repositorio, publicado por el usuario arankays, no contiene los pesos originales de PyTorch sino únicamente el grafo de red intermedio entre el espectrograma y el enmascaramiento, ya que OpenVINO no admite los tensores STFT complejos que utiliza HTDemucs.

La exportación es relevante porque permite ejecutar HTDemucs en hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO, con formas estáticas y lote 1, procesando segmentos de 7,8 segundos (343.980 muestras a 44,1 kHz) por llamada. El repositorio incluye dos variantes: `htdemucs` (4 stems) y `htdemucs_6s` (6 stems), además de una versión dividida en encoder, cross-transformer y decoder para aprovechar la NPU en el encoder y decoder mientras el transformer se ejecuta en GPU o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (híbrido tiempo-frecuencia con cross-transformer), exportado como OpenVINO IR |
| Parametros totales | No disponible (tamaño de pesos: ~84 MB para `htdemucs_core.bin`, ~55 MB para `htdemucs_6s_core.bin`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; segmento fijo de 7,8 s (343.980 muestras a 44,1 kHz) por llamada |
| Tipos de cuantizacion | fp32 (único formato incluido en el repositorio) |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | MIT (heredada del proyecto demucs upstream) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) |

## Arquitectura y entrenamiento

HTDemucs es un modelo híbrido que combina una rama espectral (operando sobre STFT compleja) y una rama temporal, unidas mediante un cross-transformer que intercambia información entre ambas representaciones. La exportación a OpenVINO IR cubre únicamente la red entre el espectrograma y la máscara: la entrada es `mix` `[1,2,343980]` (segmento estéreo normalizado) y `mag` `[1,4,2048,336]` (magnitud de la STFT con componentes complejas como canales), y las salidas son la rama espectral `[1,S,4,2048,336]` y la rama temporal `[1,S,2,343980]`, donde S es 4 (drums, bass, other, vocals) o 6 (añade guitarra y piano).

El preprocesado y postprocesado (STFT, máscara, ISTFT y suma de ramas) deben realizarse fuera del grafo, siguiendo la implementación de `htdemucs.py` de demucs. Para audio más largo que un segmento, se utiliza `demucs.apply.apply_model` con solapamiento de 0,25. La exportación coincide con PyTorch con un error relativo ≤ 5e-5 en CPU y GPU. Se incluye además una versión `split/` (solo 4 stems) que divide el modelo en encoder, cross-transformer y decoder con formas estáticas, pensada para ejecutar encoder y decoder en NPU y el transformer en GPU. No se proporcionan datos sobre el entrenamiento original (tokens, composición del dataset, RLHF); esa información pertenece al proyecto demucs upstream.

## Capacidades

- Separación de fuentes musicales en 4 stems (batería, bajo, otros, voces) o 6 stems (añadiendo guitarra y piano).
- Procesamiento de audio estéreo a 44,1 kHz en segmentos de 7,8 segundos por llamada.
- Procesamiento de canciones completas mediante segmentación con solapamiento (0,25) usando `demucs.apply.apply_model`.
- Ejecución en CPU, GPU integrada Intel y NPU (esta última solo para la variante `split/` de 4 stems, con encoder y decoder en NPU y transformer en GPU o CPU).
- Compatibilidad con OpenVINO Runtime (versión 2026.5.0 probada) y precisión fp32; en GPU se recomienda `INFERENCE_PRECISION_HINT=f32`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Separación de pistas para producción musical: el modelo permite extraer voces, batería, bajo y otros instrumentos de una mezcla estéreo para remezclas, karaoke o edición multipista, procesando cada segmento de 7,8 s con solapamiento para evitar artefactos en los cortes.
- Karaoke automático: la variante de 4 stems aísla la pista de voces, que puede eliminarse o atenuarse para generar versiones instrumentales de canciones completas en un portátil con GPU integrada Intel.
- Transcripción y análisis musical: al separar stems se facilita el análisis posterior de cada instrumento (detección de tempo, transcripción de bajo o batería) sin interferencias de otras fuentes.
- Aplicaciones de accesibilidad auditiva: aislar voces del resto de la mezcla permite mejorar la inteligibilidad en reproducción para usuarios con dificultades auditivas.
- Procesado en el borde (edge): al ejecutarse en NPU y GPU integrada con OpenVINO, el modelo es adecuado para aplicaciones de escritorio o dispositivos Intel sin GPU dedicada, con tiempos de ~58-60 s para una canción de 3 min 36 s en un portátil Intel Wildcat Lake.
- Investigación en separación de fuentes: la exportación sirve como referencia para integrar HTDemucs en pipelines OpenVINO y comparar el rendimiento entre CPU, GPU y NPU en hardware Intel.
- Extracción de guitarra y piano: la variante `htdemucs_6s` añade estos dos stems, útil para prácticas de instrumento o análisis de arreglos.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card (medidos el 2026-12-07 en un portátil Intel Wildcat Lake con OpenVINO 2026.5.0) son los siguientes:

| Escenario | NPU encoder/decoder + GPU transformer | Todo GPU (grafo completo, f32) |
|---|---|---|
| Un segmento, solo red, mediana de 10 | 754 ms | 1.096 ms |
| 30 segmentos seguidos, con STFT en NumPy | 34,7 s | 43,9 s |
| Canción de 3 min 36 s, con batería | 60 s | 58 s |

Los stems obtenidos por ambas configuraciones difieren entre 51 y 59 dB. En una canción completa el rendimiento es similar, por lo que la división en NPU principalmente descarga trabajo de la GPU. No se midió el consumo energético. Una ejecución anterior (2026-12-06) mostraba 1,22 s por segmento con la división frente a 0,99 s todo en GPU, sin que se determinara la causa del cambio. La coincidencia con PyTorch es ≤ 5e-5 de error relativo en CPU/GPU (y 3e-6 encadenando las piezas `split/` en CPU). No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos en fp32 ocupan ~84 MB (`htdemucs_core.bin`) y ~55 MB (`htdemucs_6s_core.bin`), por lo que la huella de memoria es reducida y cabe en cualquier GPU integrada o dedicada moderna.
- GPU recomendadas: GPU integrada Intel (probado en Intel Wildcat Lake); cualquier GPU compatible con OpenVINO. No se especifican modelos dedicados como A100, H100 o RTX 4090, pero por tamaño de pesos no son necesarios.
- Cabe en consumer GPU: sí, incluso en GPU integradas; también en CPU.
- Opciones de despliegue: OpenVINO Runtime (única librería soportada, `library_name: openvino`); no se incluyen pesos GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo de audio).
- Latencia y throughput: 754 ms por segmento (mediana de 10) con encoder/decoder en NPU y transformer en GPU; 1.096 ms por segmento con todo en GPU; 34,7 s para 30 segmentos encadenados con STFT en NumPy (configuración NPU+GPU); ~58-60 s para una canción de 3 min 36 s.
- Nota sobre NPU: el grafo completo no compila en NPU (más de 45 min sin terminar); el cross-transformer tampoco compila en NPU (más de 25 min, por ~115 MB de scores de atención en fp16 por capa y 22 operaciones con formas dinámicas del positional embedding). Solo la variante `split/` compila encoder y decoder en NPU (~10 s cada uno).

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto / segmento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTDemucs OpenVINO IR (este repo) | ~84 MB (4 stems), ~55 MB (6 stems) en fp32 | 7,8 s por llamada | Coincide con PyTorch ≤ 5e-5; 754 ms/segmento en NPU+GPU | MIT | Hugging Face, formato OpenVINO IR |
| HTDemucs original (demucs 4.1.0) | No disponible en la información | 7,8 s por llamada | Referencia (PyTorch) | MIT | GitHub facebookresearch/demucs |
| Otros modelos de separación (Spleeter, Open-Unmix) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas como Spleeter o Open-Unmix no puede completarse con los datos proporcionados; únicamente se dispone de la referencia al proyecto demucs upstream.

## Limitaciones y advertencias

- El repositorio contiene solo el grafo de red intermedio: no incluye el preprocesado STFT ni el postprocesado (máscara, ISTFT, suma de ramas), que deben implementarse siguiendo `htdemucs.py` de demucs.
- Formas estáticas y lote 1: cada llamada procesa exactamente un segmento de 7,8 s (343.980 muestras); audio más largo requiere segmentación con solapamiento 0,25 mediante `demucs.apply.apply_model`.
- Solo fp32: no se ofrecen versiones cuantizadas (int8, fp16) en el repositorio.
- El grafo completo no compila en NPU; la variante `split/` solo existe para 4 stems (no hay versión NPU para `htdemucs_6s`).
- El cross-transformer de la variante `split/` no compila en NPU y debe ejecutarse en GPU (con `INFERENCE_PRECISION_HINT=f32`) o CPU.
- En GPU es necesario forzar fp32 con `INFERENCE_PRECISION_HINT=f32` para mantener la precisión.
- No se han publicado métricas de calidad de separación (SDR/SIR/SAR) ni mediciones de consumo energético.
- La licencia MIT se hereda del proyecto demucs upstream; el uso comercial está permitido según MIT, pero conviene revisar el `LICENSE` incluido.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/arankays/htdemucs-ov
- Repositorio upstream de Demucs: https://github.com/facebookresearch/demucs
- Documentación de OpenVINO: no disponible en la información proporcionada
