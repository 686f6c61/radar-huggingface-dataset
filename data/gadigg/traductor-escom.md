# GadiGG/traductor-escom

## Resumen

Cuatro Voces es un modelo de traducción automática muchos-a-muchos desarrollado por GadiGG, un afinamiento de `facebook/m2m100_418M` especializado en las doce direcciones posibles entre alemán, inglés, español y rumano. Resuelve el problema de la traducción directa entre estos cuatro idiomas sin pasar por el inglés como pivote, algo relevante en entornos europeos donde el rumano y el alemán suelen quedar mal cubiertos por los modelos multilingües genéricos.

El modelo parte de la arquitectura M2M100, un transformer encoder-decoder con 483.905.536 parámetros totales, y se ha afinado con pares de TED2020 y Europarl extraídos de OPUS: 15.000 ejemplos por dirección, 180.000 en total, 2 épocas y longitud máxima de 96 subpalabras. El resultado es un modelo compacto (5,8 GB de repositorio) que cabe en GPU de consumo y que prioriza la calidad en un conjunto reducido de idiomas frente a la cobertura masiva del modelo base.

Su interés actual reside en el trabajo específico sobre modismos: además del afinamiento dirigido con equivalentes reales (no literales), el proyecto incorpora un glosario de inferencia de 81 reglas que normaliza modismos antes de traducir. Es una aproximación pragmática al problema clásico de la traducción literal, con métricas BLEU/chrF publicadas por dirección y por cadenas de cuatro saltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parametros totales | 483.905.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 96 subpalabras) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | de, en, es, ro |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/m2m100_418M |
| Pipeline | translation (text2text-generation) |
| Libreria | transformers (Transformers 5.21.0 en entrenamiento) |
| Tamano del repositorio | 5,8 GB |
| Descargas | 79 |
| Fecha de creacion | 2026-10-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura M2M100 de Facebook: un transformer encoder-decoder con atención multi-cabeza estándar, pensado originalmente para traducción multilingüe directa entre 100 idiomas. El afinamiento restringe el espacio de trabajo a cuatro idiomas y doce direcciones, lo que concentra la capacidad del modelo en un subconjunto manejable. No se documentan innovaciones arquitectónicas propias; el valor añadido está en los datos y en el post-procesado.

El entrenamiento usó pares de TED2020 y Europarl obtenidos de OPUS, con 12 direcciones equilibradas, 15.000 ejemplos por dirección (180.000 en total), 2 épocas, lote efectivo 32 y longitud máxima de 96 subpalabras. La validación multi-paralela se mantuvo separada del conjunto de entrenamiento. Los conteos exactos, la semilla y las versiones de librerías se guardan en `metadata_entrenamiento.json` junto al modelo. No se menciona uso de RLHF ni DPO; el ajuste fino es supervisado sobre corpus paralelos. El proyecto incluye además un afinamiento dirigido sobre modismos (12 oraciones, 6 modismos × 2 variantes, repetidas 30 veces) y un glosario de inferencia de 81 reglas que actúa antes de la traducción sin modificar los pesos.

## Capacidades

- Traducción directa muchos-a-muchos entre las doce direcciones de de, en, es y ro, sin pivote por inglés.
- Traducción de texto general con calidad medida en BLEU y chrF sobre TED2020 y Europarl.
- Manejo parcial de modismos: los entrenados se reproducen con alta fidelidad; los no vistos generalizan de forma limitada.
- Glosario de inferencia que normaliza modismos conocidos al sentido literal antes de traducir.
- Soporte de cadenas de cuatro saltos (round-trip) evaluado con 24 recorridos completos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada estrictamente a los cuatro idiomas del afinamiento.

## Casos de uso

- Traducción de documentación técnica entre español, inglés, alemán y rumano: el modelo cubre las doce direcciones directas y cabe en una GPU de consumo, lo que permite desplegarlo en local para equipos que no quieren enviar contenido a APIs externas.
- Localización de subtítulos y transcripciones de charlas: el entrenamiento sobre TED2020 lo hace especialmente adecuado para registro oral formal y frases de longitud media (hasta 96 subpalabras), que es el formato típico de una línea de subtítulo.
- Traducción de actas y documentos parlamentarios: Europarl aporta el registro institucional, útil para textos administrativos y jurídicos de baja criticidad que luego pasan revisión humana.
- Pre-traducción en flujos de localización de software: el modelo genera un borrador en la lengua meta que un traductor humano pule, reduciendo el coste por palabra en proyectos con estos cuatro idiomas.
- Atención al cliente multilingüe en Europa del Este: permite responder en rumano y alemán a partir de mensajes en español o inglés, con la advertencia de revisión en casos sensibles.
- Investigación en traducción automática de bajo recurso: el repositorio incluye preparación de datos, evaluación, CLI e interfaz gráfica, lo que facilita reproducir experimentos y comparar con el modelo base.
- Normalización de modismos en pipelines de traducción: el glosario de 81 reglas puede integrarse como paso previo en cualquier sistema de traducción, no solo en este modelo.

## Benchmarks y rendimiento

Promedio de BLEU/chrF por idioma de inicio sobre las 24 cadenas de cuatro saltos (round-trip), según la model card:

| Idioma de inicio | BLEU | chrF |
|---|---|---|
| de | 28,62 | 55,85 |
| en | 33,90 | 57,72 |
| es | 32,42 | 57,99 |
| ro | 24,68 | 52,84 |

El autor indica que el rumano rinde peor de forma consistente por menor disponibilidad de datos en OPUS. El detalle por dirección y por cadena está en `resultados_directos.csv` y `resultados_cadenas.csv`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparación numérica con el modelo base en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2 GB para los pesos (483,9 M de parámetros) más overhead de activaciones y tokenizador; el repositorio completo ocupa 5,8 GB por incluir artefactos adicionales.
- En fp16 la huella de pesos baja a aproximadamente 1 GB, lo que permite ejecución en GPU de consumo modestas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema. Para lotes grandes, A100 o H100.
- Cabe holgadamente en GPU de consumo; también es viable en CPU para volúmenes bajos.
- Opciones de despliegue: `transformers` (vía `M2M100ForConditionalGeneration`), y por compatibilidad con el ecosistema M2M100, herramientas como vLLM, TGI o llama.cpp tras conversión a GGUF, aunque el autor solo documenta el uso con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GadiGG/traductor-escom | 483,9 M | no disponible (entrenado a 96 subpalabras) | de, en, es, ro | MIT | Afinado específico con glosario de modismos |
| facebook/m2m100_418M | 418 M | 1024 tokens (modelo base) | 100 idiomas | MIT | Modelo base; cobertura amplia pero menor especialización |
| Helsinki-NLP/opus-mt-* | ~70-80 M por par | 512 tokens aprox. | por par | varía (MIT/CC) | Modelos por par, ligeros pero sin cobertura muchos-a-muchos |
| facebook/nllb-200-distilled-600M | 600 M | 1024 tokens | 200 idiomas | CC-BY-NC-4.0 | Más idiomas pero licencia no comercial |

La comparación cuantitativa de BLEU frente al modelo base no está publicada en la información disponible; el autor solo aporta métricas del afinamiento.

## Limitaciones y advertencias

- Puede producir errores, omisiones o traducciones literales, sobre todo en modismos no incluidos en el afinamiento dirigido.
- BLEU y chrF no garantizan equivalencia semántica; son métricas de superficie.
- TED2020 y Europarl no representan todos los registros ni variedades dialectales de cada idioma; el modelo está sesgado hacia discurso formal oral e institucional.
- Ambigüedad léxica heredada del modelo base: el rumano "nouă" ("nueva"/"nueve") se confunde en al menos un caso documentado.
- Los modismos held-out generalizan solo parcialmente; la mayoría se traducen palabra por palabra.
- Textos médicos, legales o de alto impacto requieren revisión humana obligatoria.
- Licencia MIT para arquitectura y pesos, pero los corpus de OPUS conservan sus condiciones y atribuciones originales; conviene revisarlas para uso comercial.
- Solo cuatro idiomas: no debe esperarse transferencia a otros idiomas del modelo base.
- El glosario de inferencia no modifica los pesos y sus métricas no se reflejan en los BLEU/chrF de TED2020.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GadiGG/traductor-escom
- Repositorio de código (interfaz gráfica, CLI, preparación de datos, evaluación): https://github.com/Gad-gg-23/Traductor
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Corpus OPUS (TED2020 y Europarl): https://opus.nlpl.eu/
