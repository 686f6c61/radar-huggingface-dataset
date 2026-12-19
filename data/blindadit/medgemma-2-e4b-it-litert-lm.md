# blindadit/medgemma-2-e4b-it-litert-lm

## Resumen

MedGemma 2 E4B (LiteRT-LM) es un espejo no oficial del modelo médico multimodal `google/medgemma-2-e4b-it`, empaquetado en formato LiteRT-LM (`.litertlm`) para ejecución en dispositivos. Lo publica el usuario `blindadit` con el único objetivo de permitir que la aplicación Keystone descargue el fichero sin requerir un token de Hugging Face. El contenido del fichero es idéntico al original de `litert-community/medgemma-2-e4b-it-litert-lm`: mismo tamaño (4.692.606.976 bytes) y mismo SHA-256.

El modelo subyacente, MedGemma 2 E4B, es un modelo de Google orientado a aplicaciones sanitarias, con capacidades multimodales (texto e imagen médica) y una variante de la familia Gemma 2 con aproximadamente 4.000 millones de parámetros efectivos. Su relevancia radica en que permite ejecutar inferencia médica local en hardware modesto mediante LiteRT-LM, un runtime de Google diseñado para despliegue en dispositivo (móvil, edge), lo que encaja con casos de uso sanitarios donde la privacidad y la ausencia de conectividad son requisitos críticos.

Este repositorio no es un modelo nuevo ni un fine-tuning: es una copia de conveniencia. No está afiliado ni respaldado por Google, y su uso está sujeto a los términos de Health AI Developer Foundations, incluida su política de usos prohibidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 2; no se detalla en la información proporcionada) |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere ~4B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto es un `.litertlm` ya empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`license: other`) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

Datos adicionales del repositorio: tamaño total 4,7 GB; fichero principal de 4.692.606.976 bytes; modelo base `google/medgemma-2-e4b-it`; librería `litert-lm`; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, más allá de que el modelo base pertenece a la familia MedGemma 2 de Google y que la variante "it" indica un ajuste para instrucciones. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

Lo único verificable es el formato de distribución: LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivo. Este empaquetado está pensado para ejecución local en Android, iOS, Linux, macOS y Windows, con el objetivo de reducir la dependencia de infraestructura en la nube. El repositorio no incluye información sobre el proceso de conversión ni sobre posibles cuantizaciones aplicadas durante el empaquetado.

## Capacidades

- Generación de texto y razonamiento en el dominio médico, según la orientación del modelo base MedGemma 2.
- Capacidades multimodales (texto e imagen médica) heredadas del modelo base, aunque no se detallan en la información disponible.
- Ajuste para instrucciones ("it"), lo que permite uso conversacional y seguimiento de directrices.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Ejecución en dispositivo mediante LiteRT-LM, sin necesidad de GPU de servidor.

## Casos de uso

- Asistente clínico en dispositivo para profesionales sanitarios: el modelo puede ejecutarse localmente en un móvil o tableta mediante LiteRT-LM, permitiendo consultas médicas sin enviar datos de pacientes a la nube, lo que facilita el cumplimiento de requisitos de privacidad.
- Triaje inicial en entornos con conectividad limitada: en zonas rurales o ambulancias, el modelo puede ofrecer orientación preliminar basada en síntomas descritos en texto, sin depender de red.
- Apoyo a la interpretación de imágenes médicas en punto de atención: si se confirman las capacidades multimodales del modelo base, podría asistir en la revisión preliminar de radiografías o fotografías clínicas en consultas o dispositivos portátiles.
- Formación médica interactiva: el modelo puede actuar como tutor conversacional para estudiantes de medicina, respondiendo dudas sobre casos clínicos con un despliegue local que evita costes de API.
- Integración en aplicaciones de salud móvil (como Keystone): el empaquetado LiteRT-LM está diseñado para ser descargado y ejecutado directamente por apps, sin token de autenticación ni backend propio.
- Prototipado de asistentes sanitarios en investigación: investigadores pueden desplegar el modelo en dispositivos de bajo coste para estudiar interacciones paciente-sistema sin infraestructura de servidores.
- Documentación clínica asistida: generación de resúmenes o borradores de notas clínicas a partir de texto introducido por el profesional, ejecutándose íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero ocupa 4,7 GB, por lo que se requiere al menos ese espacio de almacenamiento y una cantidad de memoria comparable (más margen para el runtime) para cargarlo. No se especifica el consumo exacto de memoria en ejecución.
- GPU recomendadas: no disponible. LiteRT-LM está orientado a ejecución en dispositivo (CPU, GPU móvil, NPU), no a GPUs de centro de datos.
- ¿Cabe en GPU consumer? No aplica en el sentido habitual: el formato `.litertlm` está pensado para móviles y equipos de escritorio con LiteRT-LM, no para servidores con CUDA. No se documenta compatibilidad con llama.cpp, vLLM u Ollama.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google para este formato). No se mencionan otras opciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma 2 E4B (LiteRT-LM) | no disponible (~4B efectivos por nomenclatura) | no disponible | Health AI Developer Foundations | LiteRT-LM | Este repositorio; espejo de `litert-community/medgemma-2-e4b-it-litert-lm` |
| `google/medgemma-2-e4b-it` | no disponible | no disponible | Health AI Developer Foundations | safetensors (presumible) | Modelo base original de Google |
| `litert-community/medgemma-2-e4b-it-litert-lm` | no disponible | no disponible | Health AI Developer Foundations | LiteRT-LM | Fuente original del fichero; mismo SHA-256 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por Google. La única garantía de integridad es la coincidencia de tamaño y SHA-256 con el original, que el autor declara pero no verifica de forma independiente en la model card.
- Licencia restrictiva: Health AI Developer Foundations Terms of Use incluye una política de usos prohibidos. Es obligatorio revisar los términos antes de cualquier uso, especialmente en aplicaciones clínicas reales.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información médica incorrecta. No debe usarse como sustituto del juicio clínico ni para diagnóstico autónomo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible.
- Uso comercial: sujeto a los términos de Health AI Developer Foundations; no se garantiza disponibilidad comercial sin revisión legal.
- Repositorio con 0 descargas y 0 likes: sin evidencia de comunidad ni de validación por terceros.
- El pipeline no está definido en Hugging Face, lo que puede indicar que el formato LiteRT-LM no es directamente consumible por las herramientas estándar de la plataforma.
- Fecha de creación y actualización: 19 de diciembre de 2026 (según los metadatos del repositorio).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blindadit/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Fuente original del fichero LiteRT-LM: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Términos de licencia (Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
