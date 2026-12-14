# mradermacher/ninja-v0.2-GGUF

## Resumen

ninja-v0.2-GGUF es la version cuantizada en formato GGUF del modelo ninja-v0.2, desarrollado por el usuario BoghdadyJR y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 772 millones de parametros, derivado de la familia Qwen3.5 (segun los tags de la model card), orientado a tareas de agentes, function calling y uso de herramientas, con soporte para ingles y arabe. La cuantizacion GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp, Ollama y herramientas compatibles.

El modelo se presenta como una destilacion on-policy de una base Qwen3.5, lo que sugiere un entrenamiento enfocado en capacidades de razonamiento agentico y llamada a funciones. Con un tamano de pesos de 772.845.888 parametros y un repositorio de 8,0 GB (que incluye multiples cuantizaciones y ficheros multimodales mmproj), esta pensado para ejecutarse en hardware de consumo.

Su relevancia actual radica en la combinacion de un modelo compacto con capacidades de tool use y soporte bilingue ingles-arabe, publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La disponibilidad de cuantizaciones desde Q2_K hasta f16 ofrece un rango amplio de compromisos entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, segun tags) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es BoghdadyJR/ninja-v0.2, etiquetado como qwen3.5 y entrenado mediante destilacion on-policy. Los tags incluyen "distillation" y "on-policy-distillation", lo que apunta a un proceso de destilacion donde el modelo aprende de las salidas de un modelo mayor o profesor, con correccion sobre las predicciones propias. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La arquitectura subyacente es un transformer, coherente con la familia Qwen3.5, aunque no se especifican detalles como el numero de capas, dimensiones de atencion o si emplea atencion lineal u otras optimizaciones. La presencia de ficheros mmproj (multi-modal supplement) en el repositorio sugiere capacidades multimodales en el modelo base, aunque no se detalla que modalidades concretas soporta.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Soporte de function calling y tool use, segun los tags del modelo.
- Capacidades orientadas a agentes y razonamiento multi-paso (tags "agent").
- Capacidades multimodales indicadas por la presencia de ficheros mmproj (multi-modal supplement), aunque no se especifica que modalidades.
- Destilacion on-policy como tecnica de entrenamiento, orientada a mejorar el comportamiento agentico.
- No se documentan capacidades especificas de vision, audio o modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con llamada a herramientas: el modelo puede integrarse en flujos donde deba decidir que funcion invocar y con que argumentos, gracias a su entrenamiento en function calling y tool use.
- Asistentes conversacionales bilingues ingles-arabe: su soporte para ambos idiomas permite desplegar chatbots que atiendan usuarios en estas dos lenguas sin necesidad de modelos separados.
- Despliegue en dispositivos de borde o hardware de consumo: con cuantizaciones desde 0,5 GB (Q2_K) hasta 0,9 GB (Q8_0), puede ejecutarse en equipos con poca VRAM o incluso en CPU mediante llama.cpp.
- Prototipado rapido de agentes: al ser un modelo compacto y con licencia Apache 2.0, es adecuado para experimentar con pipelines de agentes y evaluar comportamientos antes de escalar a modelos mayores.
- Integracion en entornos con restricciones de privacidad: al poder ejecutarse localmente con GGUF, permite procesar datos sensibles sin enviarlos a servicios en la nube.
- Educacion e investigacion en destilacion on-policy: el modelo sirve como caso de estudio de tecnicas de destilacion aplicadas a modelos de menos de 1.000 millones de parametros.
- Generacion de codigo asistida en entornos ligeros: aunque no se documenta explicitamente su rendimiento en codigo, su naturaleza de modelo conversacional con tool use permite integrarlo en asistentes de edicion basicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB para cuantizaciones Q2_K a Q4_K_M; 0,7 GB para Q5 y Q6; 0,9 GB para Q8_0; 1,7 GB para f16. Los ficheros mmproj anaden 0,2-0,3 GB si se usan capacidades multimodales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones mas pequenas; para f16 se recomienda al menos 2-3 GB. No se requieren GPUs de datacenter (A100, H100) para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ninja-v0.2-GGUF | 772,8 M | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B (base referenciada) | ~0,8 B | no disponible | Apache 2.0 (segun license_link) | Hugging Face |
| Modelos compactos de agentes (p. ej. variantes Qwen pequeñas) | ~0,5-1 B | no disponible | variable | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El modelo se posiciona en la categoria de modelos sub-1.000 millones de parametros orientados a agentes y tool use, con la particularidad de su soporte bilingue ingles-arabe.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo destilado de Qwen3.5 y entrenado con datos no detallados, puede heredar sesgos de su modelo profesor y del dataset de destilacion.
- Riesgo de alucinacion: presente en modelos de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto o idioma: solo se declaran ingles y arabe; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base (Qwen3.5-0.8B) enlazada en la model card.
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada. No hay benchmarks publicados que respalden su rendimiento. Las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Los ficheros mmproj sugieren capacidades multimodales, pero no se documenta su funcionamiento ni calidad; deben validarse antes de usarlos en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/ninja-v0.2-GGUF
- Modelo base: https://huggingface.co/BoghdadyJR/ninja-v0.2
- Licencia del modelo base referenciada: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#ninja-v0.2-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
