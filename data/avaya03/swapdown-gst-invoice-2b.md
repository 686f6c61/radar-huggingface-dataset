# Avaya03/swapdown-gst-invoice-2b

## Resumen
Swapdown GST invoice 2B es un modelo de extraccion de informacion derivado de Qwen/Qwen3.5-2B mediante un ajuste fino con LoRA (rango 16) llevado a cabo por el proyecto Swapdown, un kit open source cuya finalidad es sustituir el uso de un modelo grande por un modelo pequeno especializado en una unica tarea. En concreto, convierte el texto de una factura de GST india en JSON con 11 campos, y lo hace con un prompt fijo y sin modo de razonamiento.

El modelo es relevante para desarrolladores que necesiten extraer datos estructurados de facturas indias con bajo coste de inferencia y despliegue en un contenedor de 2.1 GB, con pesos en formato GGUF Q8_0 y adaptador LoRA incluido. Su rendimiento reportado en facturas sinteticas (99.3% de acierto completo en 11 campos) supera al de su modelo profesor Qwen3.5-9B (93.3%) y al del Qwen3.5-2B base (60.0%) en el mismo conjunto de prueba, si bien todas las facturas de entrenamiento y prueba son sinteticas.

La licencia es Apache-2.0 y el idioma declarado es unicamente ingles, aunque la tarea se centra en facturas de GST indias. No existen resultados publicados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA rango 16 |
| Parametros totales | 2B (heredados del modelo base); recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0; adaptador LoRA en carpeta `lora/` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
Se trata de un modelo denso de 2B parametros construido sobre Qwen/Qwen3.5-2B y adaptado via LoRA de rango 16. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 2e-4 sobre 1,673 ejemplos, usando Unsloth sobre una sola GPU NVIDIA L40S en un proceso completo que duro aproximadamente 25 minutos, incluyendo etiquetado y pruebas. Todas las respuestas de entrenamiento fueron generadas por Qwen3.5-9B (licencia Apache-2.0) y unicamente se conservaron las que superaron reglas de validacion; no se empleo salida de Gemini ni de otros modelos cerrados.

Las etiquetas de la model card indican un proceso de destilacion (distillation) desde el profesor Qwen3.5-9B hacia el estudiante Qwen3.5-2B. El modelo se entrenó con un prompt exacto que se distribuye en el archivo `system_prompt.txt`, y requiere que el modo de razonamiento (etiquetas think) permanezca desactivado, con `reasoning_effort: none` y `temperature: 0`. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades
- Extraccion de informacion estructurada: transforma texto de facturas de GST indias en JSON con 11 campos.
- Generacion de texto y seguimiento de un prompt fijo con instrucciones exactas (system prompt + mensaje de usuario "Extract the fields from this invoice:" + texto de la factura).
- Operacion sin modo de razonamiento (thinking desactivado).
- Compatibilidad con la API de Ollama compatible con OpenAI.
- Capacidad conversacional (tag `conversational`, pipeline `text-generation`).
- Sin soporte de vision, audio ni lectura de PDFs, escaneos o fotos (solo texto).
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Casos de uso
- Digitalizacion de facturas de GST en backend: el modelo recibe el texto extraido por OCR y devuelve un JSON con los 11 campos, permitiendo poblar un ERP sin procesar manualmente cada factura.
- Validacion previa a contabilidad: tras la extraccion, aplicar reglas de negocio (caracter de control del GSTIN, aritmetica de impuestos, coincidencia con los valores impresos) y reenviar solo las facturas fallidas a un modelo mayor, exactamente como hace Swapdown.
- Automatizacion de cuentas por pagar: integracion en un pipeline que procese lotes de facturas sinteticas o digitalmente generadas de proveedores con los 12 formatos conocidos.
- Desarrollo de prototipos de extraccion: al ser un modelo de 2B con peso Q8_0, permite iterar rapidamente en local con Ollama manteniendo `temperature: 0` para resultados deterministas.
- Clasificacion y cumplimiento fiscal preliminar: comprobar que una factura india contiene GSTIN, tipo impositivo y valores de impuesto coherentes antes de aceptarla en el flujo.
- Evaluacion comparativa de destilacion: usar el modelo como referencia en experimentos academicos sobre distilacion de tareas estrechas (profesor 9B -> estudiante 2B) con datos sinteticos.
- Entrenamiento y despliegue de agentes de bajo coste en entornos con GPU L40S o inferiores, ya que el coste de entrenamiento reportado es de unos 25 minutos en una unica GPU.

## Benchmarks y rendimiento
Los unicos resultados disponibles provienen de la model card: 150 facturas sinteticas en tres formatos ausentes en el entrenamiento, con "fully right" indicando que los 11 campos coinciden con la clave de respuestas.

| Modelo | Fully right | Fully right en el primer examen |
|---|---:|---:|
| Este modelo (v3) | 99.3% | 98.7% |
| Gemini 3.1 Flash-Lite | 99.3% | 99.3% |
| Qwen3.5-9B (profesor) | 93.3% | 81.3% |
| Qwen3.5-2B (antes de entrenar) | 60.0% | 46.0% |

Advertencias explicitas del autor: esta es la tercera version; la segunda fallo sus pruebas y tras revisar los errores se cambiaron los formatos de entrenamiento y una regla de comprobacion, por lo que el resultado no es completamente ciego. Un mismo generador produjo las facturas de entrenamiento y prueba, con listas comunes de productos, nombres y estilos numericos. Ademas, uno de los tres formatos del primer examen se anadio posteriormente al entrenamiento (no asi las facturas de prueba).

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo base es de 2B y los pesos Q8_0 ocupan parte de los 2.1 GB del repositorio. Como referencia general, una cuantizacion Q8_0 de un modelo de 2B suele caber en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia se espera compatibilidad con GPUs de consumo como RTX 3060/4060 en adelante, aunque no se reportan mediciones especificas.
- Cabe en GPU de consumo: si (el autor no publica requisitos exactos).
- Opciones de despliegue: Ollama (con `Modelfile`, `ollama create swapdown-student-v3 -f Modelfile`) y API compatible con OpenAI con `reasoning_effort: none` y `temperature: 0`.
- Latencia y throughput: no disponibles.
- El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (task in voices) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swapdown GST invoice 2B (este) | 2B (Qwen3.5-2B + LoRA) | No disponible | 99.3% fully right | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (profesor) | 9B | No disponible | 93.3% fully right | Apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | No disponible | 60.0% fully right | Apache-2.0 | Hugging Face |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 99.3% fully right | Propietaria | API |

La ventaja del modelo es que consigue el mismo porcentaje de acierto que Gemini 3.1 Flash-Lite en el conjunto de prueba sintetico, con un modelo local de 2B y sin depender de una API cerrada. La comparativa solo cubre la tarea especifica de extraccion de facturas GST; no hay comparativas en benchmarks generales.

## Limitaciones y advertencias
- Solo texto: no puede leer PDFs, escaneos ni fotos.
- Dominio restringido a facturas de GST indias; conoce 12 formatos de entrenamiento y fallara mas en formatos alejados.
- Errores conocidos en facturas con descuento por volumen: en 66 de 80 facturas sinteticas de este tipo eligio la columna de precio equivocada. Se recomienda comprobar que cantidad x precio unitario = valor imponible.
- Evaluacion sobre datos sinteticos generados por un unico generador; no se ha probado con facturas reales.
- Resultado no completamente ciego (tercera version con cambios tras revisar fallos).
- Riesgo de alucinacion: el autor recomienda expresamente aplicar reglas de validacion en cada respuesta (caracter de control del GSTIN, aritmetica de impuestos, coincidencia con los valores impresos) y escalar a un modelo mayor las que fallen.
- Requiere un prompt exacto (`system_prompt.txt`) y thinking desactivado (`reasoning_effort: none`, `temperature: 0`); desviarse de esta configuracion degrada el resultado.
- Idioma declarado unicamente ingles; no se documenta soporte multilingue.
- No es asesoramiento contable ni fiscal.
- Licencia Apache-2.0 permisiva para uso comercial, siempre que se mantengan las condiciones de la licencia.

## Enlaces
- Hugging Face: https://huggingface.co/Avaya03/swapdown-gst-invoice-2b
- Repositorio del proyecto Swapdown: https://github.com/Avaya02/swapdown
- Ollama: https://ollama.com
