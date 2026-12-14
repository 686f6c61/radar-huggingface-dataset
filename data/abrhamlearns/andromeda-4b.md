# abrhamLearns/Andromeda-4B

## Resumen

Andromeda-4B es un adaptador LoRA (PEFT) sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por el usuario abrhamLearns. Se presenta como un clasificador de seguridad de contenido compacto, de aproximadamente 4.000 millones de parametros, disenado de forma nativa para diez lenguas africanas: amharico, oromo, suajili, hausa, yoruba, igbo, twi, wolof, zulu y shona. El modelo aborda dos tareas: deteccion binaria de seguridad (etiquetas `safe`/`unsafe`) y clasificacion de dano en diez categorias.

Su relevancia radica en que evita la traduccion al ingles en el momento de la inferencia, un paso habitual en los sistemas de moderacion multilingues que introduce perdida de matices culturales y latencia adicional. Al estar empaquetado como adaptador LoRA sobre una base de 4B, el repositorio ocupa solo 2,1 GB y el autor declara un despliegue de aproximadamente 2,8 GB de VRAM en cuantizacion de 4 bits, lo que lo hace apto para infraestructura modesta y despliegue autoalojado con preservacion de privacidad.

El acceso a los pesos esta restringido (gated) para programas piloto de investigacion y tecnologia civica, y no se han publicado resultados de benchmarks ni detalles sobre el proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5 (modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1) |
| Parametros totales | ~4.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (mencionado por el autor para inferencia, ~2,8 GB de VRAM); otros formatos no disponibles |
| Idiomas soportados | am, om, sw, ha, yo, ig, tw, wo, zu, sn (10 lenguas africanas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 2,1 GB |
| Tarea | Clasificacion de seguridad binaria y clasificacion de dano en 10 categorias |
| Acceso | Restringido (gated), previa solicitud |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el modelo instructivo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, que a su vez es un transformer decoder-only de la familia Qwen3.5 con ajuste para 50 lenguas. El adaptador modifica los pesos del modelo base para especializarlo en clasificacion de seguridad, en lugar de generacion abierta. El repositorio contiene unicamente los pesos del adaptador en safetensors (2,1 GB), por lo que para la inferencia es necesario cargar el modelo base y aplicar el adaptador.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card solo indica que el modelo fue "engineered natively" para las diez lenguas, sin detallar el corpus ni el procedimiento de anotacion.

## Capacidades

- Clasificacion binaria de seguridad: emite una etiqueta `safe` o `unsafe` para un texto de entrada.
- Clasificacion de dano en 10 categorias: taxonomia multiple para tipologias de contenido danino (las categorias concretas no se detallan en la informacion disponible).
- Cobertura nativa de diez lenguas africanas sin traduccion intermedia al ingles.
- Inferencia autoalojada con preservacion de privacidad, apta para entornos con requisitos de soberania de datos.
- Despliegue ligero: ~2,8 GB de VRAM en 4 bits segun el autor.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de contenido en plataformas de mensajeria y redes sociales en Africa oriental y occidental: el modelo clasifica mensajes en suajili, hausa, yoruba o amharico sin pasar por traduccion automatica, reduciendo latencia y perdida de contexto cultural.
- Moderacion de comentarios en comunidades en linea multilingues: se puede integrar como filtro previo a la publicacion, derivando los casos `unsafe` a revision humana.
- Deteccion de discurso de odio en foros y grupos de chat: la clasificacion en diez categorias permite enrutar cada tipo de dano a distintos flujos de escalado.
- Tecnologia civica y ONG: el autor orienta el acceso a pilotos de investigacion y tecnologia civica, donde el modelo puede auditar corpus de medios locales en lenguas africanas.
- Investigacion en seguridad multilingue: sirve como linea base para estudiar el rendimiento de clasificadores de seguridad en lenguas de bajos recursos.
- Filtrado de datasets para entrenamiento: se puede usar para descartar contenido danino antes de construir corpus de preentrenamiento o ajuste fino en estas diez lenguas.
- Cumplimiento normativo en despliegues privados: al ejecutarse autoalojado, permite moderar contenido sensible sin enviar datos a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,8 GB en cuantizacion de 4 bits segun la model card; en precision completa (bf16/fp16) el modelo base de 4B requiere aproximadamente 8-9 GB, mas el adaptador.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 3060 de 12 GB o superior cubre el modelo en 4 bits con holgura, y una RTX 4090 o A100/H100 sobran para inferencia.
- Cabe en GPU de consumo: si, en 4 bits practicamente cualquier GPU con 4 GB o mas de VRAM; en bf16 se recomienda al menos 12 GB.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base), llama.cpp/Ollama si se convierte a GGUF, vLLM o TGI para servir el modelo base con el adaptador fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de una lista de alternativas equivalente en la informacion proporcionada. Como referencia estructural, se puede comparar con su modelo base y con clasificadores de seguridad genericos:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Andromeda-4B | ~4B (base) + LoRA | no disponible | 10 lenguas africanas | no disponible | Gated |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | ~4B | no disponible | 50 lenguas | no disponible | Publico |
| Clasificadores de seguridad genericos (p. ej. basados en Llama Guard) | variable | variable | predominantemente ingles | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con Llama Guard u otros clasificadores de seguridad.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en las diez lenguas es desconocido.
- El acceso esta restringido (gated): no se pueden evaluar los pesos sin solicitud previa.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Al ser un adaptador LoRA, requiere cargar el modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, con sus propios requisitos y licencia.
- Riesgo de alucinacion y de falsos positivos/negativos inherente a los clasificadores de seguridad; no se documenta calibracion ni umbrales recomendados.
- La taxonomia de las diez categorias de dano no se detalla en la informacion disponible.
- Cobertura limitada a diez lenguas africanas; no se documenta comportamiento fuera de ese conjunto.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a evasion (adversarial prompting).
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un modelo sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/abrhamLearns/Andromeda-4B
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
