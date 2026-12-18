# CladeTeam/Ouroboros-1.2B-PETase

## Resumen

Ouroboros-1.2B-PETase es un adaptador LoRA para generacion de proteinas, publicado por CladeTeam sobre su modelo base Ouroboros-1.2B (backbone Large v5). El adaptador está especializado en la generacion de secuencias de PETasa (PET hydrolase), una enzima de interes biotecnologico por su capacidad de degradar tereftalato de polietileno (PET). No es un modelo autonomo: contiene unicamente los tensores de bajo rango y requiere el backbone completo junto con el codigo de inferencia de Ouroboros.

El adaptador cubre dos direcciones (texto-a-proteina y proteina-a-texto), aunque el caso de uso principal es la generacion de proteinas a partir de descripciones textuales. Emplea LoRA con rango 64, alpha 128 y atencion sobre las proyecciones `q`, `k`, `v` y `o`. La relevancia actual reside en el uso de modelos de lenguaje como generadores condicionados de secuencias biologicas, una linea de trabajo emergente en protein design asistido por IA.

El repositorio tiene un tamano de 0,6 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (backbone Ouroboros-1.2B); configuracion texto-a-proteina con encoder de texto y decoder de proteina |
| Parametros totales | No disponible para el adaptador; el backbone base tiene 1,2B (segun el nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; la generacion tiene un maximo de 511 tokens nuevos |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del backbone) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (solo tensores LoRA de bajo rango) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el backbone Ouroboros-1.2B, que segun la model card corresponde a la version "Large v5". El adaptador es incompatible con los backbones de 92M, 365M y 770M, lo que indica que el ecosistema Ouroboros tiene varias escalas y que este LoRA esta acoplado especificamente a la de 1,2B.

La configuracion LoRA usa rango 64, alpha 128 y ataca las proyecciones de atencion `q`, `k`, `v` y `o`. El repositorio incluye dos conjuntos de adaptadores, `p_t5_model/` y `t_t5_model/`, ambos necesarios: el encoder de texto y el decoder de proteina. Los adaptadores soportan ambas direcciones, pero la direccion primaria es texto-a-proteina. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO.

## Capacidades

- Generacion de secuencias de proteinas condicionada por texto (texto-a-proteina), con tres niveles de descripcion: Tier 1 (actividad PET hydrolase), Tier 2 (familia cutinasa) y Tier 3 (superfamilia alpha/beta hydrolasa).
- Generacion inversa proteina-a-texto mediante los mismos adaptadores.
- Decodificacion por muestreo independiente (`num_beams=1`) y por beam search; la model card recomienda muestreo independiente con multiples rondas para obtener diversidad.
- Deduplicacion de secuencias generadas y generacion en multiples rondas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Diseno exploratorio de variantes de PETasa: generar candidatos de secuencia condicionados por descripciones de actividad (Tier 1) para su posterior filtrado computacional y validacion experimental.
- Exploracion de la familia cutinasa: usar el Tier 2 para muestrear secuencias cercanas a la familia cutinasa y analizar diversidad respecto a enzimas conocidas.
- Generacion amplia en la superfamilia alpha/beta hidrolasa: emplear el Tier 3 para explorar el espacio de secuencias de la superfamilia, con la advertencia de que la model card reporta secuencias repetitivas con beam sampling en este nivel.
- Anotacion inversa proteina-a-texto: dada una secuencia de interes, generar una descripcion textual que ayude a clasificarla o a construir prompts para nuevas generaciones.
- Generacion de librerias de candidatos para cribado: ejecutar multiples rondas con muestreo independiente y deduplicacion para producir un conjunto diverso de secuencias que alimente un pipeline de cribado in silico.
- Investigacion en protein design con LLM: usar el adaptador como caso de estudio de condicionamiento textual sobre un backbone de 1,2B para comparar estrategias de decodificacion (beam vs. sampling) en la generacion de proteinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta observaciones cualitativas de comprobaciones locales: con muestreo por beam en Tier 3 (4 o 50 beams) se obtuvieron secuencias muy repetitivas; con muestreo puro y un beam, 24 extracciones en los tres niveles no produjeron cadenas vacias ni repeticiones extremas de un solo residuo, 18 terminaron con EOS y 6 alcanzaron el limite de generacion (511 tokens nuevos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,6 GB y requiere cargar el backbone Ouroboros-1.2B completo, cuyo consumo depende de la precision y cuantizacion elegidas.
- GPU recomendadas: no disponible. Un backbone de 1,2B es manejable en GPUs consumer de gama media-alta en precision reducida, pero no hay datos oficiales en la informacion proporcionada.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion del backbone; no confirmado por el autor.
- Opciones de despliegue: el autor indica ejecutar desde el repositorio de codigo de Ouroboros con `./quickstart.sh petase`, pasando `--weights`, `--revision`, `--lora` y `--lora-direction text2prot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-1.2B-PETase | Adaptador LoRA sobre backbone de 1,2B | No disponible (max. 511 tokens nuevos) | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas) |
| Ouroboros-1.2B (backbone) | 1,2B | No disponible | No disponible | No disponible | Hugging Face |
| Backbones Ouroboros 92M / 365M / 770M | 92M, 365M, 770M | No disponible | No disponible | No disponible | Hugging Face (incompatibles con este adaptador) |

No se dispone de informacion sobre modelos comparables de otras familias especializados en generacion de PETasa.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el backbone Ouroboros-1.2B y el codigo de inferencia de Ouroboros; no funciona con los backbones de 92M, 365M ni 770M.
- La model card advierte explicitamente de que las comprobaciones de sintaxis de secuencia y de motivos no establecen actividad de degradacion de PET; se requiere validacion experimental de la actividad.
- El limite de generacion es de 511 tokens nuevos, por lo que algunas secuencias pueden quedar incompletas (6 de 24 extracciones alcanzaron el limite en las pruebas locales).
- El beam sampling en Tier 3 produce secuencias muy repetitivas; se recomienda muestreo independiente con multiples rondas.
- Riesgo de alucinacion en el sentido de generar secuencias plausibles pero sin actividad real; no hay garantia de funcion biologica.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Idioma: solo ingles en las descripciones de condicionamiento.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.2B-PETase
- Modelo base: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Coleccion Ouroboros: https://huggingface.co/collections/CladeTeam/ouroboros-6b193c63d6ce4656cf3f1f99
