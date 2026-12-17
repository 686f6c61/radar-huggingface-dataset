# dokdo2013/Hana-0.1-500M-Instruct-GGUF

## Resumen

Hana-0.1-500M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo instructivo Hana-0.1-500M-Instruct, desarrollado por dokdo2013 (Hana Labs). Se trata de un modelo de lenguaje compacto de aproximadamente 499 millones de parametros, disenado para inferencia local en CPU, Apple Silicon y GPU de gama baja mediante llama.cpp y Ollama. Su enfoque principal es el bilinguismo coreano-ingles, con especial atencion al coreano.

El modelo deriva de la arquitectura Qwen3 (etiqueta `qwen3` en la model card) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repo GGUF ofrece tres precisiones: Q8_0 (~530 MB, recomendada por defecto), BF16 (~1.0 GB, referencia sin perdida) y Q4_K_M (~330 MB, para entornos edge o moviles).

Su relevancia radica en ofrecer un modelo instructivo de calidad razonable para coreano en un tamano inferior a 500M de parametros, ejecutable en hardware muy modesto, algo poco comun en el ecosistema open source donde la mayoria de modelos pequenos estan dominados por ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas del autor) |
| Parametros totales | 499.192.832 (~499M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, BF16, Q4_K_M |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa basada en Qwen3, segun las etiquetas de la model card. Un detalle tecnico destacable es que Hana-0.1-500M incorpora un escalado residual de 1/32 plegado en los pesos de proyeccion durante la exportacion a Hugging Face. Por este motivo, el autor recomienda exportar en BF16 en lugar de FP16: BF16 preserva el rango completo del exponente FP32 y evita el subdesbordamiento de subnormales en FP16. Las cuantizaciones Q8_0 y Q4_K_M se generan directamente desde el GGUF BF16 sin perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion. La model card remite al modelo original para especificaciones completas y resultados de evaluacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo instructivo/chat, con plantilla ChatML (tokens de parada incluidos en el Modelfile de Ollama).
- Razonamiento basico y respuesta a preguntas dentro de las limitaciones de un modelo de ~500M de parametros.
- Generacion de codigo y matematicas basicas (capacidad esperable por la familia Qwen3, aunque no documentada explicitamente).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede gestionar dialogos multi-turno mediante ChatML en aplicaciones de escritorio o moviles, ejecutandose en CPU con llama.cpp o Ollama sin necesidad de GPU dedicada.
- Prototipado rapido de chatbots en edge: con la cuantizacion Q4_K_M (~330 MB) puede desplegarse en dispositivos con poca memoria (Raspberry Pi, moviles, navegadores via WebAssembly) para pruebas de concepto.
- Traduccion y asistencia bilingue coreano-ingles: util en herramientas de escritorio para usuarios coreanos que necesitan resumen o reformulacion de textos en ambos idiomas.
- Filtrado y clasificacion de texto en coreano: por su bajo coste computacional, es adecuado para tareas de etiquetado, moderacion o extraccion de intenciones en pipelines que procesan volumenes moderados de texto.
- Educacion y experimentacion: modelo ideal para investigadores que quieren estudiar el comportamiento de modelos pequenos en coreano, fine-tuning ligero (LoRA) o tecnicas de destilacion.
- Generacion de respuestas en sistemas embebidos: integrable en aplicaciones offline donde la privacidad impide enviar datos a la nube, con latencia aceptable en CPU moderna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al modelo original `dokdo2013/Hana-0.1-500M-Instruct` para resultados de evaluacion, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~530 MB con Q8_0, ~1.0 GB con BF16, ~330 MB con Q4_K_M (mas overhead del runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; incluso GPU integradas o Apple Silicon de gama base ejecutan el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, Apple M1/M2/M3, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF:Q8_0`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, Jan, etc.). El repo incluye un `Modelfile` con `repeat_penalty 1.12` y tokens de parada ChatML.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (~500M), se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Hana-0.1-500M-Instruct | ~499M | No disponible | ko, en | Apache 2.0 | Si (Q8_0, BF16, Q4_K_M) |
| Qwen3-0.6B | ~600M | No disponible en esta ficha | Multi (incluye zh, en) | Apache 2.0 | Si (ampliamente disponible) |
| SmolLM2-360M-Instruct | ~360M | No disponible en esta ficha | Principalmente en | Apache 2.0 | Si |
| Llama-3.2-1B-Instruct | ~1.2B | No disponible en esta ficha | Multi (incluye en) | Llama 3.2 Community | Si |

Hana-0.1-500M se posiciona como una alternativa especializada en coreano dentro de la categoria de modelos sub-1B, donde la mayoria de opciones populares (SmolLM2, Llama-3.2-1B) tienen cobertura limitada del coreano. Frente a Qwen3-0.6B, comparte familia arquitectonica pero con menor tamano y foco explicito en coreano. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Tamano reducido (~500M): capacidad limitada de razonamiento complejo, conocimiento factual y seguimiento de instrucciones largas en comparacion con modelos de mayor escala.
- Riesgo de alucinacion elevado, especialmente en consultas factuales o fuera del dominio de entrenamiento.
- Cobertura linguistica restringida a coreano e ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada; se recomienda precaucion en conversaciones largas o documentos extensos.
- No se documenta soporte de tool calling ni capacidades de agente, lo que limita su uso en pipelines automatizados complejos.
- No se documentan sesgos especificos, pero al derivar de Qwen3 y entrenarse con datos coreanos e ingleses, es esperable que herede sesgos de esos corpus.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero el archivo `NOTICE` del modelo original contiene atribuciones de datos de entrenamiento que deben respetarse.
- No se han publicado benchmarks oficiales en la informacion disponible, por lo que las decisiones de produccion deberian basarse en evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF
- Modelo instructivo original (BF16): https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct
- Modelo base: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Demo en vivo: https://try.hanalabs.kr
- Codigo y nota tecnica: https://github.com/dokdo2013/hana
- Sitio del autor: https://hanalabs.kr
