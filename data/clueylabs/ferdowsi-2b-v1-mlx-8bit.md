# ClueyLabs/ferdowsi-2b-v1-MLX-8bit

## Resumen

Ferdowsi 2B v1 MLX-8bit es la variante cuantizada a 8 bits del modelo Ferdowsi 2B v1 de ClueyLabs, un modelo multimodal de tipo imagen-texto-a-texto orientado a persa iraní y bilingüe persa-inglés. Está construido sobre Qwen3.5 y ajustado con datos persas curados (16,8 millones de tokens para la familia 2B/4B) para corregir los problemas típicos del persa cotidiano en los pesos originales: traducción literal, pérdida de modismos coloquiales, respuestas excesivamente largas que se truncan y degradación en conversaciones multi-turno.

Esta versión concreta está cuantizada directamente desde el modelo base con MLX en 8 bits (group_size=64) para ejecutarse en Apple Silicon mediante `mlx-lm`, `oMLX` y LM Studio MLX. El repositorio ocupa 2,0 GB. Según la model card, el modelo mantiene las capacidades de visión, tool calling y modo de razonamiento con etiquetas think del modelo base, y mejora la conversación persa frente a los pesos originales de 2B (puntuación de conversación persa 16,5 % frente a 3,3 %, con truncamientos reducidos de 471/600 a 12/600).

Es relevante ahora porque ClueyLabs lo publica como research preview de su trilogía persa (2B, 4B y 9B) y ofrece una alternativa ligera y ejecutable en local para aplicaciones en persa que necesitan visión, herramientas y razonamiento sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto), basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2B (según nombre y model card; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit con group_size=64 (esta variante); el modelo base dispone de BF16 y GGUF |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que deriva de Qwen3.5 y que es un modelo multimodal de imagen-texto-a-texto. El modelo base Ferdowsi 2B v1 se entrenó con 16,8 millones de tokens persas curados procedentes de corpus abiertos limpios y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluación. La composición del conjunto de datos incluye conocimiento iraní y prosa limpia con normalización estricta de ZWNJ (7,6 millones de tokens), preguntas y respuestas factuales multiángulo (9,7 millones), diálogos multi-turno naturales en ocho dominios iraníes (3,1 millones), datos de incertidumbre honesta y abstención (1,0 millones) y trazas de razonamiento bilingües con etiquetas think, codificación en Python, resolución de problemas STEM y esquemas estructurados de tool calling (12,1 millones).

La cuantización MLX 8-bit se realizó directamente desde `ClueyLabs/ferdowsi-2b-v1` con group_size=64. La model card menciona garantías de "cero olvido" verificadas en los pesos de la familia (sin RAG en tiempo de ejecución): conservación de codificación, visión, modo de razonamiento dual (NOTHINK y think) y tool calling. No se especifican detalles sobre RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en persa iraní e inglés, con normalización de ZWNJ y prosa persa limpia.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con 29/30 de precisión de visión reportada en esta variante 2B.
- Razonamiento en modo dual: modo rápido NOTHINK y modo opcional con etiquetas think.
- Tool calling y function calling estructurado (40/45 en Tool30 en modos NT y TH; 41/45 NT en Q8).
- Razonamiento multi-turno en conversaciones persas cotidianas, con modismos, ta'arof y abreviaturas de toman/rial.
- Codificación en Python y resolución de problemas STEM (HumanEval 84 en la familia 2B).
- Abstención ante premisas falsas o preguntas ambiguas para reducir alucinaciones.
- Capacidades bilingües persa-inglés.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con modismos iraníes y ta'arof, y su entrenamiento específico en diálogos naturales reduce las respuestas truncadas (2,0 % de truncamientos a 640 tokens frente al 78,5 % de los pesos originales).
- Asistentes locales en Apple Silicon: al estar en formato MLX 8-bit, se ejecuta en Macs con `mlx-lm`, `oMLX` o LM Studio MLX sin depender de la nube, adecuado para prototipos y aplicaciones de escritorio.
- Procesamiento de documentos con imágenes en persa: el pipeline image-text-to-text permite extraer y resumir información de capturas, formularios o documentos escaneados en persa.
- Agentes con herramientas: el soporte de tool calling estructurado (40/45 en Tool30) permite integrar el modelo en flujos de automatización que invocan APIs o funciones externas.
- Generación de código y resolución de problemas técnicos: con HumanEval de 84 en la familia 2B, sirve para autocompletado y asistencia de programación en entornos bilingües.
- Chatbot de conocimiento iraní: su entrenamiento en historia, geografía, literatura, cine y ciencia de Irán lo hace adecuado para asistentes educativos o de consulta cultural en persa.
- Moderación y abstención: los datos de incertidumbre honesta permiten usarlo en escenarios donde debe rechazar premisas falsas o pedir aclaraciones en lugar de inventar.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la familia Ferdowsi v1; la model card no publica una tabla específica para la variante MLX-8bit del 2B, pero sí cifras del 2B base y de la cuantización Q8 en algunos apartados.

| Modelo | Parametros | MasalBench (ACL '26, 1.700) | PQuAD-test (F1 / EM) | WMT24++ (chrF++) | Global-MMLU-fa (CS, 792) | Conversacion persa (5-dim) | Truncamientos (@640) | Loops | Thinking (120) | HumanEval (164) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ferdowsi 9B v1 | 9B | 82,1 % (ctx 95,7 %) | 85,5 % / 61,8 % | 48,2 | 60,2 % | 43,6 % | 1,2 % | 9,3 % | 85,0 % | 136 |
| Ferdowsi 4B v1 | 4B | 76,8 % (ctx 90,3 %) | 85,2 % / 63,0 % | 46,9 | 53,9 % | 33,0 % | 1,0 % | 14,7 % | 79,2 % | 128 |
| Ferdowsi 2B v1 | 2B | 62,5 % (+6,7 pp) | 69,5 % / 32,8 % | 41,4 | 41,0 % | 16,5 % (5,0x) | 2,0 % | 11,3 % | 53,3 % | 84 |

Datos adicionales de la model card para el 2B: Thinking Gate 120 mejora +20,8 pp (53,3 % frente a 32,5 % del 2B original), Tool30 con 40/45 en NT y TH (41/45 NT en Q8) y precisión de visión de 29/30. La tabla comparativa completa de la model card menciona también Qwen4-35B-A3B como referencia, pero los datos están parcialmente truncados en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio MLX-8bit ocupa 2,0 GB, por lo que la inferencia requiere aproximadamente 2-3 GB de memoria unificada, más overhead del runtime.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no está pensado para GPU NVIDIA en este formato.
- Cabe en equipos consumer: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm`, `oMLX`, LM Studio MLX. Para otros entornos, usar el modelo base BF16 o la variante GGUF de `ClueyLabs/ferdowsi-2b-v1-GGUF` con llama.cpp, Ollama o LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 2B v1 MLX-8bit (este) | 2B | No disponible | Persa-inglés, multimodal, tool calling, thinking | Apache 2.0 | Hugging Face, formato MLX |
| Ferdowsi 2B v1 (BF16) | 2B | No disponible | Mismo modelo sin cuantizar | Apache 2.0 | Hugging Face, safetensors |
| Ferdowsi 2B v1 GGUF | 2B | No disponible | Mismo modelo para llama.cpp/Ollama | Apache 2.0 | Hugging Face, GGUF |
| Ferdowsi 4B v1 | 4B | No disponible | Versión equilibrada de la misma familia | Apache 2.0 | Hugging Face, BF16/GGUF/MLX |

No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un research preview: la model card lo etiqueta explícitamente como tal, por lo que no debe asumirse estabilidad de API ni calidad de producción.
- El alcance lingüístico se limita a persa e inglés; no hay soporte declarado para otras lenguas.
- La longitud de contexto no está especificada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo 2B tiene un rendimiento notablemente inferior al 9B en benchmarks persas (16,5 % frente a 43,6 % en conversación persa; 41,0 % frente a 60,2 % en Global-MMLU-fa), por lo que conviene usarlo solo en escenarios de recursos muy limitados.
- Riesgo de alucinación: aunque se entrenó con datos de abstención, sigue siendo un modelo de 2B y puede inventar hechos, especialmente fuera del dominio persa.
- Sesgos: el entrenamiento se centra en persa iraní, por lo que puede tener sesgos culturales y de registro hacia variantes de Irán.
- La cuantización 8-bit puede introducir pequeñas pérdidas de precisión frente al BF16; la model card reporta 41/45 en Tool30 NT en Q8 frente a 40/45 en el modelo sin cuantizar, pero no hay comparación exhaustiva de todos los benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un research preview conviene revisar la model card del modelo base para condiciones adicionales.
- El formato MLX limita el despliegue a Apple Silicon; para servidores con GPU NVIDIA hay que usar las variantes BF16 o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Variante GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 4B v1: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 9B v1: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Ferdowsi 9B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Ferdowsi 9B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Ferdowsi 9B v1 MLX-4bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Página de la organización: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
