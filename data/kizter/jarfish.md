# Kizter/Jarfish

## Resumen

Jarfish es un modelo de conversión de voz (voice conversion) en tiempo real basado en RVC v2 a 40 kHz, desarrollado por el usuario Kizter. No es un modelo de lenguaje: es un checkpoint de red neuronal para transformar audio de entrada (voz de una persona) en el timbre de otra voz concreta, en este caso la del creador de contenido @JARFISH. Se distribuye como dos ficheros (`myvoice.pth` de 55,2 MB e índice FAISS `myvoice.index` de 200,5 MB) que deben colocarse en la misma carpeta con el mismo nombre base.

El modelo resuelve el problema de clonación y transformación de timbre vocal con baja latencia, pensado para su uso en herramientas como VCClient (w-okada/voice-changer) o el plugin VST de RVC Realtime. Su relevancia es acotada: se trata de un fine-tune personal de un modelo base público (`lj1995/VoiceConversionWebUI`), con licencia restringida por permiso del propietario de la voz y sin benchmarks publicados. El entrenamiento se realizó sobre 351 clips (35 minutos de audio a 40 kHz mono) durante 300 épocas, con verificación manual del autor en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (40 kHz, f0=1 con extractor RMVPE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en `.pth` (torch) y admite exportación a ONNX |
| Idiomas soportados | indonesio (etiqueta del repo); el modelo opera sobre audio, no sobre texto |
| Licencia | rvc-voice-owner-permission (licencia `other` con permiso del propietario de la voz) |
| Formato de pesos | `.pth` (checkpoint torch, 463 entradas zip) + `.index` (FAISS IVF1627, dim 768) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2 (Retrieval-based Voice Conversion), que combina un codificador de contenido basado en HuBERT de 768 dimensiones con un decoder de voz y un índice FAISS de recuperación de características para preservar el timbre objetivo. En concreto, Jarfish usa la variante `40k` con `f0=1`, es decir, con estimación de tono fundamental mediante RMVPE. Los pesos preentrenados de partida son `f0G40k.pth` (generador) y `f0D40k.pth` (discriminador) del repositorio `lj1995/VoiceConversionWebUI`.

El dataset de fine-tuning consta de 351 clips de 3 a 10 segundos, 35,0 minutos en total, a 40 kHz mono 16 bits, extraídos de audio público del creador @JARFISH. El entrenamiento se ejecutó durante 300 épocas con batch 8 (12.300 pasos, aproximadamente 31 minutos) en una RTX Pro 6000 Blackwell. El índice FAISS IVF1627 tiene `nprobe=1` y dimensión 768. El propio autor señala que la calidad auditiva es aceptable pero el timbre resulta algo robótico, y atribuye el problema a la limpieza de las muestras vocales más que al número de épocas.

## Capacidades

- Conversión de voz de audio a audio en tiempo real con timbre objetivo (voz de @JARFISH).
- Control de tono (pitch) y de intensidad del índice de recuperación (index rate) para ajustar fidelidad y naturalidad.
- Procesamiento por fragmentos (chunk) configurable, con valores recomendados de 112 a 192 ms para GPUs de 4 GB.
- Extracción de f0 mediante RMVPE, con opción de otros métodos en las herramientas cliente.
- Exportación a ONNX desde VCClient para despliegue en entornos sin PyTorch.
- Compatible con el plugin VST2/VST3 de RVC Realtime en Windows, que carga `.pth` + `.index` directamente.
- No soporta texto, tool calling, agentes, visión ni razonamiento multi-paso: es exclusivamente un modelo de audio.

## Casos de uso

- Voice changer en directo para streaming: el modelo se carga en VCClient en modo RVC v2 con chunks de 112-192 ms y transforma la voz del streamer en tiempo real con latencia baja sobre una GTX 1650 de 4 GB.
- Producción de contenido de entretenimiento: conversión de locuciones grabadas para vídeos o podcasts, usando el index rate en 0,5-0,75 para equilibrar similitud de timbre y naturalidad.
- Plugin VST en DAW: integración en una cadena de audio de un DAW Windows mediante RVC Realtime VST para aplicar la voz durante la mezcla o la grabación.
- Experimentación académica con RVC v2: el checkpoint y el índice FAISS sirven como caso de estudio reproducible de fine-tuning sobre un dataset pequeño (35 minutos) con pesos preentrenados públicos.
- Pruebas de despliegue en hardware modesto: el autor documenta inferencia en una GTX 1650 de 4 GB, lo que lo convierte en una referencia práctica para validar configuraciones de chunk y extracción de f0 en GPUs de gama baja.
- Exportación a ONNX para entornos sin PyTorch: mediante la función `export to onnx` de VCClient se puede llevar el modelo a un runtime ONNX en aplicaciones de escritorio o servidor ligero.
- Evaluación de límites de calidad en clonación de voz: el propio autor documenta el timbre robótico resultante, útil como referencia de las limitaciones de datasets pequeños y poco limpios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una valoración cualitativa del autor ("calidad auditiva bastante satisfactoria, aunque el timbre sigue siendo algo robótico") y datos de entrenamiento (300 épocas, 12.300 pasos, 35 minutos de audio). No hay métricas objetivas como MOS, WER del contenido convertido ni comparativas numéricas con otros modelos RVC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor documenta funcionamiento en una GTX 1650 de 4 GB con chunks de 112-192 ms y `extra` en 8192.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para tiempo real; el entrenamiento se realizó en una RTX Pro 6000 Blackwell.
- Cabe en GPU de consumo: sí, según el autor, en una GTX 1650 de 4 GB.
- Opciones de despliegue: w-okada/voice-changer (VCClient) en modo RVC v2, exportación a ONNX desde VCClient, y RVC Realtime VST (VST2/VST3 en Windows).
- Latencia y throughput estimados: no disponibles como cifras medidas; la configuración de chunk (112-192 ms) condiciona la latencia percibida.
- Almacenamiento: los pesos ocupan 55,2 MB (`.pth`) más 200,5 MB (`.index`), con un repo total de 0,3 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jarfish (Kizter) | RVC v2 40k, fine-tune | `.pth` 55,2 MB + `.index` 200,5 MB | no aplica (audio) | sin benchmarks; timbre algo robótico según autor | rvc-voice-owner-permission | Hugging Face, 0 descargas, 0 likes |
| Modelos RVC v2 genéricos (p. ej. checkpoints de la comunidad RVC-Project) | RVC v2 | variable, típicamente 50-200 MB | no aplica | sin benchmarks comparables publicados | variable según autor | Repositorios comunitarios y Hugging Face |
| Modelos de conversión de voz tipo So-VITS-SVC | SVC | variable | no aplica | sin benchmarks comparables publicados | variable | Repositorios comunitarios |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento con alternativas; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia `rvc-voice-owner-permission` restringe el uso: el permiso del propietario de la voz cubre solo este modelo, no la clonación de otras voces, y prohíbe presentar el audio convertido como si procediera directamente del creador original. Debe indicarse que el resultado es un voice changer.
- Los componentes de terceros (RVC, VCClient, pesos preentrenados de `lj1995/VoiceConversionWebUI`) mantienen sus propias licencias, que deben respetarse por separado.
- Calidad auditiva limitada: el autor reconoce un timbre "algo robótico", atribuido a la limpieza de las muestras vocales del dataset.
- Dataset pequeño (351 clips, 35 minutos) y entrenamiento corto (300 épocas, 31 minutos), lo que limita la generalización a condiciones acústicas distintas de las del material original.
- Uso previsto experimental o de entretenimiento; no debe emplearse para suplantar identidad, emitir declaraciones en nombre del creador o engañar a oyentes.
- Riesgo de uso indebido para deepfakes de voz: la propia licencia intenta mitigarlo exigiendo transparencia sobre el origen convertido del audio.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código, tool calling ni capacidades multilingües en el sentido habitual.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kizter/Jarfish
- Repositorio del autor (pipeline, notas de entrenamiento y guía de uso): https://github.com/Kizter/RVC_JARFISHH
- Sección de permiso y uso: https://github.com/Kizter/RVC_JARFISHH#izin-dan-penggunaan
- Guía de mejora de calidad ("kalau suara masih robot"): https://github.com/Kizter/RVC_JARFISHH/blob/main/docs/references.md#kalau-suara-mas-robot
- Modelo base: https://huggingface.co/lj1995/VoiceConversionWebUI
- Proyecto RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Plugin RVC Realtime VST: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/tree/main/RVCRealtimeVST
- VCClient (w-okada/voice-changer): https://github.com/w-okada/voice-changer
- Canal del creador de la voz: https://www.youtube.com/@JARFISH
