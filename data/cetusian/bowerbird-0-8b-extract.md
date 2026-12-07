# cetusian/bowerbird-0.8b-extract

## Resumen

spinnex-0.8b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario cetusian bajo el identificador cetusian/bowerbird-0.8b-extract. Está especializado en una única tarea: la extracción estructurada de documentos. Recibe un documento (correo, recibo, escaneo de acreditación, aviso escolar) junto con un esquema JSON y devuelve el objeto JSON rellenado conforme a ese esquema, no el esquema en sí. El modelo se entrenó con GRPO (Group Relative Policy Optimization) sobre el dataset LiquidAI/structured-extraction, que cubre 30 tipos de documento en 16 idiomas con entre 6 y 13 campos de nivel superior por tipo.

La relevancia del modelo está en su tamaño y en su enfoque de despliegue: con 0,8 mil millones de parámetros y un adaptador LoRA de rango 16, está pensado para ejecutarse en local, incluso en un portátil, lo que permite procesar contratos o documentación médica sin que los datos salgan de la máquina. La arquitectura del modelo base es un transformer híbrido de 24 capas con un ritmo 3:1 entre capas gated DeltaNet (18) y capas de atención completa (6), con anchura de 1024.

El autor reporta una mejora de 67,6 % a 87,8 % en la métrica "campos correctos" sobre 500 documentos de test reservados, tras 60 pasos de GRPO en una única GPU L40S en 27 minutos. Se distribuye como adaptador PEFT (no como pesos completos) y requiere cargar el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5): 24 capas con ritmo 3:1, 18 capas gated DeltaNet + 6 capas de atención completa, anchura 1024 |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; el entrenamiento y la evaluación se hicieron con documentos de hasta ~2.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y multilingüe (16 idiomas en el dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT; requiere el modelo base Qwen/Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer híbrido que combina 18 capas gated DeltaNet (memoria de ejecución rápida, atención lineal) con 6 capas de atención completa intercaladas en proporción 3:1. Esta mezcla reduce el coste de cómputo en contextos largos manteniendo capacidad de "mirada profunda" en las capas de atención completa. El adaptador LoRA tiene rango 16 y se entrenó con GRPO, un algoritmo de aprendizaje por refuerzo, usando 16 documentos por paso con 8 rollouts cada uno, respuestas de hasta 512 tokens y el modo de razonamiento desactivado (enable_thinking=False).

El dataset de entrenamiento es LiquidAI/structured-extraction (Apache 2.0), con 5.888 documentos de entrenamiento que cubren 30 tipos de documento en 16 idiomas y entre 6 y 13 campos de nivel superior por tipo. La recompensa es la fracción de campos de nivel superior que coinciden tras normalizar (fechas en yyyy-mm-dd, horas en hh:mm, importes como números); un JSON mal formado puntúa 0. El entrenamiento completo fueron 60 pasos de GRPO en una GPU L40S durante 27 minutos, usando el motor surogate con entrenador e inferencia compartiendo la misma tarjeta gráfica. El autor señala que la mayor parte de la mejora proviene de que el modelo base dejó de devolver el esquema relleno y empezó a devolver el objeto con los datos.

## Capacidades

- Extracción estructurada de documentos: recibe un documento y un esquema JSON y devuelve el objeto JSON rellenado conforme al esquema.
- Cobertura de 30 tipos de documento (correos, recibos, facturas, escaneos de acreditación, avisos escolares, logs de chat) con entre 6 y 13 campos de nivel superior.
- Normalización de valores: fechas en formato yyyy-mm-dd, horas en hh:mm e importes como números.
- Capacidad multilingüe: entrenado sobre 16 idiomas, con ejemplos de funcionamiento en alemán, coreano y japonés.
- Generación de JSON válido: un JSON roto puntúa 0 en la recompensa, por lo que el modelo está optimizado para producir salida parseable.
- Modo de razonamiento desactivado (enable_thinking=False) para minimizar latencia y tokens de salida.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Bandeja de entrada a CRM: el modelo convierte firmas de correo, escaneos de acreditación y correos de contacto en registros de contacto limpios y estructurados, listos para insertar en el CRM sin postprocesado manual.
- Recibos y facturas a filas de base de datos: extrae fechas, totales y monedas y los normaliza al formato que pida el esquema, lo que permite alimentar sistemas de contabilidad o conciliación de gastos.
- Documentos privados sin conexión: al ejecutarse en un portátil, contratos y cartas de pacientes no salen de la máquina, lo que facilita el cumplimiento de requisitos de privacidad y protección de datos.
- Digitalización de avisos escolares o administrativos: extrae horas de inicio, fechas y datos de contacto de avisos en distintos idiomas (por ejemplo, coreano) y los normaliza al esquema definido.
- Conversión de logs de chat en tickets de soporte: clasifica la categoría del problema y la fecha real de inicio del incidente a partir de una conversación, como en el ejemplo del sofá agrietado, donde distingue la fecha del correo de la fecha del problema.
- Procesamiento por lotes en pipelines de extracción: al ser un adaptador pequeño sobre un modelo de 0,8B, puede desplegarse en entornos con recursos limitados para procesar grandes volúmenes de documentos de forma asequible.
- Preprocesado en flujos RAG o ETL: convierte documentos heterogéneos en JSON estructurado antes de indexarlos o cargarlos en un almacén de datos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / paso | Campos correctos (500 documentos reservados) |
|---|---|
| Qwen3.5-0.8B base | 67,6 % |
| Paso 20 | 84,5 % |
| Paso 40 | 86,4 % |
| Paso 60 (spinnex-0.8b) | 87,8 % |

Comprobación externa con `transformers` + `peft` sobre los primeros 48 documentos de test: 77,6 % → 91,6 %; 2 de los 48 empeoraron. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un modelo de 0,8B en bfloat16, el modelo base ocupa aproximadamente 1,6 GB de pesos, más el adaptador LoRA y el contexto.
- GPU recomendadas: el autor entrenó en una NVIDIA L40S; para inferencia es suficiente una GPU consumer moderna.
- Cabe en GPU consumer: sí, por el tamaño del modelo base (0,8B) y el uso de bfloat16 o cuantización.
- Opciones de despliegue: el manual del autor usa `transformers` + `peft`; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (60 pasos de GRPO) tardó 27 minutos en una L40S, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spinnex-0.8b (este) | 0,8B (adaptador LoRA) | ~2.000 tokens en entrenamiento | 87,8 % campos correctos | Apache 2.0 | Hugging Face (adaptador) |
| mantix-0.8b (mismo autor) | 0,8B | no disponible | 85,3 % en peticiones telefónicas a llamadas de función | no disponible | Hugging Face |
| sentrikat-0.8b (mismo autor) | 0,8B | no disponible | 78,1 % en guardia de política de contenido | no disponible | Hugging Face |
| corvex-0.8b (mismo autor) | 0,8B | no disponible | 69,5 % en aritmética de cuenta atrás | no disponible | Hugging Face |

No se dispone de comparación con modelos de extracción estructurada de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La métrica se calcula sobre campos de nivel superior: dentro de listas (asistentes, líneas de pedido) un solo error penaliza el campo completo.
- El modelo se entrenó y evaluó con documentos de hasta ~2.000 tokens; 14 documentos de test que no caben en 2k tokens cuentan como incorrectos antes y después.
- Los resultados provienen de una sola ejecución y una sola semilla; no hay validación independiente.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-0.8B por separado; no es un paquete autónomo.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño y especializado puede fallar en tipos de documento o idiomas no cubiertos por el dataset de entrenamiento.
- Riesgo de alucinación en campos no presentes en el documento: el modelo podría rellenar valores plausibles en lugar de dejarlos vacíos, aunque no se documenta este comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- El modo de razonamiento debe desactivarse (enable_thinking=False) y usarse el prompt de sistema del entorno `doc-extract` para reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/cetusian/bowerbird-0.8b-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno doc-extract: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentación del kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Perfil del autor: https://huggingface.co/cetusian
