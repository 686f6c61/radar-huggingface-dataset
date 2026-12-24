# e-kitabu/SignoSpell-ASL

## Resumen

SignoSpell-ASL es un modelo de reconocimiento de deletreo dactilológico (fingerspelling) en lengua de signos americana (ASL) que transcribe palabras y frases deletreadas letra a letra por una persona. Lo desarrolla Hassan Mansour (@suzuya1331), vinculado a eKitabu y a Open Development & Education, y se publica en el Hub bajo el identificador e-kitabu/SignoSpell-ASL con licencia propuesta CC BY-NC-SA 4.0.

El modelo consume puntos de referencia de manos (hand landmarks) extraídos con MediaPipe (formato OpenFS) y devuelve texto sobre un alfabeto de 59 caracteres que incluye letras minúsculas, dígitos, puntuación y espacios. Se trata de un encoder Conformer de seis bloques con cabeza CTC y 7.570.812 parámetros, por lo que su huella de inferencia es muy reducida en comparación con enfoques basados en ByT5 o en vídeo completo.

Su relevancia inmediata radica en las cifras reportadas: 81,85 % de precisión por letra en ChicagoFSWild, 76,11 % en ChicagoFSWild+ y 3,842 % de tasa de error por carácter en FSboard, con 65,58 % de coincidencias exactas de frase y decodificación voraz sin modelo de lenguaje externo. Es un checkpoint de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 6 bloques de encoder con cabeza CTC |
| Parametros totales | 7.570.812 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite operativo: clips de como máximo 2.048 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ase (lengua de signos americana), deletreo dactilológico |
| Licencia | propuesta CC BY-NC-SA 4.0; el autor indica que esta propuesta no concede licencia pública |
| Formato de pesos | safetensors (repo con pesos en formato Hugging Face, librería mediapipe) |
| Tamano del repo | 0.0 GB (según metadatos del Hub) |
| Pipeline del Hub | no disponible |
| Entradas admitidas | vídeo (mp4) o archivos .npz con hand landmarks de OpenFS |
| Alfabeto de salida | 59 caracteres: minúsculas, dígitos, puntuación y espacios |
| Decodificación por defecto | voraz, sin modelo de lenguaje ni diccionario externo |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer de seis bloques acoplado a una cabeza CTC que emite secuencias de 59 clases. La entrada no es la imagen en bruto sino los puntos de referencia de manos extraídos con MediaPipe mediante el pipeline OpenFS: la extracción de landmarks se ejecuta en paralelo con el parámetro `--workers` y admite tanto vídeo como archivos `.npz` precalculados. Para clips de Chicago con varios signantes, el autor desactiva las señales de movimiento que asumen un origen de imagen compartido, un detalle relevante para la reproducibilidad de las métricas.

El entrenamiento se realizó en dos fases: 80.000 actualizaciones sobre FSboard y, a continuación, 12.000 actualizaciones sobre una mezcla con un 60 % de FSboard, un 10 % de ChicagoFSWild y un 30 % de ChicagoFSWild+. No se documentan en la información disponible detalles sobre el uso de RLHF, DPO, aumentación de datos ni sobre el número total de tokens o clips procesados. El autor declara que congeló el modelo y el decodificador antes de la segunda evaluación sobre FSboard, lo que refuerza la validez de esas cifras.

## Capacidades

- Transcripción de deletreo dactilológico en ASL: convierte secuencias de hand landmarks en texto de 59 caracteres (minúsculas, dígitos, puntuación y espacios).
- Procesamiento por lotes: el script `inference.py` acepta un clip individual o un directorio de vídeos con `--workers` y `--batch-size`, con salida en JSONL.
- Entrada flexible: vídeo en bruto o archivos `.npz` con landmarks de OpenFS ya extraídos, útil para pipelines desacoplados de la extracción.
- Clips de hasta 2.048 fotogramas, adecuados para palabras y frases deletreadas de duración media.
- Evaluación con múltiples signantes: el modelo reporta métricas en conjuntos con varios firmantes y desactiva señales de movimiento dependientes del origen de imagen.
- No soporta traducción de frases signadas: el propio autor advierte de que el modelo lee exclusivamente deletreo dactilológico.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Subtitulado accesible en tiempo casi real: integrado en una aplicación de videollamada, el modelo transcribe nombres propios y términos deletreados que el reconocimiento de ASL de vocabulario cerrado no cubre, usando clips por debajo de 2.048 fotogramas.
- Atención al cliente con intérpretes: cuando un usuario deletrea un número de pedido o una dirección, el modelo puede convertir esa secuencia en texto para alimentar el sistema de ticketing, al ser un componente de 7,57 M de parámetros fácil de co-locar junto al resto del stack.
- Investigación en reconocimiento de lengua de signos: el checkpoint sirve como línea base reproducible para ChicagoFSWild, ChicagoFSWild+ y FSboard con decodificación voraz, y el autor publica el recuento de parámetros y las métricas de los modelos comparados.
- Pipeline de datos offline sobre corpus de vídeo: con `--workers 4 --batch-size 2 videos/ > predictions.jsonl`, el modelo puede procesar lotes de clips para etiquetado asistido o auditoría de corpus existentes.
- Educación y alfabetización: aplicaciones de práctica de deletreo dactilológico que evalúan al estudiante comparando su vídeo contra la transcripción de referencia, aprovechando la baja latencia esperable de un encoder de 7,57 M de parámetros.
- Sistemas de entrada sin teclado para entorno sanitario o industrial: transcripción de contraseñas, códigos y nombres deletreados con guantes o en contextos ruidosos, donde la entrada de landmarks es más robusta que el vídeo completo.
- Evaluación comparativa de extracción de landmarks: el modelo permite medir el impacto del front-end (MediaPipe/OpenFS) aislando el reconocedor, algo útil al migrar a otro extractor de puntos de referencia.

## Benchmarks y rendimiento

| Conjunto de prueba | Métrica | SignoSpell-ASL | OpenFS (datos sintéticos) | HandReader (vídeo y keypoints) | Papadimitriou et al. |
|---|---|---:|---:|---:|---:|
| ChicagoFSWild | Precisión por letra | 81,85 % | 77,7 % | 72,9 % | 67,10 % |
| ChicagoFSWild+ | Precisión por letra | 76,11 % | 74,6 % | 75,6 % | 75,38 % |
| Parámetros | — | 7,57 M | 8,81 M (solo reconocedor) | 61,42 M / 58,24 M | 65 M |

| Conjunto de prueba | Métrica | SignoSpell-ASL | Apple Conformer | eKitabu Conformer previo | Apple TCN + LM | Apple TCN voraz | ByT5 (Tanzer) | ByT5 (Georg et al.) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FSboard | CER | 3,842 % | 4,9 % | 5,67 % | 6,75 % | 7,34 % | 8,9 % | 11,1 % |
| FSboard | Frases exactas | 65,58 % | no disponible | 54,2 % | no disponible | no disponible | 59,3 % | 52,9 % |
| Parámetros | — | 7,57 M | no disponible | 6,09 M | ≈2 M + LLM | ≈2 M | 300 M | 300 M |

Notas de comparabilidad aportadas por el autor:

- Los resultados de Apple (Lea et al.) usan una partición 70/15/15 estratificada por signante, por lo que no son directamente comparables con los resultados oficiales de FSboard.
- En ChicagoFSWild, la diferencia frente a OpenFS es de 4,15 puntos porcentuales, con intervalo de confianza al 95 % de 79,31 % a 84,36 % (remuestreo por signantes).
- En ChicagoFSWild+, la diferencia frente a HandReader es de 0,51 puntos; el intervalo (72,40 %–79,80 %) incluye la puntuación de HandReader. Excluyendo 57 clips con el mismo signante que el entrenamiento, la precisión sobre los 1.658 clips restantes es del 76,44 %.
- En FSboard, el modelo acierta 8.211 de 12.521 frases, 6,18 puntos porcentuales por encima de OpenFS. El archivo de OpenFS carecía de 8 de los 12.529 clips de prueba.
- El CER agrupado (pooled) con decodificación voraz es de 3,975 % si se promedia por clip (5,87 % para el modelo eKitabu anterior). OpenFS reporta 93,7 % de precisión por letra bajo su propia alineación.

| Conjunto de prueba | Clips | Caracteres de referencia | Errores |
|---|---:|---:|---:|
| ChicagoFSWild | 868 | 4.419 | 802 |
| ChicagoFSWild+ | 1.715 | 8.892 | 2.124 |
| FSboard | 12.521 | 221.100 | 8.494 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha del modelo. Con 7,57 M de parámetros, las cuentas genéricas sitúan los pesos en torno a 30 MB en FP32 y unos 15 MB en FP16, a lo que hay que sumar las activaciones del Conformer; no obstante, el autor no publica mediciones.
- GPU recomendadas: no disponible. Al no documentarse requisitos, cualquier GPU NVIDIA con soporte CUDA es un punto de partida razonable, pero no hay datos verificados.
- GPU de consumo: no disponible como afirmación del autor; por volumen de parámetros es esperable que quepa en cualquier GPU de consumo moderna, sin cifras confirmadas.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` para Python 3.11, con extracción de landmarks MediaPipe y ejecución por lotes (`--workers`, `--batch-size`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; se infiere que no aplican, al ser un modelo de reconocimiento y no de generación de texto.
- Latencia y throughput estimados: no disponibles. El factor de coste dominante documentado es la extracción de landmarks, que puede paralelizarse con `--workers`.
- Memoria de vídeo: límite operativo de 2.048 fotogramas por clip; el modelo también acepta `.npz` con landmarks ya extraídos, lo que elimina el coste de MediaPipe en inferencia repetida.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| SignoSpell-ASL | Deletreo dactilológico ASL desde landmarks | 7,57 M | Clips de hasta 2.048 fotogramas o .npz de landmarks | CC BY-NC-SA 4.0 propuesta (sin licencia pública concedida) | Hugging Face: e-kitabu/SignoSpell-ASL |
| OpenFS (datos sintéticos) | Ídem | 8,81 M (solo reconocedor) | Landmarks OpenFS | no disponible | Referenciado en arXiv:2602.22949 |
| HandReader | Ídem, vídeo y keypoints | 61,42 M / 58,24 M | Vídeo y keypoints | no disponible | Publicación ACL (WSLP 2026) |
| Apple Conformer / TCN | Ídem | Conformer sin dato; TCN ≈2 M (+ LLM en una variante) | Vídeo | no disponible | arXiv:2604.07606 |
| ByT5 baseline (FSboard) | Ídem, texto | 300 M | Vídeo codificado | no disponible | arXiv:2407.15806 |
| eKitabu Kenyan Sign Language Conformer | Deletreo dactilológico en lengua de signos keniana | 6,09 M | Landmarks | no disponible | Hugging Face: e-kitabu/kenyan-sign-language-fingerspelling |

En términos de precisión por letra, SignoSpell-ASL encabeza ChicagoFSWild y ChicagoFSWild+ en la tabla del autor; en FSboard obtiene el CER más bajo (3,842 %) frente al Conformer de Apple (4,9 %) y al ByT5 de 300 M (8,9 %–11,1 %). La ventaja de tamaño es de uno a dos órdenes de magnitud frente a las alternativas basadas en ByT5. La salvedad principal es que los resultados de Apple no son directamente comparables por su partición estratificada por signante.

## Limitaciones y advertencias

- Alcance restringido: el modelo solo lee deletreo dactilológico y no puede traducir frases signadas completas, tal como advierte el autor.
- Licencia: la CC BY-NC-SA 4.0 es solo una propuesta y el autor indica explícitamente que no concede licencia pública; el uso comercial queda sin autorización clara. Además, la cláusula NC afectaría a usos comerciales incluso si se concediera.
- Procedencia de datos: FSboard se publicó bajo CC BY 4.0 (Google/Kaggle), pero las condiciones de los conjuntos Chicago no quedan resueltas por completo en la información disponible; la model card queda truncada en la sección de entrenamiento y licencia.
- Fuga potencial de signantes: 57 clips de ChicagoFSWild+ comparten signante con el entrenamiento; excluidos, la precisión baja de 76,11 % a 76,44 % en el resto, sin que se publique el impacto exacto de esos 57 clips.
- Alineación de métricas: la precisión por letra depende de la alineación de OpenFS; bajo la alineación propia de OpenFS, ese modelo declara 93,7 %, cifra no comparable. No se debe mezclar entre publicaciones.
- Sensibilidad al front-end: el modelo asume hand landmarks de MediaPipe/OpenFS; otros extractores de puntos de referencia pueden degradar el rendimiento sin que existan evaluaciones publicadas.
- Contexto de entrada: clips limitados a 2.048 fotogramas; no hay mecanismo documentado para deletreos más largos ni para streaming continuo.
- Cobertura de signantes: los conjuntos de prueba tienen 868, 1.715 y 12.521 clips, con desglose demográfico no disponible; el riesgo de sesgo por signante, iluminación o cámara no está cuantificado.
- Decodificación voraz sin modelo de lenguaje: el CER de 3,842 % se obtiene sin corrección léxica; en producción habrá que decidir si añadir un LM, lo que cambiaría las cifras reportadas.
- Madurez: 0 descargas y 0 likes, repo de 0.0 GB según metadatos del Hub y modelo creado el 16 de diciembre de 2026; sin evidencia de uso en producción.
- Sin pipeline declarado en el Hub ni integración con librerías de inferencia estándar de texto; el despliegue depende de un script propio del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e-kitabu/SignoSpell-ASL
- Autor en GitHub: https://github.com/suzuya1331
- eKitabu: https://www.ekitabu.com/
- Open Development & Education: https://www.opendeved.net/
- Paper OpenFS (datos sintéticos): https://arxiv.org/pdf/2602.22949
- Paper Apple (Lea et al.), anotaciones de lengua de signos: https://arxiv.org/pdf/2604.07606
- Blog Apple Research sobre anotaciones: https://machinelearning.apple.com/research/sign-language-annotations
- FSboard (Georg et al.): https://arxiv.org/abs/2407.15806
- Dataset FSboard en Kaggle: https://www.kaggle.com/datasets/googleai/fsboard
- HandReader (ACL, WSLP 2026): https://aclanthology.org/2026.wslp-1.19.pdf
- Papadimitriou et al. (ICCV 2025 Workshop): https://openaccess.thecvf.com/content/ICCV2025W/CV4A11y/papers/Papadimitriou_Seeing_in_2D_Thinking_in_3D_3D_Hand_Mesh-Guided_Feature_ICCVW_2025_paper.pdf
- ByT5 con pretraining YouTube-ASL (Tanzer et al.): https://aclanthology.org/2025.naacl-long.19.pdf
- Referencias citadas en los tags: arXiv:1810.11438, arXiv:1908.10546 (no se detalla su relación con el modelo en la información disponible)
- DOI del modelo en el Hub: https://doi.org/10.57967/hf/12502
- Modelo previo eKitabu (lengua de signos keniana): https://huggingface.co/e-kitabu/kenyan-sign-language-fingerspelling
- DOI del modelo previo: https://doi.org/10.53832/ekitabu.1032
- Guía de descarga con huggingface_hub CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
