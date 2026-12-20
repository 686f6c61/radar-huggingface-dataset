# mradermacher/AAIKR-3.1-mini-Q4_0-QAT-unquantized-i1-GGUF

## Resumen

AAIKR-3.1-mini-Q4_0-QAT-unquantized-i1-GGUF es una cuantización en formato GGUF del modelo base DFveloper/AAIKR-3.1-mini-Q4_0-QAT-unquantized, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 4.647 millones de parámetros (4,65B) etiquetado con la arquitectura gemma4 y entrenado o ajustado para el idioma coreano (`ko`), con licencia Apache 2.0. El repositorio incluye cuantizaciones con imatrix (calibración ponderada) en múltiples niveles de precisión, desde Q2_K hasta Q6_K, además de un fichero imatrix para generar cuantizaciones propias.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4,65B parámetros en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF, con tamaños de fichero que van de 3,1 GB (Q2_K) a 3,9 GB (Q6_K). El nombre del modelo indica que el modelo base se sometió a cuantización consciente del entrenamiento (QAT) a Q4_0 antes de la cuantización final, lo que puede mitigar la pérdida de calidad típica de las cuantizaciones de baja precisión. La model card indica además que se trata de un modelo de visión, cuyos ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (según etiqueta del autor; no se detalla si es transformer denso o MoE) |
| Parametros totales | 4.647.450.147 (~4,65B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponibles cuantizaciones estáticas en el repositorio hermano) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `gemma4` incluida en los metadatos del autor, que sugiere una familia de modelos basada en la arquitectura Gemma de Google, aunque no se confirma si se trata de un transformer denso, una variante MoE o un modelo híbrido. El modelo base se denomina `AAIKR-3.1-mini-Q4_0-QAT-unquantized`, lo que indica que fue entrenado con cuantización consciente del entrenamiento (QAT) a Q4_0 y posteriormente desconectado de esa cuantización ("unquantized") para servir como punto de partida a cuantizaciones posteriores. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de este repositorio concreto es la generación de cuantizaciones GGUF con imatrix (importance matrix), una técnica que pondera los tensores según su importancia para reducir la degradación de calidad en cuantizaciones de baja precisión. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar y ofrece un fichero imatrix (`AAIKR-3.1-mini-Q4_0-QAT-unquantized.imatrix.gguf`, 0,1 GB) para que otros usuarios generen sus propias cuantizaciones. También se menciona que el modelo es de visión y que los ficheros mmproj, si existen, están en el repositorio de cuantizaciones estáticas.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` y el pipeline `text-generation-inference`.
- Capacidad de visión declarada por el autor ("This is a vision model"), aunque los ficheros mmproj no están en este repositorio sino en el de cuantizaciones estáticas.
- Soporte de cuantización con imatrix para inferencia en CPU y GPU con llama.cpp y motores compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con `text-generation-inference`.
- Capacidades multilingües: limitadas al coreano según el campo `language: ko`; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (thinking).

## Casos de uso

- Asistente conversacional en coreano en local: el modelo puede gestionar conversaciones multi-turno en coreano ejecutándose en una GPU de consumo con cuantizaciones Q4_K_M (3,5 GB) o Q5_K_M (3,7 GB), lo que lo hace adecuado para prototipos de chatbots en ese idioma sin depender de la nube.
- Procesamiento de documentos con componente visual: dado que el autor lo declara como modelo de visión, podría emplearse para tareas de descripción de imágenes o extracción de información de capturas, siempre que se descarguen los ficheros mmproj del repositorio estático y se valide la calidad real de la visión.
- Inferencia en entornos sin GPU: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,2 GB) permiten ejecutar el modelo en CPU con llama.cpp, útil para entornos de desarrollo o servidores sin acelerador.
- Generación de texto en pipelines de CI/CD: al ser compatible con `text-generation-inference` y con endpoints, puede integrarse en servicios de generación de texto para pruebas automatizadas o generación de contenido en coreano.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 15 niveles de cuantización más el fichero imatrix, lo que permite a investigadores medir el impacto de la precisión en la perplejidad y la calidad de salida sobre un mismo modelo base.
- Fine-tuning posterior sobre el modelo base: el repositorio base `DFveloper/AAIKR-3.1-mini-Q4_0-QAT-unquantized` en safetensors es el punto de partida adecuado para ajuste fino con transformers o unsloth, y las cuantizaciones GGUF sirven para desplegar el resultado ya ajustado.
- Creación de cuantizaciones propias: el fichero imatrix incluido permite a otros usuarios generar cuantizaciones personalizadas con llama.cpp para optimizar el equilibrio entre tamaño y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,1 GB (Q2_K) y 3,9 GB (Q6_K) solo para los pesos; hay que añadir el espacio del contexto KV, que depende de la longitud de contexto no documentada. Para Q4_K_M (3,5 GB) se recomienda al menos 6-8 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100. El modelo cabe holgadamente en cualquier GPU con 8 GB o más en cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4070 y superiores; también en GPUs de 6-8 GB con cuantizaciones Q3 o Q4 y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), text-generation-inference (etiqueta declarada), y servidores compatibles con GGUF como llama-cpp-python o LM Studio. Para el modelo base en safetensors, transformers y unsloth.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AAIKR-3.1-mini (este) | ~4,65B | no disponible | Apache 2.0 | GGUF / safetensors | Coreano, visión declarada, QAT Q4_0 |
| Gemma 2 2B | ~2,6B | 8K | Gemma Terms | safetensors / GGUF | Multilingüe, sin visión |
| Gemma 2 9B | ~9,2B | 8K | Gemma Terms | safetensors / GGUF | Multilingüe, mayor tamaño |
| Qwen2.5 3B | ~3,1B | 32K | Apache 2.0 | safetensors / GGUF | Multilingüe, sin visión |

La comparativa se ofrece como referencia por tamaño y licencia; no se dispone de datos de rendimiento del modelo AAIKR que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El campo `language: ko` limita el soporte declarado al coreano; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; existe riesgo de alucinación no cuantificado.
- La capacidad de visión se declara en la model card, pero los ficheros mmproj no están en este repositorio, por lo que la inferencia multimodal requiere descargar artefactos adicionales del repositorio estático y validar su funcionamiento.
- La longitud de contexto no está documentada, lo que dificulta planificar el uso en producción con conversaciones largas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda IQ3_XXS o IQ3_S frente a Q3_K_S y Q3_K_M, y Q4_K_M o Q4_K_S como opción equilibrada.
- El modelo base tiene una cuantización QAT a Q4_0 en su nombre; no se documenta si el proceso QAT se completó correctamente ni su impacto real en la calidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base DFveloper/AAIKR-3.1-mini-Q4_0-QAT-unquantized antes de uso comercial, ya que la etiqueta `gemma4` podría implicar términos adicionales de la familia Gemma.
- El repositorio ocupa 50,2 GB por incluir todas las cuantizaciones; para descargar una sola variante conviene usar el fichero concreto en lugar del repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AAIKR-3.1-mini-Q4_0-QAT-unquantized-i1-GGUF
- Modelo base: https://huggingface.co/DFveloper/AAIKR-3.1-mini-Q4_0-QAT-unquantized
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/AAIKR-3.1-mini-Q4_0-QAT-unquantized-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#AAIKR-3.1-mini-Q4_0-QAT-unquantized-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
