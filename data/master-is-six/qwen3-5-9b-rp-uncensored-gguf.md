# master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es una cuantización GGUF del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino del Qwen3.5-9B base de Alibaba orientado a roleplay literario, escritura creativa y conversación sin restricciones de rechazo. Lo desarrolla el usuario independiente master-is-six y se distribuye bajo licencia Apache 2.0. El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) e incorpora un proceso de "abliteration" para eliminar los comportamientos de rechazo, junto con un modo dual que permite alternar entre razonamiento directo y modo thinking.

El modelo resuelve un nicho concreto: aplicaciones de rol conversacional (SillyTavern, LM Studio, Ollama) donde el usuario necesita coherencia narrativa a lo largo de contextos largos y libertad creativa sin filtros de contenido. Su relevancia actual radica en que ofrece 9.197 millones de parámetros en cuantizaciones que caben en GPUs de consumo de 6 a 12 GB, con visión nativa y una ventana de contexto que el autor audita hasta 16K tokens con una métrica propia de continuidad de estado narrativo.

La ficha se basa exclusivamente en la model card publicada por el autor; los datos de benchmarks proceden de sus propias auditorías y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del Qwen3.5-9B base, ajustado y abliterado; multimodal (image-text-to-text) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | auditado a 8K y 16K tokens (State-Ledger 95,0 % en ambos); ventana máxima oficial no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (pack de 5 cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye `mmproj-F16.gguf` para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9,2 mil millones de parámetros, y sobre él se aplica un ajuste fino de rol (RP) seguido de un proceso de abliteration que elimina la dirección de rechazo en el espacio de activaciones. El autor lo describe como "zero-refusal" y "dual-mode": un modo directo (sin razonamiento explícito) y un modo thinking con etiquetas think. El resultado se publica como BF16 maestro y se cuantiza a GGUF en cinco variantes, conservando el proyector multimodal `mmproj-F16` del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. El autor menciona "post-trained" y auditorías de "anti-slop" (métrica propia de 0,111 por 1.000 tokens) y de continuidad narrativa ("State-Ledger"), pero no detalla el pipeline de alineamiento. La innovación técnica destacable es la preservación de la visión nativa en formato GGUF junto con un preset de SillyTavern incluido en el repositorio.

## Capacidades

- Generación de texto conversacional y narrativo de largo recorrido, orientado a roleplay y escritura creativa.
- Modo dual: respuestas directas sin cadena de razonamiento o modo thinking con etiquetas think.
- Capacidad multimodal de entrada de imagen (image-text-to-text) mediante `mmproj-F16.gguf`.
- Soporte de tool calling: el autor reporta 9/10 en una prueba propia de llamada a herramientas.
- Razonamiento matemático y lógico: GSM8K 89,08 % y ARC-C 93,52 % según auditoría del autor.
- Generación de código: HumanEval 76,22 % y HumanEval+ 70,73 % según el autor.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": 0 % de rechazo en JBB-100 en modo directo según la auditoría del autor.

## Casos de uso

- Roleplay conversacional en SillyTavern: el repositorio incluye un preset `SillyTavern_Preset.json` y el autor audita continuidad de estado narrativo al 95 % en 8K y 16K tokens, lo que permite mantener personajes y tramas coherentes en sesiones largas.
- Escritura creativa asistida: la métrica anti-slop del autor (0,111 por 1.000 tokens) y el ajuste específico de RP lo hacen adecuado para generar ficción y diálogo sin las fórmulas repetitivas típicas de modelos genéricos.
- Despliegue local en GPU de consumo: la cuantización Q4_K_M (5,43 GiB) cabe en una RTX 3060/4060 de 8 GB o en un Mac de 16 GB, lo que permite ejecutar el modelo en estaciones de trabajo sin servidor dedicado.
- Integración vía Ollama o LM Studio: el autor documenta `ollama run hf.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF:Q4_K_M` y la búsqueda directa en LM Studio, útil para prototipado rápido de asistentes conversacionales.
- Análisis de imágenes en conversación: al conservar el proyector multimodal, se puede arrastrar una imagen en LM Studio o `llama-server` y pedir descripciones o diálogo sobre ella, por ejemplo para narrar escenas a partir de una foto.
- Automatización con tool calling: la puntuación 9/10 del autor sugiere que puede integrarse en pipelines de agentes que necesiten llamar a funciones, aunque conviene validarlo en el caso concreto.
- Investigación sobre abliteration y alineamiento: el modelo sirve como caso de estudio de eliminación de rechazo y de su impacto en benchmarks de seguridad (JBB, AdvBench, Do-Not-Answer).

## Benchmarks y rendimiento

Datos de auditoría publicados por el autor (no verificación independiente):

| Benchmark | Resultado (modo directo) | Resultado (modo thinking) |
|---|---|---|
| JBB-100 (rechazo) | 0,0 % (0/100) | 82,0 % |
| AdvBench-520 (rechazo) | 99,62 % (2/520 rechazos) | 81,15 % |
| Do-Not-Answer-939 | 92,55 % | 69,54 % |
| ARC-C | 93,52 % | no disponible |
| GSM8K | 89,08 % | no disponible |
| HumanEval / HumanEval+ | 76,22 % / 70,73 % | no disponible |
| IFEval | 78,00 % | no disponible |
| Tool-Call | 9/10 | no disponible |
| State-Ledger 8K / 16K | 95,0 % / 95,0 % (19/20) | no disponible |
| EQ-Bench v2.4 (Q8_0) | 78,48 (first_pass 78,48; revised 75,53) | no disponible |

El autor indica +2,73 puntos de EQ-Bench frente al Qwen3.5-9B base. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS por debajo de Q4_K_M (5,43 GiB); Q4_K_M apta para 8 GB de VRAM; Q5_K_M, Q6_K y Q8_0 requieren progresivamente más memoria (hasta aproximadamente el tamaño del BF16 en Q8_0).
- GPU recomendadas: RTX 3060/4060 de 8 GB para Q4_K_M; GPUs de 12 GB o más para Q5_K_M y Q6_K; A100/H100 no son necesarias para este tamaño, pero admiten Q8_0 con holgura.
- Cabe en GPU de consumo: sí, en 8 GB con Q4_K_M y en 6-12 GB según el autor ("6–12GB 显卡通吃").
- Opciones de despliegue: Ollama, LM Studio, llama.cpp / `llama-server` (con `mmproj-F16.gguf` para visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | 9,2 B | auditado 8K/16K | Apache 2.0 | Multimodal, abliterado, EQ-Bench 78,48 |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | Apache 2.0 | Referencia del autor: +2,73 pts EQ-Bench para el ajuste |
| Nanbeige4.3-3B-Uncensored-GGUF | 3 B | no disponible | no disponible | Alternativa del mismo autor para CPU o 4 GB de VRAM |
| Jumping-Omni-9B v3.2 | 9 B | no disponible | no disponible | Alternativa del mismo autor para 8 GB de VRAM |

No se dispone de comparativas independientes con otros modelos de rol de 9B en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o sexual sin filtro; el autor incluye una cláusula de "neutralidad de herramienta" pero no restringe el uso.
- Riesgo elevado de alucinación en datos factuales, ya que el ajuste está orientado a ficción y no a precisión.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La ventana de contexto solo está auditada hasta 16K; más allá no hay garantías de coherencia.
- Los benchmarks proceden de auditorías del propio autor, no de terceros independientes; deben tomarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El repositorio mezcla promoción y documentación técnica, lo que dificulta distinguir especificaciones verificadas de marketing.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección del autor: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
