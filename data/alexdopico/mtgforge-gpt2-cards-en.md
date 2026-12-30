# AlexDopico/mtgforge-gpt2-cards-en

## Resumen

Unprinted · GPT-2 card generator (English) es un ajuste fino de GPT-2 small (124,4 millones de parametros) desarrollado por AlexDopico para generar cartas completas de Magic: The Gathering a partir de texto semilla. El modelo produce la estructura completa de una carta —nombre, coste de maná, linea de tipo, texto de reglas, fuerza/resistencia y rareza— en una serializacion con marcadores de campo, como `<START> <NAME> ... <COST> ... <TYPE> ... <TEXT> ... <RARITY> ... <END>`.

El proyecto parte del oracle text de Scryfall y se entreno sobre 28.273 cartas de una sola cara (una por Oracle ID). La version v4 (28 de diciembre de 2026) incorpora post-entrenamiento con DPO sobre la v3, con emparejamientos condicionados por color, y mejora la tasa de aceptacion N=1 del 66,8 % al 84,4 % reduciendo la copia literal de nombres del 20,0 % al 11,6 %.

Es relevante como ejemplo de ajuste fino pequeno y de bajo coste orientado a un dominio muy concreto: con 124 millones de parametros cabe en cualquier GPU de consumo y demuestra que tecnicas de preferencia (DPO) sobre un modelo base de 2019 mejoran de forma medible la calidad de generacion estructurada en un dominio cerrado. La ventana de contexto es la nativa de GPT-2 small (1.024 tokens), suficiente para una carta individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | 124.448.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (nativa de GPT-2) |
| Tipos de cuantizacion | Los pesos se publican en float16; no se listan cuantizaciones precalculadas (compatible con cuantizacion posterior a 8/4 bits mediante llama.cpp, bitsandbytes o similares) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (sobre pesos y codigo; no cubre el contenido de Wizards of the Coast) |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de `openai-community/gpt2` (GPT-2 small), un transformer decoder-only con 124,4 millones de parametros, atencion causal completamente densa y tokenizador BPE de GPT-2. No hay innovaciones arquitectonicas: el interes esta en la serializacion del dominio y en el procedimiento de entrenamiento.

El corpus de entrenamiento son 28.273 cartas de Magic: The Gathering de una sola cara, una por Oracle ID, extraidas de Scryfall. La version v2 limpio el dataset eliminando 125 cartas de playtest y no pertenecientes al juego (Mystery Booster 2 playtests, Heroes of the Realm, stickers) y tomando la rareza de la primera impresion de cada carta. La version v3 anyadio un prefijo `<COLORS>` a la serializacion para permitir condicionamiento por color. La version v4 aplica DPO sobre la v3 con beta=0,1 y pares condicionados por color, alcanzando una perdida de validacion de 0,8544 (media por token). Los pesos se almacenan en float16.

## Capacidades

- Generacion de cartas completas de Magic: The Gathering con marca de campo: nombre, coste de maná, tipo, texto de reglas, fuerza/resistencia y rareza.
- Generacion condicionada: la peticion puede fijar el comienzo de la carta, por ejemplo `<START> <NAME> Abyssal Dragon <COST> {4}{B}{R}`, y el modelo completa el resto.
- Condicionamiento por color mediante el prefijo `<COLORS>` introducido en la v3.
- Uso del simbolo `~` para referirse al nombre de la propia carta dentro del texto de reglas, convencion heredada del oracle text.
- Generacion de texto en ingles exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de diseno de cartas: un disenador escribe el nombre y el coste y el modelo propone tipo, texto de reglas y rareza coherentes, acelerando la generacion de borradores antes de la revision manual.
- Generacion de conjuntos personalizados para Cube o formatos caseros: se fijan prefijos de color y coste para poblar un pool de cartas jugables con coherencia interna.
- Creacion de contenido para juegos de cartas derivados o homenajes: el modelo produce textos con la sintaxis de Magic que sirven como punto de partida para un parser propio.
- Datos sinteticos para entrenar o evaluar otros modelos: las cartas generadas pueden usarse como aumentacion de datos en tareas de extraccion de entidades o clasificacion de texto de reglas.
- Educacion y divulgacion sobre diseno de juegos: permite generar ejemplos de coste, tipo y efecto para ilustrar principios de balance y economia de recursos.
- Demo interactiva de bajo coste: al caber en cualquier GPU de consumo, se puede desplegar como endpoint de generacion de texto en una aplicacion web o en TGI sin infraestructura dedicada.
- Exploracion de investigacion sobre DPO en dominios estructurados: sirve como caso reproducible de como el post-entrenamiento con preferencias mejora la tasa de aceptacion y reduce la copia literal de nombres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas comparativas con otros modelos). Las unicas metricas reportadas son internas del entrenamiento:

| Metrica | v3 | v4 |
|---|---|---|
| Perdida de validacion (media por token) | 0,8421 | 0,8544 |
| Aceptacion N=1 | 66,8 % | 84,4 % |
| Nombres copiados | 20,0 % | 11,6 % |
| Distinct-3 | 0,497 | 0,527 |
| Recompensa media | 0,175 | 0,390 |

Nota: la perdida de validacion de la v4 no es directamente comparable con la de versiones anteriores porque cada version se evaluo sobre un split distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 250 MB en float16 (124,4 millones de parametros); alrededor de 125-150 MB en cuantizacion de 8 bits y 70-80 MB en 4 bits.
- GPU recomendadas: cualquier GPU consumer desde una GTX 1050 Ti o superior; tambien funciona en CPU con latencia aceptable para generacion de 256 tokens.
- Cabe sin problema en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, Apple Silicon (M1 en adelante) y portatiles integrados con suficiente RAM.
- Opciones de despliegue: `transformers` (uso documentado en la model card), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama tras conversion a GGUF, y ONNX.
- Latencia y throughput estimados: no disponible; no se publican mediciones. Con 124 millones de parametros se espera generacion en tiempo real en GPU consumer, pero no hay cifras oficiales.
- Parametros de generacion recomendados por el autor: `do_sample=True`, `temperature=0.8`, `top_p=0.95`, `max_new_tokens=256`, con `eos_token_id` apuntando a `<END>`.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la informacion disponible. Como referencia estructural, cualquier ajuste fino de GPT-2 small comparte la misma arquitectura y requisitos, pero no hay datos de benchmarks ni de rendimiento de alternativas para comparar.

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| AlexDopico/mtgforge-gpt2-cards-en | 124,4 M | 1.024 | MIT | Generacion de cartas de Magic en ingles |
| openai-community/gpt2 (base) | 124,4 M | 1.024 | MIT | Generacion de texto generico |
| Alternativas especificas de generacion de cartas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo genera en ingles; no hay soporte multilingue.
- La ventana de contexto de 1.024 tokens limita la generacion a una carta por peticion y no permite razonamiento sobre conjuntos o historiales largos.
- Riesgo de alucinacion: el modelo puede producir mecanicas o combinaciones incoherentes con las reglas reales del juego; el propio autor reporta una tasa de copia literal de nombres del 11,6 % en la v4.
- Sesgo de dominio: entrenado unicamente con oracle text de Scryfall, por lo que puede reproducir convenciones de texto de cartas existentes y no explorar mecanicas originales fuera de esa distribucion.
- Licencia: la MIT cubre los pesos y el codigo del modelo, pero no el contenido de Wizards of the Coast; el proyecto es no oficial y no esta afiliado ni respaldado por Wizards.
- Idoneidad para produccion: su uso como generador de contenido comercial debe revisarse frente a los derechos de propiedad intelectual del juego original.
- No hay garantias de calidad fuera del formato serializado con marcadores; un parser o validador posterior es recomendable en cualquier pipeline.
- No se documenta soporte de tool calling, agentes ni salidas estructuradas mas alla del esquema de marcadores propio.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDopico/mtgforge-gpt2-cards-en
- Repositorio de codigo: https://github.com/AlejandroDopico2/unprinted
- Datos de cartas (Scryfall): https://scryfall.com
- Modelo base: https://huggingface.co/openai-community/gpt2
