# mradermacher/KrynexAI-1.5-250M-Instruct-Mobile-GGUF

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile-GGUF es la version cuantizada en formato GGUF del modelo KrynexAI-1.5-250M-Instruct-Mobile, un modelo de lenguaje pequeno (SLM) de 250 millones de parametros desarrollado por KrynexLabs y orientado a inferencia en dispositivo (on-device) y entornos edge. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF para la comunidad, a partir de los pesos originales en safetensors y bfloat16.

El modelo resuelve el problema de desplegar generacion de texto con requisitos minimos de hardware: con cuantizaciones Q4_K_M de aproximadamente 0,3 GB, puede ejecutarse en moviles, Raspberry Pi o cualquier equipo con poca memoria. Su relevancia radica en la combinacion de licencia Apache 2.0, soporte multilingue (ingles, frances y chino) y un abanico amplio de cuantizaciones GGUF listas para usar con llama.cpp, Ollama o LM Studio.

La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada: la model card de esta version cuantizada no detalla hiperparametros ni resultados de evaluacion, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM (transformer decoder-only, segun los tags causal-lm y transformers) |
| Parametros totales | 229.688.064 (aproximadamente 250M segun el nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors, bfloat16) |

## Arquitectura y entrenamiento

El modelo base es un causal LM de tipo transformer decoder-only de aproximadamente 230 millones de parametros, segun los metadatos del Hub. La model card de esta version cuantizada no proporciona detalles sobre numero de capas, dimensiones de atencion, tipo de normalizacion ni mecanismos de atencion (por ejemplo, GQA o atencion deslizante), por lo que no es posible describir la arquitectura interna con precision.

Los datasets declarados en los metadatos son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath, lo que sugiere un entrenamiento centrado en texto educativo filtrado, datos web de alta calidad y matematicas. No se especifica el numero total de tokens de entrenamiento, la composicion exacta de la mezcla ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT (aunque el sufijo Instruct indica que existe una fase de instruccion). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo chat/instruct (tags chat, instruct).
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 250M.
- Generacion de codigo y resolucion de problemas matematicos sencillos, favorecido por el uso de finemath en el entrenamiento.
- Soporte multilingue para ingles, frances y chino.
- Orientado a inferencia local y on-device (tags on-device, edge-ai, local).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Asistentes locales en movil o Raspberry Pi: el modelo cabe en cuantizaciones Q4_K_M de unos 0,3 GB, lo que permite ejecutar un chatbot offline en dispositivos con 1-2 GB de RAM disponible y sin conexion a red.
- Autocompletado y generacion de texto en editores: por su baja latencia en hardware modesto, puede integrarse en plugins de escritorio para sugerencias de redaccion o resumenes cortos en ingles y frances.
- Clasificacion y etiquetado de texto en pipelines edge: puede usarse como primer filtro para categorizar correos, tickets o comentarios antes de enviarlos a un modelo mayor en la nube.
- Prototipado rapido de aplicaciones de chat: al ser Apache 2.0 y estar disponible en GGUF, permite validar flujos conversacionales en local con llama.cpp u Ollama sin coste de API.
- Generacion de respuestas en entornos con requisitos de privacidad: al ejecutarse completamente en local, es adecuado para procesar texto sensible que no debe salir del dispositivo.
- Educacion y experimentacion: su tamano reducido lo hace util para estudiar el comportamiento de SLMs, comparar cuantizaciones y medir el impacto de Q2_K frente a Q8_0 en calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,2 GB (Q2_K) y 0,3 GB (Q8_0) para los pesos cuantizados; el f16 ocupa unos 0,6 GB. Hay que sumar el overhead de contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 1 GB o mas de VRAM es suficiente (GTX 1050, RTX 3050, integradas modernas).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en iGPU y SoCs moviles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. El modelo base en safetensors puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile-GGUF | ~250M | no disponible | Apache 2.0 | GGUF | Multilingue en/fr/zh, orientado a edge |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Mayor tamano y contexto documentado |
| SmolLM2-360M-Instruct | ~360M | 8K (segun documentacion publica de HuggingFace) | Apache 2.0 | safetensors, GGUF | Enfocado en ingles, ampliamente evaluado |
| TinyLlama-1.1B-Chat | ~1.1B | 2K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Mayor capacidad pero mas exigente en recursos |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse antes de usarse en decisiones tecnicas.

## Limitaciones y advertencias

- Tamano muy reducido (250M): alta probabilidad de alucinaciones, errores factuales y razonamiento limitado en tareas complejas.
- La model card de esta version cuantizada no documenta sesgos conocidos ni evaluaciones de seguridad; se recomienda auditar las salidas antes de uso en produccion.
- Cobertura multilingue limitada a ingles, frances y chino; el espanol no figura entre los idiomas soportados.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene revisar los terminos de los datasets de entrenamiento (fineweb-edu, dclm, finemath) si se requiere trazabilidad completa.
- No hay evidencia publicada de soporte para tool calling ni agentes, por lo que no debe asumirse en integraciones que lo requieran.
- Los archivos GGUF son cuantizaciones estaticas; no habia versiones imatrix/weighted disponibles en el momento de la publicacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/KrynexAI-1.5-250M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#KrynexAI-1.5-250M-Instruct-Mobile-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
