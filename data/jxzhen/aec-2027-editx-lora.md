# jxzhen/aec-2027-editx-lora

## Resumen

El modelo `jxzhen/aec-2027-editx-lora` es un adaptador LoRA para edición de audio, desarrollado por Jianxi Zheng para la pista de agentes (Agent Track) del ICASSP 2027 Audio Editing Challenge. No se trata de un modelo de lenguaje completo, sino de un conjunto de pesos de bajo rango que se monta sobre la base `stepfun-ai/Step-Audio-EditX`, un modelo multimodal de audio de StepFun. El adaptador aprende a transformar la representación acústica discreta de un audio de entrada según una instrucción de edición, en este caso restringida a cuatro emociones: miedo, alegría, tristeza e ira.

El problema que aborda es la edición controlada de voz: dado un fragmento de habla y una orden textual, producir una versión editada coherente con esa orden. El autor emplea una estrategia de autodestilación: el propio modelo base sintetiza en línea los objetivos de entrenamiento a partir de pares (audio fuente, instrucción), y sobre esas muestras se ajusta el LoRA. El conjunto de datos efectivo es muy reducido: 12 pares de edición derivados de 60 audios de LibriSpeech dev-clean, con 24 pasos de entrenamiento y rango r=16.

La relevancia del artefacto es fundamentalmente procedimental y de competición: documenta de forma explícita la fecha de publicación (28 de septiembre de 2026), los checksums SHA-256 y la cadena de custodia de los pesos, requisitos impuestos por la organización para validar que todos los componentes de un agente estaban disponibles públicamente antes del 1 de octubre de 2026. No hay resultados de evaluación ni garantías de calidad más allá de su idoneidad como entrega de concurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base `stepfun-ai/Step-Audio-EditX`; el modelo base es un transformer multimodal de audio |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el número de parámetros del LoRA no se declara) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la configuración de entrenamiento usa max_seq=1280) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el modelo base se carga en bfloat16) |
| Idiomas soportados | inglés (en) y chino (zh) según los metadatos; el entrenamiento efectivo se realizó sobre habla inglesa de LibriSpeech |
| Licencia | Apache 2.0, con NOTICE de atribución y las restricciones de uso del modelo base aplicables al derivado |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json` en `weights/files/`), con manifiesto `MANIFEST.json` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, entrenado con tasa de aprendizaje 1e-4 durante 8 épocas de 3 pasos cada una (24 pasos en total) y una longitud máxima de secuencia de 1280. El adaptador se aplica sobre `stepfun-ai/Step-Audio-EditX`, que aporta el tokenizador de audio, el codificador acústico discreto y el vocoder CosyVoice-300M-25Hz necesarios para la inferencia de extremo a extremo. La tarea aprendida es predecir la codificación acústica discreta del audio editado.

El entrenamiento sigue un esquema de autodestilación: el profesor es el propio modelo base, que genera en línea el audio objetivo para cada par (fuente, instrucción). El pool de fuentes consta de 68 audios, 60 de ellos del subconjunto dev-clean de LibriSpeech (16 kHz, 1,5 a 15 s, licencia CC BY 4.0) y el resto ejemplos incluidos en el repositorio del modelo base. De ese pool, el LoRA se ajustó realmente con 12 pares de edición de tipo emocional (fear, happy, sad, angry). El código de entrenamiento no se publica en el repositorio; el autor prevé entregar a la organización un paquete reproducible en Docker con semilla fija 20260928 para la comprobación de reproducibilidad del 7 de diciembre de 2026.

## Capacidades

- Edición de audio orientada a instrucciones: modifica la emoción de un fragmento de habla hacia miedo, alegría, tristeza o ira.
- Generación de audio condicionada por el modelo base, a través de la representación acústica discreta que produce el adaptador.
- Integración con el pipeline de `Step-Audio-EditX`: tokenizador de audio, modelo base y vocoder CosyVoice-300M-25Hz.
- Soporte multilingüe declarado (inglés y chino) por herencia del modelo base, aunque el ajuste se hizo solo con habla inglesa.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni modo de pensamiento.
- No se declaran capacidades de agente más allá de su uso como componente dentro de un agente de la competición.

## Casos de uso

- Participación en el Agent Track del ICASSP 2027 Audio Editing Challenge: el adaptador se integra como componente de edición de emoción dentro de un agente que recibe instrucciones y audios y produce la edición solicitada, cumpliendo el requisito de publicación previa al 1 de octubre de 2026.
- Investigación en autodestilación para edición de audio: sirve como referencia reproducible de un LoRA entrenado con objetivos sintetizados por el propio modelo base, útil para estudiar la viabilidad de esta técnica con muy pocos datos.
- Prototipado de edición emocional de locuciones: dado un clip corto de habla leída en inglés, se puede probar la conversión de neutral a miedo, alegría, tristeza o ira para experimentos de percepción.
- Evaluación de cadenas de custodia y reproducibilidad: el manifiesto de pesos y los checksums permiten auditar la integridad de los artefactos en flujos de revisión académica.
- Docencia y demostraciones sobre adaptadores PEFT: el ejemplo mínimo de carga con `transformers` y `peft` sirve para ilustrar cómo montar un adaptador sobre un modelo base multimodal sin redistribuir sus pesos.
- Base para futuros ajustes: el adaptador puede servir como punto de partida para ampliar el conjunto de instrucciones de edición (ritmo, timbre, estilo) en trabajos posteriores, siempre que se respeten las restricciones de uso del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se realizaron pruebas de escucha humana ni se declaran métricas de evaluación, y que no se establece comparación con ninguna línea base oficial.

## Requisitos de hardware

- VRAM estimada para el adaptador: inferior a 1 GB en safetensors (el repositorio completo ocupa 0,1 GB); el consumo real lo determina el modelo base `Step-Audio-EditX` y el vocoder CosyVoice-300M-25Hz.
- VRAM para el conjunto completo: no disponible; depende de la carga del modelo base en bfloat16 y de sus componentes de audio, no cuantificada en la documentación.
- GPU recomendadas: no disponible; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Viabilidad en GPU de consumo: no disponible; el adaptador por sí solo es trivial, pero el modelo base y el vocoder condicionan el requisito real.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `trust_remote_code=True`, tal como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jxzhen/aec-2027-editx-lora` | LoRA sobre Step-Audio-EditX | no disponible (adaptador de 0,1 GB) | no disponible | Apache 2.0 | Hugging Face y GitHub Release v1.0 |
| `stepfun-ai/Step-Audio-EditX` (modelo base) | Modelo multimodal de audio | no disponible en la información proporcionada | no disponible | Apache 2.0 para el código; campo de licencia del modelo vacío | Hugging Face |
| Alternativas de edición de audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 12 pares de edición y 24 pasos: la cobertura es mínima y no garantiza generalización a otras emociones, hablantes o condiciones acústicas.
- Restringido a habla inglesa de LibriSpeech dev-clean; no se garantiza su funcionamiento en chino, en audio con ruido ni en escenarios multihablante, pese a que los metadatos declaren en y zh.
- Sin evaluación: no hay pruebas de escucha humana ni métricas objetivas, por lo que no puede afirmarse ninguna calidad de edición.
- Riesgo de alucinación acústica: al ser un modelo generativo, puede producir artefactos o alteraciones no solicitadas en el audio editado.
- Sesgos: la fuente es habla leída de dominio público, con posibles sesgos de acento, género y estilo propios de LibriSpeech.
- Restricciones de uso: prohibido el clonado de voz no autorizado, la suplantación de identidad, el fraude y cualquier uso engañoso; las limitaciones del modelo base se aplican también al derivado.
- Licencia: Apache 2.0 para el adaptador, con la advertencia de que los productos de destilación o ajuste son obras derivadas y su distribución puede quedar sujeta a la licencia del modelo base, cuyo campo de licencia está vacío y cuyo archivo LICENSE no existe en el repositorio.
- Integridad: cualquier conversión de formato altera los checksums; la organización exige conservar los pesos originales y notificar previamente cualquier conversión.
- Uso previsto limitado a la competición y a la investigación académica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jxzhen/aec-2027-editx-lora
- Commit de publicación (evidencia temporal): https://huggingface.co/jxzhen/aec-2027-editx-lora/commit/b6d1621d583e6109ccc09f3e2dbe67b8d1820494
- GitHub Release v1.0: https://github.com/jxzhen/aec-2027-editx-lora/releases/tag/v1.0
- Modelo base Step-Audio-EditX: https://huggingface.co/stepfun-ai/Step-Audio-EditX
- Corpus LibriSpeech (OpenSLR SLR12): https://www.openslr.org/12
