# mradermacher/komz-tts-max-v0.1-GGUF

## Resumen

komz-tts-max-v0.1 es un modelo de síntesis de voz (text-to-speech) orientado a clonación de voz zero-shot, desarrollado originalmente por Synapsr y cuantizado a formato GGUF por mradermacher. El modelo está especializado en bretón (br) y francés (fr), e incorpora soporte para dialectos (etiqueta kltg) y salida de audio a 24 kHz. Su arquitectura se apoya en la familia Qwen3-TTS, según indican las etiquetas del repositorio, con un total de 1.733.157.888 parámetros (aproximadamente 1,7 mil millones).

La relevancia de esta ficha reside en dos aspectos: por un lado, cubre una lengua minoritaria (el bretón) escasamente representada en el ecosistema TTS open source; por otro, la disponibilidad de cuantizaciones GGUF desde Q2_K hasta f16 permite desplegar el modelo en hardware modesto. El repositorio incluye además ficheros mmproj (multi-modal supplement) que sugieren componentes adicionales para el pipeline de audio.

Esta ficha documenta la versión cuantizada de mradermacher, no el modelo base original. Los datos de entrenamiento, composición del dataset y benchmarks no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (según etiquetas del repositorio); detalles internos no disponibles |
| Parámetros totales | 1.733.157.888 (~1,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en formato original no disponible en esta ficha |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3-TTS, según las etiquetas del repositorio, lo que implica una arquitectura de síntesis de voz condicionada por texto con capacidad de clonación de voz zero-shot. El repositorio cuantizado no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o mecanismos de atención lineal.

La información disponible se limita a la salida de audio a 24 kHz, el soporte de dialectos (etiqueta kltg) y la presencia de ficheros mmproj que acompañan a las cuantizaciones, lo que sugiere un componente multimodal auxiliar en el pipeline. Cualquier otro detalle arquitectónico debe consultarse en el modelo base Synapsr/komz-tts-max-v0.1.

## Capacidades

- Síntesis de voz (text-to-speech) en bretón y francés.
- Clonación de voz zero-shot: permite generar habla imitando una voz de referencia sin reentrenamiento.
- Soporte de dialectos (etiqueta kltg en el repositorio).
- Salida de audio a 24 kHz.
- Cuantizaciones GGUF ligeras (desde 0,7 GB en Q2_K) para despliegue en hardware limitado.
- Ficheros mmproj que complementan el pipeline multimodal de audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Locución en bretón para medios y administración pública: el modelo permite generar audio en una lengua minoritaria con pocos recursos TTS comerciales, útil para accesibilidad y preservación lingüística.
- Clonación de voz para audiolibros en francés: a partir de una muestra corta de la voz del narrador, se puede sintetizar el texto completo manteniendo el timbre, gracias al modo zero-shot.
- Asistentes de voz embebidos en dispositivos de gama baja: la cuantización Q4_K_M (1,1 GB) permite ejecutar el modelo en CPU o GPUs consumer modestas, integrándolo en altavoces inteligentes o sistemas de kiosco.
- Doblaje y localización de contenido al bretón: combinado con un pipeline de transcripción y traducción, el modelo genera pistas de audio para vídeos educativos o divulgativos.
- Accesibilidad para personas con discapacidad visual: lectura de textos en francés y bretón con voces naturales y personalizables mediante clonación.
- Prototipado rápido de aplicaciones TTS: los ficheros GGUF se cargan con llama.cpp u Ollama, lo que facilita pruebas de concepto sin infraestructura GPU dedicada.
- Investigación en fonética y dialectología: la etiqueta de dialectos permite estudiar variación lingüística del bretón mediante síntesis controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB (Q2_K) hasta 3,6 GB (f16), según el tamaño de los ficheros GGUF publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones superiores; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para las cuantizaciones pequeñas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si se importa el GGUF), y potencialmente otros runners compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| komz-tts-max-v0.1 (esta ficha) | ~1,7 B | br, fr | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Modelo base Synapsr/komz-tts-max-v0.1 | ~1,7 B | br, fr | no disponible | Apache 2.0 | safetensors (presumiblemente) | Hugging Face |
| Alternativas TTS multilingües open source | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo cubre bretón y francés; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación y artefactos de audio en textos largos o fuera de dominio; no hay benchmarks publicados que cuantifiquen la calidad.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso fraudulento; se recomienda verificar el consentimiento de la voz de referencia.
- No se documentan sesgos específicos, pero al entrenarse sobre una lengua minoritaria los datos pueden ser limitados y sesgados hacia determinados registros o dialectos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse en el modelo base original cualquier restricción adicional.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad del audio; para producción se recomienda Q5_K_M o superior.
- No se dispone de información sobre latencia, throughput ni estabilidad en producción.
- La fecha de creación del repositorio (2026-12-09) y la ausencia de descargas o likes indican que el modelo es muy reciente y carece de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/komz-tts-max-v0.1-GGUF
- Modelo base: https://huggingface.co/Synapsr/komz-tts-max-v0.1
- Página de descargas del cuantizador: https://hf.tst.eu/model#komz-tts-max-v0.1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
