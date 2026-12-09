# mradermacher/Clairvoyance-2b-GGUF

## Resumen

Clairvoyance-2b es un modelo multimodal de la familia LFM3 (Liquid Foundation Model 3) desarrollado originalmente por Liquid AI y publicado en el repositorio `sumergoconicio/Clairvoyance-2b`. Esta ficha describe la versión cuantizada en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo y en dispositivos de borde mediante llama.cpp. El modelo integra procesamiento de audio, imagen y vídeo junto con generación de texto, lo que lo convierte en una pieza versátil para tareas de reconocimiento automático del habla y razonamiento multimodal.

Con aproximadamente 1.730 millones de parámetros (1,73 B), Clairvoyance-2b se posiciona en la gama compacta de modelos multimodales, un segmento donde la eficiencia en inferencia es tan importante como la calidad. Su pipeline principal es `automatic-speech-recognition`, aunque las etiquetas del repositorio indican soporte para `audio-text-to-text`, `image-text-to-text` y `video-text-to-text`, además de `reasoning` y uso conversacional. La licencia LFM1.0 (etiquetada como "other" en Hugging Face) impone condiciones específicas para uso comercial que conviene revisar antes de desplegarlo en producción.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece 13 cuantizaciones distintas (desde Q2_K de 0,9 GB hasta f16 de 3,6 GB) más dos variantes de proyector multimodal (mmproj-Q8_0 y mmproj-f16), lo que facilita el despliegue en GPUs de consumo, portátiles y sistemas empotrados. El modelo cubre 16 idiomas, incluido el español, y su tamaño reducido lo hace adecuado para escenarios de borde donde no es viable ejecutar modelos multimodales de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia LFM3 (Liquid), con codificadores para audio, imagen y video; etiqueta `liquid`, `lfm3`, `custom_code` |
| Parametros totales | 1.728.801.600 (≈1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyectores multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | LFM1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en transformers/safetensors; también se menciona ONNX/onnxruntime en las etiquetas |

## Arquitectura y entrenamiento

Clairvoyance-2b se basa en la arquitectura LFM3 de Liquid AI, una familia de transformers diseñada para despliegue eficiente con soporte multimodal nativo. El modelo combina un decodificador de lenguaje con codificadores especializados para audio, imagen y vídeo, lo que permite procesar entradas de texto, audio, imagen y vídeo dentro de la misma pila. Las etiquetas del repositorio (`liquid`, `lfm3`, `custom_code`) indican que requiere código personalizado para cargarse en transformers, y el pipeline declarado es `automatic-speech-recognition`, lo que sugiere que el caso de uso principal es la transcripción y el razonamiento sobre audio.

Los datos de entrenamiento no están detallados en la información disponible. El único dataset referenciado es `facebook/voxpopuli`, un corpus multilingüe de voz (principalmente parlamentaria europea) que se usa habitualmente para tareas de reconocimiento del habla. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal más allá de la etiqueta `reasoning`, que sugiere capacidades de razonamiento multi-paso. El repositorio cuantizado no incluye información sobre el proceso de alineación del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (etiqueta `reasoning`).
- Reconocimiento automático del habla (pipeline principal `automatic-speech-recognition`).
- Procesamiento multimodal de audio (`audio-text-to-text`), imagen (`image-text-to-text`) y vídeo (`video-text-to-text`).
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Uso conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con llama.cpp y con el ecosistema GGUF, lo que permite inferencia en CPU y GPU.
- Etiquetas `onnx` y `onnxruntime` en el repositorio, lo que sugiere disponibilidad de exportación a ONNX para despliegue en entornos de borde.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada (solo la etiqueta genérica `reasoning`).

## Casos de uso

- Transcripción de audio multilingüe: el modelo puede transcribir reuniones, entrevistas o contenido audiovisual en los 16 idiomas soportados, con especial utilidad en entornos donde se requiere procesamiento local sin enviar audio a la nube. Su tamaño de 1,73 B permite ejecutarlo en portátiles con GPU modesta.
- Subtitulado automático de vídeo: gracias a la etiqueta `video-text-to-text` y al proyector multimodal mmproj, puede generar subtítulos o descripciones de escenas a partir de fotogramas y pistas de audio, integrándose en pipelines de postproducción.
- Asistencia por voz en dispositivos de borde: con cuantizaciones Q4_K_S o Q4_K_M (≈1,2 GB), cabe en dispositivos con 4-8 GB de RAM y puede gestionar conversaciones habladas multi-turno en asistentes domésticos o industriales.
- Análisis de imágenes con contexto textual: aplicaciones de accesibilidad (descripción de imágenes para personas con discapacidad visual) o moderación de contenido visual, aprovechando el soporte `image-text-to-text`.
- Procesamiento de reuniones y actas: combinación de ASR con razonamiento para resumir reuniones, extraer action items y generar actas estructuradas, ejecutándose localmente para cumplir requisitos de privacidad.
- Investigación en modelos multimodales compactos: sirve como base para experimentos de destilación, cuantización extrema (Q2_K) o evaluación de capacidades multimodales en regímenes de bajo cómputo.
- Traducción asistida por voz: transcripción en un idioma y generación de texto en otro, aprovechando el soporte de 16 idiomas y la ventana conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): Q2_K ≈ 0,9 GB; Q3_K_S ≈ 1,0 GB; IQ4_XS ≈ 1,1 GB; Q4_K_M ≈ 1,2 GB; Q5_K_M ≈ 1,4 GB; Q6_K ≈ 1,5 GB; Q8_0 ≈ 1,9 GB; f16 ≈ 3,6 GB. Añadir 0,3-0,5 GB si se usa el proyector multimodal (mmproj-Q8_0 o mmproj-f16).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para f16 y para mayor throughput. También viable en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.). En iGPU y dispositivos de borde, las cuantizaciones Q2_K a Q4_K_M son las más adecuadas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), servidores compatibles con GGUF; el modelo base admite transformers con `custom_code` y posiblemente ONNX Runtime según las etiquetas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b (esta ficha) | ≈1,73 B | no disponible | Audio, imagen, vídeo, texto | LFM1.0 | GGUF en HF, base en transformers |
| Qwen2-Audio (7B) | ≈7 B | no disponible | Audio y texto | Apache 2.0 (según versión) | HF, GGUF comunitario |
| Whisper large-v3 | ≈1,55 B | 30 s por segmento | Solo audio | MIT | HF, whisper.cpp, ONNX |
| LLaVA-1.5 (7B) | ≈7 B | 4 K (aprox.) | Imagen y texto | LLaMA 2 (uso comercial restringido) | HF, GGUF comunitario |

La comparativa es orientativa: Clairvoyance-2b destaca por su tamaño reducido y su cobertura multimodal (audio, imagen y vídeo) en un solo modelo, mientras que Whisper es especialista en ASR y Qwen2-Audio y LLaVA son alternativas de mayor tamaño con más contexto pero mayor coste de inferencia. Los datos de contexto y benchmarks de los competidores no se han verificado en esta ficha y deben consultarse en sus repositorios oficiales.

## Limitaciones y advertencias

- Licencia LFM1.0: aunque se etiqueta como "other", impone condiciones específicas para uso comercial; es imprescindible revisar el archivo LICENSE del modelo base antes de desplegarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos de 1,73 B; la verificación humana es recomendable en tareas críticas (transcripción médica, legal, etc.).
- Contexto: no se ha publicado la longitud de contexto; en tareas de audio o vídeo largos puede ser necesario segmentar la entrada.
- Sesgos: no se documentan sesgos específicos, pero el dataset principal referenciado (`facebook/voxpopuli`) tiene un sesgo hacia discurso parlamentario europeo, lo que puede afectar al rendimiento en otros dominios o acentos.
- Cobertura idiomática desigual: aunque se listan 16 idiomas, el rendimiento puede variar significativamente entre ellos; no se aportan métricas por idioma.
- El repositorio cuantizado no incluye cuantizaciones ponderadas/imatrix, lo que puede suponer una ligera pérdida de calidad frente a cuantizaciones optimizadas en algunos rangos de bits.
- El modelo requiere `custom_code` en transformers; la integración con llama.cpp depende del soporte de la arquitectura LFM3 en la versión utilizada.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad sin verificación empírica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Clairvoyance-2b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Página de descargas del cuantizador: https://hf.tst.eu/model#Clairvoyance-2b-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset referenciado: https://huggingface.co/datasets/facebook/voxpopuli
- Empresa del cuantizador: https://www.nethype.de/
