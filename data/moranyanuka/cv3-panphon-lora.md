# moranyanuka/cv3-panphon-lora

## Resumen
`moranyanuka/cv3-panphon-lora` es un adaptador LoRA de investigación publicado por Moran Yanuka que condiciona el modelo de texto a voz Fun-CosyVoice3-0.5B-2512 con características fonológicas PanPhon. En lugar de alimentar al modelo de lenguaje con tokens de texto, la entrada fonética se representa como filas de 24 características PanPhon por fonema, proyectadas linealmente al espacio de embeddings del LM. El adaptador LoRA tiene rango 32 en todas las proyecciones de atención y MLP del LM.

El modelo se publica junto al artículo "Phonological Interference in Multilingual Speech Models" (arXiv:2610.11275) como uno de los modelos estudiados, y forma parte de un conjunto más amplio que incluye subespacios y sondas en `moranyanuka/phonological-interference-subspaces`. Se entrenó durante una época sobre IPAPack++ en 16 idiomas, con el objetivo de estudiar la interferencia fonológica en habla con alternancia de idiomas (code-switching).

Es relevante como herramienta de análisis del comportamiento fonético en modelos TTS multilingües, no como un sistema de producción: el autor indica explícitamente que no se ha evaluado en naturalidad, robustez ni seguridad, y que no está pensado para uso desplegado. El repositorio ocupa 0,1 GB y contiene `adapter.safetensors` y `adapter.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32 en proyecciones de atención y MLP) + proyección lineal de 24 características PanPhon por fonema sobre Fun-CosyVoice3-0.5B-2512 |
| Parámetros totales | No disponible (el modelo base Fun-CosyVoice3-0.5B-2512 tiene ~0,5B; tamaño del adaptador no especificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 16 idiomas (entrenado sobre IPAPack++); sin lista explícita en la información disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter.safetensors`) + configuración JSON (`adapter.json`) |

## Arquitectura y entrenamiento
El adaptador modifica el modelo base Fun-CosyVoice3-0.5B-2512, un TTS de aproximadamente 0,5B de parámetros. La innovación consiste en sustituir los tokens de texto por características PanPhon: cada fonema en IPA se representa como un vector de 24 características PanPhon, proyectado linealmente al espacio de embeddings del LM. Sobre esas representaciones se aplica un LoRA de rango 32 en todas las proyecciones de atención y MLP del modelo de lenguaje.

El entrenamiento se realizó durante una época sobre IPAPack++ en 16 idiomas, en el marco del estudio "Phonological Interference in Multilingual Speech Models". No se detallan en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Los subespacios de idioma y las sondas asociadas al modelo se publican en `moranyanuka/phonological-interference-subspaces` (`bases/cv3`, `probes/cv3`).

## Capacidades
- Síntesis de voz condicionada por características fonológicas PanPhon en lugar de tokens de texto.
- Manejo de entrada en IPA: cada fonema se representa como una fila de 24 características PanPhon.
- Entrenamiento multilingüe sobre 16 idiomas (IPAPack++), orientado a habla con alternancia de idiomas.
- Uso como sujeto de estudio de interferencia fonológica en modelos de habla multilingües.
- No se documentan capacidades de tool calling, agentes, visión ni multimodalidad adicional.
- Capacidad de análisis: resistencia y comportamiento fonético observables mediante los subespacios y sondas publicados.

## Casos de uso
- Investigación en interferencia fonológica: usar el adaptador como modelo experimental para estudiar cómo las representaciones PanPhon afectan al comportamiento del LM en habla multilingüe y code-switched, comparando con el modelo base en los mismos datos.
- Análisis de subespacios de idioma: cargar los ficheros `bases/cv3` y `probes/cv3` de `moranyanuka/phonological-interference-subspaces` para inspeccionar la representación de idioma en el LM condicionado por características fonológicas.
- Reproducción de experimentos del artículo: emplear el adaptador para replicar los resultados de arXiv:2610.11275 sobre interferencia fonológica en TTS.
- Evaluación de representaciones fonéticas en TTS: comparar la fidelidad de consonantes y vocales entre la entrada de texto habitual y la entrada PanPhon para estudiar el impacto en la pronunciación.
- Experimentos con IPA y fonética computacional: usar el modelo para probar hipótesis sobre cómo el LM procesa rasgos fonéticos discretos (punto de articulación, sonoridad, modo, etc.) en la generación de voz.
- Desarrollo de metodologías de probing en modelos de voz: entrenar y validar sondas lineales sobre las representaciones internas del LM para correlacionar características PanPhon con activaciones.
- Prototipado académico de sistemas de TTS controlables: usar el condicionamiento por rasgos como punto de partida para experimentos de control fonético en entornos de laboratorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no se ha evaluado en naturalidad, robustez ni seguridad.

## Requisitos de hardware
- VRAM estimada: el modelo base tiene ~0,5B de parámetros; en cuantizaciones de 8 bits o 16 bits la inferencia cabe en GPUs de gama media, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (~0,5B), una RTX 4090, una A100 o una H100 son suficientes en principio, pero no hay datos de despliegue verificados.
- En GPU de consumo: previsiblemente sí, dado el tamaño del base (~0,5B), pero no confirmado en la información disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el adaptador se distribuye en safetensors y se carga sobre Fun-CosyVoice3-0.5B-2512).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se proporcionan en la información disponible resultados comparativos con otros modelos. Como referencia de categoría, el modelo base es Fun-CosyVoice3-0.5B-2512 (TTS de ~0,5B parámetros, Apache-2.0), pero no hay benchmarks comparativos ni diagramas de rendimiento disponibles para establecer comparaciones cuantitativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `moranyanuka/cv3-panphon-lora` | Base ~0,5B (adaptador de tamaño no especificado) | No disponible | Apache-2.0 | Hugging Face |
| `FunAudioLLM/Fun-CosyVoice3-0.5B-2512` | ~0,5B | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Modelo de investigación: el autor indica que no se ha evaluado en naturalidad, robustez ni seguridad, y que no está destinado a uso desplegado.
- No se recomienda para clonar voces de personas; solo deben usarse voces de referencia (prompt voices) sobre las que se tenga derecho legal de uso.
- El adaptador solo cubre una época de entrenamiento sobre IPAPack++ en 16 idiomas; no hay datos sobre cobertura ni calidad fuera de esos idiomas.
- Riesgo de alucinación y artefactos de pronunciación: al no haber evaluación de robustez ni de naturalidad, no hay garantías de calidad en producción.
- Sesgos: no se documentan sesgos conocidos, pero al tratarse de un modelo de investigación sin evaluación de seguridad, deben asumirse sesgos posibles en los datos de IPAPack++.
- Restricciones de licencia: Apache-2.0 permite uso comercial según la licencia, pero el propio autor excluye explícitamente el uso desplegado del modelo.
- Compatibilidad: al depender de Fun-CosyVoice3-0.5B-2512 y de la proyección PanPhon, cualquier cambio en el modelo base puede invalidar el adaptador.
- Idiomas: no se ha publicado la lista concreta de idiomas cubiertos por IPAPack++, solo el número total (16).

## Enlaces
- [Hugging Face: moranyanuka/cv3-panphon-lora](https://huggingface.co/moranyanuka/cv3-panphon-lora)
- [arXiv:2610.11275 - Phonological Interference in Multilingual Speech Models](https://arxiv.org/abs/2610.11275)
- [Project Page](https://moranyanuka.github.io/phonological-interference/)
- [Código (directorio tts/)](https://github.com/moranyanuka/phonological-interference-code)
- [Subespacios y sondas: moranyanuka/phonological-interference-subspaces](https://huggingface.co/moranyanuka/phonological-interference-subspaces)
- [Modelo base: FunAudioLLM/Fun-CosyVoice3-0.5B-2512](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
