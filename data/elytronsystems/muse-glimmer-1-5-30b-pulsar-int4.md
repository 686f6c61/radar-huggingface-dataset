# ElytronSystems/Muse-Glimmer-1.5-30B-pulsar-int4

## Resumen

Muse Glimmer 1.5 30B pulsar-int4 es un contenedor de inferencia listo para servir publicado por ElytronSystems que empaqueta los pesos INT4 oficiales de Meta (modelo principal y drafter de decodificacion especulativa) para el motor pulsar. No es un modelo nuevo ni un reentrenamiento: mantiene los pesos cuantizados de Meta sin recuantizar y anade la configuracion necesaria para ejecutarlo con decodificacion especulativa en GPUs Turing conectadas por NVLink. El repositorio ocupa 33,9 GB segun los metadatos del Hub y el propio autor indica 17,8 GB en disco.

El modelo subyacente es multimodal de tipo image-text-to-text, con 17.478.907.136 parametros segun los metadatos del Hub (el nombre comercial indica 30B, lo que sugiere un total nominal distinto al peso almacenado en INT4). Incorpora un codificador de vision que acepta imagenes PNG y JPEG enviadas en base64, con un coste de hasta 4.096 tokens por imagen, y el autor ha servido el sistema con 131.072 tokens de contexto.

Su relevancia es practica: permite ejecutar un modelo multimodal de esta escala en dos tarjetas profesionales Turing de 16 GB cada una, con velocidades de 89-116 tokens/s gracias al drafter DFlash-2. Esta es la primera version con codificador de vision; la subida inicial del 28 de diciembre de 2026 carecia de el. Es un build no oficial, no afiliado a Meta, y solo carga en pulsar v0.5.9-beta.11 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text con decodificacion especulativa (modelo principal + drafter DFlash-2); arquitectura interna del transformer no especificada |
| Parametros totales | 17.478.907.136 (metadatos del Hub); nombre comercial 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion servida y probada por el autor) |
| Tipos de cuantizacion | INT4 con group size 256 en lineales de LM y drafter; INT4 e INT8 con group size 32 en el codificador de vision; BF16 en normas, convoluciones y selector de tokens; F32 en normas, sesgos y tabla de posiciones de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluida) |
| Formato de pesos | safetensors (libreria pulsar; no compatible con vLLM, transformers ni llama.cpp) |

## Arquitectura y entrenamiento

El contenedor agrupa dos modelos INT4 originales de Meta: el modelo principal `meta-models/Muse-Glimmer-1.5-30B-INT4` y el drafter `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, utilizado para decodificacion especulativa. El autor declara que no se ha recuantizado nada: los lineales del modelo de lenguaje, el embedding y la cabeza de salida conservan la cuantizacion INT4 con group size 256 de Meta, y el codificador de vision mantiene su INT4/INT8 con group size 32. Los componentes que Meta distribuye en BF16 (normas, convoluciones y selector de tokens del drafter) se mantienen en BF16, mientras que las normas, sesgos y tabla de posiciones del codificador de vision se han ampliado de BF16 a F32.

La decodificacion especulativa esta activada por defecto y, segun el autor, produce texto identico al obtenido sin drafter en todas las ejecuciones con decodificacion avariciosa. El encaminamiento multimodal convierte imagenes PNG o JPEG en hasta 4.096 tokens; una captura de 1920x1080 consume 2.691 tokens. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion (RLHF/DPO), puesto que el contenedor no entrena ningun componente y remite a las model cards de Meta incluidas en el repositorio.

## Capacidades

- Generacion de texto y conversacion multiturno con ventanas de hasta 131.072 tokens.
- Razonamiento y modo de razonamiento integrado en la API (el autor indica que chat, reasoning y llamadas a herramientas funcionan sobre las APIs de OpenAI y Anthropic).
- Llamadas a herramientas (tool calling) al estilo OpenAI y Anthropic.
- Entrada de imagenes en mensajes de usuario y en resultados de herramientas, en PNG o JPEG codificadas en base64.
- Decodificacion especulativa activada por defecto mediante el drafter DFlash-2.
- Salida coherente con y sin drafter en decodificacion avariciosa (identidad textual verificada por el autor).
- Capacidad de servidor multi-GPU con paralelismo de tensor por P2P sobre NVLink.
- Vision limitada a imagenes estaticas: el video no esta soportado y la carcasa no incluye capa de audio.
- Idiomas: no disponible; el repositorio no enumera lenguas soportadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multiturno de largo alcance gracias a los 131.072 tokens de contexto y al soporte de las APIs de OpenAI y Anthropic, lo que facilita integrarlo en backends existentes sin reescribir el cliente.
- Analisis de capturas y documentos tecnicos: al aceptar imagenes en base64 con un coste de hasta 4.096 tokens por imagen (2.691 para una captura 1920x1080), es adecuado para revisar paneles de control, terminales y graficos; el autor verifico lecturas correctas de un dashboard, una terminal y un grafico.
- Generacion de codigo asistida: con 116 tokens/s en codigo (decodificacion avariciosa con drafter) y tool calling, puede alimentar autocompletado o agentes de programacion en entornos con dos GPUs Turing de 16 GB.
- Agentes multi-paso con herramientas: el soporte de function calling y razonamiento permite orquestar flujos que alternan llamadas a herramientas y lectura de imagenes de resultado.
- Despliegue en infraestructura legada de gama profesional: al estar probado en dos Quadro RTX 5000 (Turing, 16 GB cada una) unidas por NVLink, es una opcion para equipos sin Ampere, Hopper o Ada.
- Procesamiento por lotes de imagenes con extraccion de texto y datos: el codificador de vision tarda unos 0,2 s en una foto de 512x512 y 2,7 s en el tamano maximo, adecuado para lotes moderados con lectura asistida por LLM.
- Asistentes de documentacion con recuperacion de contexto extenso: los 131.072 tokens permiten inyectar manuales completos y preguntar sobre ellos en un unico prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. El autor advierte explicitamente de que las puntuaciones publicadas por Meta no deben leerse como puntuaciones de este contenedor.

Los unicos datos publicados son internos del autor:

| Metrica | Resultado |
|---|---|
| KL media frente a la implementacion de referencia de Meta (INT4) | 0,033 |
| Coincidencia de token top-1 frente a la referencia | 166 de 186 (con 16 empates cercanos) |
| Referencia frente a si misma sin redondeo INT8 de activaciones | KL 0,026; 91,4 % de coincidencia |
| Diferencia del codificador de vision frente a transformers en FP32 (6 imagenes sinteticas) | 0,2 % - 4,7 % (el redondeo a 16 bits por si solo causa 0,1 % - 4,8 %) |
| Diferencia total incluyendo redimensionado de imagen | hasta 11 % |

Rendimiento medido en dos RTX 5000 por NVLink, una peticion a la vez, 400 tokens generados, decodificacion avariciosa:

| Modo | Sin drafter | Con drafter |
|---|---|---|
| Codigo | 44 tokens/s | 116 tokens/s |
| Prosa | 44 tokens/s | 89 tokens/s |
| Codigo con muestreo (temperatura 0,7) | no disponible | 89 tokens/s |
| Prosa con muestreo (temperatura 0,7) | no disponible | 79 tokens/s |

Lectura de prompts largos: aproximadamente 1.400 tokens/s.

## Requisitos de hardware

- VRAM: el autor no publica una cifra de VRAM total; indica 17,8 GB en disco y que el codificador de vision consume unos 1,2 GB en cada una de las dos tarjetas. El contenedor esta pensado para repartirse entre dos GPUs.
- GPU recomendadas: dos Quadro RTX 5000 (Turing, 16 GB cada una) unidas por NVLink, unica configuracion probada por el autor.
- Consumer GPU: no disponible; no se documenta ejecucion en una sola GPU de consumo.
- Opciones de despliegue: solo `pulsar-server` (pulsar v0.5.9-beta.11 o posterior), con dos procesos (worker y leader) y transporte P2P por NVLink; no carga en vLLM, transformers ni llama.cpp. Existe el flag `--no-vision` para omitir el codificador de vision y rechazar imagenes.
- Latencia y throughput: 116 tokens/s en codigo y 89 en prosa con decodificacion avariciosa y drafter activo; 89 y 79 tokens/s respectivamente con temperatura 0,7; lectura de prompts a unos 1.400 tokens/s. Codificacion de imagen: 0,2 s (512x512), 1 s (1400x1100) y 2,7 s en el tamano maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos de despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-pulsar-int4 (este) | 17.478.907.136 (metadatos Hub) | 131.072 | pulsar unicamente | Apache 2.0 | Multimodal imagen-texto, decodificacion especulativa DFlash-2, probado en 2x RTX 5000 por NVLink |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base de Meta) | no disponible | no disponible | no disponible | Apache 2.0 (indicada en este repo) | Pesos INT4 de origen; el contenedor no los modifica |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (drafter) | no disponible | no disponible | no disponible | Apache 2.0 (indicada en este repo) | Drafter para decodificacion especulativa incluido en el contenedor |

Otras alternativas de mismo tamano o tarea: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no esta afiliado ni respaldado por Meta; los cambios respecto a los pesos originales se documentan en NOTICE.
- Compatibilidad restringida: solo carga en pulsar v0.5.9-beta.11 o superior; no funciona en vLLM, transformers ni llama.cpp, lo que limita la portabilidad del despliegue.
- Configuracion unica probada: dos Quadro RTX 5000 por NVLink; el rendimiento en otra topologia o con mas de una peticion concurrente no esta documentado.
- Sin video: la entrada se limita a imagenes estaticas PNG o JPEG en base64, y la model card de Meta sobre uso previsto y limitaciones se aplica aqui con esa excepcion.
- Calidad no verificada frente a benchmarks publicos: el autor declara que no ha ejecutado benchmarks publicos y que no deben usarse las cifras de Meta como cifras de este contenedor.
- Desviacion frente a la referencia: la KL media de 0,033 frente a la implementacion de referencia de Meta supera el limite estricto que el propio autor se fijo, aunque la muestra es pequena (186 tokens).
- Vision con desviaciones: hasta un 11 % de diferencia respecto a transformers en FP32 incluyendo el redimensionado, y errores observados de posicionamiento de dos puntos en el eje de un grafico.
- Sesgos y alucinacion: no hay evaluacion publicada en este contenedor; el autor remite a las model cards de Meta (META_MODEL_CARD.md y META_DRAFTER_MODEL_CARD.md) para uso previsto, limitaciones y seguridad.
- Idiomas: no disponible; no se enumeran lenguas soportadas, por lo que el rendimiento multilingue no puede evaluarse con la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se conserva USAGE_POLICY.md de Meta, cuyas condiciones de uso deben revisarse antes de productos en produccion.
- Coste de imagen en contexto: cada imagen puede consumir hasta 4.096 tokens, lo que reduce de forma significativa el contexto efectivo en conversaciones con muchas imagenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElytronSystems/Muse-Glimmer-1.5-30B-pulsar-int4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos de referencia incluidos en el repositorio: `USAGE_POLICY.md`, `META_MODEL_CARD.md`, `META_DRAFTER_MODEL_CARD.md`, `NOTICE`, `SHA256SUMS`
