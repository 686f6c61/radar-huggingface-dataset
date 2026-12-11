# emreseyhan/es-Bilge-gemma3-27b-translate-GGUF

## Resumen

es-Bilge-gemma3-27b-translate-GGUF es una conversión no oficial al formato GGUF del modelo Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo especializado en traducción bidireccional turco-inglés, construido sobre la arquitectura Gemma 3 de Google con 27.000 millones de parámetros. La conversión la firma el usuario de Hugging Face emreseyhan y su objetivo es facilitar la inferencia local mediante llama.cpp y runtimes compatibles con GGUF.

El modelo original se entrenó con datos bilingües con el turco como idioma prioritario, e incorpora capacidades para preservar el significado semántico y manejar referencias culturales y expresiones idiomáticas. Esta versión GGUF ofrece dos precisiones: BF16 (unos 54 GB) y Q4_K_M (16-17 GB), lo que permite desplegarlo en hardware de consumo con la cuantización de 4 bits.

La relevancia de esta ficha radica en que documenta una conversión comunitaria de un modelo institucional turco, con benchmarks reportados únicamente por los desarrolladores originales (COMET-DA de 0,901840 en WMT18 EN-TR y M-ETA de 43,93) y sin pruebas independientes de la versión cuantizada. La model card advierte explícitamente de que la cuantización puede afectar a la calidad de la traducción y de que las pruebas de inferencia están pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 3 (detalles específicos de atención y capas no disponibles) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (54 GB) y Q4_K_M (16-17 GB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Gemma Terms of Use + Bilge Additional Terms |
| Formato de pesos | GGUF (conversión desde Safetensors BF16 original) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 3 de Google, un transformer decoder-only. La model card no detalla la configuración interna de capas, cabezas de atención ni mecanismos específicos (por ejemplo, atención local/global o ventana de contexto), por lo que estos datos se consideran no disponibles. El modelo original fue desarrollado por TÜBİTAK BİLGEM y entrenado con datos bilingües de traducción con el turco como idioma prioritario, según indica la model card.

La conversión a GGUF se realizó con llama.cpp a partir de los pesos Safetensors BF16 originales, generando una versión BF16 y una cuantizada Q4_K_M. No se realizó entrenamiento ni fine-tuning adicional durante la conversión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las propias de la familia Gemma 3.

## Capacidades

- Traducción bidireccional turco-inglés como tarea principal (pipeline de traducción).
- Preservación del significado semántico en la traducción.
- Manejo de referencias culturales y expresiones idiomáticas.
- Generación de texto en turco e inglés (heredada de la base Gemma 3, aunque no documentada explícitamente en la model card).
- Compatibilidad con runtimes de inferencia GGUF para Gemma 3.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Traducción documental turco-inglés: el modelo puede traducir textos completos entre ambos idiomas manteniendo el significado semántico, adecuado para documentación técnica, contratos o informes donde la fidelidad es crítica.
- Localización de contenido web y marketing: permite adaptar sitios y campañas al turco o al inglés conservando referencias culturales e idiomáticas, gracias a su entrenamiento con datos bilingües con el turco como prioritario.
- Subtitulado y traducción de transcripciones: útil para convertir transcripciones de reuniones o vídeos entre turco e inglés, con la ventaja de ejecutarse localmente en formato Q4_K_M (16-17 GB) en equipos con GPU de consumo.
- Traducción en entornos con requisitos de privacidad: al poder desplegarse con llama.cpp en infraestructura propia sin conexión a servicios en la nube, es apto para organismos o empresas que no pueden enviar datos a terceros.
- Atención al cliente bilingüe: puede integrarse en un pipeline de respuesta que traduzca mensajes de usuarios turcos a inglés para agentes o sistemas internos y viceversa, siempre que se valide la calidad de la versión cuantizada.
- Investigación en traducción automática: sirve como base para experimentos de evaluación con métricas COMET o M-ETA, comparando el rendimiento de la versión BF16 frente a Q4_K_M y analizando el impacto de la cuantización.
- Generación de material didáctico bilingüe: elaboración de glosarios, ejercicios o guías de estudio turco-inglés donde se requiere consistencia terminológica y tratamiento de expresiones idiomáticas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por los desarrolladores originales del modelo base, no por la conversión GGUF ni por la versión cuantizada. La model card advierte que no representan mediciones independientes del modelo GGUF.

| Benchmark (EN-TR) | Puntuación |
|---|---:|
| COMET-DA (WMT18) | 0,901840 |
| M-ETA | 43,93 |

No se han publicado resultados de benchmarks de la versión GGUF ni de la cuantización Q4_K_M en la información disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K u otras pruebas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 54 GB en BF16 y 16-17 GB en Q4_K_M (tamaños de archivo indicados en la model card; la VRAM real puede ser algo superior por el contexto y el overhead del runtime).
- GPU recomendadas: para BF16, GPU de 80 GB como A100 o H100; para Q4_K_M, GPU de 24 GB como RTX 4090 o A10G pueden ser suficientes, aunque no se han publicado pruebas.
- Cabe en GPU de consumo: la versión Q4_K_M (16-17 GB) es apta para GPU de consumo con 24 GB de VRAM; la BF16 no cabe en GPU de consumo habituales.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF para Gemma 3; no se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la model card indica que las pruebas de inferencia independientes están pendientes.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la información proporcionada. Como referencia de categoría, se puede situar frente a otros modelos de traducción de tamaño similar, pero sin cifras contrastadas:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| es-Bilge-gemma3-27b-translate-GGUF | 27B | No disponible | Gemma + Bilge Additional Terms | GGUF en Hugging Face |
| Bilge-gemma3-27b-translate (original) | 27B | No disponible | Gemma + Bilge Additional Terms | Safetensors BF16 en Hugging Face |
| Alternativas de traducción de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables con datos de rendimiento contrastables.

## Limitaciones y advertencias

- Conversión no oficial: no está creada, respaldada ni soportada por Google ni por TÜBİTAK BİLGEM; los archivos se proporcionan tal cual.
- Calidad de la cuantización no verificada: la model card advierte de que la cuantización puede afectar a la calidad de la traducción y que las pruebas independientes están pendientes.
- Idiomas limitados: solo turco e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación: no documentado específicamente, pero inherente a los modelos generativos; debe validarse en dominios especializados.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Contexto: la longitud de contexto no está disponible, lo que limita la planificación de casos con documentos largos.
- Licencia: sujeta a Gemma Terms of Use y Bilge Additional Terms; es necesario revisar ambas antes de cualquier uso comercial, y se debe cumplir la política de usos prohibidos de Gemma.
- Atribución obligatoria: la licencia Bilge exige el cumplimiento de su política de atribución y nomenclatura (bilge.gov.tr/license).
- Sin métricas de la versión GGUF: los benchmarks reportados corresponden al modelo original, no a esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emreseyhan/es-Bilge-gemma3-27b-translate-GGUF
- Modelo original: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
