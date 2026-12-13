# AEmotionStudio/ace-music-v1-flash-models

## Resumen

ACE Music v1 Flash es un sistema de generación musical texto-a-audio desarrollado por ACE Music (TimeDomain, Inc.) que convierte indicaciones textuales y letras en canciones completas de audio estéreo a 48 kHz. Este repositorio concreto es un espejo no oficial mantenido por Æmotion Studio para su estación de trabajo Mæstræa, con los pesos byte a byte idénticos al repositorio original en el commit `5d871e92f030`. No añade términos ni relicencia nada: la licencia vinculante es la ACE Music v1 Flash Community License del autor original.

El sistema no es un único modelo monolítico, sino una cadena de tres componentes: un modelo de lenguaje que redacta el plan, la partitura y los tokens musicales; un diffusion transformer que transforma esos tokens en latentes; y un decodificador que convierte los latentes en audio estéreo a 48 kHz. Esta arquitectura híbrida combina la capacidad de planificación simbólica de un LM con la síntesis de alta fidelidad de un modelo de difusión.

Es relevante para desarrolladores que quieran integrar generación musical en productos locales o pipelines creativos, ya que el espejo incluye todo lo necesario para ejecución en una GPU de consumo: en una RTX 4070 de 12 GB las canciones se emiten en streaming mientras se escriben, con 18 canciones de prueba (60 s, 3 min y 6 min) sin underruns en las pruebas del mantenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: modelo de lenguaje (plan/partitura/tokens musicales) + diffusion transformer (tokens a latentes) + decodificador (latentes a audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos LM en bf16 en el repo; el upstream ofrece checkpoints int8 y mxfp8 (no incluidos en este espejo); Mæstræa empaqueta el LM a int8 al cargar |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License (Copyright © 2026 TimeDomain, Inc.); código upstream bajo Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (bf16) |
| Tamano del repo | 10,5 GB |
| Frecuencia de muestreo de salida | 48 kHz estéreo |
| Pipeline declarado | text-to-audio |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres etapas encadenadas. El directorio `lm/` contiene el modelo de lenguaje en bf16 que genera el plan, la partitura y los tokens musicales. El directorio `dit/` aloja el diffusion transformer que convierte esos tokens en latentes, junto con el tokenizador del codificador de texto. El directorio `decoder/` contiene el decodificador que transforma los latentes en audio estéreo a 48 kHz. El repositorio incluye además el `config.json` de nivel superior del upstream.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. El upstream publica checkpoints adicionales en int8 y mxfp8 que este espejo no incluye. La innovación operativa destacable es la emisión en streaming: el sistema genera y entrega audio de forma incremental mientras el modelo de lenguaje sigue escribiendo la pieza, lo que permite reproducción progresiva sin esperar a la síntesis completa.

## Capacidades

- Generación de música a partir de texto (text-to-music): descripciones textuales producen audio musical completo.
- Generación de canciones a partir de letras (lyrics-to-song): convierte letras en una pieza cantada con acompañamiento.
- Planificación musical simbólica: el modelo de lenguaje redacta un plan y una partitura antes de la síntesis.
- Soporte opcional de partitura: las pruebas del mantenedor incluyen ejecuciones con y sin score.
- Salida de audio estéreo a 48 kHz mediante decodificador dedicado.
- Streaming de audio durante la generación, con reproducción progresiva.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de visión o audio de entrada.

## Casos de uso

- Generación de bandas sonoras para vídeo y juegos: el modelo recibe una descripción del ambiente musical deseado y produce una pieza estéreo a 48 kHz lista para mezcla, adecuada para prototipado rápido de música incidental.
- Creación de canciones con letras para demos: a partir de un texto de letra, el sistema genera una canción completa, útil para maquetas de composición antes de la producción final.
- Herramientas creativas de escritorio: integrado en una estación de trabajo local como Mæstræa, permite a músicos y diseñadores de sonido generar variaciones en streaming sin depender de servicios en la nube.
- Prototipado de contenido musical para redes y publicidad: la generación rápida de piezas de 60 segundos a 6 minutos con distintas semillas permite explorar variantes creativas en poco tiempo.
- Investigación en generación musical: el pipeline de tres etapas (LM, diffusion transformer, decodificador) sirve como base para estudiar la planificación simbólica frente a la síntesis neuronal de audio.
- Educación y experimentación con IA generativa de audio: el despliegue en una GPU de consumo de 12 GB facilita laboratorios y talleres sin infraestructura de centro de datos.
- Generación de música de fondo bajo demanda en aplicaciones: con la licencia comunitaria, productos con ingresos anuales inferiores a 500.000 USD pueden integrar la generación musical mostrando la atribución requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el mantenedor es cualitativo y operativo: en una RTX 4070 de 12 GB, las 18 canciones de prueba (60 s, 3 min y 6 min, tres semillas cada una, con y sin partitura) se emitieron en streaming sin underruns.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el mantenedor reporta ejecución funcional en una RTX 4070 de 12 GB con la aplicación en marcha, empaquetando el modelo de lenguaje a int8 al cargar.
- GPU recomendadas: RTX 4070 (12 GB) verificada por el mantenedor; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, al menos en una RTX 4070 de 12 GB según las pruebas del mantenedor.
- Opciones de despliegue: código upstream Apache 2.0 con la ruta de modelo de lenguaje basada en nano-vLLM; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; se documenta emisión en streaming sin underruns en las pruebas citadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos de parámetros, contexto y rendimiento de alternativas de generación musical no están disponibles en este repositorio.

## Limitaciones y advertencias

- Licencia comunitaria con restricciones: uso comercial permitido solo con ingresos anuales inferiores a 500.000 USD; por encima se requiere licencia separada.
- Ofrecer el modelo a terceros como servicio de generación musical requiere una licencia adicional.
- Los productos que lo usen deben mostrar "ACE Music" enlazado a https://acemusic.ai.
- Se aplica la Acceptable Use Policy (Exhibit A de la licencia), que prohíbe imitar a cantantes o artistas reales sin consentimiento.
- Los resultados generados no pueden usarse para entrenar otros modelos de IA.
- Es un espejo no oficial: no incluye los checkpoints int8 y mxfp8 del upstream, ni `assets/` ni el README original; para esos recursos hay que acudir al repositorio upstream.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas del modelo.
- Riesgo de alucinación no evaluado en la información disponible; la calidad musical y la fidelidad a la indicación textual no están cuantificadas.
- El mantenimiento del espejo depende de Æmotion Studio y no del autor original.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/AEmotionStudio/ace-music-v1-flash-models
- Repositorio upstream en Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Código upstream en GitHub: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Sitio oficial: https://acemusic.ai
- Estación de trabajo Mæstræa: https://github.com/AEmotionStudio
