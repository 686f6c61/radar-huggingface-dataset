# Navneeth017/Llama-3.2-1B-Malayalam-Cultural-SFT

## Resumen

Llama-3.2-1B-Malayalam-Cultural-SFT es un ajuste fino supervisado (SFT) completo del modelo base meta-llama/Llama-3.2-1B, desarrollado por Navneeth017 en el marco de un estudio academico presentado en SPELLL 2026 sobre modelos de lenguaje en malayalam. El modelo se entrena sobre un corpus de instrucciones centrado en la cultura de Kerala, con 75.239 ejemplos de entrenamiento repartidos en diez dominios culturales (cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda).

Con 1.235.814.400 parametros y una arquitectura transformer decoder-only de tipo Llama, el modelo busca instalar estilo, pureza de escritura y registro en malayalam, ademas de conocimientos culturales especificos de Kerala. Es relevante como ejemplo de adaptacion de un modelo pequeno (1B) a un idioma de bajos recursos mediante SFT completo, sin adaptadores, y como caso de estudio sobre los limites de esta tecnica: segun el propio autor, la ganancia en conocimiento cultural factual es solo parcial y el modelo no debe usarse como fuente de informacion factual.

La ficha se basa exclusivamente en la informacion publicada en el Hub y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 (1,24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 1.536 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar de la familia Llama, pero no se documenta en la ficha) |
| Idiomas soportados | Malayalam (ml) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B, un transformer decoder-only denso de 1,24B parametros con tokenizador Byte-BPE (1,61 tokens por caracter malayalam segun la model card). El ajuste fue completo (full fine-tuning, sin adaptadores LoRA ni similares) sobre un corpus de instrucciones de cultura de Kerala: 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, distribuidos en diez dominios (cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda).

Hiperparametros declarados: learning rate 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, batch efectivo 16, longitud de secuencia 1.536, perdida con mascara de prompt (completion-only), precision bf16, AdamW de 8 bits y semilla 42. La misma receta se aplico a los nueve modelos del estudio. No se menciona RLHF, DPO ni entrenamiento con refuerzo. El modelo base no tiene plantilla de chat nativa, por lo que el SFT uso un formato de texto plano con etiquetas especiales `<|system|>`, `<|user|>` y `<|assistant|>` que debe replicarse en inferencia.

## Capacidades

- Generacion de texto en malayalam con estilo y registro ajustados al corpus de SFT.
- Instalacion de pureza de escritura y registro en malayalam (mejoras medidas en las metricas automaticas de estilo del estudio).
- Respuesta a instrucciones en el formato de tres turnos system/user/assistant definido por el autor.
- Conocimiento cultural parcial sobre Kerala en los diez dominios del corpus (cocina, festivales, artes, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue: solo malayalam declarado en los metadatos; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Generacion de texto en malayalam con registro culto: el modelo puede redactar respuestas en malayalam con estilo y pureza de escritura mejorados respecto al base, util como componente de generacion en aplicaciones de contenido editorial en ese idioma, siempre con revision humana.
- Prototipos de asistentes conversacionales en malayalam: replicando el formato system/user/assistant del SFT, puede gestionar turnos simples de conversacion en malayalam para demos academicas o pruebas de concepto.
- Investigacion sobre SFT en idiomas de bajos recursos: sirve como punto de partida reproducible (receta, hiperparametros y corpus documentados) para estudiar el efecto del SFT en fluidez, estilo y conocimiento cultural.
- Generacion de material didactico sobre cultura de Kerala con supervision humana: puede producir borradores sobre temas de los diez dominios del corpus, que un experto debe validar antes de publicar, dado que el propio autor advierte de que no es fiable como fuente factual.
- Evaluacion de metricas de estilo en malayalam: el modelo y su bateria de 96 sondas permiten reproducir experimentos de pureza, coherencia, adherencia y BPC en un entorno controlado.
- Base para experimentos de destilacion o adaptacion adicional: al ser un checkpoint de 1,24B en safetensors y transformers, puede servir como inicializacion para nuevos ajustes en dominios especificos de Kerala o para comparar tecnicas de fine-tuning.
- Despliegue ligero en entornos con recursos limitados: su tamano de 1,24B permite inferencia en GPU de consumo o incluso CPU con cuantizacion, aunque no se documentan recetas concretas en la ficha.

## Benchmarks y rendimiento

La model card reporta resultados del articulo asociado, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen). Se presentan tal cual:

| Metrica | Base → SFT | Delta [IC 95%] | p (Holm) |
|---|---|---|---|
| Puntuacion humana de contenido (0-3), 33 sondas de Kerala | 0,00 → 0,64 | +0,64 [0,39; 0,91] | <0,001 |
| Utilizabilidad (%) | 0 → 12 | No disponible | No disponible |

| Metrica automatica (bateria de 96 sondas) | Delta base → SFT |
|---|---|
| Pureza (Purity) | +0,02 |
| Coherencia (Coherence) | +0,21 |
| Adherencia (Adherence) | +0,23 |
| BPC | +0,34* |

\* El propio autor indica que los deltas positivos de BPC en Llama reflejan un artefacto de deflacion por respuestas cortas del modelo base (ver articulo).

Hallazgo principal declarado: el SFT instala de forma fiable estilo, pureza de escritura y registro en malayalam, pero solo produce ganancias parciales en conocimiento cultural; incluso el mejor modelo del estudio promedia 1,18/3 y la mayoria de las salidas no son utilizables como respuestas factuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano (1,24B parametros), en bf16/fp16 serian aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el requisito seria menor, pero no se documenta en la ficha.
- GPU recomendadas: no se especifican en la informacion proporcionada.
- GPU de consumo: por tamano, el modelo es compatible con GPU de consumo con al menos ~4-6 GB de VRAM en bf16 y menos con cuantizacion; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints compatibles (etiquetas del Hub). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan solo caracteristicas estructurales verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-Malayalam-Cultural-SFT | 1,24B | No disponible | Llama 3.2 Community License | Hugging Face (Navneeth017) |
| meta-llama/Llama-3.2-1B (base) | 1,24B | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face (Meta) |
| Otros modelos malayalam del estudio SPELLL 2026 | No disponible | No disponible | No disponible | No disponible |

La comparativa de rendimiento frente a alternativas no puede realizarse con los datos disponibles; el articulo del estudio evalua nueve modelos con la misma receta, pero sus resultados individuales no se incluyen en la model card.

## Limitaciones y advertencias

- El propio autor advierte explicitamente: no confiar en este modelo para informacion factual. La puntuacion humana media de contenido es 0,64/3 y solo el 12% de las salidas son utilizables.
- Riesgo alto de alucinacion en preguntas culturales o factuales sobre Kerala: el SFT mejora estilo y registro, no la exactitud.
- Sesgos conocidos: no documentados en la informacion proporcionada; el corpus se limita a diez dominios culturales de Kerala y puede sobrerrepresentar ciertas perspectivas.
- Limitacion idiomatica: solo malayalam (ml) declarado; no se documenta calidad en otros idiomas ni en variantes regionales.
- Longitud de contexto: no documentada en la ficha; el entrenamiento uso secuencias de 1.536 tokens, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta sujeto a los terminos de Meta y a la politica de uso aceptable. El modelo fue modificado respecto al base.
- Formato de prompt obligatorio: no hay plantilla de chat nativa; usar otro formato puede degradar la calidad de las respuestas.
- Caveat de evaluacion: los deltas positivos de BPC en Llama se atribuyen a un artefacto de deflacion por respuestas cortas del base, segun el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Llama-3.2-1B-Malayalam-Cultural-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
- Licencia Llama 3.2 y politica de uso aceptable: referenciados en el repositorio como `LICENSE.txt` y `USE_POLICY.md` (no se proporcionan URL directas en la informacion disponible).
