# Eikovo/Staffgen-L

## Resumen

mintSheets (StaffMint-L) es un modelo de generación de partituras simbólicas en notación ABC, desarrollado por Eikovo como un fine-tuning del modelo NotaGen-X de ElectricAlexis. Su propósito es generar música clásica multi-instrumento en formato ABC, que puede convertirse posteriormente a MusicXML, PDF o MIDI mediante herramientas como MuseScore o abctoolkit.

El modelo parte de la arquitectura NotaGenLMHeadModel (un decoder GPT-2 a nivel de patch y de carácter) y amplía el decoder de patches de 20 a 24 capas y el contexto de 1024 a 2048 tokens, alcanzando 595,8 millones de parámetros únicos. Se ha entrenado sobre 5.830 partituras grabadas de dominio público y licencias abiertas, cubriendo orquestal, cámara, teclado, coral, art song y vocal-orquestal, con compositores ausentes en el modelo base.

Su relevancia radica en que ofrece una alternativa de código abierto (licencia MIT) para la generación simbólica de música clásica con contexto extendido, un nicho poco cubierto por los modelos generativos habituales centrados en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NotaGenLMHeadModel (decoder GPT-2 a nivel de patch + decoder a nivel de carácter) |
| Parametros totales | 595.759.360 (~595,8M únicos; 595.923.200 elementos en el state dict incluyendo lm_head atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens a nivel de patch; 17 tokens a nivel de carácter |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP16) |
| Idiomas soportados | No disponible (el modelo genera notación musical ABC, no texto natural) |
| Licencia | MIT (preservando el aviso MIT de NotaGen) |
| Formato de pesos | PyTorch (.pth, torch.float16, 1.191.971.013 bytes / 1.136,75 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de dos niveles: un decoder de patches de 24 capas con `wpe = (2048, 1280)`, tamaño oculto 1280 y 20 cabezas de atención (477.506.560 parámetros), y un decoder de caracteres de 6 capas con `wpe = (17, 1280)` y vocabulario de 128 (118.416.640 elementos, con `lm_head` y `wte` atados). El prompt sigue el formato `%<Period>\n%<Composer>\n%<Instrumentation>\n`.

El entrenamiento parte de NotaGen-X (20 capas @ 1024 de contexto) y se amplía mediante inserción con inicialización identidad estilo LLaMA-Pro hasta 24 capas @ 2048 de contexto, seguido de fine-tuning completo con learning rate base de 5e-6. El dataset se divide en 5.478 muestras de entrenamiento y 352 de evaluación (5.830 partituras únicas deduplicadas, agrupadas por título normalizado para evitar fuga). Se aplicó aumentación de ±2 semitonos solo en Keyboard y Choral. La optimización constó de 6 épocas, 2.058 pasos, batch efectivo de 16, gradient checkpointing activado, sin skips por OOM ni NaN. Las métricas finales fueron train loss 0,2512, eval loss 0,2544 y eval perplexity 1,29.

## Capacidades

- Generación de partituras simbólicas en notación ABC a partir de un prompt de periodo, compositor e instrumentación.
- Generación multi-instrumento con cobertura de orquestal, cámara, teclado, coral, art song y vocal-orquestal.
- Contexto extendido de 2048 tokens a nivel de patch (el doble que el modelo base), permitiendo piezas más largas.
- Conversión posterior a MusicXML, PDF y MIDI mediante MuseScore o abctoolkit.
- Soporte de compositores no presentes en NotaGen-X, incluyendo parientes como C.P.E. Bach, J.C. Bach, A. Scarlatti y F. Berwald.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en texto natural.

## Casos de uso

- Generación de partituras para proyectos educativos: el modelo puede producir piezas en notación ABC a partir de un compositor y una instrumentación, útiles para material didáctico de conservatorios y escuelas de música.
- Composición asistida para músicos: un compositor puede usar el modelo para generar borradores de piezas orquestales o de cámara que luego edita en MuseScore tras convertir el ABC a MusicXML.
- Producción de MIDI para maquetas: al convertir la salida ABC a MIDI, el modelo sirve para generar maquetas rápidas de arreglos corales o de cuerda antes de la orquestación final.
- Investigación en generación musical simbólica: el checkpoint y su configuración permiten reproducir y extender experimentos sobre modelos GPT-2 aplicados a notación musical con contexto extendido.
- Generación de repertorio coral de dominio público: gracias a su entrenamiento sobre CPDL y OpenScore, puede generar piezas corales con estética de música clásica libre de restricciones de derechos.
- Creación de datasets sintéticos para entrenamiento: las partituras ABC generadas pueden servir como datos aumentados para otros modelos de música simbólica.
- Prototipado de aplicaciones de notación musical: integrable en pipelines que requieran generar notación ABC programáticamente sin depender de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Tarea | Métrica | Valor | Verificado |
|---|---|---|---|---|
| mintSheets (StaffMint-L · 24L @ 2048 ctx) | Generación de partituras simbólicas (notación ABC) | Eval Cross-Entropy Loss | 0,2544 | No |
| mintSheets (StaffMint-L · 24L @ 2048 ctx) | Generación de partituras simbólicas (notación ABC) | Eval Perplexity | 1,2897 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en FP16 (595,8M parámetros × 2 bytes) más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits podría reducirse a ~1,2 GB o ~0,6 GB respectivamente, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más de VRAM.
- Opciones de despliegue: carga directa con PyTorch y transformers (GPT2Config + NotaGenLMHeadModel); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mintSheets (StaffMint-L) | 595,8M | 2048 (patch) | MIT | Hugging Face (Eikovo/Staffgen-L) |
| NotaGen-X (ElectricAlexis/NotaGen) | 515,7M | 1024 (patch) | MIT | Hugging Face |
| Otros modelos de música simbólica | No disponible | No disponible | No disponible | No disponible |

mintSheets amplía NotaGen-X en +80M de parámetros y duplica el contexto, con fine-tuning sobre compositores adicionales. No se dispone de datos de benchmarks comparativos con otros modelos de música simbólica en la información proporcionada.

## Limitaciones y advertencias

- El modelo genera notación ABC, no audio ni texto natural; su evaluación se limita a loss y perplexity sobre el conjunto de evaluación propio, sin métricas musicales objetivas publicadas.
- Riesgo de alucinación musical: puede producir notación ABC sintácticamente válida pero musicalmente incoherente o con rangos instrumentales inadecuados.
- La aumentación de ±2 semitonos solo se aplicó a Keyboard y Choral; en ensembles y obras vocal-orquestales no se transpone, lo que puede limitar la variedad tonal en esos géneros.
- Restricciones de licencia: aunque el modelo es MIT, parte de los datos de entrenamiento provienen de NIFC con licencia CC-BY-4.0, lo que puede requerir atribución en usos derivados; se recomienda verificar el cumplimiento legal para uso comercial.
- La deduplicación por título normalizado mitiga pero no garantiza la ausencia total de fuga entre train y eval.
- No se documentan idiomas soportados ni capacidades multilingües; el modelo no está orientado a texto natural.
- El checkpoint se publica solo en FP16; no hay versiones cuantizadas oficiales.
- La model card está truncada en la sección de limitaciones, por lo que puede haber caveats adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Eikovo/Staffgen-L
- Modelo base NotaGen-X: https://huggingface.co/ElectricAlexis/NotaGen
- Dataset cstr/cometbeat-assets: https://huggingface.co/cstr/cometbeat-assets
- OpenScore/Lieder: https://github.com/OpenScore/Lieder
- OpenScore/StringQuartets: https://github.com/OpenScore/StringQuartets
- josquin-research-project/jrp-scores: https://github.com/josquin-research-project/jrp-scores
