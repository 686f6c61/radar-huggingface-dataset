# mradermacher/Amoeba-2B-i1-GGUF

## Resumen

Amoeba-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo base Amoeba-2B, publicada por el usuario mradermacher, especializado en la generación de cuantizaciones con imatrix para la comunidad de llama.cpp. El modelo original, Amoeba-2B, lo desarrolla leexamp y está etiquetado como un modelo pequeño orientado a decodificación especulativa (speculative decoding) y como small language model (SLM). Esta ficha describe la versión cuantizada, que es la que se distribuye en este repositorio.

El modelo base cuenta con 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. La relevancia de este repositorio radica en que ofrece el modelo en formatos GGUF optimizados con imatrix (tabla de importancia), lo que permite ejecutarlo en hardware de consumo con pérdidas de calidad controladas, algo especialmente útil para un modelo pensado como draft model en pipelines de decodificación especulativa.

La model card del repositorio no documenta la arquitectura interna del modelo base, la longitud de contexto ni los datos de entrenamiento. Toda la información técnica disponible se limita a los parámetros, la licencia, el idioma declarado (inglés) y el conjunto de cuantizaciones ofrecidas, que van desde IQ1_S (~0,8 GB) hasta Q6_K (~2,2 GB).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como small language model y speculative-decoding) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Amoeba-2B en la documentación proporcionada. Las etiquetas del repositorio lo identifican como "small-language-model" y "speculative-decoding", lo que sugiere que está diseñado para servir como modelo borrador (draft) en esquemas de decodificación especulativa junto a un modelo mayor, o bien como un SLM autónomo de baja latencia. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción tuning.

La contribución técnica de este repositorio concreto es la cuantización con imatrix (importance matrix), un método que calcula la importancia de cada tensor a partir de estadísticas de activación sobre un corpus de calibración, mejorando la calidad de las cuantizaciones de baja precisión frente a las cuantizaciones estáticas equivalentes. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y que las i1-Q6_K son prácticamente equivalentes a las Q6_K estáticas. También se incluye el fichero imatrix (`Amoeba-2B.imatrix.gguf`, 0,1 GB) para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto en inglés: el modelo declara únicamente el idioma inglés en sus metadatos.
- Decodificación especulativa: etiqueta explícita del repositorio; el modelo está pensado para acelerar la inferencia de un modelo mayor actuando como draft model.
- Modelo pequeño de propósito general (SLM): adecuado para tareas de generación de texto de baja latencia en entornos con recursos limitados.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking en la información disponible.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Decodificación especulativa en producción: usar Amoeba-2B como modelo borrador que propone tokens candidatos verificados por un modelo mayor, reduciendo la latencia de generación en pipelines de llama.cpp con soporte de speculative decoding.
- Inferencia en dispositivos de borde: con cuantizaciones de 0,8 a 1,7 GB, el modelo cabe en Raspberry Pi, móviles de gama alta o mini-PC sin GPU dedicada, permitiendo generación de texto local en inglés.
- Prototipado rápido y pruebas de concepto: la cuantización i1-Q4_K_M (1,7 GB) ofrece un equilibrio razonable entre tamaño y calidad para validar ideas antes de escalar a modelos mayores.
- Generación de texto en inglés de baja latencia: tareas como autocompletado, resumen corto o clasificación de texto donde el coste por token es crítico y la calidad de un modelo de 2,5 B es suficiente.
- Experimentación académica con cuantización: el fichero imatrix y el amplio rango de cuantizaciones permiten estudiar el impacto de la precisión en la calidad de un modelo de 2,5 B.
- Despliegue en entornos con memoria muy restringida: las variantes IQ2 e IQ3 (0,9 a 1,5 GB) permiten ejecutar el modelo en GPUs de 2 GB o en CPU con RAM limitada, aceptando una pérdida de calidad mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~0,8 GB (i1-IQ1_S) hasta ~2,2 GB (i1-Q6_K); la recomendada i1-Q4_K_M ocupa ~1,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; en GPUs de datacenter (A100, H100) el modelo es sobredimensionado para el hardware, pero puede usarse como draft model en pipelines especulativos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints. No se documenta soporte explícito de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a parámetros y licencia:

| Modelo | Parámetros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Amoeba-2B (esta ficha) | ~2,5 B | no disponible | Apache 2.0 | GGUF (i1), safetensors en el base |
| Alternativas de ~2-3 B | no disponible | no disponible | no disponible | no disponible |

No disponible: no se han identificado en la información proporcionada modelos comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado principalmente en inglés, es esperable un sesgo lingüístico y cultural hacia ese idioma.
- Riesgo de alucinación: no cuantificado en la documentación; como modelo de 2,5 B, la fiabilidad factual es limitada en comparación con modelos mayores.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original (leexamp/Amoeba-2B), que según los metadatos también es Apache 2.0.
- El repositorio no incluye información sobre tool calling ni formato de chat, por lo que su integración en pipelines de agentes requeriría validación empírica.
- Las fechas de creación y actualización del repositorio (2026) no son coherentes con el estado actual; conviene tratar los metadatos temporales con cautela.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Amoeba-2B-i1-GGUF
- Modelo base: https://huggingface.co/leexamp/Amoeba-2B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Amoeba-2B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Amoeba-2B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
