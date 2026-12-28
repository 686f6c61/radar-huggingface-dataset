# Abduali/daughter-arabic-hamasa

## Resumen

Daughter Arabic · Dīwān al-Ḥamāsa es un modelo de lenguaje a nivel de carácter (character-level) en árabe, de autoría independiente (usuario Abduali en Hugging Face), que continúa el checkpoint original «Chinese Daughter» publicado por OpenAI. Su vocabulario y sus frecuencias fijas de caracteres se derivaron exclusivamente del split de entrenamiento de la antología poética de Abu Tammam, en la edición comentada por al-Tabrizi. Es un modelo de investigación y generación de poesía, no un asistente generalista.

El modelo tiene un tamaño muy reducido: 638.976 parámetros según los metadatos del Hub (491.520 según la model card) y una ventana de 128 posiciones. Se entrenó durante 12 épocas sobre 703 extractos poéticos (3.053 versos), con pérdida de validación mínima de 2,16779 nats por carácter y una perplejidad de test de 8,679. Es relevante por su enfoque estrecho: modelar a nivel de carácter la distribución de la poesía árabe clásica, con un registro reproducible y métricas documentadas, más que por su capacidad generativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje a nivel de carácter (character-level), tipo transformer/red neuronal; detalles exactos no disponibles |
| Parámetros totales | 638.976 (metadatos del Hub); 491.520 según la model card del autor |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo opera a nivel de carácter: predice el siguiente carácter dado un contexto de hasta 128 posiciones, sin tokenización subpalabra. El vocabulario y las frecuencias fijas de caracteres se extrajeron únicamente del split de entrenamiento de la antología de Abu Tammam (edición de al-Tabrizi, Shamela 6907, digitalizada por OpenITI). Es un modelo separado de `daughter-arabic`, que se entrenó con el corpus de Tarab. No se especifican en la documentación disponible capas, dimensión del modelo ni número de cabezas de atención.

El entrenamiento se realizó en una única Amodo H200 NVL durante 12 épocas, con 8 ventanas empaquetadas por lote y 128 posiciones por ventana. Se usó AdamW con 60 pasos de warmup hasta 0,0015 y decaimiento coseno hasta 0,00015, semilla 857960057 y recorte de gradiente con norma 1,0 (que afectó a 1.618 de 1.812 actualizaciones, el 89,3 %, ratio que el propio autor señala como digno de investigación). El dataset de 847 extractos se dividió en 703 de entrenamiento (3.053 versos), 94 de validación (391 versos) y 50 de test (206 versos), con agrupación por línea plegada o subcadena de 18 caracteres para evitar fugas.

## Capacidades

- Generación de texto árabe a nivel de carácter mediante muestreo (temperatura configurable, semilla fija).
- Continuación de fragmentos poéticos: dado un prompt, produce texto plausible que puede incluir el prompt.
- Eliminación automática de diacríticos y puntuación en la salida.
- No dispone de restricción explícita de metro ni de rima.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Generación de fragmentos poéticos en árabe clásico para experimentación literaria: el modelo continúa prompts cortos (`لو كنت`) con 90 caracteres de salida, útil para explorar variantes estilísticas de la antología de Abu Tammam.
- Investigación en modelado a nivel de carácter: sirve como línea base ligera para estudiar distribuciones de caracteres y métricas de perplejidad en corpus árabes clásicos.
- Reproducibilidad de experimentos educativos: con 638.976 parámetros y ejecución en CPU, permite demostrar el ciclo completo de entrenamiento, validación y muestreo en un portátil.
- Análisis de corpus históricos: su ventana de 128 posiciones y su vocabulario derivado de OpenITI lo hacen adecuado para probar detectores de anomalías o errores de transcripción en textos digitalizados.
- Pruebas de pipelines de infraestructura de inferencia: su tamaño mínimo permite validar scripts de descarga, carga de safetensors y muestreo antes de escalar a modelos mayores.
- Estudio de sesgos y artefactos en modelos generativos de bajo nivel: la model card advierte de fragmentos inventados y frases repetidas, lo que lo convierte en un caso de estudio controlado de esos fenómenos.

## Benchmarks y rendimiento

| Medición | Valor |
|---|---:|
| Pérdida de validación inicial | 3,86574 |
| Pérdida de validación mínima (paso 1.650) | 2,16779 |
| Pérdida de validación final (paso 1.812) | 2,17020 |
| Pérdida de test del modelo seleccionado | 2,16091 |
| Perplejidad de carácter en test | 8,679 |
| Precisión en test (todos los objetivos) | 38,21 % |
| Precisión en test para letras | 28,11 % |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden predicción del siguiente carácter; la calidad poética no se ha evaluado formalmente.

## Requisitos de hardware

- VRAM estimada: mínima; el modelo tiene 638.976 parámetros y el repo ocupa 0,0 GB, por lo que cabe con holgura en cualquier GPU de consumo y en CPU.
- GPU recomendadas: ninguna específica; la model card incluye instrucciones explícitas de generación en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (e incluso sin GPU).
- Opciones de despliegue: ejecución directa con PyTorch (`python sample.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento se realizó en una Amodo H200 NVL, pero no se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Nivel | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Daughter Arabic · Dīwān al-Ḥamāsa | 638.976 (Hub) / 491.520 (model card) | 128 posiciones | Carácter | No disponible | Hugging Face (Abduali) |
| daughter-arabic (Abduali) | No disponible | No disponible | Carácter | No disponible | Hugging Face (Abduali), corpus Tarab |
| Chinese Daughter (sampler de OpenAI) | No disponible | No disponible | No disponible | No disponible (el sampler enlazado no declara licencia para sus pesos) | CDN de OpenAI |

## Limitaciones y advertencias

- El modelo puede emitir fragmentos plausibles, formas inventadas y frases repetidas; no impone restricción de metro ni de rima.
- Ventana de contexto muy corta (128 posiciones), insuficiente para coherencia de textos largos.
- Precisión de predicción del siguiente carácter baja (38,21 % global; 28,11 % en letras).
- La model card no especifica licencia del modelo; los pesos son de disponibilidad pública, pero su uso comercial no está garantizado. El corpus de OpenITI se cita como CC BY-NC-SA 4.0, lo que afecta a los datos de origen.
- El ratio de recorte de gradiente (89,3 % de las actualizaciones) sugiere inestabilidad en el entrenamiento, según el propio autor.
- No se pueden reproducir exactamente los experimentos: faltan `hamasa/prepare.py` y `hamasa/train_hamasa.py` en la release, y el `requirements.txt` publicado tiene un SHA-256 distinto al del entrenamiento.
- El modelo se limita al árabe y a un registro poético concreto (antología de Abu Tammam); no es adecuado para tareas generales de NLP.
- Pueden persistir errores de transcripción y problemas de delimitación de variantes en el corpus extraído.

## Enlaces

- Hugging Face: https://huggingface.co/Abduali/daughter-arabic-hamasa
- Modelo relacionado: https://huggingface.co/Abduali/daughter-arabic
- Checkpoint original «Chinese Daughter» (sampler): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Edición de al-Tabrizi (Shamela 6907): https://shamela.ws/book/6907
- OpenITI: https://openiti.org/documentation/
- Texto digital fijado (OpenITI): https://raw.githubusercontent.com/OpenITI/0525AH/54df944932a726b19c9fc93da4d68ce044a70bb6/data/0502IbnCaliTabriziShaybani/0502IbnCaliTabriziShaybani.DiwanHamasa/0502IbnCaliTabriziShaybani.DiwanHamasa.Shamela0006907-ara1
- Licencia del corpus (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
