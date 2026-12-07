# Agentic-AI-Group-8/accord-agent2

## Resumen

Accord Agent 2 es un modelo de lenguaje de 7.615.616.512 parámetros (7,6 mil millones) derivado de Qwen/Qwen2.5-Coder-7B-Instruct, al que se le ha fusionado un adaptador LoRA entrenado específicamente para una tarea muy concreta: transformar una especificación confirmada de un acuerdo de servicios en un contrato de escrow por hitos escrito en Solidity. Lo desarrolla Agentic-AI-Group-8 en el marco de un proyecto de curso (Columbia IEOR 4011, equipo 8, "Accord"), y su función es sustituir localmente al modelo hospedado que originalmente ocupaba la posición de "Agente 2" en el pipeline del proyecto.

El modelo no es un generador general de Solidity ni un asistente de contratos inteligentes: está entrenado para un prompt y una interfaz concretos, con una especificación de entrada que contiene las partes, los importes por hito y, opcionalmente, un periodo de revisión, y con una salida obligatoria en forma de objeto JSON con la clave `source`. Su relevancia es acotada pero clara: demuestra que un ajuste fino con QLoRA sobre 109 ejemplos sintéticos validados puede llevar a un modelo base de 0 a 25 aciertos sobre 30 en especificaciones sintéticas no vistas, y a una tasa de aprobación del 100 % en los conjuntos de validación del proyecto.

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso (no MoE) con licencia Apache 2.0, pesos en safetensors y bfloat16, y un tamaño de repositorio de 15,2 GB. El modelo se distribuye ya fusionado, de modo que carga como un modelo estándar de `transformers` sin necesidad de `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | El modelo se publica en bfloat16; el adaptador original se evaluo con el modelo base en 4 bits. No se enumeran otros formatos en la informacion disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. Sobre ese modelo base se aplicó un ajuste fino con QLoRA de rango 16 y alpha 32 durante 3 épocas, y posteriormente se fusionó el adaptador en los pesos del modelo base. El resultado es un checkpoint completo que se carga con `AutoModelForCausalLM` de `transformers` sin dependencia de `peft`.

Los datos de entrenamiento son 109 ejemplos sintéticos generados por un modelo profesor; un ejemplo solo se incluye en el conjunto si el contrato generado pasa el validador independiente del proyecto. No se menciona en la información disponible el uso de RLHF, DPO ni una fase de alineación adicional más allá del ajuste supervisado. La innovación técnica principal no está en la arquitectura, sino en el procedimiento de filtrado por validador: el conjunto de entrenamiento está sesgado hacia contratos que ya han sido aceptados por una comprobación automática, lo que explica la alta tasa de aprobación observada en los conjuntos de validación.

## Capacidades

- Generación de contratos de escrow por hitos en Solidity a partir de una especificación confirmada (partes, importes por hito, periodo de revisión opcional) y de la interfaz del contrato.
- Producción de salida estructurada en un único objeto JSON con el formato `{"source": "<Solidity>"}`.
- Generación de código Solidity limitada al dominio del proyecto: no es un modelo general de Solidity.
- Comprensión de especificaciones en inglés (único idioma declarado).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del flujo del propio proyecto (generación y, externamente, reparación con feedback del compilador, de Slither y de tests de cláusulas).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación automática de contratos de escrow por hitos en el pipeline "Accord": el modelo recibe la especificación confirmada del Agente 1 y devuelve el código Solidity listo para pasar por el validador independiente del proyecto; es su caso de uso nativo y el único para el que fue entrenado.
- Sustitución local del modelo hospedado del Agente 2: al estar publicado como checkpoint fusionado, permite ejecutar el pipeline completo en local (incluido Apple Silicon, según el procedimiento `npm run models:get` y `npm run demo:local` del repositorio) sin depender de una API externa.
- Docencia y experimentación sobre ajuste fino con QLoRA: sirve como ejemplo reproducible de cómo un adaptador de rango 16 sobre 109 ejemplos validados transforma el comportamiento de un modelo base de 7B en una tarea estrecha.
- Evaluación de pipelines de validación de contratos: al generar contratos que deben pasar un validador, es útil para probar herramientas de análisis estático (Slither) y de compilación como parte de un flujo de reparación automática.
- Prototipado de flujos de acuerdo a contrato en entornos de investigación: permite generar borradores de contratos de escrow para experimentar con interfaces de compilación y pruebas de cláusulas, siempre sin fondos reales.
- Estudio de transferencia de formato de salida: el contraste documentado entre el modelo base (0 de 30 por no producir el JSON aceptado por el parser) y el ajustado (25 de 30) lo hace útil para analizar hasta qué punto el ajuste fino enseña formato frente a contenido.

## Benchmarks y rendimiento

Los resultados publicados corresponden al adaptador con el modelo base en 4 bits; el modelo fusionado no se midió por separado según la model card. El modelo base se evalúa como resultado de formato: su respuesta no es el objeto JSON que acepta el parser.

| Conjunto de prueba | Modelo base | Ajustado |
|---|---|---|
| 30 especificaciones sintéticas no vistas | 0 de 30 | 25 de 30 |
| 16 acuerdos de servicio reales (split de desarrollo) | 0 de 48 | 48 de 48 |
| 26 casos de escrow "Smart Invoice" de cadenas públicas (split final congelado) | 0 de 78 | 234 de 234 |

En las dos últimas filas, cada caso se ejecuta en tres ajustes (sin reparación, reparación con feedback de compilador y Slither, y reparación con feedback de tests de cláusulas); el modelo ajustado pasó al primer intento en cada ejecución, por lo que las tres configuraciones arrojan la misma tasa de aprobación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 15,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 20-24 GB para contexto moderado.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB para los pesos, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con throughput alto; RTX 4090 (24 GB) para bfloat16 ajustado o 4 bits; RTX 3090/4080 (16-24 GB) para 4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en GPUs de 8 GB o más; en bfloat16 requiere al menos 24 GB.
- Opciones de despliegue: `transformers` (procedimiento documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general herramientas compatibles con safetensors. No se documentan instrucciones específicas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Accord Agent 2 | 7,6 B | No disponible | Escrow en Solidity a partir de especificación confirmada (LoRA fusionado) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | No disponible en esta ficha | Generación de código general | Apache 2.0 | Hugging Face |
| Modelos generales de código de 7B (p. ej., variantes Coder de la misma familia) | ~7 B | No disponible | Generación de código general | Apache 2.0 en la familia Qwen | Hugging Face |

La comparación relevante es contra su propio modelo base: Accord Agent 2 no supera al base en capacidad general de código, sino que lo especializa en una tarea y un formato de salida concretos. Frente a modelos generales de generación de Solidity, no hay datos de benchmarks comparables en la información disponible.

## Limitaciones y advertencias

- Es un resultado de investigación: no deben usarse los contratos generados con fondos reales.
- Un contrato solo se considera correcto si el validador independiente del proyecto lo acepta; hay que ejecutar siempre el validador.
- El modelo está entrenado para un prompt y una interfaz concretos; no es un modelo general de Solidity y no debe interpretarse como habilidad general en el lenguaje.
- La entrada es una especificación confirmada, no el texto del acuerdo; los importes y las partes son argumentos del constructor.
- Los 5 fallos sobre el conjunto sintético corresponden a especificaciones con periodo de revisión, y el paso de reparación no los corrigió (cada borrador de reparación era idéntico al anterior). No debe confiarse en la reparación con este modelo.
- El resultado del modelo base es un resultado de formato (la respuesta no era el JSON aceptado por el parser), no una medida de calidad del código.
- Los conjuntos de prueba son pequeños (30, 48 y 234 evaluaciones), lo que limita la significación estadística de las tasas de aprobación.
- Solo se declara inglés como idioma; no hay soporte multilingüe documentado.
- Riesgo de alucinación en cláusulas o interfaces fuera del dominio de entrenamiento; no se documentan sesgos específicos.
- Licencia Apache 2.0, que permite uso comercial, pero el aviso de "no usar con fondos reales" debe respetarse en cualquier despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agentic-AI-Group-8/accord-agent2
- Adaptador, datos de entrenamiento y procedimiento: https://huggingface.co/nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora
- Código y procedimiento del proyecto: https://github.com/qiaoyan11/Plain-language-to-smart-contracts (carpeta `finetune/`)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
