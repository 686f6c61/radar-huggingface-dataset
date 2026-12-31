# Bochkov/BVV-TKN-Tri-48K-Protocol-v1

## Resumen
BVV-TKN-Tri-48K-Protocol-v1 es un tokenizador multilingüe con protocolo de tokens de control fijo, publicado por el usuario Bochkov en Hugging Face. No es un modelo de lenguaje: el repositorio no incluye pesos neuronales preentrenados, sino un vocabulario BPE de nivel de byte acompañado de una interfaz de 256 posiciones de control reservadas para roles, razonamiento, herramientas, código, visión, audio, vídeo y documentos.

El tokenizador cubre ruso, inglés y chino con un vocabulario total de 49.152 identificadores: 48.896 ordinarios, resultado de 48.640 fusiones BPE sobre un alfabeto inicial de 256 bytes, y 256 posiciones de protocolo, de las cuales 88 están nombradas y 168 quedan en reserva. La normalización es identidad y no se aplica entrenamiento adicional por frecuencia.

Su interés práctico reside en separar el contenido de usuario de los marcadores de control mediante identificadores registrados como tokens especiales de Hugging Face, lo que facilita construir formatos de conversación, tool calling o placeholders multimodales sin ambigüedad. La evaluación publicada mide eficiencia intrínseca de tokenización (bytes por token) sobre corpus de Wikipedia, no calidad de modelos aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (nivel de byte) con protocolo de tokens de control |
| Parametros totales | No aplica: no contiene pesos neuronales preentrenados |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso (ru), inglés (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); `protocol.json` y `protocol.csv` como documentación legible por máquina |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Tri |
| Vocabulario ordinario | 48.896 (IDs 0–48895) |
| Posiciones de protocolo | 256 (IDs 48896–49151) |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 49.152 |
| Fusiones BPE binarias | 48.640 |
| Alfabeto inicial de bytes | 256 |
| Normalización | Identidad |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |

Tokens de control destacados: BOS (48896), EOS (48897), PAD (48898), fin de mensaje (48913) y fin de turno (48920).

## Arquitectura y entrenamiento
El componente de tokenización es un BPE de nivel de byte con normalización de identidad: no hay normalización Unicode previa, de modo que la codificación es reversible byte a byte. El vocabulario ordinario de 48.896 entradas se obtiene a partir de un alfabeto inicial de 256 bytes y 48.640 fusiones binarias. Sobre esa base se añade un bloque contiguo de 256 posiciones de protocolo registradas como tokens especiales de Hugging Face, organizadas por rangos: 0–15 control de secuencia, 16–31 conversación y roles, 32–47 razonamiento y canales, 48–79 herramientas y salida estructurada, 80–95 código y fill-in-the-middle, 96–127 placeholders de visión, 128–143 de audio, 144–159 de vídeo, 160–191 documentos y anotaciones, y 192–255 reserva futura.

La model card indica que el vocabulario se generó mediante síntesis sin corpus ("corpus-free-synthesis") y que no se realizó entrenamiento adicional por frecuencia. No se documentan en la información disponible detalles sobre el corpus de entrenamiento de las fusiones BPE, el proceso de selección de fusiones ni técnicas de regularización. Tampoco se describe ningún ajuste tipo RLHF o DPO, lo cual es coherente con que no exista un modelo neuronal asociado. La evaluación publicada se limita a métricas intrínsecas de tokenización sobre los corpus de test congelados de Wikipedia de noviembre de 2023.

## Capacidades
- Tokenización reversible byte a byte en modo texto ordinario, con cero fallos de reconstrucción en los documentos evaluados.
- Codificación multilingüe para ruso, inglés y chino con el mismo vocabulario.
- Registro de 88 tokens funcionales nombrados para estructurar conversaciones (roles de usuario y asistente), marcadores de inicio y fin de mensaje y de turno.
- Soporte de marcadores para razonamiento y canales separados, útil para separar trazas internas del texto final.
- Marcadores para herramientas y salida estructurada (function calling) y para código con fill-in-the-middle.
- Placeholders para modalidades de visión, audio y vídeo, y para documentos y anotaciones.
- 168 posiciones reservadas para extensiones futuras del protocolo.
- Compatibilidad de integración: un modelo inicializado desde cero necesita al menos 49.152 filas de embeddings; el autor advierte de que no debe usarse la longitud del vocabulario ordinario sola y de que no se debe asumir compatibilidad con matrices de embeddings preentrenadas existentes.
- El protocolo no añade automáticamente una plantilla de conversación entrenada: el contenido de usuario se codifica por separado de los identificadores de control asignados explícitamente.

## Casos de uso
- Construcción de plantillas de conversación multi-turno: los tokens de rol, inicio y fin de mensaje y fin de turno permiten delimitar turnos de forma inequívoca, evitando que texto de usuario que contenga cadenas parecidas a marcadores se confunda con control.
- Pipelines de tool calling y salida estructurada: el rango 48–79 ofrece identificadores dedicados para invocaciones de herramientas, de modo que un parser puede separar la llamada del texto libre sin heurísticas sobre cadenas.
- Formateo de código con fill-in-the-middle: el rango 80–95 permite marcar prefijo, sufijo y hueco en tareas de completado de código, un caso habitual en asistentes de programación.
- Investigación en protocolos de tokens especiales: el repositorio sirve como base experimental para estudiar cómo afecta un conjunto fijo de marcadores de control al entrenamiento y a la estabilidad de formatos estructurados.
- Docencia sobre tokenización: al incluir `protocol.json`, `protocol.csv` y una tabla de rangos, resulta adecuado para explicar la diferencia entre vocabulario ordinario y tokens especiales, y entre registrar un token y disponer de la capacidad aprendida.
- Diseño de modelos multimodales desde cero: los placeholders de visión, audio y vídeo permiten reservar posiciones de vocabulario antes de entrenar, siempre que el modelo se inicialice con las 49.152 filas de embeddings.
- Evaluación comparativa de eficiencia de tokenización: las métricas de bytes por token publicadas para ruso, inglés y chino permiten usar el tokenizador como referencia en estudios de compresión de representaciones textuales.

## Benchmarks y rendimiento
Evaluación intrínseca de tokenización sobre los corpus de test congelados de Wikipedia (noviembre de 2023), sin inyectar marcadores de protocolo en documentos ordinarios:

| Métrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.533.741 | 14.115.123 |
| Macro BPT | 4,107650 | 3,045932 |
| Micro BPT | 4,106996 | 3,060661 |
| Fallos de reconstrucción | 0 | 0 |

Bytes por token por idioma principal:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,211135 |
| Inglés | 3,863990 |
| Chino | 3,575924 |

Según la model card, el macro BPT es el recíproco del coste medio de tokens por byte UTF-8 por idioma, y un BPT mayor indica representaciones más cortas para una cantidad fija de bytes de entrada. El autor advierte de que estas mediciones se refieren a eficiencia intrínseca de tokenización y no a calidad de modelos de lenguaje aguas abajo.

Equivalencia con el tokenizador padre: los 9.919 documentos evaluados produjeron secuencias de identificadores idénticas en modo texto ordinario frente al tokenizador BPE original, comparando secuencias completas y no solo longitudes.

Verificación de ingeniería:

| Propiedad | Resultado |
|---|---|
| Estado de cualificación | PASS |
| Perfil de cualificación | full |
| Grupos de comprobaciones superados | 27 |
| Posiciones de protocolo comprobadas | 256 |
| Alfabeto ordinario de bytes | 256 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el repositorio no contiene pesos neuronales.

## Requisitos de hardware
- VRAM para inferencia: no aplica al tokenizador en sí; el consumo es de CPU y memoria RAM del orden de megabytes para cargar `tokenizer.json`.
- Requisito de integración: si se inicializa un modelo neuronal con este vocabulario, la matriz de embeddings necesita al menos 49.152 filas; el tamaño en VRAM dependerá de la dimensión de embedding y de la precisión elegida (por ejemplo, 49.152 × d × 2 bytes en FP16).
- GPU recomendadas: no procede para el tokenizador; para un modelo que lo use, la elección depende de su tamaño, no del vocabulario.
- GPU de consumo: el tokenizador funciona en CPU sin GPU; la viabilidad en GPU de consumo (RTX 4090 y similares) depende exclusivamente del modelo que se entrene o cargue con este vocabulario.
- Opciones de despliegue: la model card documenta el uso con la librería `tokenizers` de Hugging Face y `huggingface_hub` para descargar `tokenizer.json` y `protocol.json`. No se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; al ser un BPE de nivel de byte con 49.152 entradas, la carga y codificación son ligeras, pero no se publican mediciones.

## Comparativa con modelos similares

| Criterio | BVV-TKN-Tri-48K-Protocol-v1 | BVV-TKN XL40 (variante referenciada) | Tokenizadores BPE multilingües convencionales |
|---|---|---|---|
| Tipo | Tokenizador ByteLevel BPE con protocolo de control | Tokenizador ByteLevel BPE | Tokenizador BPE |
| Idiomas | 3 (ru, en, zh) | 40 | Variable, no disponible en la información |
| Vocabulario total | 49.152 (48.896 ordinario + 256 protocolo) | No disponible | Habitualmente entre 32K y 256K, no disponible como dato concreto |
| Tokens de control dedicados | 256 posiciones, 88 nombradas | No disponible | Normalmente un conjunto reducido de tokens especiales |
| Macro BPT (Wikipedia) | 4,107650 | 3,045932 | No disponible |
| Fallos de reconstrucción | 0 de 1.437 documentos | 0 de 8.482 documentos | No disponible |
| Licencia | No disponible | No disponible | Variable según proyecto |
| Pesos neuronales | No incluidos | No incluidos | No aplica |

La única comparación con datos publicados en la información disponible es frente al propio tokenizador XL40 del mismo autor, que cubre 40 idiomas con 8.482 documentos y 43,2 MB de bytes UTF-8, frente a los 3 idiomas, 1.437 documentos y 6,3 MB del modelo TRI. No se proporcionan comparativas con tokenizadores de terceros.

## Limitaciones y advertencias
- No es un modelo de lenguaje: el repositorio no incluye pesos neuronales preentrenados, por lo que no genera texto, razona ni ejecuta tool calling por sí mismo.
- Registrar tokens de control no confiere capacidad aprendida: la model card advierte explícitamente de que la existencia de placeholders de visión, audio o vídeo no implica que un modelo sepa procesar esas modalidades.
- Incompatibilidad con embeddings existentes: no se debe asumir compatibilidad con matrices de embeddings preentrenadas; un modelo nuevo necesita al menos 49.152 filas.
- Filas de relleno: si se asignan filas de padding adicionales sin significado explícito, deben excluirse de la generación.
- Sin plantilla de conversación entrenada: el protocolo no añade automáticamente un formato de chat; hay que construir las secuencias manualmente.
- Cobertura lingüística limitada a ruso, inglés y chino; el rendimiento en otros idiomas no está documentado.
- Métricas de eficiencia, no de calidad: los BPT publicados miden coste de tokenización sobre Wikipedia y no predicen el rendimiento de un modelo aguas abajo.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que debe consultarse al autor antes de usarlo en producción.
- Riesgo de alucinación: no aplica al tokenizador; sí aplica a cualquier modelo que se entrene con él.
- Sesgos: no se documenta análisis de sesgos en el vocabulario ni en la selección de fusiones.
- Estado de publicación: el repositorio registra 0 descargas y 0 "likes" en la información disponible, y fue creado y actualizado el 31 de diciembre de 2026, por lo que no hay evidencia pública de adopción.

## Enlaces
- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-48K-Protocol-v1
- Documentación del protocolo: `PROTOCOL.md` en el repositorio
- Versiones legibles por máquina: `protocol.json` y `protocol.csv` en el repositorio
- Artículo referenciado en las etiquetas: arXiv:2612.48750
- Dataset de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
- Librería de tokenizadores: https://github.com/huggingface/tokenizers
