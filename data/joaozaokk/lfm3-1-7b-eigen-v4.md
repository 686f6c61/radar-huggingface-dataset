# JoaoZaokk/LFM3-1.7B-Eigen-v4

## Resumen

LFM3-1.7B-Eigen-v4 es un ajuste fino de pesos completos en BF16 del modelo LiquidAI/LFM3-1.7B, publicado por el usuario JoaoZaokk. El modelo base es un transformer hibrido de 24 capas que combina convoluciones, atencion de ventana deslizante y atencion completa, con 1.728.801.536 parametros y una ventana de contexto de 262.144 tokens. El objetivo declarado del ajuste es internalizar un mecanismo de control de cierre de razonamiento denominado Cassandra directamente en los pesos, de modo que no requiere critico externo, hooks ni sobrecoste en inferencia.

La relevancia de esta ficha radica en que es un ejemplo de ajuste fino orientado a reducir el coste de razonamiento en modelos pequenos para edge: segun la model card, el modelo mejora al base en +6,90 puntos porcentuales ponderados sobre 1.102 items de 8 benchmarks, reduce los tokens de pensamiento medios un 44,9% y ejecuta 2,43 veces mas rapido en tiempo de reloj. La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con Conv, Sliding-Window Attention y Full Attention (clase Lfm3ForCausalLM) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | en, pt, zh, es, fr, de, ja, ko |
| Licencia | lfm1.0 (license: other en el Hub) |
| Formato de pesos | safetensors (bfloat16), libreria transformers con custom_code |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer hibrido de 24 capas con hidden_size de 2048 e intermediate_size de 7680, que alterna capas convolucionales, de atencion de ventana deslizante y de atencion completa. Esta combinacion busca mantener calidad de atencion a contexto largo (262K tokens) con un coste computacional menor que un transformer denso equivalente, lo que lo hace adecuado para despliegue en edge.

El ajuste Eigen-v4 se describe como un "native-transfer" de pesos completos en BF16 entrenado para internalizar el control de cierre de razonamiento Cassandra en los pesos. La version publicada combina el campeon v4.2 con un pulido denso anti-snipe interpolado a beta = 0,30. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona una release relacionada, Eigen-v5, basada en GRPO/RLVR con multiples verificadores.

## Capacidades

- Generacion de texto conversacional en 8 idiomas (en, pt, zh, es, fr, de, ja, ko).
- Razonamiento con modo de pensamiento interno (etiquetas think), con una tasa declarada de cierre nativo del 91,2% en el perfil de evaluacion de 4.096 tokens.
- Generacion de codigo: 93,3% en HumanEval y 90,7% en MBPP bajo el perfil de 4.096 tokens.
- Matematicas: 94,0% en GSM8K, 72,7% en MATH-500 y 13,3% en AIME 2026 en el perfil de 4.096 tokens.
- Tool calling / function calling: 98,3% en ToolCall JSON.
- Seguimiento de instrucciones: 86,5% en IFEval.
- Razonamiento cientifico: 36,9% en GPQA Diamond.
- Capacidad de contexto largo: evaluado hasta 256K tokens sin limite de presupuesto.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistentes en edge con presupuesto de computo limitado: el modelo esta disenado para ejecutarse en dispositivos con poca VRAM y su modo de pensamiento reducido (781,3 tokens medios en regimen Edge Greedy) permite respuestas rapidas en hardware consumer.
- Generacion de codigo en pipelines de CI/CD: con 93,3% en HumanEval y soporte de tool calling, puede integrarse como generador de parches o tests en flujos automatizados donde el coste por llamada debe ser bajo.
- Automatizacion de atencion al cliente multilingue: los 8 idiomas soportados y la ventana de 262K tokens permiten mantener conversaciones multi-turno con historial extenso sin truncar contexto.
- Agentes con llamadas a herramientas: el 98,3% en ToolCall JSON lo hace adecuado para orquestacion de funciones en agentes de un solo paso o cadenas cortas.
- Resolucion de problemas matematicos en entornos educativos: GSM8K al 94,0% y MATH-500 al 72,7% permiten tutoria automatizada de ejercicios de secundaria y bachillerato.
- Clasificacion y extraccion estructurada en documentos largos: la ventana de 256K tokens permite procesar contratos o informes completos en una sola pasada sin chunking.
- Evaluacion de razonamiento con coste controlado: el modo de pensamiento reducido (44,9% menos tokens que el base) lo hace util para experimentos de investigacion donde el presupuesto de inferencia es una restriccion.

## Benchmarks y rendimiento

Resultados medidos por el autor con seed = 42, N = 1.102 items, Cassandra OFF y perfil de muestreo oficial de 4.096 tokens de LiquidAI:

| Modelo | Params | GPQA | IFEval | HumanEval | MBPP | MATH-500 | GSM8K | AIME 2026 | ToolCall | Macro8 | Weighted | Avg Think |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B-Eigen-v4 | 1,73B | 36,9% | 86,5% | 93,3% | 90,7% | 72,7% | 94,0% | 13,3% | 98,3% | 73,21% | 76,95% | 1.100,5 |
| LFM3-1.7B-Eigen-v3 | 1,73B | 43,4% | 86,5% | 82,3% | 80,7% | 76,7% | 88,0% | 0,0% | 100,0% | 69,70% | 74,59% | 642,3 |
| LFM3-1.7B-Eigen-v2 | 1,73B | 32,3% | 86,0% | 90,2% | 86,7% | 76,7% | 92,0% | 20,0% | 100,0% | 72,99% | 75,59% | 1.528,1 |
| LFM3-1.7B Conv-SFT | 1,73B | 27,8% | 79,0% | 84,1% | 89,3% | 74,7% | 90,7% | 10,0% | 100,0% | 69,45% | 72,23% | 1.904,8 |
| LFM3-1.7B (base) | 1,73B | 23,2% | 75,5% | 88,4% | 82,0% | 72,0% | 91,3% | 13,3% | 96,7% | 67,80% | 70,05% | 1.998,7 |
| MiniCPM5-2B | 2B | 15,2% | 89,0% | 83,5% | 81,3% | 64,7% | 86,0% | 3,3% | 98,3% | 65,16% | 68,33% | 1.775,0 |
| Qwen3.5-4B | 4B | 0,5% | 57,5% | 65,9% | 74,7% | 21,3% | 54,7% | 0,0% | 100,0% | 46,83% | 46,28% | 2.750,3 |
| Qwen3.5-9B | 9B | 0,5% | 61,5% | 91,5% | 83,3% | 26,0% | 50,7% | 0,0% | 93,3% | 50,85% | 51,72% | 2.431,7 |
| Gemma 4 E4B | 4,5B/8B | 43,9% | 85,0% | 93,9% | 93,3% | 78,0% | 94,7% | 33,3% | 98,3% | 77,55% | 79,76% | 1.113,8 |

En regimen Edge Greedy (presupuesto 1.024-1.536 tokens), Eigen-v4 obtiene 60,95% de Macro8 y 62,07% ponderado, frente al 44,88% y 42,47% del base. En regimen sin limite de 256K, obtiene 84,16% de Macro8 y 87,48% ponderado, frente al 89,15% y 89,11% del base.

Tests de McNemar exactos reportados por el autor: frente al base en 4.096, 103 victorias de v4 frente a 27 del base (+6,90 pp, p = 1,184e-11); en Edge Greedy, +19,60 pp (p = 3,742e-55).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 1,8-2 GB y en 4 bits alrededor de 1 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el modelo esta orientado a edge, por lo que cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y en aceleradores de borde como Jetson Orin o Apple Silicon con 8 GB o mas de memoria unificada.
- En consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en BF16, y en GPUs de 2-4 GB con cuantizacion.
- Opciones de despliegue: transformers con custom_code (requiere trust_remote_code), vLLM, llama.cpp, Ollama y TGI (no confirmado en la informacion disponible para este ajuste concreto).
- Latencia y throughput: la model card reporta 4.228,6 s de tiempo de reloj total en la evaluacion de 1.102 items a 4.096 tokens, frente a 10.279,2 s del base (2,43 veces mas rapido). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Macro8 (4.096) | Weighted (4.096) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LFM3-1.7B-Eigen-v4 | 1,73B | 256K | 73,21% | 76,95% | lfm1.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| LFM3-1.7B (base) | 1,73B | 256K | 67,80% | 70,05% | lfm1.0 | Hugging Face (LiquidAI) |
| MiniCPM5-2B | 2B | no disponible | 65,16% | 68,33% | no disponible | no disponible |
| Gemma 4 E4B | 4,5B/8B | no disponible | 77,55% | 79,76% | no disponible | no disponible |

El modelo supera al base en +5,41 pp de Macro8 y +6,90 pp ponderados, y queda por debajo de Gemma 4 E4B (77,55% Macro8) pese a tener menos de la mitad de parametros.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor del ajuste, no verificados de forma independiente; deben interpretarse con cautela.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, lo que indica ausencia de validacion por la comunidad.
- Licencia lfm1.0 (etiquetada como "other" en el Hub): es necesario revisar los terminos del archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a modelos de 1,73B; el 36,9% en GPQA y el 13,3% en AIME 2026 indican que el razonamiento cientifico y matematico avanzado sigue siendo debil.
- El modelo requiere cargar codigo personalizado (custom_code) con trust_remote_code en transformers, lo que implica ejecutar codigo del autor.
- La ventana de 262K tokens es nominal; el rendimiento en regimen sin limite de 256K cae en AIME 2026 al 40,0% frente al 76,7% del base, lo que sugiere degradacion en tareas de razonamiento matematico con presupuesto muy alto.
- El ajuste esta orientado a reducir tokens de pensamiento; en tareas que requieren cadenas de razonamiento muy largas puede rendir peor que el base (GPQA 36,9% frente al 43,4% de Eigen-v3).
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni composicion del dataset, lo que impide evaluar riesgos de sesgo sistematico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Release relacionada (Eigen-v5): https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5
- Informes de benchmarks del autor: carpeta reports/ dentro del repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
