# CSRHybrid/VoxCMP2-khmer

## Resumen
VoxCMP2-khmer es una adaptación del modelo de síntesis de voz (text-to-speech) VoxCPM2 de OpenBMB, publicada por el usuario CSRHybrid bajo licencia Apache-2.0. Se trata de un modelo de TTS multilingüe que cubre 30 idiomas, incluido el jemer (khmer), y que incorpora capacidades de clonación de voz a partir de audio de referencia y diseño de voz a partir de una descripción textual. La arquitectura combina componentes autorregresivos (AR) y de difusión para generar audio a 48 kHz, según indican las etiquetas del repositorio.

El modelo cuenta con aproximadamente 2.290 millones de parámetros en pesos completos y un repositorio de 5,0 GB en formato safetensors. El autor indica que se trata de una versión duplicada y/o ajustada (fine-tuned) del modelo base openbmb/VoxCPM2, orientada a construir un servicio o aplicación de TTS personalizada. Su relevancia radica en que amplía la cobertura lingüística del modelo base hacia el jemer y otros idiomas de bajos recursos, manteniendo las capacidades de clonación y diseño de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida autorregresiva (AR) y de difusión, según etiquetas del repositorio |
| Parámetros totales | ~2.290.004.544 (2,29 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 30: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Modelo base | openbmb/VoxCPM2 |

## Arquitectura y entrenamiento
Las etiquetas del repositorio indican una arquitectura que combina componentes autorregresivos (AR) y de difusión para la generación de audio, con una salida de 48 kHz. El modelo se presenta como una versión duplicada y/o ajustada del modelo base openbmb/VoxCPM2, por lo que hereda su diseño arquitectónico y su entrenamiento multilingüe original.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá de la combinación AR-difusión y las capacidades de clonación y diseño de voz. El código de uso hace referencia al paquete `voxcpm` con parámetros como `cfg_value` (2.0) e `inference_timesteps` (10), lo que sugiere un proceso de inferencia por difusión con guiado por clasificador libre (CFG) y un número configurable de pasos.

## Capacidades
- Síntesis de voz multilingüe en 30 idiomas, incluido el jemer (km).
- Clonación de voz a partir de audio de referencia.
- Diseño de voz a partir de una descripción textual.
- Generación de audio a 48 kHz.
- Soporte de inferencia configurable mediante `cfg_value` e `inference_timesteps`.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se indica soporte de visión ni de audio de entrada más allá de la referencia para clonación.

## Casos de uso
- Atención al cliente automatizada: el modelo puede generar respuestas de voz naturales en varios idiomas, incluido el jemer, para sistemas de IVR o asistentes telefónicos, aprovechando su salida a 48 kHz para una calidad de audio superior.
- Audiolibros y narración de contenidos: permite sintetizar texto largo en múltiples idiomas con una voz consistente mediante clonación a partir de una muestra de referencia del narrador.
- Localización de contenidos multimedia: facilita el doblaje de vídeos y podcasts a los 30 idiomas soportados, manteniendo el timbre de la voz original mediante clonación.
- Accesibilidad: generación de voz para lectores de pantalla y aplicaciones de accesibilidad en idiomas de bajos recursos como el jemer, donde las soluciones TTS comerciales son escasas.
- Creación de personajes para videojuegos y animación: el diseño de voz a partir de descripción textual permite generar voces únicas para personajes sin necesidad de grabaciones previas.
- Sistemas de megafonía y anuncios públicos: síntesis de anuncios multilingües en entornos como aeropuertos o transporte público, con la posibilidad de ajustar la voz mediante clonación.
- Prototipado de aplicaciones de voz: integración mediante el paquete `voxcpm` en pipelines de desarrollo para generar audio de prueba en fase de diseño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 2,29 mil millones de parámetros en safetensors (5,0 GB de repositorio), se estima que la inferencia en precisión completa requiere del orden de 5-6 GB de VRAM, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del modelo es plausible que quepa en GPU de consumo con 8 GB o más de VRAM, pero no se indica en la información disponible.
- Opciones de despliegue: el código de ejemplo utiliza el paquete `voxcpm` con `VoxCPM.from_pretrained(...)` y `soundfile` para guardar el audio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el ejemplo usa `inference_timesteps=10`, lo que sugiere un coste computacional moderado por pasos de difusión, pero no se aportan cifras.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia, el modelo base openbmb/VoxCPM2 es el punto de partida directo de esta adaptación, con la misma licencia Apache-2.0 y capacidades equivalentes, pero sin la orientación específica hacia el jemer que indica el nombre de este repositorio.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CSRHybrid/VoxCMP2-khmer | ~2,29 mil millones | No disponible | Apache-2.0 | Hugging Face |
| openbmb/VoxCPM2 (base) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo TTS multilingüe, puede reflejar sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un modelo TTS puede producir pronunciaciones incorrectas o artefactos de audio en textos fuera de dominio o en idiomas con pocos datos.
- Limitaciones de contexto o idioma: aunque se listan 30 idiomas, no se especifica la calidad por idioma; el jemer (km) es el foco de esta adaptación, pero no se aportan métricas de calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card menciona "responsible-use restrictions" del modelo base, cuyos términos concretos no se detallan en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicación reciente o poco validada por la comunidad; se recomienda evaluar la calidad de audio y la estabilidad antes de un despliegue en producción.
- El código de ejemplo referencia el identificador "ravuthz/VoxCPM2-khmer", distinto del ID del repositorio (CSRHybrid/VoxCMP2-khmer), lo que puede indicar una discrepancia entre la model card y el repositorio actual.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/CSRHybrid/VoxCMP2-khmer
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Referencia en el código de ejemplo: https://huggingface.co/ravuthz/VoxCPM2-khmer
