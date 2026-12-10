# Jibbscript/privacy-filter-plus

## Resumen

privacy-filter-plus es un modelo de clasificación de tokens (token classification) especializado en detección y redacción de información personal identificable (PII), desarrollado por el usuario Jibbscript como un fine-tune de openai/privacy-filter. Mantiene las 8 clases de PII originales del modelo base y añade cuatro nuevas: edad, género, organización vinculada a una persona concreta y condición médica. La cabeza de clasificación crece de 33 a 49 etiquetas en formato BIES, donde los identificadores 33 a 48 corresponden a las nuevas clases en ese orden.

El modelo está pensado para la redacción de datos personales en dispositivo (on-device redaction) dentro de la herramienta redactpiitools, y cuenta con una variante cuantizada a 8 bits en formato MLX para Apple Silicon publicada en Jibbscript/privacy-filter-plus-mlx-8bit. Con 1.399.497.121 parámetros y un tamaño de repositorio de 2,8 GB, es un modelo de escala media que prioriza la precisión en la detección de entidades sensibles sobre la generación de texto.

Su relevancia actual radica en la creciente demanda de herramientas de privacidad que funcionen localmente, sin enviar datos sensibles a servicios en la nube, y en la ampliación de categorías PII que van más allá de las cubiertas por el modelo base de OpenAI. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificación de tokens (fine-tune de openai/privacy-filter) |
| Parámetros totales | 1.399.497.121 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (variante MLX para Apple Silicon); bf16 en el checkpoint principal |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint principal); MLX 8-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de openai/privacy-filter, un encoder transformer con cabeza de clasificación de tokens en esquema BIES. El fine-tune conserva el comportamiento de las 8 clases originales mediante destilación por divergencia KL desde los logits del modelo base congelado en cada token, mientras que las cuatro clases nuevas se entrenan con entropía cruzada sobre etiquetas plateadas (silver labels) generadas por un LLM. El entrenamiento incorpora nulls contrafactuales (documentos positivos con las frases etiquetadas eliminadas), negativos duros, documentos clínicos con contraste de rol y documentos de contraste con marcas públicas.

Se entrenaron dos ramas desde la misma base y se fusionaron por promedio de pesos: una ejecución de experto congelado (atención y cabeza) sobre todos los datos, y un fine-tune completo sobre documentos de contraste de rol y marcas públicas. Las fusiones ponderadas (30/70) y una fusión a tres bandas no superaron la fusión uniforme de dos ramas. Los documentos cuyas etiquetas del LLM no se pudieron parsear o alinear se descartaron (12,8% del total) en lugar de entrenarse como limpios. Los offsets de decisión por clase se eligieron únicamente sobre datos de validación (golden dev, 600 documentos limpios generados y 1.507 documentos reales de Nemotron-PII y Gretel) y se incorporaron al sesgo de la cabeza.

## Capacidades

- Detección y clasificación de PII en texto en inglés con esquema BIES de 49 etiquetas.
- Ocho clases PII heredadas del modelo base de OpenAI (no detalladas en la información disponible).
- Cuatro clases nuevas: edad, género, organización vinculada a una persona concreta (empleador, escuela, aseguradora, clínica, banco, casero) y condición médica (trastorno, lesión, alergia, embarazo, grupo sanguíneo, medicación o procedimiento, incluida historia familiar).
- Distinción entre organizaciones vinculadas a personas y marcas públicas: las marcas que aparecen como tiendas, proveedores, fuentes de noticias u organismos normativos no se etiquetan.
- Redacción on-device: el modelo está diseñado para ejecutarse localmente en la herramienta redactpiitools.
- Variante MLX 8-bit para Apple Silicon que reproduce el checkpoint bf16 en el 92,6% de los spans (solapamiento) sobre 60 documentos de desarrollo.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Redacción de historiales clínicos: el modelo detecta condiciones médicas, medicaciones y procedimientos junto con la identidad del paciente, lo que permite anonimizar documentos clínicos antes de compartirlos con investigadores o sistemas externos. La clase medical_condition está entrenada específicamente para este dominio.
- Cumplimiento de HIPAA en pipelines de datos: con una cobertura del 91,7% en las 18 categorías de HIPAA según la evaluación golden, puede integrarse como paso de preprocesado en flujos que manipulan registros sanitarios.
- Anonimización de currículums y candidaturas: las clases de edad, género y organización (empleador anterior, centro educativo) permiten eliminar sesgos demográficos de los CV antes de la revisión por reclutadores.
- Protección de datos en atención al cliente: integrado en un sistema de tickets, redacta nombres, edades, condiciones médicas y empleadores de los clientes antes de almacenar o analizar las conversaciones.
- Saneamiento de conjuntos de datos para entrenamiento: elimina PII de corpus textuales antes de usarlos para entrenar otros modelos, reduciendo el riesgo de memorización de datos personales.
- Despliegue local en dispositivos Apple: la variante MLX 8-bit permite ejecutar la redacción en portátiles y equipos de sobremesa con chip Apple Silicon sin conexión a internet, útil en entornos con requisitos estrictos de confidencialidad.
- Filtrado de documentos legales o financieros: la detección de organizaciones vinculadas a personas (banco, aseguradora, casero) facilita la redacción en contratos y expedientes antes de su publicación o compartición.

## Benchmarks y rendimiento

Evaluación golden v1.0.0, split de test (2.414 documentos), checkpoint MLX 8-bit, umbral 0,5:

| Build | Core recall | Fully masked | HIPAA-18 | Precision | F2 | Decoy hits | Clean docs flagged | Docs fully clean |
|---|---|---|---|---|---|---|---|---|
| openai/privacy-filter MLX 8-bit (upstream) | 90,6 | 88,1 | 89,6 | 90,0 | 90,4 | 27,7 | 47,2 | 49,4 |
| privacy-filter-plus MLX 8-bit | 92,5 (92,0-93,0) | 90,5 | 91,7 | 90,8 | 92,2 | 27,0 | 42,2 | 53,2 |

Clases nuevas en el test golden: age 73,4; gender 42,0; organization 37,2; medical_condition 31,9 (el modelo base no predice ninguna de estas clases). Decoy hits de organizaciones públicas: 5,1.

Conjunto de documentos reales de validación (1.507 documentos, etiquetas plateadas de LLM, bf16), clases nuevas: recall 68,3, precision 48,7, F1 56,8. Por clase (recall / precision): age 86,0 / 48,4; gender 80,4 / 83,7; organization (vinculada a persona) 35,8 / 54,0; medical_condition 52,5 / 29,8. El 14,3% de los 1.268 documentos sin span de clase nueva recibe una detección falsa de clase nueva.

pii-zero, los 5.082 documentos (bf16): cualquier look-alike marcado en el 79,6% de los documentos (upstream 76,6), tasa de entidades 42,3 (upstream 40,9). Las clases nuevas se activan en el 18,3% de los documentos, principalmente organization y medical_condition.

Otros puntos de operación (mismos pesos, distintos offsets, datos de validación):

| Offsets (age, gender, org, med) | Golden dev new recall | Held-out recall / F1 | pii-zero docs flagged (1.500 docs) |
|---|---|---|---|
| -4, -4, -4, -4 | 48 / 60 / 21 / 4 | 52,3 / 58,3 | 77,3 |
| -3, -3, -3, -3 | 67 / 67 / 29 / 20 | 62,6 / 57,9 | 78,9 |
| -2, -3, -3, -2 (enviado) | 70 / 67 / 29 / 35 | 68,3 / 56,9 | 79,5 |
| -2, -3, -2, -2 | 70 / 67 / 32 / 35 | 71,9 / 57,2 | 81,3 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,8 GB para los pesos, más memoria para activaciones y overhead del runtime; un presupuesto de 4-6 GB es razonable para inferencia por lotes pequeños.
- La variante MLX 8-bit reduce el peso a aproximadamente 1,4 GB, adecuada para memoria unificada de Apple Silicon.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En Apple Silicon, la variante MLX funciona en chips M1 en adelante.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16 y en equipos Apple Silicon con la variante MLX 8-bit.
- Opciones de despliegue: transformers con PyTorch para el checkpoint safetensors; MLX para la variante 8-bit en Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Clases PII | Rendimiento |
|---|---|---|---|---|---|---|
| privacy-filter-plus | 1.399.497.121 | no disponible | en | Apache-2.0 | 12 (8 base + 4 nuevas) | Core recall 92,5; F2 92,2 (golden test) |
| openai/privacy-filter | no disponible | no disponible | en | Apache-2.0 | 8 | Core recall 90,6; F2 90,4 (golden test) |
| Alternativas de clasificación PII de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base openai/privacy-filter, del que hereda arquitectura y licencia. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas, lo que limita su uso en entornos multilingües.
- Etiquetas plateadas de LLM: las clases nuevas se entrenaron con etiquetas generadas por un LLM, lo que introduce ruido; el campo de organización vinculada o no vinculada a una persona es el más ruidoso.
- La clase organization sigue activándose en algunas marcas públicas cercanas a una persona; los offsets priorizan reducir falsos positivos a costa de recall.
- Recall bajo en clases nuevas sobre documentos reales: medical_condition 52,5 y organization 35,8, con precision de 29,8 y 54,0 respectivamente. No es adecuado como único mecanismo de cumplimiento normativo.
- El 14,3% de los documentos sin clase nueva recibe una detección falsa de clase nueva, lo que puede provocar redacciones innecesarias.
- Riesgo de alucinación no aplicable en el sentido generativo (es un modelo de clasificación), pero sí de falsos positivos y falsos negativos en la detección.
- La variante MLX 8-bit pierde algunos spans de clase nueva cercanos al umbral: coincide con el checkpoint bf16 en el 92,6% de los spans sobre 60 documentos de desarrollo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; se recomienda validación sobre el dominio concreto antes de producción.
- Créditos de datos: el entrenamiento incluye NVIDIA Nemotron-PII (CC-BY-4.0) y conjuntos sintéticos de PII de Gretel (Apache-2.0), cuyas condiciones pueden afectar a la redistribución de derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibbscript/privacy-filter-plus
- Variante MLX 8-bit: https://huggingface.co/Jibbscript/privacy-filter-plus-mlx-8bit
- Modelo base: https://huggingface.co/openai/privacy-filter
- Repositorio de la herramienta redactpiitools: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
