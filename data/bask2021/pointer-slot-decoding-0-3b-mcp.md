# Bask2021/pointer-slot-decoding-0.3b-mcp

## Resumen

Pointer-Slot Decoding (PSD) 0.3B Prototype Checkpoint (MCP Reference) es un checkpoint de prototipo de ingenieria publicado por Bask2021, derivado mediante fine-tuning de taobao-mnn/MNN-Pocket-0.3B. Su proposito no es competir como modelo de proposito general, sino demostrar una tecnica de enrutamiento de herramientas y decodificacion de argumentos restringida por gramatica: combina sondeo de estados ocultos, puntuacion bilineal de punteros sobre un catalogo de herramientas y decodificacion forzada por prefijo dentro de una unica cache KV compartida.

El modelo tiene unicamente 302,831 millones de parametros unicos (0,303B) y esta orientado a ejecucion estructurada en entornos MCP (Model Context Protocol), con cuantizacion y despliegue en el borde. Es relevante ahora porque propone un patron de bajo coste (una sola cache KV para cuatro bloques) para que modelos sub-1B resuelvan tool calling con argumentos derivados del catalogo, algo habitualmente reservado a modelos de decenas de miles de millones de parametros. El propio autor advierte de que se trata de un prototipo de ingenieria con benchmarks sinteticos que no deben citarse como SOTA academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal 1D con self-attention estandar, sin mascaras 2D personalizadas; combina sondeo de estados ocultos, puntuacion bilineal de punteros (pointer scoring) y decodificacion forzada por prefijo sobre una cache KV compartida |
| Parametros totales | 302,831M (0,303B) unicos con embeddings compartidos (correccion del autor respecto a la cifra informal previa de 361,6M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion disponible en el repo (tag quantized); existe un bundle Apple MLX de 4 bits de 169 MiB; no se detallan otros esquemas |
| Idiomas soportados | Ingles y chino segun metadatos; el entrenamiento de enrutamiento se realizo solo en ingles sintetico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); variante MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

PSD mantiene la arquitectura del backbone base (MNN-Pocket-0.3B, familia Qwen3 segun los tags) con self-attention causal 1D estandar, sin mascaras de atencion 2D personalizadas y sin ampliacion de vocabulario: reutiliza tokens reservados del tokenizer. Sobre ese backbone se anaden tres mecanismos ya conocidos que operan dentro de una misma cache KV compartida: sondeo/routing desde estados ocultos, puntuacion bilineal para seleccionar la herramienta del catalogo y decodificacion forzada por gramatica de prefijo para los argumentos. El autor declara explicitamente que no reclama teoria matematica nueva ni SOTA academico.

El entrenamiento se realizo sobre 2.400 consultas sinteticas en ingles con plantillas, divididas en 2.400 de entrenamiento y 600 de test, abarcando 18 y 6 servidores MCP respectivamente, con argumentos planos y sin corpus conversacionales abiertos ni datos en chino. El informe tecnico v1.3.1 documenta un postmortem de entrenamiento conjunto en el que se recomienda aplicar RMSNorm antes de la proyeccion y usar recorte de gradiente y tasas de aprendizaje desacoplados entre las cabezas de la etapa 1 y el LoRA del backbone; con clip_grad_norm_(1.0) compartido y estados ocultos sin normalizar, el grad_norm escala hasta 90,01 y la LoRA de la etapa 2 queda inanicionada.

## Capacidades

- Generacion de texto con decodificacion restringida por gramatica de prefijo.
- Tool calling y function calling mediante enrutamiento a un catalogo de herramientas MCP suministrado por el usuario.
- Decodificacion de argumentos mediante punteros sobre valores del catalogo (pointer-slot decoding), con 0,00% de alucinacion fuera de catalogo por construccion.
- Ejecucion estructurada en un unico paso de enrutamiento con cache KV compartida.
- Capacidades multilingues limitadas: soporte declarado en ingles y chino, pero entrenamiento de enrutamiento exclusivamente en ingles.
- Cuantizacion y despliegue en hardware de borde, incluida una variante MLX de 4 bits para Apple Silicon.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutador de herramientas en asistentes MCP: el modelo recibe el catalogo de servidores y selecciona la herramienta y los argumentos en una sola pasada de decodificacion, lo que resulta adecuado por su mecanismo de punteros sobre catalogo y su cache KV unica.
- Autorizacion y validacion previa de llamadas en pipelines de agentes: al restringir los argumentos al catalogo, se usa como primera capa para filtrar llamadas mal formadas antes de llegar a un ejecutor con permisos.
- Automatizacion en dispositivos de borde: con 0,303B de parametros y una variante MLX 4-bit de 169 MiB, es viable en portatiles Apple Silicon y mini-PC para tareas de seleccion de funciones sin nube.
- Rellenado de formularios y parametros desde plantillas: la decodificacion forzada por prefijo garantiza que cada campo se emita con el formato esperado, util en integraciones con APIs internas.
- Prototipado e investigacion sobre decodificacion restringida: su funcion principal es servir de referencia reproducible para medir el equilibrio entre tokens ahorrados y ancho de banda en hardware concreto (el informe mide un punto de equilibrio de 5-6 tokens ahorrados en un M2 Ultra con 4 bits).
- Base para fine-tuning especifico de dominio: dado que el autor advierte que la cobertura out-of-distribution cae al 0,6% en BFCL v3 live, se usa como punto de partida para ajustar modelos de enrutamiento en un dominio concreto.
- Filtro de seguridad determinista complementario: combinado con una capa externa de politicas, sirve para detectar acciones destructivas o rutas no permitidas dentro del catalogo antes de ejecutarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible que sean validos como rendimiento academico. La model card incluye una tabla de MCP con K=32 obtenida sobre un benchmark sintetico de plantillas en ingles (2.400 train / 600 test, 18 / 6 servidores) que, segun la propia auditoria posterior, contiene atajos de catalogo ciego con puntuaciones del 99,44% al 100%. El autor pide tratar esos numeros estrictamente como registro de cordura del checkpoint y de paridad de cuantizacion, no como SOTA. Se menciona tambien una evaluacion clean-room sobre BFCL v4 con particion personalizada de herramientas no comparable al leaderboard oficial, cuyos resultados numericos no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para pesos completos en precision original; el bundle Apple MLX de 4 bits ocupa 169 MiB, lo que situa la inferencia por debajo de 1 GB en GPU o memoria unificada.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en cualquier GPU consumer moderna y en Apple Silicon (el informe cita mediciones reales en un Apple M2 Ultra con cuantizacion 4 bits).
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual y en mini-PC con poca VRAM.
- Opciones de despliegue: transformers con safetensors (libreria declarada), MLX en Apple Silicon y MNN (herencia del backbone taobao-mnn/MNN-Pocket-0.3B). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el informe tecnico reporta un punto de equilibrio de 5-6 tokens ahorrados respecto a la decodificacion estandar en un M2 Ultra con 4 bits; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSD 0.3B Prototype (este) | 0,303B | no disponible | Enrutamiento MCP con punteros y gramatica de prefijo | Apache-2.0 | Hugging Face, MLX 4-bit, espejo en ModelScope |
| taobao-mnn/MNN-Pocket-0.3B (base) | 0,303B | no disponible | LLM compacto de proposito general | no disponible en la informacion | Hugging Face |
| Modelos de tool calling sub-1B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base del que deriva.

## Limitaciones y advertencias

- No es un enrutador conversacional zero-shot: solo se entreno con 2.400 consultas sinteticas en ingles con plantillas, sin chino, sin corpus conversacionales abiertos y con argumentos planos.
- En BFCL v3 live zero-training (n=2.190, fuera de distribucion), la cobertura por defecto cae al 0,6% y AUROC se situa en 0,32-0,54. El autor exige fine-tuning especifico de dominio para cualquier aplicacion real.
- Los numeros de MCP con K=32 provienen de un benchmark sintetico con atajos de catalogo del 99,44% al 100%; no deben citarse como resultado academico.
- La ausencia del 0,00% de alucinacion fuera de catalogo no impide llamadas peligrosas dentro del catalogo: hay que aplicar comprobaciones deterministas de acciones destructivas, rutas y permisos en una capa externa.
- Entrenamiento conjunto delicado: sin RMSNorm previo a la proyeccion y sin recorte de gradiente y tasas desacopladas, el grad_norm alcanza 90,01 y la LoRA de la etapa 2 no converge.
- Licencia Apache-2.0, permisiva para uso comercial, pero el estado de prototipo y los avisos de la model card hacen desaconsejable su uso en produccion sin evaluacion propia.
- Longitud de contexto no especificada en la informacion disponible, lo que limita la planificacion de escenarios con catalogos muy grandes.
- El repo tiene un historial minimo (0 descargas, 1 like) y la version actual es v1.3.1, que reemplaza el marco academico anterior v1.2.4; conviene revisar el postmortem antes de reutilizar los resultados previos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Bundle Apple MLX 4-bit: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Repositorio GitHub: https://github.com/yes999zc/pointer-slot-decoding
- Release v1.3.1 y postmortem: https://github.com/yes999zc/pointer-slot-decoding/releases/tag/v1.3.1
- Informe tecnico en ingles (PDF): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_en.pdf
- Informe tecnico en chino (PDF): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_zh.pdf
- Pagina del proyecto: https://psd.bakeyzhang.dev
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25436807
- Espejo en ModelScope: https://www.modelscope.ai/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
