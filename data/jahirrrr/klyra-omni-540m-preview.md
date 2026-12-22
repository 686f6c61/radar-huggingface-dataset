# Jahirrrr/Klyra-Omni-540M-Preview

## Resumen

Klyra-Omni-540M-Preview es un checkpoint de investigacion temprana ("early research preview") publicado por Jahirrrr bajo la marca Polyvor Labs. Se trata de un modelo omni-modal en ingles de unos 542 millones de parametros que fusiona tres modalidades (texto, vision y audio) partiendo de dos modelos base: LiquidAI/LFM2.5-VL-450M como backbone de vision-lenguaje y openai/whisper-small como codificador de voz congelado, unido mediante un proyector de audio a 10 Hz.

El modelo no pretende ser una version final: segun la propia model card, es una prueba de concepto entrenada en una unica GPU Colab T4 en menos de 30 minutos para validar la arquitectura de fusion de tres modalidades de extremo a extremo. Su relevancia es, por tanto, experimental: demuestra que es viable combinar un backbone VLM pequeno con un encoder de audio congelado y un proyector ligero para obtener un pipeline "any-to-any" de menos de 1 GB de pesos.

El pipeline declarado es `any-to-any`, con soporte de tareas `audio-text-to-text` e `image-text-to-text`. El repositorio ocupa aproximadamente 0,9 GB y esta etiquetado como `preview`, sin descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje LFM2.5-VL-450M + encoder de audio Whisper-small congelado + proyector de audio a 10 Hz (fusion de 3 modalidades) |
| Parametros totales | ~542M (nucleo declarado en la model card); el total exacto con el encoder de audio no esta desglosado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una fusion multimodal de tres vias. El nucleo textual y visual es LiquidAI/LFM2.5-VL-450M, un modelo de vision-lenguaje pequeno de la familia LFM2.5 de Liquid AI. A ese backbone se le acopla openai/whisper-small como codificador de voz congelado, cuyas representaciones se proyectan al espacio del modelo de lenguaje mediante un proyector de audio que opera a 10 Hz. El resultado es un unico modelo capaz de recibir texto, imagenes y audio y producir texto.

El entrenamiento es deliberadamente minimo: la model card indica que el checkpoint se entreno en una unica GPU T4 de Google Colab en menos de 30 minutos, con el objetivo de validar la fusion de las tres modalidades de extremo a extremo. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El encoder de audio permanece congelado, de modo que el entrenamiento se concentra en el proyector y, presumiblemente, en adaptar el backbone a las entradas de audio.

## Capacidades

- Generacion de texto en ingles a partir de entradas de texto, imagen y audio (pipeline `any-to-any`).
- Comprension de imagenes (`image-text-to-text`) heredada del backbone LFM2.5-VL-450M.
- Comprension de audio y voz (`audio-text-to-text`) mediante el encoder Whisper-small y el proyector a 10 Hz.
- Fusion de tres modalidades en una sola pasada (texto + vision + audio), que es el objetivo declarado del checkpoint.
- Capacidades de razonamiento, codigo y matematicas: no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Validacion de arquitecturas de fusion multimodal: el checkpoint sirve como referencia reproducible para investigadores que quieran comprobar como se acopla un encoder de audio congelado a un VLM pequeno sin reentrenar el encoder.
- Prototipado de asistentes de voz en ingles: al aceptar audio y texto, permite construir demos de transcripcion mas respuesta textual en un unico pipeline, util para pruebas de concepto en entornos con recursos limitados.
- Descripcion de imagenes con contexto hablado: combinando `image-text-to-text` y `audio-text-to-text`, se pueden probar escenarios en los que el usuario aporta una imagen y una pregunta dictada por voz.
- Educacion e investigacion en modelos compactos: con ~542M de parametros y 0,9 GB de repo, es adecuado para laboratorios docentes que quieran estudiar fusion multimodal sin infraestructura de gran escala.
- Experimentos de destilacion o adaptacion: al estar basado en LFM2.5-VL-450M y Whisper-small, puede servir como punto de partida para fine-tuning con datos propios en ingles.
- Evaluacion comparativa de proyectores de audio: el diseno con proyector a 10 Hz permite medir el impacto de la tasa de muestreo del proyector en tareas de comprension de audio.
- Demos en entornos con GPU de consumo: su tamano reducido facilita desplegar prototipos en GPUs modestas para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (~542M de parametros en safetensors, repo de 0,9 GB), la inferencia en fp16 requeriria del orden de 1,1-1,5 GB de VRAM solo para pesos, mas overhead de activaciones y del encoder de audio; en cuantizacion de 8 bits o 4 bits (no documentada) bajaria por debajo de 1 GB.
- GPU recomendadas: no disponibles en la documentacion. El propio autor indica que el entrenamiento se hizo en una T4 de Colab, lo que sugiere que la inferencia es viable en GPUs de gama media.
- GPU de consumo: por tamano, es probable que quepa en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060), aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato safetensors sugiere uso via `transformers` u otras librerias que carguen pesos de PyTorch, pero no esta confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-Omni-540M-Preview | ~542M | no disponible | texto, vision, audio | lfm1.0 | Hugging Face (preview) |
| LiquidAI/LFM2.5-VL-450M | ~450M | no disponible | texto, vision | lfm1.0 (modelo base) | Hugging Face |
| openai/whisper-small | ~244M | no aplica (audio) | audio a texto | MIT (segun el modelo base) | Hugging Face |

La comparativa se limita a los modelos base declarados, ya que no se dispone de datos de benchmarks ni de otros modelos omni-modales comparables en la informacion proporcionada. Klyra-Omni anade la modalidad de audio sobre LFM2.5-VL-450M, a costa de un proyector adicional y de un checkpoint experimental sin evaluacion publicada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion temprana ("early research preview") y no una version final; el propio autor advierte de que no debe tratarse como release oficial.
- Entrenado en menos de 30 minutos en una T4, por lo que la calidad de la fusion multimodal no esta garantizada ni evaluada con benchmarks.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y poco entrenado, es esperable una tasa alta de errores y respuestas inventadas.
- Sesgos conocidos: no documentados, pero hereda los sesgos de LFM2.5-VL-450M y Whisper-small.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con entradas largas.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), heredada del modelo base; es necesario revisar los terminos de LFM1.0 antes de cualquier uso comercial.
- No se documentan soporte de tool calling, agentes, modo thinking ni cuantizaciones; no asumir estas capacidades en produccion.
- El repo tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/Klyra-Omni-540M-Preview
- Modelo base vision-lenguaje: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo base de audio: https://huggingface.co/openai/whisper-small
