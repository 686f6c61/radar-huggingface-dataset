# Gar2007/Trinity

## Resumen

Trinity es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el proyecto independiente S.T.A.R., con sede en Italia. Se trata de un fine-tune del checkpoint `moonshotai/Kimi-K3.1-Pro` que ha sido expandido mediante una técnica de "expert upcycling": a cada una de sus 92 capas MoE se le anadieron 256 expertos nuevos, generados por fusion en el espacio de pesos de pares de expertos padre, hasta alcanzar un total de 1.152 expertos enrutados por capa. El resultado es un modelo de 3,56 billones de parametros (3.558.205.159.168, contados por Hugging Face a partir de los shards), que el autor presenta como el mayor modelo de pesos abiertos hasta la fecha de su publicacion.

El modelo esta disenado especificamente para dominios cientificos y de ingenieria donde el coste de un error es alto: diseno digital de hardware y RTL, mecanica orbital y sistemas espaciales, y fisica. La filosofia del proyecto es "verificacion primero": Trinity propone respuestas y el ecosistema de herramientas de S.T.A.R. (comprobadores de equivalencia de circuitos, integradores independientes de orbitas, solvers formales) las valida, adjuntando el metodo y el "recibo" reproducible de cada comprobacion.

La relevancia actual de Trinity radica en dos factores. Por un lado, su escala: supera en parametros a los mayores modelos abiertos previos (en torno a 2,8 T). Por otro, la publicacion completa de artefactos: pesos en MXFP4 (96 shards, 1,97 TB), la cache de activaciones de su ultima capa sobre 2,1 millones de tokens cientificos (147 GB), y mas de 1,35 TB de datos cientificos abiertos, todo sin solicitud de acceso. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales, aunque la model card no detalla la arquitectura de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 93 capas, de las cuales 92 son capas MoE; 1.152 expertos enrutados por capa |
| Parametros totales | 3.558.205.159.168 (3,56 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en MXFP4; tag de repo "8-bit"; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | `other`, bajo nombre `kimi-k3.1-pro` (licencia personalizada del modelo base; consultar el archivo LICENSE) |
| Formato de pesos | `.safetensors` (96 shards, MXFP4, 1,97 TB); requiere `trust-remote-code` |

## Arquitectura y entrenamiento

Trinity es un transformer MoE derivado de Kimi-K3.1-Pro. Su innovacion principal es el "expert upcycling": en cada una de las 92 capas MoE se crearon 256 expertos nuevos (23.552 en total) mediante fusion en el espacio de pesos de dos expertos padre, y cada uno recibio su propia fila en el router. Estos expertos son enrutables desde el primer dia, es decir, representan capacidad adicional lista para ser especializada. El autor indica que cada cabecera de shard fue verificada para confirmar la presencia de 1.152 expertos y un router de 1.152 filas en cada capa MoE.

El proceso de construccion descrito incluye la transmision de casi dos terabytes de pesos a traves de las herramientas propias del proyecto, la verificacion de los 96 shards, la captura de los estados internos de la ultima capa sobre 2,1 millones de tokens de ciencia, y la recopilacion de 1,35 TB de datos cientificos abiertos. Todo el proceso se ejecuto sobre tiempo de cloud alquilado y gratuito. No se especifican en la informacion disponible el numero de tokens de entrenamiento del fine-tune, la composicion exacta del dataset de ajuste, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un "Trinity Science Adapter" evaluado sobre un conjunto sellado de articulos publicados despues del 1 de noviembre de 2026, pero no detalla su arquitectura ni su metodo de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general, heredados del checkpoint base Kimi-K3.1-Pro.
- Especializacion declarada en diseno de hardware digital y RTL, mecanica orbital y sistemas espaciales, y fisica.
- Capacidades multimodales de entrada (pipeline `image-text-to-text`), aunque el alcance concreto no esta detallado en la informacion disponible.
- Integracion con herramientas de verificacion del ecosistema S.T.A.R.: comprobacion de equivalencia de circuitos, integradores independientes de orbitas y comprobaciones formales exhaustivas.
- Servido mediante API de chat compatible con OpenAI una vez desplegado, lo que permite conectar cualquier cliente o herramienta que acepte un proveedor compatible.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la compatibilidad con la API de OpenAI lo hace plausible.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Verificacion de disenos RTL: Trinity puede proponer modificaciones o correcciones sobre codigo Verilog/VHDL y el comprobador de equivalencia de S.T.A.R. valida formalmente que el circuito resultante es equivalente al de referencia, lo que encaja en flujos de trabajo con OpenROAD, Yosys y kits SKY130, GF180MCU o IHP SG13G2.
- Mecanica orbital y analisis de conjunciones: el modelo puede asistir en el calculo y la revision de efemerides y maniobras, con un integrador independiente que recalcula la orbita por una segunda via y emite un recibo reproducible.
- Investigacion en fisica asistida: generacion de hipotesis, derivaciones y comprobaciones sobre datos cientificos abiertos (TESS, ChEMBL, PubChem, PDB) incluidos en Trinity-SciData, con trazabilidad del metodo.
- Especializacion sobre la cache de activaciones: investigadores pueden ajustar y evaluar la ultima capa de Trinity sobre los estados internos ya capturados (147 GB, 2,1 millones de tokens) en una sola GPU, sin necesidad de cargar los 2 TB del modelo completo.
- Laboratorio educativo y de prototipado: Trinity Starter (21 KB) permite a cualquier equipo comprobar su hardware y ejecutar laboratorios de verificacion offline (por ejemplo, la prueba exhaustiva de un sumador de 8 bits sobre 131.072 entradas) antes de abordar descargas grandes.
- Plataforma de evaluacion de tecnicas de upcycling: al publicar los pesos, la configuracion y los artefactos de expansion, Trinity sirve como banco de pruebas para estudiar como se comportan los expertos fusionados y disenar estrategias de especializacion posteriores.
- Despliegue como servicio cientifico interno: servido con SGLang en un servidor multi-GPU y expuesto mediante API compatible con OpenAI, puede integrarse en pipelines internos de laboratorio que ya usen ese formato.

## Benchmarks y rendimiento

La model card reporta resultados del Trinity Science Adapter sobre un conjunto sellado de articulos publicados despues del 1 de noviembre de 2026, expresados como diferencia respecto al checkpoint base:

| Dominio | Diferencia frente al base | Intervalo de confianza |
|---|---|---|
| Diseno de chips | −0,20 % | 95 %, enteramente por debajo de cero |
| Fisica | −0,35 % | 95 %, enteramente por debajo de cero |
| Texto general | dentro de la guarda | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden a una metrica de error sobre un conjunto propio y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados en MXFP4 ocupan 1,97 TB, por lo que la inferencia en precision completa requiere un nodo multi-GPU con al menos 2,1 TB de VRAM agregada y mas de 2,1 TB de disco libre.
- GPU recomendadas: el autor sugiere servir con SGLang y `--tp 16` (tensor parallelism sobre 16 GPUs); encajan nodos de A100 80 GB, H100 80 GB o H200. La validacion de servido por parte de S.T.A.R. esta en curso segun la model card.
- GPU de consumo: el modelo completo no cabe en ninguna GPU de consumo. La unica via practica en hardware modesto es trabajar con la cache de activaciones de la ultima capa (147 GB), que el autor indica que puede especializarse y evaluarse en una sola GPU.
- Opciones de despliegue: SGLang (soporta la arquitectura, con `trust-remote-code`); implementacion de referencia propia de S.T.A.R. capa por capa; cliente compatible con la API de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trinity | 3,56 T (MoE, 1.152 expertos/capa) | no disponible | `other` (kimi-k3.1-pro) | Pesos abiertos, 96 shards MXFP4 |
| Kimi-K3.1-Pro (base) | no disponible | no disponible | kimi-k3.1-pro | Checkpoint base del que deriva Trinity |
| Mayores modelos abiertos previos (segun el autor, ~2,8 T) | ~2,8 T | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento comparables entre estos modelos, por lo que la comparativa se limita a escala y disponibilidad. No se dispone de alternativas adicionales documentadas en la informacion disponible.

## Limitaciones y advertencias

- Licencia personalizada `kimi-k3.1-pro`: las condiciones de uso comercial no estan resumidas en la informacion disponible y deben consultarse en el archivo LICENSE antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas; el propio diseno del proyecto asume que la respuesta debe verificarse con herramientas externas, no aceptarse por si sola.
- Los benchmarks reportados son diferencias de error sobre un conjunto propio y sellado, no resultados absolutos ni comparables con benchmarks estandar; no deben interpretarse como una medida de calidad general.
- Idiomas soportados no documentados: no hay garantia de comportamiento adecuado fuera de los idiomas del checkpoint base.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Los parametros activos no se especifican, de modo que no puede estimarse el coste computacional real por token.
- El servido con SGLang esta en validacion por parte del autor; la implementacion de referencia es capa por capa y presumiblemente lenta.
- El modelo tiene muy poca traccion (13 descargas, 0 likes) y fue creado y actualizado el mismo dia; no hay evidencia independiente de su calidad ni de su reproducibilidad.
- La afirmacion de ser "el mayor modelo de pesos abiertos" es del propio autor ("to the best of our knowledge") y no esta contrastada de forma independiente en la informacion disponible.
- Requiere `trust-remote-code`, lo que implica ejecutar codigo del autor en el entorno de despliegue; conviene auditar dicho codigo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gar2007/Trinity
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Cache de activaciones (train2): https://huggingface.co/datasets/STAR-future/Trinity-k3cache-train2
- Cache de activaciones (train3): https://huggingface.co/datasets/STAR-future/Trinity-k3cache-train3
- Trinity-SciData: https://huggingface.co/datasets/STAR-future/Trinity-SciData
- Trinity-SpaceData: https://huggingface.co/datasets/STAR-future/Trinity-SpaceData
- Trinity Starter: https://andrea07072000.github.io/S.T.A.R.-/phisis/#trinity
