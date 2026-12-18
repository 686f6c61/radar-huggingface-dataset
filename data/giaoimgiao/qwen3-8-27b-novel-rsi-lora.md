# giaoimgiao/Qwen3.8-27B-novel-rsi-lora

## Resumen

Qwen3.8-27B-novel-rsi-lora es un adaptador LoRA (PEFT) publicado por el usuario giaoimgiao sobre el modelo base Qwen/Qwen3.8-27B-FP8 de Alibaba. Su proposito es especializar al modelo en la escritura de novela china (网文, web novel), con un enfoque tecnico poco habitual: en lugar de entrenar al modelo para copiar frases de un corpus, el adaptador le ensena a localizar donde debe insertarse una escena concreta dentro de un texto ya existente y con que estilo escribirla.

El adaptador tiene rango 32, alpha 64 y cubre 10 tipos de target_modules, con un peso de repositorio de 0,9 GB. Se entreno con 176 ejemplos derivados de 88 capitulos de una novela (1,3 millones de caracteres), combinando dos tareas cruzadas: generacion de prosa a partir de una version censurada y clasificacion estructural del capitulo en cinco etapas narrativas.

Su relevancia radica en la metodologia de "concept entropy + position localisation": el autor documenta explicitamente por que un SFT convencional falla (similitud de 0,96 entre entrada y salida que permite copiar) y como el uso de etiquetas think para localizar posiciones y una tarea auxiliar de estructura narrativa evita ese atajo. Es un caso de estudio util para quien disena datasets de ajuste fino con tareas correlacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.8-27B; r=32, alpha=64, 10 tipos de target_modules |
| Parametros totales | No disponible (adaptador de 0,9 GB en repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso cutoff_len 13.000 tokens |
| Tipos de cuantizacion | El modelo base se publica en FP8 (FineGrainedFP8Config); el adaptador se carga en bf16 sobre el base de-cuantizado |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B-FP8, un transformer de 27.000 millones de parametros en formato FP8. La arquitectura interna del base (atencion, capas, atencion lineal o GQA) no se describe en la model card; solo se indica que la carga se hace con `AutoModelForImageTextToText`, lo que sugiere soporte multimodal en el modelo base, aunque la tarea entrenada es puramente de texto.

El entrenamiento se realizo con 176 ejemplos (88 capitulos x 2 tareas) durante 132 pasos (3 epocas, batch global 4, micro 1), con learning rate 2e-4 y scheduler OneCycle (coseno, pct_start 0,05), bf16, activation checkpointing y semilla 1234. El punto de partida fue un adaptador previo ("g3z adapter") mediante checkpoint-init. La innovacion principal es el diseno del dataset: la tarea A (88 ejemplos) empareja una version "limpia" del capitulo con el texto original y anade etiquetas think que localizan, mediante alineamiento de secuencias (SequenceMatcher), los bloques insertados o reemplazados de 30 o mas caracteres, indicando tras que frase del texto limpio falta un fragmento y de cuantos caracteres. La tarea B (88 ejemplos) pide clasificar el capitulo en cinco etapas narrativas (normal, transicion, progresion, acercamiento de camara y cierre desplazado) con evidencia textual. El autor reporta 11 patrones estructurales distintos entre los 88 capitulos, lo que evita que la tarea B sea trivial. La curva de perdida media por epoca baja de 0,942 a 0,793 y a 0,703, con una distribucion bimodal (53 pasos por debajo de 0,5 y 80 picos por encima) que el autor interpreta como la firma esperada del diseno: baja perdida en las tareas de copia y picos en las de generacion real.

## Capacidades

- Generacion de texto en chino orientada a ficcion y novela web (网文).
- Escritura creativa con control de estilo: el autor define un estilo propio ("estilo Fei") que combina terminos anatomicos directos con modificadores clasicos, con enfasis en descripcion fisica y ritmo de camara lento.
- Localizacion de posiciones de insercion: el adaptador aprende a emitir etiquetas think que indican tras que frase debe continuar una escena, en lugar de reescribir el texto completo.
- Clasificacion estructural de capitulos en cinco etapas narrativas con justificacion textual.
- Generacion a partir de esquema o resumen (27 de los 88 ejemplos de la tarea A son de este tipo).
- Continuacion de texto largo: el entrenamiento uso ventanas de hasta 13.000 tokens, con mediana de 5.096 y maximo de 11.424.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento general; las etiquetas think del entrenamiento son de localizacion, no de razonamiento libre.

## Casos de uso

- Continuacion de novelas web por capitulos: dado un capitulo censurado o resumido, el adaptador localiza los puntos donde falta desarrollo y genera la escena con el estilo entrenado, respetando la estructura narrativa del original.
- Control de calidad estructural en editoriales: la tarea B permite clasificar automaticamente un capitulo en las cinco etapas (normal, transicion, progresion, acercamiento, cierre desplazado) y detectar patrones repetidos entre capitulos, util para evaluar ritmo narrativo antes de publicar.
- Generacion a partir de esquema: los ejemplos de "大纲 + estilo Fei" permiten convertir un outline en prosa completa, util para autores que trabajan por capitulos con guion previo.
- Reescritura de escenas con estilo consistente: en lugar de reescribir un capitulo entero, se puede pedir al modelo que inserte o amplie una escena concreta manteniendo la voz del resto del texto.
- Estudio de metodologia de ajuste fino: el dataset y la curva de perdida documentados sirven como referencia para disenar tareas auxiliares que eviten el atajo de copia en SFT sobre pares de alta similitud.
- Prototipado de asistentes de escritura en chino: integrado sobre el modelo base en un pipeline de generacion de texto, puede servir como componente especializado en ficcion dentro de una herramienta de escritura.
- Analisis de corpus narrativo: la tarea de clasificacion estructural se puede aplicar a novelas existentes para extraer la distribucion de patrones narrativos por capitulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento por epoca (0,942, 0,793 y 0,703) y la distribucion de perdida por paso (53 pasos por debajo de 0,5 y 80 picos por encima).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 27.000 millones de parametros; en FP8 el peso ocupa aproximadamente 27 GB, y con de-cuantizacion a bf16 (como indica el codigo de ejemplo) se necesitan del orden de 54 GB solo para pesos, mas cache KV. No se proporcionan cifras oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para cargar el base en bf16 de-cuantizado con margen para contexto largo; con FP8 nativo, una A100 40 GB o L40S 48 GB podria ser suficiente segun el contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; en FP8 con cuantizacion adicional y contexto reducido podria ser ajustado, pero no esta documentado.
- Opciones de despliegue: el codigo de ejemplo usa transformers con `FineGrainedFP8Config(dequantize=True)` y `PeftModel.from_pretrained`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el adaptador es PEFT y requiere cargar el base por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-novel-rsi-lora | Adaptador LoRA sobre 27B | No disponible (entreno a 13.000 tokens) | Ficcion china, localizacion de posiciones y estructura narrativa | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B-FP8 (base) | 27B | No disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Otros LoRA de escritura creativa en chino | Variable | Variable | Estilo o generacion de ficcion | Variable | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en chino; no hay evidencia de transferencia a otros idiomas.
- El contenido del dataset incluye material sexual explicito y el adaptador esta disenado para generarlo; su uso en produccion requiere filtros y politicas de contenido adecuadas.
- El autor reporta que en la epoca 1 (paso 44) se produjo un colapso de la capacidad de "tres capitulos dorados" (las etiquetas think degeneraron en formato de localizacion y repeticion); se recupero en la epoca 3 (paso 132).
- En textos largos persisten repeticiones ocasionales; el autor recomienda continuacion por segmentos.
- El adaptador depende de un modelo base de 27B, lo que implica coste de inferencia alto y requisitos de VRAM significativos.
- La licencia Apache-2.0 se declara en la ficha, pero no se detalla si el dataset de entrenamiento (una novela concreta de 88 capitulos) impone restricciones adicionales sobre el uso comercial del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documenta el comportamiento con tool calling ni con tareas fuera de la ficcion china.
- La model card no describe la arquitectura interna del modelo base ni sus limites de contexto oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/giaoimgiao/Qwen3.8-27B-novel-rsi-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
