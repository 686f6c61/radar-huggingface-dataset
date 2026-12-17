# hucarpent/tinystories-llm

## Resumen

`tinystories-llm` es un modelo de lenguaje de 34,6 millones de parámetros desarrollado por el usuario hucarpent que genera cuentos infantiles cortos en inglés. Se trata de un proyecto educativo construido íntegramente desde cero en PyTorch: tanto la arquitectura transformer como el tokenizador BPE y el bucle de entrenamiento son implementaciones propias, no basadas en `transformers` ni en librerías de terceros.

El modelo sigue el estilo de un decoder-only transformer tipo Llama (RMSNorm, RoPE, SwiGLU) y se entrenó sobre una porción del dataset TinyStories (49.976 historias, 12 millones de tokens), con una fase posterior de ajuste fino sobre pares instrucción-respuesta generados automáticamente. Todo el entrenamiento se completó en un MacBook con chip M2 y 8 GB de memoria unificada en aproximadamente 8 horas.

Su relevancia es fundamentalmente didáctica: sirve como referencia reproducible para entender el ciclo completo de entrenamiento de un LLM pequeño, y como ejemplo de cómo un modelo de este tamaño puede aprender a generar texto coherente en un dominio muy restringido con recursos de consumo. No está pensado para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (RMSNorm, RoPE, SwiGLU) |
| Parametros totales | 34.628.096 (32-bit floats) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors a 32-bit float) |
| Idiomas soportados | Inglés (inglés sencillo de cuentos infantiles) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Capas | 8 |
| Cabezas de atencion | 8 |
| Tamano de embedding | 512 |
| Tamano feed-forward | 2.048 |
| Vocabulario | 2.048 (BPE) |
| Normalizacion | RMSNorm antes de cada bloque |
| Capa de salida | Comparte pesos con el embedding (weight tying) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 8 capas, 8 cabezas de atención, dimensión de embedding 512 y dimensión feed-forward 2.048 con activación SwiGLU. Utiliza normalización RMSNorm aplicada antes de cada bloque, posiciones rotatorias (RoPE) y comparte los pesos de la capa de salida con la matriz de embedding. El tokenizador es un BPE propio con un vocabulario de solo 2.048 tokens, lo que reduce el tamaño del modelo pero limita su expresividad y hace que las perplejidades no sean comparables con las de modelos que usan otros vocabularios.

El entrenamiento se dividió en dos fases. La preetrenamiento usó 49.976 historias (12,0 millones de tokens) extraídas del inicio del dataset TinyStories (historias cortas escritas por GPT-3.5 y GPT-4 con vocabulario infantil, licencia CDLA-Sharing-1.0), durante 15.000 pasos con lotes de 32 ventanas de 256 tokens, lo que equivale a unas diez pasadas sobre los datos. Después se realizó un ajuste fino de 3.000 pasos sobre pares instrucción-respuesta generados automáticamente a partir de las mismas historias, donde la instrucción es `Write a story starting with:` seguida de la primera frase y la respuesta es el cuento completo; solo la respuesta contribuye a la pérdida. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de cuentos infantiles cortos en inglés a partir de una frase inicial, siempre que se use el formato de instrucción `Write a story starting with:`.
- Generación de texto autoregresiva con decodificación por temperatura y top-k (el autor reporta resultados con temperatura 0,8 y top-k 40).
- Seguimiento de la instrucción aprendida: en el 73 % de 500 prompts retenidos, el modelo comenzó exactamente con la frase solicitada.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), visión, audio ni otras modalidades.
- Capacidad multilingüe: no disponible; solo inglés sencillo de cuentos infantiles.

## Casos de uso

- Generación de cuentos infantiles para prototipos educativos: el modelo produce historias cortas en inglés sencillo a partir de una frase inicial, adecuado para demos de aplicaciones de lectura infantil o para ilustrar cómo funciona la generación de texto en talleres de formación.
- Estudio y reproducción del entrenamiento de un LLM desde cero: al incluir código propio de tokenizador, arquitectura y bucle de entrenamiento, sirve para que desarrolladores e investigadores comprendan cada componente sin depender de abstracciones de `transformers`.
- Experimentos de ajuste fino y comparación de hiperparámetros: su tamaño reducido (34,6 M de parámetros) permite iterar rápido en un portátil con 8 GB de memoria unificada, por ejemplo para estudiar el efecto del weight tying, el tamaño de vocabulario o la longitud de contexto.
- Benchmark docente de tokenizadores: el vocabulario BPE de 2.048 tokens permite analizar cómo afecta el tamaño del vocabulario a la perplejidad, la longitud de las secuencias y la calidad del texto generado.
- Generación de datos sintéticos de dominio restringido: puede usarse para producir corpus de cuentos cortos en inglés sencillo destinados a entrenar o evaluar otros modelos pequeños en tareas de generación narrativa.
- Pruebas de despliegue en entornos con recursos muy limitados: al ser un modelo de 0,1 GB en disco y 34,6 M de parámetros, es útil para validar pipelines de inferencia en CPU o en dispositivos de borde, aunque requiere el código del repositorio en lugar de `transformers`.

## Benchmarks y rendimiento

El autor reporta pérdida media por token y perplejidad sobre 5.000 historias aleatorias del split de validación de TinyStories (no usadas en entrenamiento) y sobre 5.000 historias usadas en entrenamiento. Se excluye la frase inicial (que el modelo solo debe copiar del prompt) y las historias se cortan a 256 tokens.

| Conjunto | Loss | Perplexity |
|---|---|---|
| Historias retenidas (held-out) | 1,545 | 4,69 |
| Historias de entrenamiento | 1,157 | 3,18 |

La diferencia entre ambos valores indica sobreajuste. El autor advierte que la perplejidad depende del tokenizador y que, con un vocabulario de solo 2.048 tokens, no es comparable con la de modelos que usan otro vocabulario. Además, con 500 prompts retenidos, el modelo comenzó exactamente con la frase solicitada el 73 % de las veces (temperatura 0,8, top-k 40). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 140 MB para los pesos en 32-bit float (34,6 M de parámetros × 4 bytes), más el overhead de activaciones y del contexto de 256 tokens, que es despreciable en comparación.
- GPU recomendadas: no requiere GPU; el entrenamiento completo se realizó en un MacBook con chip M2 y 8 GB de memoria unificada en unas 8 horas. Para inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y Apple Silicon, y también en CPU sin aceleración dedicada.
- Opciones de despliegue: no es compatible con `transformers` porque la arquitectura y el tokenizador son personalizados; debe usarse el código del repositorio de GitHub (`generate.py`). No hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hucarpent/tinystories-llm | 34,6 M | 256 tokens | MIT | Hugging Face + GitHub |
| TinyStories-1M (roneneldan) | 1 M | 256 tokens | MIT | Hugging Face |
| TinyStories-33M (roneneldan) | 33 M | 256 tokens | MIT | Hugging Face |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face |

Los modelos TinyStories de roneneldan son los comparables más directos por tamaño y dominio, aunque no se dispone en la información proporcionada de sus métricas para una comparación numérica. SmolLM-135M es un modelo de propósito general más grande y con mayor contexto, pero no está especializado en cuentos infantiles. No se dispone de datos de rendimiento comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo se entrenó con historias generadas por GPT-3.5 y GPT-4, por lo que puede heredar sesgos de esos modelos.
- Riesgo de alucinación: alto en el sentido de que el modelo no tiene conocimiento factual; ante preguntas devuelve un cuento en lugar de una respuesta.
- Las historias derivan: los personajes intercambian roles, los objetos cambian y los finales pueden no tener continuidad.
- Limitación de instrucciones: solo fue entrenado con el formato `Write a story starting with:`; otras peticiones suelen producir un cuento igualmente.
- Limitación de idioma: solo inglés sencillo de cuentos infantiles; aperturas inusuales se reemplazan o se malinterpretan a menudo.
- Limitación de contexto: en historias de más de 256 tokens (unos 200 palabras) el modelo deja de ver el principio.
- Sobreajuste: vio unas 50.000 de las 2,1 millones de historias de TinyStories y sobreajusta ese subconjunto.
- Tokenizador: elimina espacios antes de signos de puntuación, por lo que las comillas aparecen como `said,"Hello`.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque el dataset TinyStories tiene licencia CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- Producción: no hay filtrado de salida; el autor recomienda leer un cuento antes de dárselo a un niño. No es apto para uso general en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hucarpent/tinystories-llm
- Código en GitHub: https://github.com/hucarpent/tinystories-llm
- Ejemplos de historias generadas: https://github.com/hucarpent/tinystories-llm#samples
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
