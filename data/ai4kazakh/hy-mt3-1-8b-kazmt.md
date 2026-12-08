# ai4kazakh/Hy-MT3-1.8B-KazMT

## Resumen

Hy-MT3-1.8B-KazMT es un modelo de traduccion automatica derivado de tencent/Hy-MT3-1.8B, ajustado por el proyecto ai4kazakh para el par de idiomas kazajo-ingles-ruso. Se distribuye como un adaptador LoRA sobre el modelo base, con un ajuste fino completo (full fine-tuning) adicional segun los tags del repositorio, y esta especializado en traduccion kazajo-ingles y kazajo-ruso. El modelo parte de una arquitectura transformer de 1.800 millones de parametros (1.8B) del modelo Hy-MT3 de Tencent, del que hereda la ventana de contexto y el tokenizador multilingue.

La relevancia del modelo radica en su enfoque en el kazajo, un idioma de bajos recursos con poca cobertura en los sistemas de traduccion comerciales. El ajuste se ha realizado sobre el corpus KazParC (issai/kazparc), un conjunto de datos paralelos kazajo-ingles-ruso, lo que lo hace util para aplicaciones de traduccion en el ecosistema linguistico kazajo. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

El modelo se publica bajo la libreria transformers con pesos en safetensors y un tamano de repositorio de 3,6 GB, coherente con un modelo de 1.8B en precision de 16 bits. No se dispone de informacion publica sobre el numero de tokens de entrenamiento ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/Hy-MT3-1.8B) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | kk (kazajo), en (ingles), ru (ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de tencent/Hy-MT3-1.8B, un modelo de traduccion automatica de 1.800 millones de parametros. El ajuste realizado por ai4kazakh combina un adaptador LoRA con un ajuste fino completo (full fine-tuning) sobre el corpus KazParC, un dataset paralelo kazajo-ingles-ruso. Los tags del repositorio indican el uso de la libreria transformers y la publicacion de pesos en safetensors, con un tamano de repositorio de 3,6 GB.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF o DPO en el ajuste. El modelo cita los papers arXiv:2403.19399 y arXiv:2611.27673, que probablemente documentan la metodologia de KazParC y del ajuste, respectivamente, aunque su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Traduccion automatica entre kazajo e ingles (kk-en) y entre kazajo y ruso (kk-ru).
- Traduccion bidireccional segun el pipeline de translation declarado.
- Especializacion en un idioma de bajos recursos (kazajo) con corpus paralelos dedicados.
- Soporte de los tres idiomas declarados en la model card: kk, en, ru.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Traduccion de documentacion oficial kazajo-ruso: el modelo puede traducir textos administrativos y legales entre kazajo y ruso, un par critico en Kazajistan, gracias a su ajuste sobre corpus paralelos del dominio.
- Localizacion de contenido web y aplicaciones: integracion en pipelines de traduccion para convertir interfaces y textos de producto del ingles al kazajo, aprovechando la licencia Apache 2.0 para uso comercial.
- Traduccion de noticias y medios: traduccion de articulos periodisticos entre kazajo, ruso e ingles para medios de comunicacion que operan en varios idiomas en Asia Central.
- Subtitulado y transcripcion multilingue: traduccion de transcripciones o subtitulos del kazajo al ruso o al ingles en flujos de postproduccion.
- Atencion al ciudadano: traduccion automatica de consultas y respuestas en servicios publicos bilingues kazajo-ruso, con el modelo desplegado en servidores propios por la licencia permisiva.
- Investigacion linguistica: generacion de corpus traducidos y evaluacion de sistemas de traduccion para el kazajo, un idioma con escasos recursos, usando el modelo como referencia o baseline.
- Traduccion en entornos con requisitos de privacidad: al ser un modelo de 1.8B desplegable en infraestructura propia, permite traducir documentos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,6 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 6-8 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: NVIDIA RTX 3060/4060 (12/8 GB), RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI, llama.cpp u Ollama si se generan los formatos correspondientes (no documentado oficialmente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| ai4kazakh/Hy-MT3-1.8B-KazMT | 1.8B | no disponible | kk, en, ru | Apache 2.0 | Gated |
| tencent/Hy-MT3-1.8B (base) | 1.8B | no disponible | multilingue (segun modelo base) | no disponible en esta ficha | no disponible |
| Modelos de traduccion genericos (p. ej. NLLB-200) | variable (desde 600M) | variable | multilingue | variable | publico |

La comparacion con alternativas especificas para kazajo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Cobertura limitada a tres idiomas (kk, en, ru); no se garantiza calidad fuera de esos pares.
- Posible riesgo de alucinacion en traducciones de dominios especializados no representados en KazParC.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus paralelos puede heredar sesgos de las fuentes originales.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita la planificacion para documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base tencent/Hy-MT3-1.8B antes de uso comercial.
- Sin benchmarks publicados, la calidad real del ajuste no puede validarse con datos objetivos a partir de esta informacion.

## Enlaces

- Hugging Face: https://huggingface.co/ai4kazakh/Hy-MT3-1.8B-KazMT
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Dataset KazParC: https://huggingface.co/datasets/issai/kazparc
- Paper arXiv:2403.19399: https://arxiv.org/abs/2403.19399
- Paper arXiv:2611.27673: https://arxiv.org/abs/2611.27673
