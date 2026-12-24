# ddcnb/Iris-ASR-0.8B

## Resumen

Iris-ASR-0.8B es un modelo de reconocimiento automático del habla (ASR) de 776 millones de parámetros publicado por el usuario ddcnb en Hugging Face el 8 de diciembre de 2026. Deriva mediante ajuste fino del modelo base ai-sage/GigaAM-Multilingual-v2, un sistema multilingüe entrenado para transcribir audio en kazajo, ruso e inglés, y conserva la arquitectura GigaAM con decodificación RNNT y soporte de streaming.

El modelo resuelve la transcripción de voz a texto en tres idiomas (kk, ru, en) con una ventana de proceso orientada a streaming, lo que lo hace adecuado para dictado, subtitulado y automatización de llamadas. Su tamaño inferior a 800 millones de parámetros permite desplegarlo en GPUs de consumo, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

La relevancia actual del modelo radica en su equilibrio entre tamaño, cobertura multilingüe (incluido kazajo, un idioma con menos recursos) y licencia permisiva Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GigaAM (transformer con cabecera RNNT, feature-extraction, soporte de streaming) |
| Parámetros totales | 776.477.605 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, con código personalizado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GigaAM, un sistema de ASR tipo transformer con decodificación RNNT (Recurrent Neural Network Transducer) y capacidad de streaming, según indican las etiquetas del repositorio. El modelo base es ai-sage/GigaAM-Multilingual-v2, sobre el que se aplicó un ajuste fino para obtener Iris-ASR-0.8B. Dispone de una cabecera end-to-end ("e2e head") que permite la transcripción sin pista de idioma, tal como se refleja en la evaluación de benchmarks.

No se proporcionan en la información disponible detalles sobre el número de tokens de audio empleados, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El dataset de evaluación citado en la model card es google/fleurs en sus configuraciones kk_kz, ru_ru y en_us. El repositorio usa código personalizado (custom_code) en la librería transformers.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en kazajo, ruso e inglés.
- Decodificación RNNT con cabecera end-to-end y funcionamiento sin pista de idioma.
- Soporte de streaming (etiqueta "streaming"), orientado a transcripción incremental.
- Capacidad multilingüe nativa para tres idiomas.
- Uso como extractor de características de audio (feature-extraction).
- Integración mediante la librería transformers con Python.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni modalidades adicionales (visión, audio generativo).

## Casos de uso

- **Dictado por voz en ruso y kazajo**: transcripción en tiempo real de audio de usuario mediante el modo streaming, adecuado para aplicaciones de escritorio o móviles que convierten voz en texto con baja latencia.
- **Subtitulado automático de vídeo**: generación de subtítulos en kk, ru y en a partir de pistas de audio, aprovechando la sensibilidad multilingüe y la cabecera sin pista de idioma para no requerir detección previa.
- **Automatización de centros de contacto**: conversión de llamadas grabadas a texto para sistemas de análisis de sentimiento o extracción de entidades, con un tamaño de modelo manejable para inferencia en clústeres modestos.
- **Transcripción de reuniones y notas**: generación de actas en entornos corporativos multilingües, con soporte para mezcla de idiomas ruso-kazajo frecuente en la región.
- **Subtitulado y búsqueda en archivos de audio**: indexación de bibliotecas de grabaciones para búsqueda por texto, usando el modelo como extractor de transcripciones en un pipeline de búsqueda.
- **Chatea por voz y asistentes domésticos**: conversión de comandos de voz a texto como etapa previa a un LLM, integrando el modelo en pipelines de ASR en GPU de consumo.
- **Etiquetado de datasets de audio**: generación de transcripciones provisionales para corpus propios de kazajo, ruso o inglés, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

Datos declarados por el autor en la model-index de la model card (no verificados):

| Modelo | Dataset | Configuración | Split | Métrica | Valor |
|---|---|---|---|---|---|
| Iris-ASR-0.8B | FLEURS kk (test) | kk_kz | test | WER, e2e head, sin pista de idioma | 4,18 |
| Iris-ASR-0.8B | FLEURS ru (test) | ru_ru | test | WER, e2e head, sin pista de idioma | 2,94 |
| Iris-ASR-0.8B | FLEURS en (test) | en_us | test | WER, e2e head, sin pista de idioma | 5,12 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; con 776 M parámetros en fp32 serían aproximadamente 3,1 GB de pesos, y en fp16/bf16 unos 1,6 GB, a los que habría que añadir el consumo de las activaciones y el buffer de audio.
- **GPU recomendadas**: no disponible; por tamaño, el modelo es apto para GPUs de consumo, aunque no se especifican modelos concretos.
- **Cabe en GPU de consumo**: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque el dato no está confirmado en la documentación.
- **Opciones de despliegue**: la librería indicada es transformers con código personalizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. El único modelo relacionado mencionado es el modelo base ai-sage/GigaAM-Multilingual-v2, del que Iris-ASR-0.8B deriva mediante ajuste fino, pero no se dispone de benchmarks de ese modelo base para comparar.

## Limitaciones y advertencias

- **Acceso restringido**: el repositorio está gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede impedir el acceso en entornos automatizados.
- **Sesgos**: no se documentan sesgos conocidos, pero al estar entrenado sobre FLEURS y datos predominantemente de kk, ru y en, su rendimiento fuera de esos idiomas será limitado.
- **Riesgo de alucinación**: como todo modelo de ASR, puede producir transcripciones incorrectas en audio con ruido, acento marcado o términos técnicos; no se documentan tasas de error fuera de FLEURS.
- **Limitaciones de contexto e idioma**: la longitud de contexto no está disponible; el modelo solo cubre kazajo, ruso e inglés, y no se documenta el comportamiento en otros idiomas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base puede imponer condiciones adicionales; conviene revisar la licencia de ai-sage/GigaAM-Multilingual-v2 antes de uso en producción.
- **Madurez**: el modelo se publicó en diciembre de 2026 y aún tiene pocas descargas (222) y likes (7), por lo que carece de validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ddcnb/Iris-ASR-0.8B
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
