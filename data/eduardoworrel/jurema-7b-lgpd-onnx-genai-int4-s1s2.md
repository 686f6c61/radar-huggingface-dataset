# eduardoworrel/Jurema-7B-LGPD-ONNX-genai-int4-S1S2

## Resumen

Jurema-7B-LGPD-ONNX-genai-int4-S1S2 es una distribucion cuantizada y empaquetada para inferencia local del modelo base Jurema-br/Jurema-7B, publicada por el usuario eduardoworrel. El modelo se presenta como una adaptacion orientada a clasificacion de texto en el ambito de la privacidad de datos y la LGPD (Lei Geral de Protecao de Dados, la normativa brasilena de proteccion de datos), con una arquitectura de "doble sistema" (system-1 / system-2) y una cabeza de decision tipada (decision-head) que produce salidas estructuradas.

Tecnicamente combina dos piezas: por un lado, los pesos del modelo base de 7B parametros convertidos a formato ONNX y cuantizados a int4 para ejecutarse con onnxruntime-genai, con soporte de aceleracion WebGPU; por otro, un envoltorio de inferencia (la libreria s1s2) que anade un mecanismo de razonamiento dual inspirado en los sistemas cognitivos rapido y lento, orientado a emitir decisiones tipadas en lugar de texto libre.

Su relevancia es doble: demuestra un flujo completo de despliegue de un LLM de 7B en el navegador o en el borde mediante ONNX Runtime y WebGPU, y lo aplica a un dominio concreto y regulado como es el cumplimiento de la LGPD. La informacion publica disponible es escasa: no hay model card detallada, no se publican resultados de benchmarks y el acceso al repositorio esta restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Jurema-7B) con envoltorio de decision dual system-1/system-2; exportado a ONNX |
| Parametros totales | 7B (heredados del modelo base Jurema-br/Jurema-7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (unica variante publicada en este repo) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | cc-by-4.0 (modelo derivado); la licencia del modelo base debe verificarse por separado |
| Formato de pesos | ONNX (runtime onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo parte de Jurema-br/Jurema-7B, un transformer decoder-only de 7B parametros, del que este repositorio ofrece una conversion a ONNX cuantizada a int4 para su ejecucion con onnxruntime-genai. Sobre esa base, el paquete anade una capa de inferencia denominada s1s2 que implementa un esquema de "doble sistema": un modo rapido (system-1) para clasificacion directa y un modo lento (system-2) para razonamiento mas elaborado, con una cabeza de decision que emite etiquetas tipadas en lugar de texto generativo libre. Esta orientacion esta pensada para tareas de clasificacion de texto y decisiones estructuradas en el contexto de la LGPD.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base fue sometido a RLHF, DPO u otras fases de alineamiento. Tampoco se detalla la innovacion tecnica del envoltorio s1s2 mas alla de los tags del repositorio (dual-system, typed-decisions, decision-head). El soporte de WebGPU y el formato ONNX int4 son los elementos tecnicos mas relevantes para el despliegue.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) en portugues e ingles.
- Clasificacion de texto orientada a dominio: evaluacion de cumplimiento y privacidad en el marco de la LGPD.
- Razonamiento dual: modo system-1 (respuesta rapida) y system-2 (razonamiento extendido) segun la tarea.
- Decisiones tipadas mediante una cabeza de decision, que devuelve etiquetas estructuradas en lugar de texto libre.
- Inferencia local en navegador o borde mediante ONNX Runtime y WebGPU.
- Capacidades de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion publicada.

## Casos de uso

- Clasificacion de documentos de privacidad: el modelo puede etiquetar politicas de privacidad y avisos legales segun categorias relevantes para la LGPD, usando la cabeza de decision tipada para obtener salidas consistentes.
- Triaje de solicitudes de titulares de datos: en un flujo de atencion al ciudadano, el modo system-1 clasifica rapidamente la solicitud (acceso, rectificacion, eliminacion) y el modo system-2 se reserva para casos ambiguos.
- Revision de contratos y clausulas: deteccion de clausulas que puedan incumplir requisitos de proteccion de datos, con salida estructurada apta para su integracion en un sistema de gestion documental.
- Despliegue en el navegador para entornos sensibles: al ejecutarse con ONNX Runtime y WebGPU, permite procesar texto en el propio dispositivo del usuario sin enviar datos a un servidor, lo que encaja con requisitos de minimizacion de datos.
- Filtrado previo en pipelines de moderacion o compliance: clasificacion rapida de grandes volumenes de texto antes de escalar a revision humana o a un modelo mayor.
- Prototipado de asistentes legales en portugues: generacion de borradores y respuestas conversacionales sobre obligaciones de la LGPD, con la ventaja de ejecucion local.
- Integracion en aplicaciones de escritorio o moviles: el formato ONNX int4 reduce el peso del modelo y facilita su empaquetado en clientes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a int4, el peso de los pesos ronda los 3,5-4 GB; el repositorio ocupa 4,8 GB en total. La VRAM necesaria para inferencia depende del runtime y del contexto, pero deberia situarse en el entorno de 5-6 GB con contexto moderado.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador; en servidor, GPUs con al menos 8 GB de VRAM. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM, dado el tamano int4; no confirmado por el autor.
- Opciones de despliegue: onnxruntime-genai con backend WebGPU; otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan soportados por este paquete al no distribuirse en GGUF ni en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jurema-7B-LGPD-ONNX-genai-int4-S1S2 | 7B | no disponible | ONNX int4 | cc-by-4.0 | Enfoque LGPD, doble sistema, WebGPU |
| Jurema-br/Jurema-7B (base) | 7B | no disponible | safetensors | verificar en el repo base | Modelo original sin cuantizar |
| Otros 7B en ONNX int4 | 7B | variable | ONNX int4 | variable | Alternativas genericas de despliegue en navegador; sin enfoque LGPD |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Sesgos conocidos: no documentados; al derivar de un modelo base entrenado principalmente en portugues e ingles, puede presentar sesgos linguisticos y culturales propios de esos datos.
- Riesgo de alucinacion: presente como en cualquier LLM; la cabeza de decision tipada mitiga parcialmente el problema en tareas de clasificacion, pero no lo elimina.
- Limitaciones de contexto e idioma: solo portugues e ingles; la longitud de contexto no esta documentada.
- Licencia: el modelo derivado es cc-by-4.0, pero es imprescindible verificar la licencia del modelo base Jurema-br/Jurema-7B antes de un uso comercial.
- Caveat de produccion: la cuantizacion int4 puede degradar la precision en tareas de clasificacion fina; conviene validar con un conjunto de evaluacion propio. El soporte de WebGPU depende del navegador y del dispositivo del usuario.
- Documentacion escasa: no hay model card detallada ni resultados de evaluacion publicados, lo que dificulta estimar su calidad real.

## Enlaces

- Hugging Face: https://huggingface.co/eduardoworrel/Jurema-7B-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/Jurema-br/Jurema-7B
- Paper de referencia (segun tag arxiv): arxiv:2611.15302 (no verificable en la informacion disponible)
- ONNX Runtime GenAI: no disponible en la informacion proporcionada
- Repositorio de la libreria s1s2: no disponible en la informacion proporcionada
