# JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2

## Resumen

LFM3-1.7B-Eigen-Clean-v2 es un ajuste fino a nivel de pesos (full BF16) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario JoaoZaokk. El modelo aplica una técnica denominada Cassandra Native Transfer, que destila en los propios pesos la disciplina de razonamiento de un controlador externo de bucle y parada, de modo que en inferencia no se necesita ningún hook, wrapper ni controlador adicional: es un modelo drop-in estándar de 1,7B parámetros.

El problema que aborda es el sobre-razonamiento de los modelos pequeños con modo de pensamiento: el LFM3-1.7B base con frecuencia agota el presupuesto de tokens sin llegar a cerrar la etiqueta think, desperdiciando cómputo y perdiendo respuestas que ya conocía. El ajuste incrementa la tasa de cierre natural de la etiqueta think y, según la model card, mejora la media de ocho benchmarks en +10,5 puntos porcentuales (de 44,9% a 55,4%) y reduce el tiempo de pared en un factor de 1,56×.

Es relevante para desarrolladores que despliegan modelos de razonamiento en el edge o en hardware limitado, porque ofrece mejoras medibles de precisión y latencia sin cambiar el tamaño del modelo ni añadir infraestructura en tiempo de ejecución. El repositorio incluye pesos safetensors en BF16, un GGUF en BF16 y los registros JSON de las evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1,7B (según el nombre del modelo y el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | BF16 (safetensors y GGUF); no se publican otras cuantizaciones en el repo |
| Idiomas soportados | en, pt, es, fr, de, zh, ja, ko |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16, 3,3 GB) y GGUF (BF16, 3,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de las etiquetas `liquid` y `lfm3`, que apuntan a la familia Liquid Foundation Models de LiquidAI. Tampoco se detallan el número de tokens de entrenamiento ni la composición del dataset original.

El ajuste fino se realizó mediante Cassandra Native Transfer: transferencia a nivel de pesos de la disciplina de un controlador externo de bucle y parada (Cassandra) usando trayectorias autodestiladas verificadas, calibración focal del cierre de la etiqueta think, unlikelihood de bucles y anclaje KL estricto. El resultado es un checkpoint BF16 completo en el que, en inferencia, Cassandra está completamente desactivado. La model card indica que la misma receta se validó aplicándola a cuatro familias de modelos distintas.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`chat_template.jinja` incluida).
- Razonamiento con modo de pensamiento (etiquetas think), con cierre más fiable que el modelo base.
- Generación de código: evaluado en HumanEval (64,6%) y MBPP (74,0%).
- Matemáticas: evaluado en GSM8K (78,0%), MATH-500 (64,0%) y AIME 2026 (3,3%).
- Seguimiento de instrucciones: evaluado en IFEval (44,5%).
- Tool calling en JSON: evaluado con 98,3% de acierto (59/60).
- Multilingüe en ocho idiomas: inglés, portugués, español, francés, alemán, chino, japonés y coreano.
- Uso como modelo drop-in en transformers con `trust_remote_code=True` y en llama.cpp vía GGUF.

## Casos de uso

- Asistente de razonamiento en el edge: con 1,7B parámetros en BF16 (3,3 GB) cabe en GPUs de consumo y en dispositivos con memoria moderada; la reducción de tokens de razonamiento desperdiciados (1,56× más rápido según la model card) lo hace adecuado para entornos con presupuesto de latencia ajustado.
- Generación de código asistida: su rendimiento en HumanEval (64,6%) y MBPP (74,0%) permite integrarlo en editores o pipelines de revisión de código donde se requiera un modelo pequeño y desplegable localmente.
- Resolución de problemas matemáticos de nivel escolar: GSM8K al 78,0% lo hace viable para tutores automáticos de matemáticas básicas y medias, con la salvedad de su bajo rendimiento en problemas de competición (AIME 3,3%).
- Agentes con tool calling: el 98,3% en Tool Calling JSON permite usarlo como planificador de llamadas a funciones en flujos de automatización, aunque conviene validar el esquema de salida en producción.
- Atención al cliente multilingüe: cubre ocho idiomas y mantiene conversaciones multi-turno mediante la plantilla de chat incluida, adecuado para despliegues locales con requisitos de privacidad.
- Evaluación de técnicas de destilación de razonamiento: los registros JSON reproducibles en `metrics/` y la receta Cassandra Native Transfer lo convierten en una referencia para investigadores que estudian el control del sobre-razonamiento en modelos pequeños.

## Benchmarks y rendimiento

Evaluación oficial de 8 benchmarks con N = 1.102 preguntas por modelo, decodificación greedy (T=0), mismo presupuesto de tokens y Cassandra desactivado en inferencia, según la model card:

| Benchmark | N | LFM3-1.7B base | Eigen-Clean-v2 | Delta | Aceleración |
|---|---:|---:|---:|---:|---:|
| GPQA Diamond | 198 | 9,1% | 16,2% | +7,1 pp | 1,29× |
| IFEval | 200 | 18,5% | 44,5% | +26,0 pp | 1,94× |
| HumanEval (Full) | 164 | 41,5% | 64,6% | +23,1 pp | 2,02× |
| MBPP | 150 | 60,0% | 74,0% | +14,0 pp | 2,27× |
| MATH-500 | 150 | 60,0% | 64,0% | +4,0 pp | 1,46× |
| GSM8K | 150 | 70,0% | 78,0% | +8,0 pp | 1,18× |
| AIME 2026 | 30 | 0,0% | 3,3% | +3,3 pp | ~1,0× |
| Tool Calling JSON | 60 | 100,0% | 98,3% | -1,7 pp | 1,42× |
| Media 8 benchmarks | 1.102 | 44,9% | 55,4% | +10,5 pp | 1,56× |

La model card atribuye la mejora al aumento de la tasa de cierre natural de la etiqueta think: GPQA pasa de 15,2% a 24,2%, IFEval de 24,5% a 51,0%, HumanEval de 47,0% a 68,9%, MBPP de 63,3% a 76,0% y GSM8K de 74,0% a 86,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB de pesos más overhead de contexto y activaciones; el tamaño del repo es de 6,9 GB (incluye pesos BF16, GGUF y artefactos de evaluación).
- GPU recomendadas: cualquier GPU con al menos ~5-6 GB de VRAM libre para BF16; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; llama.cpp, LM Studio u Ollama mediante el GGUF BF16 incluido (ejemplo de la model card: `llama-cli -hf JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2:gguf/LFM3-1.7B-Eigen-Clean-v2-BF16.gguf -cnv -c 8192`).
- Latencia y throughput: no se publican cifras absolutas; la model card reporta una aceleración media de 1,56× frente al modelo base en la suite de ocho benchmarks (2.034 s frente a 1.300 s en total).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 8 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Eigen-Clean-v2 | 1,7B | No disponible | 55,4% | LFM Open License v1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | 44,9% | LFM Open License v1.0 | Hugging Face |
| Otros modelos de ~1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos comparativos frente al modelo base en la propia suite de evaluación del autor; no hay información en la model card sobre otros modelos de tamaño similar.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor del modelo, con N reducidas en algunos casos (AIME 2026 con N=30, Tool Calling con N=60); los resultados deben interpretarse con cautela.
- GPQA Diamond (16,2%) y AIME 2026 (3,3%) muestran un rendimiento bajo en razonamiento avanzado, muy por debajo de modelos de mayor tamaño.
- El modelo base es de 1,7B parámetros, por lo que es propenso a alucinaciones en tareas de conocimiento factual; no se documentan sesgos específicos.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo en producción.
- La licencia LFM Open License v1.0 es "other" con términos propios; es necesario revisar `LICENSE` para confirmar las condiciones de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que carece de validación independiente de la comunidad.
- La longitud de contexto no está documentada en la model card; el ejemplo de llama.cpp usa 8192 tokens, pero no debe asumirse como límite oficial.
- El rendimiento en tool calling empeora ligeramente frente al base (98,3% frente a 100%), por lo que en flujos críticos de funciones conviene validar la salida.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (referenciada en la model card): LICENSE del repositorio
- Registros de evaluación: carpeta `metrics/` del repositorio
