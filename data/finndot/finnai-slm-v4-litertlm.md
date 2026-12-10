# finndot/finnai-slm-v4-litertlm

## Resumen

FinnAI SLM v4 LiteRT-LM es un paquete listo para ejecutar del modelo de lenguaje pequeño finndot/finnai-slm-v4, empaquetado en formato LiteRT-LM con cuantización INT4 para su despliegue en dispositivos Android. Lo desarrolla finndot y está especializado en el análisis de SMS bancarios indios y en responder preguntas breves sobre finanzas directamente en el dispositivo, sin conexión a servidores externos.

El modelo deriva de la familia Qwen3, concretamente de una variante de 1.7 mil millones de parámetros según el nombre del fichero de pesos (qwen3_1.7b_finndot_nothink_q4_ekv1280.litertlm). Está afinado a partir de finndot/finnai-slm-v4, cuyos pesos completos en bf16 se publican por separado. La variante aquí descrita desactiva el modo de razonamiento (thinking off) y fija una caché KV de 1280, priorizando la latencia y el consumo de memoria en móvil frente a la profundidad de razonamiento.

Su relevancia radica en el nicho: procesamiento de notificaciones y SMS de la banca india en el propio teléfono, con implicaciones de privacidad al no enviar datos financieros a la nube, y con soporte de inglés y hindi. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 1.7B (según nombre del fichero de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (caché KV configurada a 1280) |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); pesos completos bf16 en el repo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su origen en Qwen3, un transformer decoder-only. El paquete LiteRT-LM es una conversión cuantizada a INT4 del modelo finndot/finnai-slm-v4, con la caché KV limitada a 1280 posiciones y el modo de razonamiento desactivado (variante nothink). El fichero pesa 973.979.088 bytes (aproximadamente 974 MB).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El nombre del modelo y sus etiquetas indican un ajuste fino orientado a finanzas, análisis de SMS y banca india, pero no se ofrecen detalles del proceso. La innovación principal es el empaquetado para ejecución on-device en Android mediante LiteRT-LM con cuantización INT4.

## Capacidades

- Generación de texto orientada a dominios financieros breves.
- Análisis y extracción de información de SMS bancarios indios.
- Respuesta a preguntas cortas sobre finanzas.
- Ejecución on-device en Android sin conexión a la nube.
- Soporte bilingüe inglés (en) e hindi (hi).
- Modo de razonamiento desactivado en este paquete (nothink).
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de SMS bancarios en el móvil: el modelo extrae importes, remitentes y conceptos de notificaciones de transacciones bancarias indias directamente en el dispositivo, evitando enviar datos financieros a servidores externos.
- Asistente financiero personal offline: responde preguntas breves sobre gastos o movimientos a partir de información local, con latencia baja al ejecutarse en el propio teléfono.
- Filtrado y clasificación de notificaciones: identifica y categoriza mensajes bancarios entrantes para mostrarlos de forma estructurada en una aplicación Android.
- Aplicaciones de finanzas personales con privacidad reforzada: integrado en apps que procesan datos sensibles y requieren que el cómputo permanezca en el dispositivo.
- Prototipado de asistentes bilingües en hindi e inglés: útil para desarrolladores que construyen experiencias para el mercado indio con soporte de ambos idiomas.
- Integración en el proyecto FinnDot: el modelo se emplea en la aplicación FinnDot (repositorio público) como motor de análisis financiero on-device.
- Demostraciones y pruebas de LiteRT-LM: sirve como ejemplo de despliegue de un SLM cuantizado en Android para evaluar la viabilidad de modelos pequeños en producción móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el paquete está pensado para ejecución en CPU/NPU de dispositivos Android. El fichero ocupa aproximadamente 974 MB en INT4.
- GPU recomendadas: no disponible; el objetivo es hardware móvil Android, no GPU de servidor.
- Cabe en dispositivos consumer: sí, está diseñado para teléfonos Android; requiere al menos alrededor de 1 GB de almacenamiento para los pesos y memoria adicional para la caché KV (1280 posiciones).
- Opciones de despliegue: LiteRT-LM (runtime de Google para Android); los pesos bf16 del modelo base pueden desplegarse con frameworks estándar, aunque no se detalla en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FinnAI SLM v4 LiteRT-LM | 1.7B | no disponible (KV 1280) | Apache 2.0 | .litertlm INT4 | Especializado en SMS bancarios indios, on-device |
| Qwen3 1.7B | 1.7B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base generalista del que deriva |
| FinnAI SLM v3 LiteRT-LM | no disponible | no disponible | Apache 2.0 | .litertlm | Versión anterior de la misma familia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un nicho muy concreto (SMS bancarios indios y finanzas breves); su rendimiento en tareas generales será limitado frente a modelos de propósito general.
- El modo de razonamiento está desactivado en este paquete, lo que reduce la calidad en tareas que requieren cadenas de razonamiento largas.
- La caché KV limitada a 1280 posiciones restringe el contexto efectivo, lo que puede afectar a conversaciones o documentos largos.
- Solo soporta inglés e hindi; no se garantiza un comportamiento adecuado en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en datos financieros; no debe usarse como única fuente para decisiones económicas.
- Sesgos conocidos: no disponible en la información; al derivar de Qwen3 puede heredar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de ajuste fino.
- El paquete está orientado a Android y LiteRT-LM; su uso fuera de ese ecosistema requiere recurrir a los pesos bf16 del repo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finndot/finnai-slm-v4-litertlm
- Modelo base (pesos bf16): https://huggingface.co/finndot/finnai-slm-v4
- Versión v3: https://huggingface.co/finndot/finnai-slm-v3
- Versión v3 LiteRT-LM: https://huggingface.co/finndot/finnai-slm-v3-litertlm
- Versión v2: https://huggingface.co/finndot/finnai-slm-v2
- Repositorio FinnDot: https://github.com/AnomaProAI/Finndot
