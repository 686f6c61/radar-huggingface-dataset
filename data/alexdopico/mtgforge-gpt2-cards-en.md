# AlexDopico/mtgforge-gpt2-cards-en

## Resumen

Unprinted GPT-2 card generator (English) es un ajuste fino de GPT-2 small (openai-community/gpt2) publicado por AlexDopico, especializado en generar cartas completas de *Magic: The Gathering* a partir del texto Oracle de Scryfall. El modelo produce todos los campos de una carta —nombre, coste de maná, línea de tipo, texto de reglas, fuerza/resistencia y rareza— serializados con marcadores de campo, lo que permite condicionar la generación desde el prompt.

El modelo tiene 124.448.256 parámetros totales (124,4 M) y una ventana de contexto heredada de GPT-2: 1.024 tokens. Se entrenó sobre 28.273 cartas de una cara (una por Oracle ID) y alcanza una pérdida de validación de 0,8421 por token en la versión v3 (2026-12-27). Los pesos están en float16 y se distribuyen en formato safetensors con licencia MIT.

Su relevancia es acotada pero concreta: es un modelo pequeño, ejecutable en CPU o en GPU de gama de entrada, útil para prototipar generadores de cartas, estudiar ajuste fino de modelos de lenguaje sobre datos estructurados o alimentar herramientas de diseño de contenido para *Magic*. El proyecto es un trabajo de aficionado no afiliado a Wizards of the Coast.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador GPT-2 (gpt2 small) |
| Parámetros totales | 124.448.256 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (heredada de GPT-2; no se indica ampliación en la información disponible) |
| Tipos de cuantización | No disponible (pesos publicados en float16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (cubre pesos y código; no el contenido de Wizards of the Coast) |
| Formato de pesos | Safetensors (float16) |
| Modelo base | openai-community/gpt2 |
| Biblioteca | transformers |
| Tarea | text-generation |
| Tamaño del repositorio | 0,7 GB |
| Descargas / likes | 80 descargas, 0 likes (a 2026-12-27) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de GPT-2 small, un transformer decodificador autorregresivo con 124,4 M de parámetros y atención de contexto completo limitada a 1.024 tokens. No incorpora innovaciones arquitectónicas adicionales respecto al modelo base; la contribución está en la formulación del formato de serialización de cartas con marcadores de campo (`<START>`, `<NAME>`, `<COST>`, `<TYPE>`, `<TEXT>`, `<RARITY>`, `<END>` y, en v3, `<COLORS>`) y en el conjunto de datos.

El entrenamiento se realizó sobre 28.273 cartas de una sola cara, una por Oracle ID, extraídas del texto Oracle de Scryfall. En la versión v2 se eliminaron 125 cartas de playtest y no jugables (Mystery Booster 2 playtests, Heroes of the Realm, adhesivos) y se tomó la rareza de la primera impresión de cada carta. La versión v3 añadió el prefijo `<COLORS>` para condicionar la generación por color. No se indica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; los datos disponibles solo mencionan aprendizaje supervisado con pérdida de validación como métrica. El símbolo `~` representa el nombre de la propia carta en el texto de reglas.

## Capacidades

- Generación de cartas completas de *Magic: The Gathering* en inglés: nombre, coste de maná, línea de tipo, texto de reglas, fuerza/resistencia y rareza.
- Generación condicionada por prefijo: el prompt puede fijar el inicio de la carta (por ejemplo, nombre y coste) para guiar el resto.
- Condicionamiento por color mediante el prefijo `<COLORS>` introducido en v3.
- Serialización estructurada con marcadores de campo y terminación mediante el token `<END>`.
- Generación de texto autorregresiva con muestreo configurable (temperatura, top-p, longitud máxima).
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni pensamiento estructurado.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).

## Casos de uso

- Prototipado de generadores de cartas: usar el modelo con muestreo (temperatura 0,8 y top-p 0,95, como sugiere la model card) para producir borradores de cartas nuevas a partir de un nombre o un coste fijado en el prompt.
- Herramientas de diseño para creadores de contenido de *Magic* o de juegos de cartas coleccionables: generar variantes de cartas con restricciones de color y rareza para inspirar diseño.
- Condicionamiento por atributos: fijar `<NAME>`, `<COST>` o `<COLORS>` en el prompt para explorar combinaciones coherentes de coste, texto y rareza.
- Investigación sobre ajuste fino de modelos de lenguaje pequeños sobre datos estructurados: el proyecto sirve como caso de estudio reproducible por incluir código, versionado del dataset y métricas de validación.
- Generación de datasets sintéticos de cartas para aumentar datos de entrenamiento de otros modelos o para pruebas de sistemas de análisis de cartas.
- Despliegue ligero en entornos con recursos limitados: al ser un modelo de 124,4 M en float16, puede ejecutarse en CPU o en GPUs de gama de entrada para demos interactivas.
- Evaluación de formatos de serialización: comparar el impacto de marcadores de campo y prefijos de condicionamiento (como `<COLORS>`) en la calidad de la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación del propio autor:

| Versión | Fecha | Pérdida de validación | Notas |
|---|---|---|---|
| v1 | 2026-12-12 | 0,8881 | Lanzamiento inicial |
| v2 | 2026-12-12 | 0,8807 | Dataset más limpio (se eliminaron 125 cartas de playtest y no jugables); rareza de la primera impresión |
| v3 | 2026-12-27 | 0,8421 | Prefijo `<COLORS>` para condicionamiento por color |

Las pérdidas de v2 y v3 se miden en un nuevo split de validación, por lo que no son comparables con v1 según el propio autor (v1 obtiene 0,8806 en ese nuevo split).

## Requisitos de hardware

- VRAM estimada para inferencia: con 124,4 M de parámetros en float16, los pesos ocupan aproximadamente 250 MB; en cuantización de 8 bits o 4 bits (no publicada por el autor, pero aplicable con herramientas estándar) bajaría a unos 125-65 MB.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; tarjetas como RTX 3050, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; no se documentan variantes GGUF para llama.cpp ni para Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables específicos de generación de cartas de *Magic: The Gathering*. Como referencia de la categoría de modelos pequeños ajustados de propósito específico:

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlexDopico/mtgforge-gpt2-cards-en | 124,4 M | 1.024 tokens | Generación de cartas MTG en inglés | MIT | Hugging Face |
| GPT-2 small (base) | 124,4 M | 1.024 tokens | Generación de texto general en inglés | MIT | Hugging Face |
| Alternativas específicas de generación de cartas MTG | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alucinación: el modelo puede generar textos de reglas o costes incohrentes con las reglas oficiales de *Magic*; no está alineado con verificación de legalidad ni de balance.
- Sesgos: los sesgos del dataset de Scryfall y del modelo base GPT-2 se trasladan sin corrección documentada; puede reproducir sesgos de representación presentes en los textos de las cartas.
- Idioma y contexto: solo inglés y ventana de 1.024 tokens, limitada para cartas largas o para generar varias cartas en una misma secuencia.
- Restricciones de licencia: la licencia MIT cubre los pesos y el código, pero no el contenido de Wizards of the Coast; los nombres y textos de reglas de *Magic: The Gathering* son propiedad de Wizards of the Coast y el proyecto no está afiliado ni respaldado por la compañía.
- Uso comercial: aunque la licencia del modelo es MIT, la reutilización de contenido de *Magic: The Gathering* puede tener restricciones legales independientes que deben evaluarse antes de un uso comercial.
- Producción: no se han publicado benchmarks de calidad de generación ni evaluaciones humanas; la única métrica es la pérdida de validación. El autor advierte que las pérdidas entre versiones no son directamente comparables por cambios en el split.
- Tamaño: un modelo de 124,4 M puede presentar coherencia limitada en generaciones largas y diversidad reducida con muestreo de baja temperatura.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDopico/mtgforge-gpt2-cards-en
- Repositorio de código: https://github.com/AlejandroDopico2/unprinted
- Scryfall (fuente de datos): https://scryfall.com
- Modelo base: https://huggingface.co/openai-community/gpt2
