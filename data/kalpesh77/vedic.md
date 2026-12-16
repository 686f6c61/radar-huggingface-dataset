# kalpesh77/Vedic

## Resumen

Vedic (वेदिक) es un repositorio publicado por el usuario kalpesh77 bajo el identificador `kalpesh77/Vedic` y licencia Apache 2.0, etiquetado con los idiomas maratí (mr) e inglés (en). A pesar de la denominación "modelo" y de las etiquetas de Hugging Face, la model card describe una biblioteca de Python —no un modelo de lenguaje con pesos entrenados— que combina conceptos del conocimiento védico con lógica computacional moderna.

La biblioteca se organiza en cuatro módulos (`shabda`, `chetana`, `spanda` y `nyaya`) que realizan análisis fonético de texto en maratí, clasificación de nodos mediante percentiles dinámicos (TattvaMapper), comprobación de resonancia a frecuencias de 432 Hz y 538,56 Hz, y reconstrucción de capas. El repositorio ocupa 0,2 GB, pero no se documenta ningún checkpoint de red neuronal, arquitectura transformer, tokenizador ni proceso de entrenamiento.

Su relevancia es limitada en el contexto de IA open source: se trata de un proyecto experimental o de nicho sin descargas ni interacciones registradas, y no debe confundirse con un LLM utilizable para generación de texto. Se incluye en esta ficha para dejar constancia de sus especificaciones reales y evitar expectativas erróneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe una biblioteca de Python, no una red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Maratí (mr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (sin ficheros de pesos documentados; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

No se documenta ninguna arquitectura de modelo (transformer, MoE, SSM ni híbrida) ni proceso de entrenamiento con tokens, datasets o técnicas de alineación como RLHF o DPO. La model card describe exclusivamente una biblioteca de Python con cuatro módulos:

- `shabda`: motor de palabras y fonética, con análisis de oraciones en maratí mediante `VedicLanguageEngine.vakya_vishleshan`.
- `chetana`: núcleo de "consciencia" con reglas lógicas ("prohibición del 0", "aceptación de π") y un `TattvaMapper` de clasificación basada en percentiles dinámicos (p25, p50, p75, máximo).
- `spanda`: comprobación de resonancia a 432 Hz y 538,56 Hz mediante `om_resonance_check`.
- `nyaya`: reconstrucción de capas ("आवरण").

El proyecto menciona el uso de datos en formato Parquet (`vedic_master.parquet`) y clasificación de nodos según métricas como frecuencia (10 kHz-27 kHz), recuento de aristas y flujo neto. No hay innovaciones técnicas propias de modelos generativos (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Análisis fonético y de oraciones en maratí en modo offline (`vakya_vishleshan`).
- Clasificación de nodos mediante percentiles dinámicos que devuelve etiquetas de chakra, kosha y prana (por ejemplo, `{'chakra': 'अनाहत/विशुद्ध', 'kosha': 'मनोमय', 'prana': 'समान'}`).
- Comprobación de resonancia a frecuencias específicas (432 Hz, 538,56 Hz) con `om_resonance_check`.
- Reconstrucción de capas mediante el módulo `nyaya`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Procesamiento lingüístico de maratí: uso de `VedicLanguageEngine` para segmentar y analizar oraciones en maratí en aplicaciones educativas o de investigación filológica, aprovechando su funcionamiento offline.
- Clasificación experimental de datos por percentiles: aplicar `TattvaMapper` a conjuntos de datos numéricos (energía, recuento de aristas, flujo neto) para asignar etiquetas categóricas según umbrales p25/p50/p75.
- Análisis de resonancia en proyectos de audio: emplear `om_resonance_check` para verificar si una frecuencia dada coincide con los valores de referencia de 432 Hz o 538,56 Hz.
- Prototipado de lógica simbólica personalizada: usar las reglas de `chetana` ("prohibición del 0", "aceptación de π") como base para experimentos de razonamiento simbólico.
- Docencia y divulgación: ilustrar la intersección entre terminología védica (kosha, prana, chakra) y programación en Python en talleres o cursos.
- Reconstrucción de capas en pipelines de datos: emplear `nyaya` para reensamblar estructuras por capas en flujos de procesamiento propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de modelo que cargar; la biblioteca es código Python).
- GPU recomendadas: no aplica; el proyecto no requiere GPU según la documentación.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: instalación como biblioteca de Python (`from shabda import VedicLanguageEngine`, `from chetana import TattvaMapper`, `from spanda import om_resonance_check`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje comparable con LLM de su tamaño o tarea; no se han identificado alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni dispone de pesos entrenados; la etiqueta "modelo" en Hugging Face puede inducir a confusión.
- Documentación únicamente en maratí, lo que limita su uso a lectores de ese idioma.
- Sin descargas ni interacciones registradas (0 descargas, 0 likes), lo que indica ausencia de validación por la comunidad.
- Sin benchmarks, sin arquitectura declarada y sin proceso de entrenamiento verificable.
- Las reglas de `chetana` ("prohibición del 0", "aceptación de π") y las frecuencias de resonancia son afirmaciones del autor sin respaldo técnico documentado.
- Licencia Apache 2.0: permite uso comercial, pero al no existir un modelo entrenado, la restricción práctica es sobre el código de la biblioteca.
- Riesgo de alucinación: no aplica al no ser un modelo generativo; el riesgo es de expectativas incorrectas sobre sus capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/kalpesh77/Vedic
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
