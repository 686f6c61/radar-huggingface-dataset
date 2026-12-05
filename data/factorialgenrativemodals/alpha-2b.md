# FactorialGenrativeModals/alpha-2b

## Resumen

Alpha 2B es una redistribución renombrada y reconfigurada del modelo Ternary-Bonsai-2-2B de Prism ML, publicada por el usuario FactorialGenrativeModals. No se trata de un modelo base original, sino de una derivación que redistribuye los pesos originales bajo licencia Apache-2.0 con un nombre nuevo, un system prompt personalizado y unos valores por defecto de inferencia modificados. El modelo se presenta como el miembro más pequeño y rápido de una supuesta "familia griega" de asistentes on-device.

Técnicamente es un transformer de 1.881.825.088 parámetros (aproximadamente 1,9B) cuantizado en formato ternario Q2_0 (GGUF), lo que reduce drásticamente el tamaño del repositorio hasta 0,9 GB. El modelo base declara una ventana de contexto de hasta 262.000 tokens, aunque los valores por defecto documentados limitan el contexto a 4.096 tokens para priorizar la velocidad. Incluye soporte de visión mediante un proyector separado (`mmproj.gguf`) y capacidades de tool use.

La relevancia de este modelo radica en su orientación a inferencia en hardware modesto (CPU, dispositivos de borde) con velocidades medidas de entre 53 y 86 tokens por segundo en una única máquina CPU. No obstante, la propia model card advierte que la cuantización ternaria de 2 bits sacrifica calidad por tamaño, y los resultados medidos incluidos en la documentación muestran errores factuales y aritméticos evidentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; el renderer/parser es `qwen3.5`) |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.000 tokens en el modelo base; 4.096 tokens por defecto en esta configuración |
| Tipos de cuantización | Q2_0 (ternaria); no se aplicó cuantización adicional |
| Idiomas soportados | no disponible (la etiqueta `greek` hace referencia a la "familia griega", no al idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`alpha-2b-Q2_0.gguf`), más `mmproj.gguf` para visión |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna del modelo base más allá de identificarlo como un transformer compatible con el renderer y parser `qwen3.5` y con soporte para pesos ternarios tipo Bonsai en llama.cpp. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo único que se indica sobre el proceso de esta derivación es que se renombró el modelo, se añadió un system prompt que fija la identidad como "Alpha 2B" y se modificaron los valores por defecto de inferencia (pensamiento extendido desactivado, contexto limitado a 4.096 tokens, temperatura baja y límite de `num_predict`).

## Capacidades

- Generación de texto conversacional con respuestas concisas y directas.
- Razonamiento básico y aritmética simple, aunque con errores frecuentes según los propios resultados medidos.
- Generación de código sencillo (por ejemplo, funciones Python elementales).
- Soporte de visión mediante el proyector `mmproj.gguf` y un runtime compatible.
- Tool use / function calling, según declara la model card.
- Modo de pensamiento extendido en el modelo base, desactivado por defecto en esta configuración mediante la etiqueta think y el flag `--hidethinking`.
- Multilingüismo: no disponible; no se documentan los idiomas soportados.
- Identidad forzada por system prompt: responde como "Alpha 2B" y se le instruye a no reclamar ser Qwen, ChatGPT u otro modelo.

## Casos de uso

- Asistente on-device en hardware modesto: el modelo está diseñado para ejecutarse en CPU y dispositivos de borde con un tamaño de 0,9 GB, lo que permite desplegarlo en equipos sin GPU dedicada para respuestas rápidas y de baja latencia.
- Respuestas rápidas de propósito general en local: con velocidades medidas de 53-86 tok/s en CPU, es adecuado para consultas simples como preguntas factuales básicas o conversión de formato, siempre asumiendo riesgo de error.
- Prototipado de pipelines de inferencia ternaria: sirve para validar flujos con llama.cpp y Ollama usando pesos Q2_0 antes de escalar a modelos mayores de la misma familia.
- Generación de fragmentos de código triviales en entornos de desarrollo local: útil para autocompletar funciones sencillas, aunque no es fiable para lógica compleja.
- Experimentación con visión en el borde: mediante `mmproj.gguf` se puede probar entrada de imágenes en dispositivos con recursos limitados, con la advertencia de que requiere un runtime compatible.
- Pruebas de integración de tool calling en agentes ligeros: permite ensayar flujos de function calling en local sin coste de API, aceptando las limitaciones de fiabilidad del modelo.
- Docencia y demostraciones de cuantización extrema: ilustra de forma tangible el compromiso entre tamaño, velocidad y calidad en modelos ternarios de 2 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente mediciones locales de comportamiento en CPU con el pensamiento desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| "Who are you? Answer in one sentence." | "I am Pascal 0." | 57,2 tok/s |
| "What is 17*23? Answer with the number only." | "491" (incorrecto; 17*23 = 391) | 64,6 tok/s |
| "What is the capital of France? One word." | "Paris" | 86,4 tok/s |
| "Write a Python function that returns the sum of a list." | `def sum_list(lst): return sum(lst)` | 53,2 tok/s |

Estos datos provienen de una única máquina con CPU y no son representativos de otros entornos. Los propios resultados muestran fallos de identidad y de aritmética.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos ternarios Q2_0 de aproximadamente 1,9B parámetros, el archivo principal ocupa alrededor de 0,9 GB; la huella en memoria es muy reducida, aunque no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y hardware modesto. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) podría alojarlo con holgura, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con al menos 2-4 GB de memoria libre, aunque no se documenta oficialmente.
- Opciones de despliegue: Ollama (requiere versión 0.40.6 o superior por el renderer `qwen3.5`) y llama.cpp con soporte para qwen3.5 y pesos ternarios Bonsai. No se mencionan vLLM ni TGI.
- Latencia y throughput: medidos en CPU con pensamiento desactivado, entre 53,2 y 86,4 tok/s según el prompt; no hay datos para GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia explícito es el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Relación |
|---|---|---|---|---|---|
| Alpha 2B | 1,9B | 4.096 por defecto (262K en base) | Q2_0 ternaria | Apache-2.0 | Derivación renombrada |
| prism-ml/Ternary-Bonsai-2-2B-gguf | 1,9B | 262K | Q2_0 ternaria | Apache-2.0 | Modelo base original |

No se conocen otros modelos comparables de la misma categoría con datos verificables en la información disponible.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits sacrifica calidad de forma significativa; cabe esperar errores factuales y aritméticos, como demuestra el resultado "491" para 17*23.
- El system prompt fija identidad y estilo, pero no puede hacer que un modelo pequeño sea fiable a nivel factual; el propio modelo se identifica erróneamente como "Pascal 0" en una de las pruebas.
- Riesgo elevado de alucinación en preguntas factuales y de razonamiento.
- La visión requiere `mmproj.gguf` y un runtime compatible; no funciona de forma aislada.
- El contexto por defecto está limitado a 4.096 tokens, muy por debajo de los 262K del modelo base; usarlo con contextos mayores requiere reconfiguración.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Prism ML y el aviso de cambios según LICENSE y NOTICE.
- No está afiliado ni respaldado por Prism ML; es una redistribución de terceros.
- Los datos de velocidad provienen de una sola máquina CPU y no son extrapolables.

## Enlaces

- [Hugging Face: FactorialGenrativeModals/alpha-2b](https://huggingface.co/FactorialGenrativeModals/alpha-2b)
- [Modelo base: prism-ml/Ternary-Bonsai-2-2B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
