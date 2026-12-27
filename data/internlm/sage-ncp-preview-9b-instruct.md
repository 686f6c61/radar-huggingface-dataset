# internlm/Sage-NCP-Preview-9B-Instruct

## Resumen

Sage-NCP-Preview-9B-Instruct es un modelo de lenguaje denso de 8,9 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory) y publicado en Hugging Face bajo licencia Apache 2.0. Forma parte de la familia Sage-NCP-Preview-9B, que incluye checkpoints Base, Instruct, Agent y Blender, todos compartiendo una arquitectura denominada Next Concept Prediction (NCP): el modelo predice tanto el siguiente token como una representacion conceptual de los cuatro tokens siguientes.

El checkpoint Instruct es una mezcla ponderada (weighted merge) de cuatro checkpoints de ajuste fino supervisado (SFT) derivados de Base-Agentic: dos centrados en matematicas y seguimiento de instrucciones, y dos en tareas generales. La fusión se realizo en FP32 y se guardo en BF16, sin usar aprendizaje por refuerzo (RL). Incorpora un modo de razonamiento opcional (thinking mode) que el propio autor recomienda activar para matematicas, programacion y razonamiento complejo.

Su relevancia actual radica en combinar una ventana de contexto de 262.144 tokens con una arquitectura hibrida de capas Gated DeltaNet y Multi-head Latent Attention (MLA), ademas de soporte de tool calling. El modelo esta disponible en ingles y chino, con pesos safetensors y codigo personalizado (`SageNCPForCausalLM`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sage NCP (Next Concept Prediction): encoder de tokens + predictor de conceptos + decoder de tokens; capas hibridas Gated DeltaNet / MLA |
| Parametros totales | 8,90B (8.896.602.394) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (codificacion posicional YaRN, escalado 32x desde 8.192) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 17,8 GB), codigo personalizado (`trust_remote_code`) |

Parametros arquitectonicos adicionales:

| Propiedad | Valor |
|---|---|
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Capas del encoder de tokens | 8 |
| Capas del predictor de conceptos | 16 |
| Capas del decoder de tokens | 8 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codebooks del predictor | 32 codebooks de 128 vectores de dimension 128 |
| Clase del modelo | `SageNCPForCausalLM` |
| Clase de configuracion | `SageNCPConfig` |
| Tipo de modelo | `sage_ncp` |

## Arquitectura y entrenamiento

Sage-NCP introduce un objetivo adicional al de prediccion del siguiente token: el modelo aprende a predecir una representacion conceptual de los cuatro tokens siguientes (Next Concept Prediction). El encoder promedia los estados ocultos de los tokens 1-4 para formar un concepto; el predictor estima el concepto correspondiente a los tokens 5-8; y el decoder utiliza esa prediccion para generar los tokens 5-8 uno a uno. El predictor emplea 32 codebooks, cada uno con 128 vectores de dimension 128, y una cabeza separada puntua los vectores de cada codebook; las puntuaciones brutas se usan como pesos y se concatenan las 32 sumas ponderadas para formar un vector de concepto de 4.096 dimensiones.

La arquitectura es hibrida: cada grupo de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa Multi-head Latent Attention (MLA). Conexiones residuales aprendidas mezclan estados entre capas y transmiten informacion del encoder y del predictor al decoder. Para un prompt de 4.096 tokens, cada una de las 16 capas del predictor de conceptos procesa 1.024 posiciones, un 75% menos que una capa a nivel de token, mientras que encoder y decoder siguen procesando todos los tokens.

El checkpoint Instruct se obtuvo mediante un merge ponderado de cuatro checkpoints SFT derivados de Base-Agentic (dos de matematicas y seguimiento de instrucciones, dos de tareas generales), fusionados en FP32 y guardados en BF16. El entrenamiento no utilizo RL (ni RLHF ni DPO segun la informacion disponible). Base-Agentic procede de una cadena de entrenamiento continuado: Base -> Base-Long -> Base-Agentic.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla de chat (`chat_template.jinja`).
- Seguimiento de instrucciones y respuesta a preguntas; el comportamiento por defecto es dar respuestas directas.
- Modo de razonamiento opcional (thinking mode) activable con `enable_thinking=True`, recomendado para matematicas, programacion y razonamiento complejo.
- Escritura y generacion de codigo.
- Razonamiento matematico.
- Tool calling / function calling, con servidor API local (LMDeploy) que admite definiciones de herramientas y resultados de herramientas.
- Capacidad de agente y razonamiento multi-paso en la variante Agent (thinking activado por defecto en esa variante).
- Contexto largo de hasta 262.144 tokens.
- Capacidad especial: prediccion de conceptos (NCP) como mecanismo interno de generacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales extensos de cliente o documentacion de producto dentro de la misma sesion.
- Generacion de codigo en produccion: al soportar tool calling, puede integrarse en pipelines para invocar linters, ejecutar pruebas o consultar APIs, con thinking mode para tareas de depuracion compleja.
- Asistentes de analisis de codigo sobre repositorios completos: la ventana de 262.144 tokens permite cargar archivos multiple y hacer preguntas de arquitectura o refactorizacion sin trocear el contexto.
- Razonamiento matematico y resolucion de problemas: el checkpoint procede de dos ejecuciones SFT centradas en matematicas, y el thinking mode mejora el rendimiento en este dominio.
- Agentes multi-paso con herramientas: aunque la variante Agent esta optimizada para ello, Instruct tambien permite definir herramientas y procesar resultados; util para orquestacion de tareas automatizadas.
- Analisis de documentos extensos en chino o ingles: resumenes, extraccion de entidades y preguntas sobre informes largos aprovechando el contexto extendido.
- Generacion de contenido asistida en entornos bilingues en/z h: redaccion de correos, documentacion tecnica o articulos con cambio de idioma dentro de la misma conversacion.

## Benchmarks y rendimiento

La model card indica que se publican resultados de 21 benchmarks para Sage-NCP-Preview-9B-Instruct y Qwen3.5-9B, pero las tablas completas no se incluyen en la informacion proporcionada. Dato de rendimiento disponible:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (checkpoint Base) | 2,60x respecto a Qwen3.5-9B-Base |
| Memoria GPU maxima (checkpoint Base, 16 peticiones concurrentes de 192K tokens de entrada) | 42,8 GiB en H200 |

No se han publicado en la informacion disponible los resultados numericos detallados de los 21 benchmarks de Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 17,8 GB de pesos, mas espacio para el cache KV; el checkpoint Base consumio 42,8 GiB de pico en H200 con 16 peticiones concurrentes de 192K tokens de entrada.
- GPU recomendadas: NVIDIA H200 (referencia del autor, ejecuta BF16 con contexto de 262.144 tokens en una sola GPU). No se proporcionan cifras para A100, H100 ni RTX 4090 en la informacion disponible.
- Encaje en GPU de consumo: no confirmado; el repo ocupa 17,8 GB, por lo que en BF16 no cabe en tarjetas consumer de menos de 24 GB; no obstante, no se especifican cuantizaciones alternativas.
- Opciones de despliegue documentadas: Transformers (conversaciones cortas), LMDeploy (respuestas largas, tool calling, servidor API local y pipeline Python), vLLM (seccion documentada en la model card).
- Limites de servidor API: por defecto 8.192 tokens por sesion; la conversacion, definiciones y resultados de herramientas, razonamiento y respuesta cuentan contra ese limite.
- Latencia y throughput de Instruct: dependen de la carga y de la configuracion de servicio; no se ofrecen cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Instruct | 8,90B denso | 262.144 | 2,60x decodificacion vs Qwen3.5-9B-Base (checkpoint Base); 21 benchmarks publicados no detallados en la info disponible | Apache 2.0 | Hugging Face, llama-style integraciones via LMDeploy/vLLM |
| Qwen3.5-9B | no disponible en la info proporcionada | no disponible | referencia de comparacion usada por el autor | no disponible | Hugging Face |
| Sage-NCP-Preview-9B-Agent | 8,90B denso | 262.144 | thinking activado por defecto | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Blender | 8,90B denso | 262.144 | especializado en scripts Python de Blender 5.0 | Apache 2.0 | Hugging Face |

No se dispone de mas datos de modelos comparables en la informacion proporcionada (por ejemplo Llama, Mistral u otros 9B) para completar la comparativa.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un modelo generativo sin RL, no se manipulan mecanismos de verificacion de hechos; sus respuestas largas o matematicas deben validarse.
- El thinking mode no esta activado por defecto en Instruct, y las respuestas directas pueden omitir pasos intermedios utiles en problemas complejos.
- El servidor API de LMDeploy limita por defecto a 8.192 tokens por sesion; aunque el contexto maximo es 262.144, el limite practico depende de la configuracion.
- Requiere `trust_remote_code` (codigo personalizado, clase `SageNCPForCausalLM`) y una version reciente de Transformers/LMDeploy; no es plug-and-play en cualquier runtime.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero requiere conservar avisos de licencia y atribuciones; conviene revisar las condiciones de la plantilla de chat y del codigo personalizado.
- Memoria en BF16: 17,8 GB de repo mas cache KV; en contexto extendido la memoria crece de forma notable (42,8 GiB de pico en el test del Base).
- No se proporcionan cifras de benchmarks completos en la informacion disponible, por lo que el rendimiento en tareas especificas debe medirse antes de adoptarlo en produccion.

## Enlaces

- Modelo Instruct en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Base-Agentic: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Checkpoint Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion completa (todos los checkpoints): https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Paper referenciado (arXiv): https://arxiv.org/abs/2609.10715
