# AlexDopico/mtgforge-gpt2-cards-en

## Resumen

MTG Nameforge GPT-2 es un ajuste fino de GPT-2 small (124,4 millones de parametros) desarrollado por AlexDopico para generar cartas completas de *Magic: The Gathering* en ingles a partir de texto Oracle de Scryfall. El modelo produce la estructura completa de una carta —nombre, coste de mana, linea de tipo, texto de reglas, fuerza/resistencia y rareza— serializada mediante marcadores de campo como `<NAME>`, `<COST>`, `<TYPE>`, `<TEXT>` y `<RARITY>`.

Se trata de un proyecto de nicho orientado a la generacion creativa y al prototipado de cartas personalizadas, no a tareas generales de lenguaje. Su relevancia es acotada: sirve como ejemplo de ajuste fino de un modelo pequeno en un dominio muy estructurado, con un esquema de serializacion que permite condicionar la generacion fijando el prefijo (por ejemplo, nombre y coste de mana).

La version v2 fue entrenada sobre 28.273 cartas de una sola cara (una por Oracle ID) y almacena los pesos en float16. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia MIT, aunque los datos de origen pertenecen a Wizards of the Coast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal) |
| Parametros totales | 124.447.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 base admite 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (los pesos y el codigo; el contenido de Wizards of the Coast no queda cubierto) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai-community/gpt2` (GPT-2 small), un transformer decoder-only causal de 12 capas con 124,4 millones de parametros. No incorpora innovaciones arquitectonicas: la adaptacion al dominio se realiza exclusivamente mediante ajuste fino supervisado sobre texto serializado.

El conjunto de entrenamiento consta de 28.273 cartas de una sola cara, una por Oracle ID, con datos procedentes de Scryfall. Las cartas se serializan con marcadores de campo y el simbolo `~` representa el nombre de la propia carta, de modo que el modelo aprende a referenciarse a si mismo dentro del texto de reglas. La version v2 (2026-12-12, commit `b140760`) elimino 125 cartas de playtest y no pertenecientes al juego (Mystery Booster 2 playtests, Heroes of the Realm, stickers) y tomo la rareza de la primera impresion de cada carta. La perdida de validacion reportada es de 0,8807 por token en el nuevo split de validacion; el autor advierte que no es comparable con la de v1 (0,8881), aunque v1 obtiene 0,8806 en ese mismo split nuevo. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de cartas completas de *Magic: The Gathering* con todos sus campos: nombre, coste de mana, linea de tipo, texto de reglas, fuerza/resistencia y rareza.
- Generacion condicionada por prefijo: el prompt puede fijar el inicio de la carta (por ejemplo, `<START> <NAME> Abyssal Dragon <COST> {4}{B}{R}`) para controlar nombre y coste.
- Autoreferencia mediante el simbolo `~`, que el modelo sustituye por el nombre de la carta en el texto de reglas.
- Generacion de texto en ingles exclusivamente, dentro del dominio de cartas de MTG.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es un modelo de proposito general: fuera del dominio de cartas de MTG su comportamiento no esta garantizado.

## Casos de uso

- Prototipado de cartas personalizadas: un disenador introduce un nombre y un coste de mana como prefijo y el modelo completa tipo, texto de reglas, fuerza/resistencia y rareza, acelerando la generacion de borradores para sets caseros o cubes.
- Generacion masiva de ideas para drafts de diseno: ejecutando el modelo con muestreo (`temperature=0.8`, `top_p=0.95`) se obtienen muchas variantes de una misma carta para filtrar manualmente las mas interesantes.
- Herramientas de fans y comunidades: integracion en generadores web o bots que producen cartas aleatorias con la estructura de campos ya serializada, lista para renderizar en una plantilla de carta.
- Creacion de contenido para juegos derivados o homebrew: el esquema de marcadores permite parsear la salida y mapearla a un motor de reglas propio o a un formato de carta personalizado.
- Estudio de ajuste fino en dominios estructurados: sirve como referencia reproducible (codigo publico en GitHub, versiones y perdidas documentadas) para experimentos de fine-tuning de GPT-2 sobre datos serializados.
- Generacion de datos sinteticos para entrenamiento o evaluacion: el modelo puede producir pares de carta y texto de reglas para aumentar datasets de investigacion sobre generacion de texto estructurado.
- Educacion y divulgacion: ejemplo practico de como un modelo de 124 millones de parametros aprende un formato de dominio con marcadores explicitos y un token de fin `<END>`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrique reportado es la perdida de validacion por token: 0,8807 en la version v2 (0,8806 para v1 en el mismo split nuevo; 0,8881 para v1 en su split original).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en float16 (124,4 millones de parametros), mas el overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; al ser un GPT-2 estandar en safetensors, es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlexDopico/mtgforge-gpt2-cards-en | 124,4 M | no disponible (GPT-2 base: 1024) | Cartas de MTG en ingles | MIT (pesos y codigo) | Hugging Face, 56 descargas |
| openai-community/gpt2 | 124,4 M | 1024 | Proposito general en ingles | MIT | Hugging Face |
| Modelos de generacion de cartas de MTG alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables especificamente ajustados para generar cartas de *Magic: The Gathering*. La comparacion natural es con el modelo base GPT-2: misma arquitectura y tamano, pero sin el esquema de serializacion de campos ni el conocimiento del dominio de cartas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con cartas de MTG en ingles, hereda los sesgos de ese corpus y del GPT-2 base.
- Riesgo de alucinacion: alto en el sentido de que el modelo puede generar costes de mana, tipos o textos de reglas incoherentes con las reglas reales de MTG; la perdida de validacion de 0,8807 por token indica que la generacion no es exacta.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se documenta, aunque el GPT-2 base admite 1024 tokens, suficiente para una carta pero no para conversaciones largas.
- Restricciones de licencia: la licencia MIT cubre los pesos y el codigo del modelo, pero no el contenido de Wizards of the Coast (nombres de cartas y textos de reglas); el autor declara que es un proyecto no oficial no afiliado ni respaldado por Wizards of the Coast, con datos de Scryfall.
- Caveats para produccion: es un modelo de nicho con 56 descargas y 0 likes; no hay garantia de coherencia de reglas, no soporta tool calling ni agentes, y su uso fuera del dominio de cartas de MTG no esta garantizado.
- El propio autor advierte que la perdida de validacion de v2 no es comparable con la de v1 por el cambio de split.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDopico/mtgforge-gpt2-cards-en
- Codigo en GitHub: https://github.com/AlejandroDopico2/magic-card-name-generator
- Modelo base: https://huggingface.co/openai-community/gpt2
- Scryfall (fuente de datos): https://scryfall.com
