# ahmed-amedoo/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de pesos abiertos, nativamente multimodal y orientado a agentes, desarrollado por Moonshot AI. Se presenta como el modelo mas capaz de la clase 3T de la compania y como el primer miembro de la serie K3.1. Deriva de Kimi K3 mediante un post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios, y esta disenado para tareas de codigo, creacion 3D, investigacion financiera, precision factual y flujos agenticos de varios pasos.

Tecnicamente es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones activos por token, distribuidos en 93 capas (una densa). Combina 69 capas de atencion KDA con 24 capas de Gated DSA, y emplea 896 expertos con 16 seleccionados por token mas 2 expertos compartidos. Su ventana de contexto alcanza 1 millon de tokens, lo que lo situa en la liga de modelos de contexto largo para cargas agenticas y de documentos extensos.

La relevancia actual reside en dos factores: por un lado, publica pesos abiertos de una escala poco habitual (repo de 1.561,4 GB en safetensors, con cuantizacion de 8 bits via compressed-tensors); por otro, su enfasis en multimodalidad nativa (pipeline image-text-to-text) y en capacidades agenticas. La ficha corresponde a una copia alojada por el usuario ahmed-amedoo, no al repositorio oficial de Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2.780.110.363.392 (2,8T) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8 bits (compressed-tensors); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (license: other) |
| Formato de pesos | safetensors (compressed-tensors), transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas, de las cuales 92 son MoE y 1 es densa. La composicion de atencion es hibrida: 69 capas usan KDA y 24 usan Gated DSA (DeepSeek Sparse Attention con compuerta). La dimension oculta de atencion es 7168 con 96 cabezas; la rama DSA emplea 32 cabezas de indice de dimension 128 y un top-k de 2048, lo que permite atender de forma dispersa sobre contextos de hasta 1M de tokens con coste sublineal en la practica. La capa MoE opera en un espacio latente de 3584 dimensiones, con 896 expertos de dimension oculta 3072 cada uno, 16 expertos seleccionados por token y 2 expertos compartidos. El vocabulario es de 160K tokens.

El entrenamiento parte de Kimi K3 y aplica un post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, segun indica la model card. No se detalla el volumen de tokens de preentrenamiento, la composicion exacta del dataset ni si hubo fases especificas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica mas destacable es la combinacion de atencion lineal KDA con DSA dispersa para sostener un contexto de 1M tokens, junto con el enrutado latente de expertos (latent MoE) que reduce el coste de las proyecciones por experto.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta 1M tokens.
- Generacion y analisis de codigo, con mejoras declaradas en tareas de programacion.
- Creacion 3D: la model card menciona mejoras sustanciales en este dominio.
- Investigacion financiera y analisis de documentos extensos.
- Precision factual reforzada mediante el post-entrenamiento con RL conjunto.
- Multimodalidad nativa de entrada imagen-texto (pipeline image-text-to-text).
- Capacidades agenticas: razonamiento multi-paso y ejecucion de tareas encadenadas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo de gran tamano en una sola pasada y responder preguntas de arquitectura, dependencias o deuda tecnica sin trocear el codigo.
- Agentes de codigo autonomos: su naturaleza agentica y su entrenamiento en dominios de programacion lo hacen adecuado para pipelines que planifican, editan y verifican cambios en varios pasos, con contexto persistente entre iteraciones.
- Investigacion financiera asistida: analisis de informes anuales, transcripciones de resultados y series de datos en una misma ventana, con extraccion de cifras y comparacion entre ejercicios.
- Creacion 3D y prototipado: generacion de descripciones estructuradas, scripts de modelado o assets procedurales a partir de especificaciones en lenguaje natural e imagenes de referencia.
- Procesamiento de documentos largos multimodales: contratos, patentes o expedientes con tablas e imagenes escaneadas, aprovechando la entrada image-text-to-text y el contexto de 1M tokens.
- Asistentes de soporte tecnico de nivel experto: conversaciones multi-turno con historial largo y acceso a documentacion extensa, manteniendo coherencia gracias a la ventana de contexto.
- Auditoria de cumplimiento normativo: revision cruzada de politicas internas y legislacion en un unico contexto, con citas verificables y deteccion de contradicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2,8T de parametros, incluso en 8 bits el peso completo ronda los 2,8 TB; en FP16 superaria los 5,5 TB. No cabe en ninguna GPU individual ni en nodos de 8 GPU convencionales.
- GPU recomendadas: despliegue multi-nodo con H100 (80 GB) o H200/B200 en configuraciones de decenas a centenares de aceleradores; A100 de 80 GB solo en clusters grandes.
- GPU de consumo: no es viable en RTX 4090, RTX 5090 ni similares, ni siquiera con cuantizacion agresiva, dado el tamano del checkpoint y el repo de 1.561,4 GB.
- Opciones de despliegue: transformers con soporte de compressed-tensors y custom_code; vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles. Los 104B de parametros activos por token implican un coste de computo por token elevado pese al enrutado disperso, por lo que se espera un throughput bajo por GPU en comparacion con modelos densos de menor tamano.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T / 104B | 1M | kimi-k3.1-pro (other) | Pesos abiertos en HF (copia de terceros) |
| Kimi K3 | no disponible | no disponible | no disponible | Referencia base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos habituales de los corpus web a gran escala.
- Riesgo de alucinacion: presente como en cualquier LLM; la model card reivindica mejoras en precision factual, pero no aporta metricas que lo cuantifiquen.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento equilibrado fuera de los idiomas mayoritarios del entrenamiento.
- Licencia: "other" con nombre kimi-k3.1-pro; es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion proporcionada.
- Repositorio de terceros: esta copia la mantiene el usuario ahmed-amedoo, no Moonshot AI; conviene verificar integridad y procedencia frente al repositorio oficial.
- Requisitos de infraestructura: el despliegue exige clusters multi-nodo; no es apto para entornos de una sola GPU ni para prototipado local.
- Contexto de 1M tokens: el coste de atencion y memoria crece con la longitud; el rendimiento real en el extremo de la ventana no esta documentado.
- Tool calling y modo thinking: no confirmados; deben validarse empiricamente antes de disenar agentes que dependan de ellos.
- Fecha del repositorio: creado el 2026-12-11, sin descargas ni likes, lo que impide contrastar su uso en produccion.

## Enlaces

- Modelo en Hugging Face (copia): https://huggingface.co/ahmed-amedoo/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web oficial: https://www.kimi.ai
- Homepage de Moonshot AI: https://www.moonshot.ai
- Discord: https://discord.gg/TYU2fdJykW
- X (Twitter): https://twitter.com/kimi_moonshot
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
