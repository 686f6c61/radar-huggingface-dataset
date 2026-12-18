# mradermacher/Hey-Function-270M-GGUF

## Resumen

Hey-Function-270M es un modelo de lenguaje de 268.098.176 parametros (aproximadamente 270M) orientado a function calling y tool use, publicado originalmente por el usuario thantzinphyo y cuantizado a GGUF por mradermacher. Su arquitectura se basa en la familia Gemma (etiquetado como gemma y gemma3 en los metadatos), y esta especializado en tareas de invocacion de funciones, uso de herramientas y razonamiento multi-turno en entornos on-device, con enfasis en acciones moviles y soporte para birmano y ingles con code-switching.

La relevancia del modelo radica en su tamano reducido (270M parametros), que permite ejecutarlo en dispositivos de borde, navegadores mediante WebGPU y transformers.js, o en GPUs de consumo con requisitos minimos de memoria. El repositorio cuantizado ofrece 12 variantes GGUF desde Q2_K hasta f16, con tamanos que van de 0,3 GB a 0,6 GB, lo que facilita su despliegue en entornos con recursos limitados.

La ficha se centra en la version GGUF cuantizada por mradermacher, aunque la informacion disponible sobre el modelo base (thantzinphyo/Hey-Function-270M) es limitada y no incluye detalles sobre datos de entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma (etiquetado como gemma / gemma3) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Birmano (my) e ingles (en), con code-switching |
| Licencia | gemma |
| Formato de pesos | GGUF (transformers, safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Gemma, segun las etiquetas de los metadatos (gemma, gemma3). Con 268 millones de parametros, es un modelo compacto disenado para inferencia en dispositivos de borde. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (por ejemplo, atencion lineal o sliding window) ni sobre innovaciones tecnicas especificas como decodificacion especulativa.

Respecto al entrenamiento, la model card indica el uso del dataset thantzinphyo/Hey-Function-Burmese, pero no se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. El modelo esta especializado en function calling y tool use, lo que sugiere un entrenamiento orientado a tareas de invocacion de funciones y razonamiento multi-turno, aunque no se detallan los metodos concretos.

## Capacidades

- Generacion de texto y razonamiento multi-turno orientado a acciones.
- Function calling y tool use: el modelo esta disenado para invocar funciones y herramientas, segun las etiquetas function-calling y tool-use.
- Razonamiento multi-step y soporte para agentes, segun la etiqueta multi-turn.
- Capacidades multilingues limitadas a birmano (my) e ingles (en), con soporte para code-switching entre ambos idiomas.
- Orientado a on-device y mobile-actions, lo que sugiere capacidad de ejecucion en dispositivos moviles.
- Compatible con WebGPU y transformers.js, lo que permite inferencia en navegador.
- No se dispone de informacion sobre capacidades de vision, audio, modo thinking ni matematicas avanzadas.

## Casos de uso

- Asistentes de voz y accion movil en birmano: el modelo puede interpretar comandos en birmano o en code-switching birmano-ingles y traducirlos en llamadas a funciones del sistema (por ejemplo, abrir aplicaciones, enviar mensajes o configurar alarmas), gracias a su especializacion en function calling y su tamano reducido para ejecucion on-device.
- Automatizacion de tareas en navegador: al ser compatible con WebGPU y transformers.js, puede integrarse en aplicaciones web para invocar funciones de la API del navegador o de servicios externos sin necesidad de servidor, usando el formato GGUF cuantizado Q4_K_M (0,4 GB).
- Agentes conversacionales multi-turno en dispositivos con recursos limitados: su ventana de contexto (no disponible) y su entrenamiento en multi-turn permiten gestionar conversaciones encadenadas para reservas, consultas o formularios, ejecutandose en GPUs de consumo o incluso en CPU con cuantizaciones Q3_K_S o Q2_K (0,3 GB).
- Procesamiento de lenguaje natural para birmano en entornos edge: el modelo puede utilizarse para tareas de clasificacion, extraccion de intenciones o generacion de respuestas en birmano en dispositivos IoT o moviles, aprovechando su soporte nativo del idioma y su baja huella de memoria.
- Integracion en pipelines de CI/CD para pruebas de function calling: al ser un modelo pequeno y cuantizable, puede desplegarse en entornos de integracion continua para validar esquemas de herramientas y flujos de invocacion de funciones sin requerir GPUs dedicadas.
- Prototipado rapido de asistentes con tool use en ingles: desarrolladores que necesiten validar disenos de agentes o esquemas de funciones pueden usar el modelo en local con llama.cpp u Ollama, con cuantizaciones Q4_K_S o Q5_K_M (0,3-0,4 GB) para iterar rapidamente.
- Educacion e investigacion en NLP para birmano: el modelo sirve como base para experimentos de fine-tuning o evaluacion de tecnicas de code-switching y function calling en un idioma de bajos recursos, con la ventaja de su licencia Gemma y su disponibilidad en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K_S, IQ4_XS) y 0,6 GB (f16), segun la cuantizacion elegida. Para Q4_K_M, aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM puede ejecutar el modelo; se recomiendan GPUs de consumo como RTX 3060, RTX 4060 o superiores para mayor velocidad, aunque el modelo cabe en GPUs integradas y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo actual e incluso en GPUs integradas, gracias a su tamano inferior a 1 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), transformers.js (WebGPU), y cualquier runtime compatible con GGUF. El modelo base tambien puede ejecutarse con la libreria transformers.
- Latencia y throughput estimados: no disponible. Dado el tamano de 270M parametros, se espera una latencia baja en GPU de consumo y en CPU moderna, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hey-Function-270M-GGUF | 268M | no disponible | no disponible | gemma | GGUF en Hugging Face |
| Gemma 2 2B | 2B | 8K (segun version) | no disponible en esta ficha | gemma | GGUF, safetensors |
| Qwen2.5-0.5B | 0.5B | 32K | no disponible en esta ficha | Apache 2.0 | GGUF, safetensors |
| SmolLM2-360M | 360M | 8K | no disponible en esta ficha | Apache 2.0 | GGUF, safetensors |

La comparativa se basa en modelos de tamano similar orientados a entornos on-device. Hey-Function-270M se distingue por su especializacion en function calling y su soporte para birmano, mientras que alternativas como Qwen2.5-0.5B o SmolLM2-360M ofrecen mayor contexto y licencias permisivas (Apache 2.0), pero no estan especializadas en tool use ni en birmano. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo. Al estar entrenado principalmente en birmano e ingles, puede presentar sesgos culturales o linguisticos en otros idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje de 270M parametros, el riesgo de alucinacion es elevado, especialmente en tareas de generacion abierta o razonamiento complejo. Su uso recomendado es en function calling con esquemas bien definidos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a birmano e ingles. No se garantiza un buen rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia es gemma, que impone condiciones de uso comercial y requiere aceptar los terminos de Google. Es necesario revisar los terminos de la licencia Gemma antes de un uso comercial.
- Caveats para produccion: el modelo es muy pequeno, por lo que su capacidad de razonamiento y generacion es limitada. No se recomienda para tareas que requieran conocimiento factual extenso o razonamiento complejo. La ausencia de benchmarks publicados impide evaluar su calidad frente a alternativas. La cuantizacion Q2_K y Q3_K_M pueden degradar la calidad; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hey-Function-270M-GGUF
- Modelo base: https://huggingface.co/thantzinphyo/Hey-Function-270M
- Dataset: https://huggingface.co/datasets/thantzinphyo/Hey-Function-Burmese
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Hey-Function-270M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
