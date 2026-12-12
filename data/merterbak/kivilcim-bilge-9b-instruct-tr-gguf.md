# merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo instructivo turco Kıvılcım-Bilge-9B-Instruct-TR, publicado por el usuario merterbak. El modelo deriva de Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, la unidad de investigacion en tecnologias de la informacion del consejo cientifico y tecnologico de Turquia. Este repositorio concreto es una conversion comunitaria a llama.cpp y no tiene vinculacion oficial con TÜBİTAK ni con BİLGEM, tal y como aclara el propio autor.

El modelo resuelve la necesidad de disponer de un asistente conversacional en turco que pueda ejecutarse en local sobre hardware de consumo. Con 9.031.693.312 parametros totales (aproximadamente 9B), se ofrece en cinco niveles de cuantizacion que van desde Q4_K_M (5,5 GB) hasta BF16 (18,1 GB), lo que permite desplegarlo desde una GPU de gama media hasta servidores con aceleradores profesionales.

La relevancia actual radica en dos factores: por un lado, cubre el hueco de modelos instructivos de calidad especificamente entrenados para turco, un idioma con menos representacion en el ecosistema open source; por otro, al estar en formato GGUF es compatible con llama.cpp, Ollama y LM Studio, lo que reduce la barrera de entrada para desarrolladores que quieren integrar un chat en turco sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-Base, detalles no publicados en la informacion disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Bilge-9B-Base en la documentacion proporcionada. El recuento de parametros (9.031.693.312) es coherente con un transformer denso de aproximadamente 9B, pero no se confirma si emplea atencion estandar, atencion lineal u otra variante. Tampoco se especifican el numero de capas, las dimensiones ocultas ni el numero de cabezas de atencion.

Respecto al entrenamiento, la model card remite a la pagina del modelo base para consultar los datos de entrenamiento y el metodo, pero esa informacion no se incluye en el material disponible. No se detalla el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicionales al modelo base. La unica innovacion tecnica documentada en este repositorio es la conversion a GGUF mediante llama.cpp, publicada con el pre-tokenizador `llama-bpe` para garantizar compatibilidad con las versiones actuales de llama.cpp, LM Studio y Ollama. El chat template (ChatML, con `<|im_start|>` y `<|im_end|>`) esta embebido en los propios archivos.

## Capacidades

- Generacion de texto conversacional en turco, orientada a tareas de chat e instrucciones.
- Formato instructivo: responde a instrucciones y mantiene conversaciones multi-turno mediante plantilla ChatML.
- Sistema de mensaje por defecto: si no se proporciona un system prompt, el template inyecta uno con la identidad del modelo; si el usuario aporta el suyo, se respeta.
- Generacion de tablas y formulas (el autor advierte que un `repeat_penalty` superior a 1.0 puede degradar estas salidas).
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue en infraestructura de inferencia estandar.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar dialogos multi-turno con contexto de hasta 8192 tokens (segun el ejemplo de despliegue), adecuado para resolver consultas frecuentes sin enviar datos a terceros.
- Chatbot de soporte interno en empresas turcas: al ejecutarse en local con Ollama o llama.cpp, permite desplegar un asistente sobre documentacion interna sin salida de datos a la nube.
- Generacion de contenido en turco: redaccion de correos, resumenes y textos corporativos con la cuantizacion Q5_K_M o Q6_K para mantener calidad cercana al original.
- Prototipado rapido de aplicaciones de IA en turco: la version Q4_K_M (5,5 GB) permite iterar en un portatil con GPU de gama media usando LM Studio.
- Educacion y tutoria automatizada: respuestas a preguntas en turco en entornos con requisitos de privacidad, como aulas o plataformas academicas.
- Procesamiento de formularios y tablas: el modelo genera tablas Markdown, util para extraer y estructurar informacion de documentos en turco, siempre con `repeat_penalty=1.0` para evitar deformaciones.
- Investigacion en PLN turca: servir como linea base cuantizada para comparar tecnicas de ajuste fino o evaluacion de modelos en turco sin requerir hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo y overhead de llama.cpp):
  - Q4_K_M (5,5 GB): en torno a 6-7 GB de VRAM.
  - Q5_K_M (6,4 GB): en torno a 7-8 GB de VRAM.
  - Q6_K (7,4 GB): en torno a 8-9 GB de VRAM.
  - Q8_0 (9,6 GB): en torno a 10-11 GB de VRAM.
  - BF16 (18,1 GB): en torno a 20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4070 Ti Super, RTX 4080 o RTX 4090 para Q8_0; A100, H100 o L40S para BF16.
- Cabe en GPU de consumo: si, al menos las cuantizaciones Q4_K_M, Q5_K_M y Q6_K en tarjetas con 8-12 GB de VRAM; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio. No se documenta soporte explicito para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | turco | bilge-community-1.0 | GGUF |
| Modelo base Kıvılcım-Bilge-9B-Instruct-TR | 9,03B | no disponible | turco | bilge-community-1.0 | safetensors |
| Alternativas de ~9B multilingues (p. ej. Gemma, Llama) | ~8-9B | variable | multilingue | licencias propias | GGUF/safetensors |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- No es un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; es una conversion y publicacion comunitaria. El autor lo declara explicitamente.
- Licencia `bilge-community-1.0`: es una licencia "other" con terminos propios. Antes de uso comercial es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md; no se confirma en la informacion disponible que permita uso comercial sin restricciones.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- El `repeat_penalty` debe mantenerse en 1.0; valores superiores degradan tablas y formulas segun el autor.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto real no se especifica; el ejemplo de uso fija 8192 tokens, pero no se confirma como maximo del modelo.
- El repositorio ocupa 188,3 GB, aunque cada archivo individual es mucho menor; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF
- Modelo base en Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
