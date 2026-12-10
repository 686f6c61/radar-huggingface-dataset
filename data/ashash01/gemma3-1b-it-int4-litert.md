# Ashash01/gemma3-1b-it-int4-litert

## Resumen

`gemma3-1b-it-int4-litert` es una redistribución del modelo Gemma 3 1B IT de Google en formato LiteRT (`.task`), cuantizado a int4. No se trata de un modelo nuevo ni de un ajuste fino: el autor, Ashash01, aloja sin modificaciones el archivo original publicado por `litert-community/Gemma3-1B-IT`, con el objetivo de evitar el mecanismo de gating de descargas de Hugging Face y permitir que la librería `flutter_gemma` pueda descargarlo directamente.

El modelo subyacente es Gemma 3 1B Instruction Tuned, un transformer decoder-only de aproximadamente 1.000 millones de parámetros desarrollado por Google DeepMind, diseñado para ejecución en dispositivo (on-device) en móviles y equipos de gama baja. La versión int4 reduce el peso del archivo a unos 554 MB, lo que lo hace viable en dispositivos Android e iOS con memoria limitada.

Su relevancia es práctica: sirve como artefacto listo para integrar en aplicaciones Flutter mediante `flutter_gemma` y LiteRT-LM, sin necesidad de solicitar acceso al repositorio original. La ficha del autor indica que se usa en la función de retrospectiva con IA on-device de la aplicación `haruhoego_lite` (하루회고 Lite). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card técnica propia más allá de la procedencia y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), segun el modelo base |
| Parametros totales | Aproximadamente 1.000 millones (Gemma 3 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (unico formato publicado en este repositorio) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT `.task` (`gemma3-1b-it-int4.task`, aproximadamente 554 MB) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna ni el proceso de entrenamiento. Por procedencia, el modelo es Gemma 3 1B Instruction Tuned de Google, un transformer decoder-only ajustado con instrucciones (IT). El autor no aporta detalles sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO), por lo que esos datos deben consultarse en la documentación oficial de Gemma 3.

La innovación relevante de este repositorio no es arquitectónica, sino de empaquetado: la conversión a LiteRT en formato `.task` con cuantización int4 permite la inferencia en dispositivo mediante LiteRT-LM y su integración con `flutter_gemma`. El autor declara explícitamente que el archivo es idéntico al del repositorio original y que no ha sido modificado.

## Capacidades

- Generación de texto conversacional en modo instrucciones (variante IT del modelo base).
- Ejecución on-device: pensado para inferencia local en móviles y dispositivos con recursos limitados.
- Integración con Flutter mediante `flutter_gemma` y con el runtime LiteRT-LM.
- Capacidades multilingües: no detalladas en la informacion proporcionada; deben consultarse en la documentación de Gemma 3.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Retrospectiva con IA en aplicaciones móviles: el caso declarado por el autor es la función de retrospectiva on-device de `haruhoego_lite`, donde el modelo genera resúmenes o reflexiones a partir de las entradas del usuario sin enviar datos a un servidor.
- Asistentes conversacionales offline en apps Flutter: al distribuirse como `.task` sin gating, se puede descargar e integrar directamente con `flutter_gemma` para chat local en el dispositivo.
- Procesamiento de texto privado en el dispositivo: notas, diarios o registros personales que no deben salir del terminal; el tamaño int4 (aproximadamente 554 MB) permite almacenarlo localmente.
- Prototipado rápido de funciones de IA generativa en móvil: útil para equipos que quieren validar una experiencia de texto generativo sin depender de APIs en la nube ni de aprovisionar GPU.
- Clasificación y resumen de textos cortos en local: tareas de extracción o síntesis de entradas breves donde un modelo de 1B es suficiente y la latencia de red es un problema.
- Aplicaciones con conectividad intermitente: escenarios de campo, viaje o entornos sin red donde la inferencia debe seguir funcionando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa aproximadamente 554 MB en int4; se necesita memoria adicional para el runtime y el contexto, por lo que conviene disponer de al menos 1,5-2 GB de RAM libre en el dispositivo (estimación orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no aplica en el sentido de GPU de servidor; el formato LiteRT está orientado a aceleradores móviles (CPU, GPU integrada y NPU de Android/iOS).
- Cabe en dispositivos de consumo: sí, es su propósito; está pensado para teléfonos y tablets, no para A100/H100.
- Opciones de despliegue: LiteRT-LM y `flutter_gemma` (integración Flutter). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.task`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ashash01/gemma3-1b-it-int4-litert` (esta ficha) | Aproximadamente 1B | No disponible | LiteRT `.task`, int4 | Gemma Terms of Use | Publico, sin gating |
| `litert-community/Gemma3-1B-IT` (original) | Aproximadamente 1B | No disponible | LiteRT | Gemma Terms of Use | Repositorio con gating |
| Gemma 3 1B IT (formato estandar de Google) | Aproximadamente 1B | No disponible | Safetensors y otros | Gemma Terms of Use | Publico |

La comparación se limita al mismo modelo en distintos empaquetados, ya que la informacion proporcionada no incluye datos de rendimiento ni alternativas de otros desarrolladores. No disponible para comparaciones con modelos de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia sin modificar del archivo de `litert-community/Gemma3-1B-IT`; cualquier limitación del modelo base aplica íntegramente.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento.
- Ausencia de model card técnica: no se documentan contexto, idiomas, benchmarks ni proceso de entrenamiento; la información debe obtenerse del repositorio original.
- Riesgo de alucinación: inherente a un modelo de 1B; no se han publicado evaluaciones específicas en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; deben asumirse los del modelo base Gemma 3.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy; la redistribución exige incluir copia de los términos y el aviso correspondiente.
- Formato específico: el `.task` int4 está atado al runtime LiteRT-LM y a `flutter_gemma`; no es directamente utilizable en stacks de servidor convencionales.
- Idiomas: no confirmados para esta variante; verificar en la documentación oficial de Gemma 3 antes de desplegar en producción multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ashash01/gemma3-1b-it-int4-litert
- Modelo base en Hugging Face: https://huggingface.co/litert-community/Gemma3-1B-IT
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
