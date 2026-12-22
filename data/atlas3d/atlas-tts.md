# Atlas3D/atlas-tts

## Resumen

Atlas TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Atlas3D, publicado bajo licencia Apache-2.0 y orientado a su integración en ComfyUI mediante la clave de carpeta `tts`. Se presenta como un "skeleton" acústico PanPhon-24 de construcción limpia (clean-room), con pesos cuantizados en INT4 en formato `.safetensors` y un tamaño total de apenas unos 430 KB repartidos entre varios ficheros (skeleton acústico de 228.954 bytes, alineador CTC de 194.798 bytes y dos "speaker fleas" de 1.820 bytes cada uno).

El modelo se encuentra en una fase experimental muy temprana (Stage 4, Exp 12 Alpha, con `certifies_zero_unknowns: false`), lo que indica que no está certificado como libre de incógnitas y que su uso en producción no está validado. Incluye un alineador CTC y una configuración de vocoder v7 con preservación armónica y un objetivo de nivel de pico de -3,5 dBTP, además de dos locutores públicos concretos (1272 y 1988 de LibriTTS-R, licencia CC-BY-4.0).

Su relevancia radica en la propuesta de un pipeline TTS completamente Apache-2.0, sin dependencias GPL y sin datos personales identificables (PII), con garantía de "zero-pickle" (todos los binarios usan `.safetensors`, `.kkvz` o `.bullion` con `allow_pickle=False`). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Skeleton acústico PanPhon-24 con alineador CTC y vocoder v7; no se especifica la arquitectura de red subyacente (transformer, SSM, etc.) |
| Parámetros totales | No disponible (tamaño de ficheros: skeleton INT4 de 228.954 bytes, alineador CTC INT4 de 194.798 bytes, dos speaker fleas de 1.820 bytes cada uno) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (ficheros `*_int4.safetensors` y `*_int4pack.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (también `.kkvz` y `.bullion` según la garantía zero-pickle) |

## Arquitectura y entrenamiento

La model card describe un pipeline TTS compuesto por tres piezas: un skeleton acústico PanPhon-24 cuantizado a INT4 de 228.954 bytes, un alineador CTC cuantizado a INT4 de 194.798 bytes (`atlas_cleanroom_tts_v5_ctc_aligner_int4pack.safetensors`), y dos módulos de locutor denominados `VoicingGatedSpeakerFlea` de 1.820 bytes cada uno, asociados a los locutores públicos 1272 y 1988 de LibriTTS-R (licencia CC-BY-4.0). A esto se añade una configuración de vocoder v7 con preservación armónica y un objetivo de -3,5 dBTP, que según el autor mejora en +1,03 dB la relación señal-ruido de claridad de formantes respecto a la versión v5 y sin clipping.

El modelo se describe como "clean-room" y "ground-up", es decir, construido desde cero sin dependencias GPL y sin PII. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detalla la innovación técnica del alineador CTC ni del vocoder más allá de la mejora de SNR de formantes y el control de pico. La fase indicada es Stage 4, Exp 12 Alpha, con `t == 0` y `certifies_zero_unknowns: false`, lo que sugiere un estado experimental no certificado.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con un skeleton acústico PanPhon-24 y vocoder v7.
- Alineación fonética mediante alineador CTC incluido en el repositorio.
- Soporte de dos locutores públicos concretos (1272 y 1988 de LibriTTS-R) mediante módulos `VoicingGatedSpeakerFlea`.
- Integración con ComfyUI mediante la clave de carpeta `tts`.
- Garantía de carga segura de pesos sin pickle (`allow_pickle=False`) en formatos `.safetensors`, `.kkvz` y `.bullion`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni multilingüismo.

## Casos de uso

- Integración en flujos de ComfyUI para generación de voz en proyectos de creación de contenido: el modelo se coloca en la carpeta `tts` y se invoca desde el nodo correspondiente, aprovechando que todos los pesos están en `.safetensors` y no requieren pickle.
- Prototipado de pipelines TTS con licencia Apache-2.0 en entornos corporativos que no pueden asumir dependencias GPL: el conjunto de ficheros (skeleton, alineador CTC, speaker fleas y configuración de vocoder) permite montar un pipeline completo sin componentes GPL.
- Evaluación de alineación fonética con CTC en investigación: el alineador `atlas_cleanroom_tts_v5_ctc_aligner_int4pack.safetensors` puede usarse para estudiar la correspondencia texto-fonema en un esquema PanPhon-24.
- Experimentación con vocoder de preservación armónica: la configuración `vocoder_v7_harmonic_config.json` (383 bytes) y el informe `exp12_s4_mouth_tts_v7_results.json` (2.814 bytes) permiten reproducir la comparativa de +1,03 dB de SNR de formantes frente a v5.
- Generación de voz con locutores fijos en demos y pruebas de concepto: los dos módulos de locutor (1272 y 1988) permiten alternar entre dos voces públicas sin necesidad de clonación.
- Auditoría de seguridad de pesos: la garantía zero-pickle y el sellado SHA-256 del `manifest.json` facilitan verificar la integridad de los binarios antes de cargarlos en producción.
- Base para investigación en TTS de bajo tamaño: con un total de ficheros inferior a 0,5 MB, el modelo es adecuado para experimentos en entornos con recursos muy limitados, siempre que se asuma su estado experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una métrica interna de comparación de vocoder: +1,03 dB de SNR de claridad de formantes respecto a la versión v5, con 0 clipping y un objetivo de -3,5 dBTP. No hay datos de MMLU, HumanEval, GSM8K ni métricas TTS estándar (MOS, WER, CER).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño total de los ficheros de pesos es inferior a 0,5 MB, por lo que la huella de memoria de los pesos es mínima, pero no se documenta la memoria necesaria para el vocoder ni para el resto del pipeline.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por el tamaño de los pesos, aunque no se especifica hardware mínimo ni probado.
- Opciones de despliegue: ComfyUI (carpeta `tts`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS) ni datos de rendimiento que permitan establecer una comparación con alternativas.

## Limitaciones y advertencias

- Estado experimental: Stage 4, Exp 12 Alpha, con `certifies_zero_unknowns: false`; no está certificado como libre de incógnitas y no se recomienda su uso en producción sin validación adicional.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo indicado como 0.0 GB, lo que puede indicar que los ficheros no están realmente alojados o que el repositorio está incompleto.
- Idiomas no especificados: no se indica qué idiomas soporta el modelo, por lo que no puede asumirse cobertura multilingüe.
- Sin benchmarks públicos: no hay métricas estándar de calidad TTS (MOS, WER, CER) que permitan evaluar su rendimiento objetivo.
- Locutores limitados: solo se incluyen dos módulos de locutor (1272 y 1988 de LibriTTS-R), por lo que la variedad de voces es muy reducida.
- Dependencia de datos CC-BY-4.0: los locutores provienen de LibriTTS-R, cuya licencia CC-BY-4.0 exige atribución; debe verificarse el cumplimiento al redistribuir.
- Riesgo de alucinación y artefactos: no se documentan evaluaciones de estabilidad, clipping ni comportamiento en textos largos o fuera de dominio.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo experimental sin certificación de calidad, el riesgo de fallos en producción recae en el integrador.
- Sin información sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/atlas-tts
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
