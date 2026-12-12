# manateelazycat/Qwen3-ASR-AIPod-HF

## Resumen

Qwen3-ASR-AIPod-HF es una distribución de los pesos del modelo de reconocimiento automático de voz Qwen3-ASR, empaquetada por el usuario manateelazycat para su despliegue en dispositivos NVIDIA Jetson, concretamente en las plataformas AGX Thor y AGX Orin. El repositorio incluye los pesos en formato safetensors, el tokenizador y el código de inferencia upstream, junto con archivos de runtime específicos por dispositivo. La versión documentada en la model card es la 0.1.5, que según el autor ha superado la aceptación final del paquete LPK y las pruebas de instalación y desinstalación en ambas plataformas.

El modelo base es Qwen3-ASR en sus variantes de 0,6B y 1,7B parámetros, orientado a la transcripción de audio a texto. El repositorio no es un modelo entrenado desde cero por el autor, sino una adaptación de despliegue: el interés práctico reside en que permite ejecutar un ASR de calidad en hardware de borde (edge) con aceleración integrada, algo relevante para aplicaciones de transcripción local sin dependencia de la nube.

La información pública disponible es escasa: el repositorio tiene cero descargas y cero likes, no declara pipeline en los metadatos de Hugging Face (aunque la model card indica `automatic-speech-recognition`), no especifica idiomas soportados y la licencia es una combinación de componentes (Apache-2.0 para los pesos y el código upstream, con componentes de terceros bajo términos propios). El tamaño del repositorio es de 21,9 GB, coherente con el empaquetado de dos variantes de modelo más los runtimes por dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Qwen3-ASR; arquitectura interna no detallada en la información) |
| Parámetros totales | 0,6B y 1,7B (dos variantes) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | component-specific-licenses (pesos y código upstream Apache-2.0; componentes de terceros con términos propios, incluidos NVIDIA cuDSS y NVPL, y libsndfile bajo LGPL) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo Qwen3-ASR en la documentación proporcionada. La model card se centra en el empaquetado y despliegue en Jetson, no en la arquitectura de la red ni en el proceso de entrenamiento. No se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación destacable del repositorio no es arquitectónica sino de ingeniería de despliegue: el paquete incluye runtimes específicos para Jetson AGX Thor y AGX Orin, con componentes acelerados por hardware (cuDSS y NVPL en Thor), un mecanismo de desinstalación gestionada síncrona y una ruta de desinstalación directa de plataforma con compensación asíncrona persistente, ambas probadas según el autor. El formato de distribución es un paquete LPK (Linux Package Kit) con verificación de aceptación documentada en `releases/0.1.5/final-acceptance/`.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto), según el `pipeline_tag` de la model card.
- Dos variantes de tamaño (0,6B y 1,7B) para ajustar el equilibrio entre precisión y recursos.
- Ejecución en hardware de borde NVIDIA Jetson AGX Thor y AGX Orin.
- Incluye tokenizador y código de inferencia upstream.
- Instalación y desinstalación gestionadas mediante paquete LPK, con rutas de compensación probadas.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión ni audio más allá de la propia transcripción.

## Casos de uso

- Transcripción local en dispositivos de borde: el modelo se ejecuta en Jetson AGX Thor u Orin, lo que permite transcribir audio sin enviar datos a la nube, útil en entornos con requisitos de privacidad o conectividad limitada.
- Subtitulado automático en tiempo casi real: con la variante de 0,6B se puede integrar en un pipeline de generación de subtítulos sobre el propio dispositivo, reduciendo la latencia de red.
- Asistentes de voz embebidos: la transcripción en local sirve como primera etapa de un asistente por voz que después procese el texto con un LLM, manteniendo el audio dentro del dispositivo.
- Actas y notas de reuniones: la variante de 1,7B, con mayor capacidad, es adecuada para transcribir grabaciones de reuniones en un equipo Jetson dedicado.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en quioscos o dispositivos empotrados, aprovechando la ejecución sin dependencia de servicios externos.
- Procesamiento por lotes de archivos de audio: el paquete puede desplegarse en un Jetson como nodo de transcripción para colas de trabajo locales, con la ventaja de que la instalación y desinstalación están gestionadas por LPK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. El repositorio ocupa 21,9 GB, pero incluye ambas variantes y los runtimes por dispositivo, por lo que el requisito de memoria en ejecución es inferior a esa cifra; no se especifica.
- GPU recomendadas: NVIDIA Jetson AGX Thor y Jetson AGX Orin son las plataformas soportadas oficialmente según la model card.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo (RTX 4090, etc.); el empaquetado está orientado a Jetson.
- Opciones de despliegue: instalación mediante paquete LPK en las plataformas Jetson indicadas, con runtimes específicos por dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-AIPod-HF | 0,6B / 1,7B | no disponible | component-specific-licenses | Hugging Face (0 descargas) |
| Whisper (variantes small/medium) | no disponible en esta ficha | no disponible | MIT (según versión) | ampliamente disponible |
| Otros ASR de la familia Qwen3-ASR | 0,6B / 1,7B | no disponible | Apache-2.0 (upstream) | según distribución upstream |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La información pública es muy limitada: cero descargas y cero likes, sin pipeline declarado en los metadatos de Hugging Face y sin idiomas especificados.
- La licencia es una combinación de componentes: los pesos y el código upstream son Apache-2.0, pero los runtimes incluyen componentes de NVIDIA (cuDSS, NVPL) con términos propios y libsndfile bajo LGPL; es necesario revisar los avisos por dispositivo antes de un uso comercial.
- El repositorio está orientado exclusivamente a plataformas Jetson AGX Thor y AGX Orin; no se documenta su funcionamiento en GPU convencionales ni en CPU.
- No se han publicado benchmarks, por lo que no es posible evaluar la calidad de transcripción frente a alternativas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en modelos ASR es habitual que aparezcan errores en audio con ruido, acentos o idiomas no cubiertos, pero no se aportan datos concretos.
- La model card indica que es un lanzamiento por etapas y que la aceptación final del LPK se documenta en el directorio de aceptación; conviene verificar ese material antes de desplegar en producción.
- El autor del repositorio no es el desarrollador original del modelo; se trata de un empaquetado de terceros, con el riesgo de desincronización respecto al upstream que ello implica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/Qwen3-ASR-AIPod-HF
- Licencia de NVIDIA cuDSS: https://docs.nvidia.com/cuda/cudss/license.html
- Licencia de NVIDIA NVPL: https://docs.nvidia.com/nvpl/latest/license.html
