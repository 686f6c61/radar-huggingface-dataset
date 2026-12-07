# cetusian/qwen3.5-0.8b-doc-extract-grpo

## Resumen

spinnex-0.8b es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección "action-fleet". Su tarea concreta es la extracción estructurada de documentos: recibe un documento (correo, recibo, escaneo de acreditación) junto con un JSON schema y devuelve el objeto JSON relleno con los campos extraídos y normalizados. El modelo cubre 30 tipos de documento, 16 idiomas y entre 6 y 13 campos de primer nivel por tipo.

La relevancia del modelo está en su tamaño: con 0,8 mil millones de parámetros y un adaptador LoRA de rango 16, está pensado para ejecutarse en local, incluso en un portátil, lo que permite procesar documentos sensibles (contratos, historiales, comunicaciones internas) sin enviarlos a la nube. El entrenamiento fue notablemente económico: 60 pasos de GRPO en una sola GPU L40S durante 27 minutos.

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida denominada DA-24, con 24 capas en un ritmo 3:1 (18 capas Gated DeltaNet de memoria recurrente rápida y 6 capas de atención completa) y una anchura de 1024. El adaptador mejora la precisión en campos correctos del 67,6 % al 87,8 % sobre el split de test completo de 500 documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16) sobre Qwen3.5-0.8B, transformer híbrido DA-24 (18 capas Gated DeltaNet + 6 capas de atención completa, 24 capas, anchura 1024) |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Documentos de hasta ~2.000 tokens (rango de entrenamiento); ventana del modelo base no disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-0.8B) |
| Idiomas soportados | Inglés y multilingüe (16 idiomas en la tarea de extracción) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer híbrido de 24 capas que combina 18 capas Gated DeltaNet (mecanismo de memoria recurrente lineal, orientado a eficiencia en secuencias largas) con 6 capas de atención completa distribuidas en un patrón 3:1. La anchura del modelo es de 1024. Sobre esta base se entrena un LoRA de rango 16 mediante GRPO, un algoritmo de aprendizaje por refuerzo que optimiza directamente una recompensa definida por el usuario en lugar de ajustar por máxima verosimilitud.

El entrenamiento usó el dataset LiquidAI/structured-extraction (licencia Apache 2.0), con 5.888 documentos de entrenamiento. La receta concreta: 60 pasos de GRPO, 16 documentos por paso con 8 rollouts cada uno, respuestas de hasta 512 tokens, modo thinking desactivado y una sola GPU L40S durante 27 minutos. La función de recompensa es la proporción de campos de primer nivel que coinciden tras normalizar (fechas en formato yyyy-mm-dd, horas en hh:mm, importes como números); un JSON malformado puntúa 0. El motor de entrenamiento fue surogate (Apache 2.0), en modo `grpo-colocate` con entrenador e inferencia compartiendo la misma tarjeta gráfica.

## Capacidades

- Extracción estructurada de documentos a JSON conforme a un schema proporcionado por el usuario.
- Cobertura de 30 tipos de documento (correos de contacto, recibos, facturas, acreditaciones de eventos, avisos escolares, tickets de soporte, etc.).
- Normalización de campos: fechas a yyyy-mm-dd, horas a hh:mm, importes como valores numéricos.
- Soporte multilingüe en la tarea: 16 idiomas, con ejemplos documentados en alemán, coreano y japonés.
- Generación de texto general (pipeline text-generation), heredada del modelo base.
- Modo thinking desactivable (`enable_thinking=False`), que es la configuración recomendada para esta tarea.
- Ejecución en local y en dispositivos de gama baja (on-device), sin dependencia de API externa.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Bandeja de entrada a CRM: procesar correos de contacto, firmas y escaneos de acreditaciones para generar registros de contacto limpios y normalizados, con los campos que defina el schema del CRM.
- Recibos y facturas a filas de base de datos: extraer fechas, totales y divisas de documentos contables, normalizados según el schema, para su ingesta automatizada en sistemas de contabilidad o ERP.
- Documentos privados en local: procesar contratos, cartas de pacientes o documentación legal en un portátil, garantizando que los datos no salgan de la máquina, algo crítico en sectores regulados.
- Digitalización de acreditaciones de eventos: convertir escaneos de badges (con nombres, cargos y organizaciones en varios idiomas) en registros estructurados para gestión de asistentes.
- Clasificación y enriquecimiento de tickets de soporte: transformar conversaciones o correos de incidencia en tickets JSON con categoría, fecha de inicio del problema y campos descriptivos, como muestra el ejemplo del sofá agrietado.
- Procesamiento de avisos y comunicaciones escolares o administrativas: extraer horarios, fechas y datos de contacto de notificaciones multilingües para su integración en calendarios o sistemas de gestión.
- Pipeline de extracción por lotes en entornos con GPU modesta: al caber en una sola tarjeta (entrenado en L40S) y ser un adaptador ligero, permite desplegar extracción masiva de documentos sin infraestructura de gran escala.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / paso | Campos correctos (500 documentos held-out) |
|---|---|
| Qwen3.5-0.8B base | 67,6 % |
| Paso 20 | 84,5 % |
| Paso 40 | 86,4 % |
| Paso 60 (spinnex-0.8b) | 87,8 % |

Comprobación externa con `transformers` + `peft` sobre los primeros 48 documentos de test: 77,6 % → 91,6 % (2 de los 48 empeoraron). Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 0,8B en bfloat16, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090, RTX 4090, etc.) es suficiente; el entrenamiento se realizó en una NVIDIA L40S.
- Cabe en GPU consumer: sí, y el autor indica que se ejecuta en un portátil.
- Opciones de despliegue: `transformers` + `peft` (receta oficial de la model card); el modelo base Qwen3.5-0.8B puede servirse con vLLM, llama.cpp u Ollama, aunque la información no detalla la integración del adaptador en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| spinnex-0.8b (cetusian) | 0,8B + LoRA r16 | ~2.000 tokens (documentos) | Extracción de documentos a JSON | Apache 2.0 | 87,8 % campos correctos en 500 documentos |
| mantix-0.8b (cetusian) | 0,8B | No disponible | Peticiones telefónicas a llamadas de función | Apache 2.0 | 74,2 % → 85,3 %; misma familia y base |
| sentrikat-0.8b (cetusian) | 0,8B | No disponible | Guardián de política de contenido | Apache 2.0 | 54,4 % → 78,1 %; misma familia y base |
| octorig-2b (cetusian) | 2B | No disponible | Agente sobre servidor MCP | Apache 2.0 | 48,4 % → 81,5 %; mayor tamaño |

No se dispone de datos de benchmarks de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- La métrica se calcula sobre campos de primer nivel: dentro de listas (asistentes, líneas de detalle), un solo error invalida el campo completo.
- El modelo está entrenado para documentos de hasta ~2.000 tokens; 14 documentos del test no caben en ese presupuesto y cuentan como incorrectos tanto antes como después del entrenamiento.
- Resultados basados en una sola ejecución y una sola semilla; no hay validación estadística de la varianza.
- El salto principal de rendimiento proviene de que el modelo base devolvía el propio schema rellenado en lugar de los datos; parte de la mejora es de formato, no solo de extracción.
- Riesgo de alucinación en campos no presentes en el documento, especialmente con documentos atípicos o fuera de los 30 tipos cubiertos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El adaptador requiere cargar el modelo base Qwen3.5-0.8B por separado; no es un modelo autónomo.
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-doc-extract-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno de extracción: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentación del kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Perfil del autor: https://huggingface.co/cetusian
