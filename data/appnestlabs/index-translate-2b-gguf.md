# AppNestLabs/Index-Translate-2B-GGUF

## Resumen

Index-Translate-2B-GGUF es la cuantización en formato GGUF del modelo Index-Translate-2B, desarrollado originalmente por el equipo Index de Bilibili bajo licencia Apache-2.0. Esta versión concreta la publica AppNestLabs para el motor de traducción de Fukidashi, su traductor de manga que funciona en el propio dispositivo. El modelo resuelve un problema muy específico: la traducción automática de texto entre idiomas del este asiático (japonés, coreano y chino) y lenguas occidentales como el español, el inglés o el portugués de Brasil.

Con 1.942.653.248 parámetros totales (aproximadamente 2B, de ahí el nombre), el modelo está pensado para ejecutarse en hardware modesto mediante llama.cpp. Esta ficha cubre la versión Q5_K_M, que ocupa 1,46 GB en disco y es la que el autor recomienda por su equilibrio entre calidad y tamaño. Su relevancia actual radica en que permite integrar traducción de calidad en aplicaciones locales sin depender de APIs en la nube, algo crítico para casos de uso con privacidad o conectividad limitada.

La model card es deliberadamente escueta: no documenta la arquitectura interna, los datos de entrenamiento ni los benchmarks oficiales, que remite a la model card del modelo base. Esta ficha refleja esa limitación y marca como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta ficha); Q4_K_M también evaluado por el autor; f16 en el proceso de conversión |
| Idiomas soportados | japonés, coreano, chino (origen); español, inglés, portugués de Brasil (destino) según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Index-Translate-2B-Q5_K_M.gguf`, 1,46 GB) |
| Modelo base | IndexTeam/Index-Translate-2B (Bilibili) |
| Libreria de inferencia | llama.cpp (tag b12774) |
| Hash SHA-256 | disponible en la página del archivo, no reproducido aquí |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE, ni detalles sobre atención o mecanismos de decodificación. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Lo único que se sabe con certeza es que el modelo base fue entrenado con un prompt de instrucción en chino y que admite un bloque de razonamiento (etiquetas think) que en esta aplicación de traducción se deja vacío.

El proceso de conversión sí está documentado con precisión: los pesos oficiales en bfloat16 (`model.safetensors`) se convirtieron a GGUF f16 con `convert_hf_to_gguf.py` de llama.cpp (tag b12774) y después se cuantizaron a Q5_K_M con `llama-quantize` de la misma release. El autor declara que no se hizo ninguna otra modificación al modelo, por lo que las capacidades y limitaciones del original se mantienen íntegras.

## Capacidades

- Traducción de texto entre japonés, coreano y chino (como lenguas de origen) y español, inglés y portugués de Brasil (como lenguas de destino).
- Generación de traducciones directas sin explicaciones adicionales cuando se instruye adecuadamente en el prompt.
- Soporte de modo de razonamiento con etiquetas think; para traducción se recomienda desactivarlo dejando el bloque vacío.
- Compatibilidad con llama.cpp y, por extensión, con el ecosistema de herramientas que consumen GGUF (llama-cli, servidores compatibles con la API de endpoints).
- Formato conversacional ChatML (`<|im_start|>` / `<|im_end|>`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Traducción de manga y cómic en dispositivo: es el caso de uso original. El modelo traduce líneas cortas de diálogo de japonés, coreano o chino a español con un tamaño de 1,46 GB, lo que permite integrarlo en una app móvil o de escritorio sin conexión a internet.
- Traducción de subtítulos de series y películas asiáticas: el modelo puede procesar líneas de subtítulo individuales de forma secuencial, manteniendo el formato de salida limpio que exige un pipeline de subtitulado.
- Localización de videojuegos independientes: para títulos con diálogos cortos y repetitivos, el modelo ofrece una primera pasada de traducción que reduce el trabajo del traductor humano, que después revisa y pule.
- Herramientas de lectura de novelas web y fanfics: integrado en un lector, permite consultar traducciones al vuelo de capítulos en japonés, coreano o chino sin enviar el texto a servidores externos, algo relevante para contenido con derechos de autor.
- Traducción de documentación técnica y mensajes de comunidades: para equipos que trabajan con repositorios o foros en lenguas asiáticas, el modelo puede generar borradores de traducción al español o al inglés que después se revisan.
- Prototipado de motores de traducción multilingüe: al ser Apache-2.0 y caber en hardware de consumo, sirve como base para experimentar con pipelines de traducción, comparar cuantizaciones (Q4_K_M frente a Q5_K_M) o evaluar la integración con llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor solo publica una evaluación propia, pequeña y sintética, sobre 72 líneas cortas de cómic (japonés, coreano y chino hacia español), con chrF calculado contra referencias humanas:

| Cuantizacion | chrF |
|---|---|
| Q5_K_M (esta ficha) | 56,3 |
| Q4_K_M | 54,9 |

El propio autor advierte que esta prueba es reducida y no dice nada sobre textos largos ni sobre otros pares de idiomas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible. Para la evaluación oficial, la model card remite a la del modelo base.

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K_M ocupa 1,46 GB, por lo que la inferencia requiere aproximadamente 1,5-2 GB de memoria, más el espacio para el contexto.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutarlo con margen.
- Funciona también en CPU: al ser GGUF y estar pensado para llama.cpp, es viable en portátiles sin GPU dedicada, con velocidades de decodificación de decenas de tokens por segundo en CPU modernas (cifra no publicada por el autor).
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 si se necesita servir muchas peticiones concurrentes, aunque el modelo está sobredimensionado para estas tarjetas en uso individual.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que acepten el formato ChatML y el bloque think vacío).
- Latencia y throughput: no publicados. El autor solo indica decodificación greedy (`--temp 0`) para la evaluación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparativa rigurosa. A continuación se indican alternativas de la misma categoría (traducción multilingüe de tamaño pequeño), marcando los campos que no se pueden verificar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Index-Translate-2B (GGUF Q5_K_M) | ~2B | no disponible | Apache-2.0 | GGUF | Enfoque este asiático a lenguas occidentales |
| NLLB-200 (variantes pequeñas) | 600M-1,3B | 512 tokens | CC-BY-NC | safetensors, CTranslate2 | 200 idiomas, pero licencia no comercial |
| M2M-100 (418M) | 418M | 1024 tokens | MIT | safetensors | 100 idiomas, calidad inferior en pares lejanos |
| Helsinki-NLP opus-mt | 70M-300M | 512 tokens | CC-BY-4.0 | safetensors | Un modelo por par de idiomas, muy ligero |

La comparación cuantitativa de calidad (chrF, BLEU) entre estos modelos y Index-Translate-2B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado con datos de cómic y texto conversacional, es probable que arrastre sesgos de ese dominio (estereotipos de personajes, registro coloquial).
- Riesgo de alucinación: en traducción, puede generar contenido que no está en el original, especialmente con líneas ambiguas o muy cortas. El autor recomienda decodificación greedy para reducir variabilidad, pero no la elimina.
- El prompt de instrucción está en chino: para obtener el mejor rendimiento hay que escribir las instrucciones en chino (por ejemplo, "请将以下日语文本翻译为西班牙语"), lo que añade una dependencia cultural y limita a usuarios que no dominan ese idioma.
- La evaluación publicada es muy limitada (72 líneas sintéticas, solo hacia español) y no cubre textos largos, documentos técnicos ni otros pares de idiomas.
- No se documenta la longitud de contexto; para textos largos conviene trocear en segmentos y traducir por separado, lo que puede romper la coherencia entre frases.
- La licencia Apache-2.0 permite uso comercial, pero el autor de esta cuantización no ofrece garantías sobre el modelo base; conviene revisar la model card original de IndexTeam/Index-Translate-2B antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que indica que es una publicación muy reciente y sin validación comunitaria.
- El modo de razonamiento (etiquetas think) debe desactivarse explícitamente para traducción; si se deja activo, el modelo puede generar cadenas de pensamiento que ensucian la salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AppNestLabs/Index-Translate-2B-GGUF
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B
- Proyecto Fukidashi (AppNestLabs): https://appnestlabs.com
- llama.cpp (conversión y cuantización, tag b12774): https://github.com/ggerganov/llama.cpp
