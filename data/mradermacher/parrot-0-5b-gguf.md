# mradermacher/Parrot-0.5B-GGUF

## Resumen

Parrot-0.5B-GGUF es la distribucion en formato GGUF del modelo Parrot-0.5B, desarrollado originalmente por Axam-industries y cuantizado por mradermacher. Se trata de un modelo de lenguaje de pequeno tamano (SLM) con 470.070.272 parametros (aproximadamente 0,47 mil millones), disenado especificamente para inferencia en el borde (edge AI), CPU y entornos con muy poca VRAM. La model card lo etiqueta explicitamente como "zero-tool-calling" y "no-tools", lo que indica que no soporta llamadas a funciones ni uso de herramientas.

El modelo base se describe como "distilled" y "pruned", es decir, derivado mediante destilacion y poda a partir de un modelo mayor, con referencias a Nanbeige y Fenix-1 en las etiquetas. Soporta los idiomas ingles y espanol, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual radica en la creciente demanda de modelos ultraligeros que puedan ejecutarse localmente en dispositivos con recursos limitados, sin depender de la nube.

Esta ficha se centra en la version GGUF cuantizada, que ofrece 12 variantes de cuantizacion desde Q2_K hasta f16, con tamanos que van desde 0,4 GB hasta 1,0 GB. El repositorio incluye tambien archivos ONNX y soporte para llama-cpp y onnxruntime, lo que amplia las opciones de despliegue en entornos heterogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige, destilada y podada); detalles exactos no disponibles |
| Parametros totales | 470.070.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, ONNX, safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas que indican que el modelo es una version destilada y podada de un modelo mayor, con referencias a Nanbeige y Fenix-1. La etiqueta "nanbeige" sugiere que la arquitectura base podria derivar de la familia Nanbeige, aunque no se confirma en la model card. El proceso de destilacion y poda implica que se ha reducido el numero de parametros y se ha transferido conocimiento desde un modelo profesor, lo que explica su reducido tamano de 470 millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card no incluye detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion fue realizada por mradermacher con la herramienta de cuantizacion estandar (quantize_version 2), generando variantes estaticas y tambien versiones con imatrix disponibles en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Razonamiento basico y respuesta a preguntas, limitado por su reducido tamano.
- No soporta tool calling ni function calling (etiquetas explicitas "zero-tool-calling" y "no-tools").
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y espanol.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- Adecuado para tareas de generacion de texto ligero, clasificacion simple y respuestas conversacionales.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo cabe en menos de 1 GB en cuantizacion Q4_K_M, por lo que puede ejecutarse en Raspberry Pi, moviles o navegadores mediante ONNX Runtime para respuestas conversacionales basicas sin conexion.
- Clasificacion y etiquetado de texto en tiempo real: con 470M de parametros y cuantizacion Q4, se puede desplegar en CPU para tareas de moderacion de contenido o categorizacion de tickets en ingles y espanol.
- Generacion de texto en aplicaciones de bajo consumo: integrable en editores de texto o herramientas de autocompletado que requieran latencia baja y no puedan depender de APIs en la nube.
- Prototipado rapido de pipelines de NLP: sirve como modelo de referencia para validar arquitecturas de inferencia (llama.cpp, ONNX) antes de escalar a modelos mayores.
- Educacion e investigacion: util para experimentar con destilacion, poda y cuantizacion en entornos academicos con recursos limitados.
- Despliegue en entornos air-gapped: al ser un modelo pequeno y con licencia Apache 2.0, puede instalarse en sistemas sin acceso a internet para generar respuestas simples en ingles y espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K, Q3_K_S, Q4_K_S, Q4_K_M) y 1,0 GB (f16). La etiqueta "1gb-vram" confirma que el modelo cabe en 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, integradas modernas). Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a traves de GGUF), ONNX Runtime, transformers (con el modelo base en safetensors), vLLM no confirmado para este tamano.
- Latencia y throughput estimados: no disponibles. Dado el reducido tamano, se espera una latencia baja en CPU y muy baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Parrot-0.5B-GGUF | 470M | no disponible | Apache 2.0 | GGUF, ONNX, safetensors |
| Qwen2.5-0.5B | 494M | 32K (segun documentacion publica de Qwen) | Apache 2.0 | GGUF, safetensors |
| SmolLM-360M | 360M | 2K (segun documentacion publica) | Apache 2.0 | GGUF, safetensors |

La comparativa se limita a datos publicos de modelos de tamano similar; no se dispone de benchmarks comparativos directos para Parrot-0.5B en la informacion proporcionada. Qwen2.5-0.5B y SmolLM-360M son alternativas establecidas con documentacion mas completa, pero sus cifras de rendimiento no se han verificado en esta ficha.

## Limitaciones y advertencias

- Modelo de muy reducido tamano (470M), con capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos.
- Riesgo elevado de alucinacion en tareas que requieran precision factual.
- No soporta tool calling ni function calling, lo que limita su integracion en pipelines de agentes.
- Longitud de contexto no documentada; probablemente corta, lo que restringe conversaciones multi-turno largas.
- Solo soporta ingles y espanol; no se garantiza calidad en otros idiomas.
- Al ser una version destilada y podada, puede presentar degradacion en tareas complejas frente al modelo profesor.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- No se han publicado evaluaciones de sesgo ni de seguridad; se desconoce el comportamiento en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Parrot-0.5B-GGUF
- Modelo base: https://huggingface.co/Axam-industries/Parrot-0.5B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Parrot-0.5B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Parrot-0.5B-GGUF
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
