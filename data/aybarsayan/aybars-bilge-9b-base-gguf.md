# aybarsayan/Aybars-Bilge-9B-Base-GGUF

## Resumen

Aybars-Bilge-9B-Base-GGUF es una conversión no oficial a formato GGUF del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y criptografía del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de aproximadamente 9.031 millones de parámetros, preentrenado sobre todo para turco e inglés, y esta conversión lo empaqueta en cuantizaciones Q8_0 y Q4_K_M para ejecutarlo localmente con llama.cpp.

La relevancia de esta ficha reside en dos aspectos. Primero, Bilge-9B es uno de los pocos modelos base de tamaño medio entrenados explícitamente con un tokenizer propio para turco, un idioma tradicionalmente infrarrepresentado en los grandes modelos abiertos. Segundo, la conversión introduce un tipo de pre-tokenizer nuevo (`bilge`) que el llama.cpp oficial todavía no reconoce, de modo que requiere aplicar un parche de tres archivos y 14 líneas antes de compilar. Sin ese parche, herramientas como LM Studio u Ollama rechazan la carga con el error `unknown pre-tokenizer type: 'bilge'`.

Al tratarse de un modelo base (no instruct ni chat), no sigue instrucciones ni responde a preguntas: continúa texto. Su uso en producción pasa por fine-tuning o por integración en pipelines de completado, no por conversación directa. La licencia es la Bilge Community License 1.0, propia de TÜBİTAK, con condiciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 9.031.693.312 (~9,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0 (8 bits, 9,6 GB), Q4_K_M (4 bits, 5,5 GB); referencia bf16 no subida (18,1 GB) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0) |
| Formato de pesos | GGUF (llama.cpp); el original en safetensors bf16 (`model.safetensors`, 18,06 GB) |

## Arquitectura y entrenamiento

La información disponible confirma que Bilge-9B-Base es un transformer decoder-only de 9.031 millones de parámetros, preentrenado por TÜBİTAK BİLGEM. No se detallan en la información proporcionada el número de capas, la dimensión oculta, el número de cabezas de atención, la composición exacta del dataset ni el número de tokens de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO o ajuste por instrucciones; la model card insiste en que es un modelo base y que no incorpora plantilla de chat.

La innovación técnica más destacable es el tokenizer. Bilge-9B usa un pre-tokenizer BPE propio cuyo regex de división es el patrón de Llama 3 pero sin la rama de contracciones inglesas (`'s`, `'t`, `'re`, `'ve`, `'m`, `'ll`, `'d`). Esta diferencia es funcional para el turco: el tokenizer original mantiene `İstanbul'da` como `İstanbul` + `'da`, mientras que la regla de Llama 3 lo partiría como `'d` + `a`, degradando la morfología turca. La conversión verificó la equivalencia del tokenizer en 1.735 textos (unos 97.000 tokens, incluyendo turco, inglés, emoji, CJK, apóstrofos y espacios en blanco) con IDs idénticos en todos los casos, y midió una diferencia de perplejidad inferior al 0,1 % entre el GGUF bf16 y el modelo original. Los pesos solo se convirtieron y cuantizaron, sin fine-tuning ni otras modificaciones.

## Capacidades

- Generación de texto por continuación de prompt (completado), no por instrucciones: no hay plantilla de chat ni modo conversacional.
- Modelado de lenguaje en turco e inglés, con especial atención a la morfología turca gracias a su tokenizer específico.
- Razonamiento y conocimiento general implícitos en el preentrenamiento, sin garantías de corrección factual.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin ajuste para ello).
- No soporta agentes ni razonamiento multi-paso estructurado de serie.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Completado de texto en turco para asistentes de redacción: el modelo continúa frases y párrafos con morfología correcta gracias a su tokenizer, útil en herramientas de escritura que envían un prompt y esperan continuación.
- Generación de datos sintéticos en turco para entrenar modelos más pequeños: al ser un modelo base, se puede muestrear texto diverso y filtrarlo después, aprovechando su conocimiento del idioma.
- Fine-tuning supervisado para tareas concretas (clasificación, extracción, resumen): al ser base, sirve como punto de partida para adaptar a dominios como legal, sanitario o administrativo turco.
- Perplejidad y evaluación de modelos lingüísticos en turco: la model card documenta su uso con `llama-perplexity` sobre texto turco de oficina, lo que lo hace adecuado como referencia en benchmarks de idioma.
- Experimentación local en investigación: con Q4_K_M (5,5 GB) cabe en GPU de consumo de 8 GB, lo que permite estudiar el comportamiento de un modelo base de 9B entrenado para turco sin infraestructura de datacenter.
- Prototipado de autocompletado en editores y terminales: mediante `llama-server` y el endpoint `/completion`, se puede integrar en herramientas de desarrollo para sugerencias de texto en turco o inglés.
- Traducción asistida turco-inglés como continuación de texto: útil en pipelines internos donde se controla el formato del prompt y se postprocesa la salida.

## Benchmarks y rendimiento

La información proporcionada solo incluye métricas de perplejidad de la conversión, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Se presentan los datos disponibles:

| Metrica | Q8_0 | Q4_K_M | bf16 (referencia) |
|---|---|---|---|
| Perplejidad (llama-perplexity, turco, `-c 512 --chunks 8`) | 12,00 | 12,40 | 11,98 |
| Tamano del archivo | 9,6 GB | 5,5 GB | 18,1 GB |

La perplejidad se midió sobre unos 350.000 caracteres de turco de oficina de uso cotidiano. El autor advierte que estas cifras solo son comparables entre sí, no con las de otros modelos o datasets. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 5,5 GB de pesos más overhead de contexto; con 8 GB de VRAM es suficiente según el autor. Q8_0 requiere 9,6 GB de pesos y el autor recomienda 12 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 y H100 para Q8_0 o bf16. Para Q4_K_M basta una GPU de 8 GB.
- Cabe en GPU de consumo: sí, Q4_K_M en 8 GB y Q8_0 en 12 GB o más.
- Opciones de despliegue: llama.cpp (con el parche `bilge-pretokenizer.patch`), `llama-server`, `llama-cli`, llama-cpp-python 0.3.38 (versión vendorizada parcheada). LM Studio, Ollama y otras herramientas basadas en llama.cpp oficial no cargan los archivos hasta que se acepte el PR #34397.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan únicamente parámetros y disponibilidad con alternativas de tamaño similar, sin afirmar superioridad de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Aybars-Bilge-9B-Base-GGUF | ~9,03 B | No disponible | bilge-community-1.0 | Sí (Q8_0, Q4_K_M) | Requiere llama.cpp parcheado; base, no chat |
| BILGEM-AI/Bilge-9B-base | ~9,03 B | No disponible | bilge-community-1.0 | No (safetensors bf16) | Modelo original oficial |
| Alternativas de ~9B (p. ej. Gemma 2 9B, Llama 3.1 8B) | 8-9 B | 8k-128k según modelo | Licencias propias | Sí | Datos de contexto y rendimiento no verificados en esta información |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base: no responde a instrucciones ni mantiene conversaciones; usarlo como chat produce resultados incoherentes.
- Riesgo alto de alucinación: como cualquier modelo base, puede generar texto fluido pero factualmente incorrecto.
- Requiere un llama.cpp parcheado: el llama.cpp oficial, LM Studio y Ollama rechazan los archivos con `unknown pre-tokenizer type: 'bilge'` hasta que se fusione el PR #34397.
- La conversión es no oficial: no está hecha, aprobada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM; los errores de conversión son responsabilidad del tercero.
- Idiomas limitados a turco e inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será bajo.
- Licencia bilge-community-1.0: es una licencia propia con condiciones específicas; hay que leer el archivo `LICENSE` antes de cualquier uso comercial o redistribución.
- Longitud de contexto no documentada: el ejemplo de la model card usa 4.096 tokens, pero no se confirma el máximo real.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse principalmente con datos turcos e ingleses, es esperable un sesgo cultural y lingüístico hacia esas poblaciones.
- Los números de perplejidad solo son comparables entre las variantes de este repositorio, no con otros modelos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aybarsayan/Aybars-Bilge-9B-Base-GGUF
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Parche del pre-tokenizer: https://huggingface.co/aybarsayan/Aybars-Bilge-9B-Base-GGUF/blob/main/bilge-pretokenizer.patch
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Bilge: https://bilge.gov.tr/license
