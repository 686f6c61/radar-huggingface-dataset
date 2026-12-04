# 41vi4p/karma-laya

## Resumen

Karma Laya es un clasificador de decisión rápido, denominado "System 1", que forma parte del asistente on-device Karma. No es un modelo generativo: su función es realizar un único pase hacia delante para decidir qué necesita un mensaje entrante entre siete rutas posibles (remember, recall, act, chat, decline, unsupported, unclear), identificar qué herramienta del teléfono se refiere y detectar si contiene un detalle privado. Lo desarrolla el usuario 41vi4p y deriva del modelo base convaiinnovations/laya-multilingual, que a su vez se construye sobre jhu-clsp/mmBERT-base.

El modelo está pensado para ejecutarse en dispositivos móviles: se distribuye como un paquete ONNX con pesos en fp16 y un vocabulario podado a 77.600 tokens, lo que reduce el tamaño del repositorio a 1,2 GB. Está afinado sobre aproximadamente 20.000 mensajes sintéticos en inglés e hinglish generados mediante plantillas, incluyendo casos difíciles de aspecto similar.

Su relevancia radica en su papel como capa de enrutamiento determinista dentro de un asistente: al no generar texto, evita los riesgos de alucinación en la fase de decisión y permite que el sistema decida con una sola inferencia qué acción tomar antes de invocar cualquier herramienta o modelo generativo. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de mmBERT-base vía laya-multilingual) |
| Parámetros totales | no disponible (repo de 1,2 GB con pesos fp16 y vocabulario podado a 77,6k tokens) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (pesos ONNX); no se documentan otras |
| Idiomas soportados | inglés (en), hinglish (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (laya.onnx + laya.onnx.data), checkpoint con config y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual, un modelo basado en jhu-clsp/mmBERT-base (licencia MIT), y se afina con la herramienta `laya-train` sobre unos 20.000 mensajes sintéticos en inglés e hinglish generados por plantillas, con inclusión deliberada de casos "look-alike" difíciles. Los cambios respecto al modelo base incluyen el propio fine-tuning, la exportación a ONNX, la poda del vocabulario y la conversión de pesos a fp16.

La tarea es de clasificación multi-cabeza: una única pasada hacia delante produce la ruta de decisión, la herramienta del teléfono implicada y la marca de sensibilidad del contenido. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO. La versión 6 corresponde a la media de dos ejecuciones de entrenamiento e incorpora reconocimiento de medicamentos, pruebas o médicos nombrados en notificaciones de farmacia, laboratorio o clínica, que la versión 5 fallaba en su mayoría.

## Capacidades

- Clasificación de intención en siete rutas: remember, recall, act, chat, decline, unsupported y unclear.
- Identificación de la herramienta del teléfono a la que se refiere el mensaje.
- Detección de detalles privados (sensitivity) en el texto entrante.
- Reconocimiento de entidades sanitarias y financieras en notificaciones (medicamentos, pruebas, médicos, dinero, identificadores, códigos).
- Procesamiento de inglés e hinglish.
- Inferencia on-device en un único pase hacia delante, sin generación de texto.
- Integración con el sistema Karma mediante `policy.json` y una puerta de acción determinista.

## Casos de uso

- Enrutamiento de mensajes en asistentes móviles: el modelo decide en una sola inferencia si un mensaje debe recordarse, recuperarse, ejecutar una acción o simplemente conversar, lo que permite al asistente elegir el siguiente paso sin coste de generación.
- Detección de acciones sobre herramientas del teléfono: al identificar la herramienta implicada, el sistema puede invocar la función adecuada (recordatorios, alarmas, etc.) con bajo consumo de recursos.
- Filtrado de privacidad: la marca de sensibilidad permite que Karma solicite confirmación o aplique políticas especiales antes de almacenar o procesar detalles privados.
- Procesamiento de notificaciones sanitarias y financieras: reconoce medicamentos, pruebas, médicos y datos monetarios en notificaciones de farmacia, laboratorio o clínica, útil para asistentes de salud o finanzas personales.
- Asistentes en dispositivos con recursos limitados: al distribuirse en ONNX fp16 con vocabulario podado, puede ejecutarse localmente sin conexión ni GPU dedicada.
- Moderación y declinación de peticiones: la ruta decline y la clase unsupported permiten rechazar o marcar solicitudes fuera de alcance antes de que lleguen a un modelo generativo.
- Preprocesamiento en pipelines híbridos: como "System 1" rápido, filtra y clasifica la entrada antes de invocar un "System 2" generativo, reduciendo latencia y coste.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test escritos a mano (route / tool / sensitivity):

| Conjunto | Route | Tool | Sensitivity |
|---|---|---|---|
| Set 1 | 97,1 | 98,9 | 98,3 |
| Set 2 | 90,1 | 95,5 | 98,2 |
| Set 3 | 96,2 | 93,6 | 100 |
| Set 4 (parcialmente in-distribution) | 98,1 | 100 | 100 |
| Set 5 (solo sensibilidad) | no aplica | no aplica | 100 |

La versión 5 obtenía 65,6 en el set 5; la versión 6 lo eleva a 100 al reconocer medicamentos, pruebas y médicos en notificaciones.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el paquete ONNX en fp16 con vocabulario podado está diseñado para ejecución on-device, por lo que cabe en memoria de móviles y GPUs de consumo.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU/NPU de dispositivos móviles mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque no se documentan cifras.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el diseño de un único pase hacia delante sugiere baja latencia, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Karma Laya | Clasificador encoder (mmBERT) | en, hi | Apache-2.0 | ONNX fp16 | Enrutamiento y sensibilidad on-device |
| convaiinnovations/laya-multilingual | Modelo base multilingüe | no disponible | Apache-2.0 | no disponible | Base del que deriva Karma Laya |
| jhu-clsp/mmBERT-base | Encoder multilingüe | multilingüe | MIT | safetensors | Base de laya-multilingual |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto sintético generado por plantillas, lo que puede reducir la generalización a lenguaje real espontáneo.
- Rendimiento más débil en peticiones vagas o no soportadas y en la distinción remember-versus-act en hinglish.
- Las peticiones negadas no son seguras por sí solas: Karma siempre pregunta antes de olvidar o corregir, y la puerta de acción y el relleno determinista de slots actúan como red de seguridad.
- La confianza del modelo no separa bien sus errores, por lo que no debe usarse como único criterio de decisión.
- No genera texto: cualquier capacidad conversacional debe delegarse a otro modelo.
- Solo soporta inglés e hinglish; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias del modelo base (Apache-2.0) y de mmBERT (MIT).
- Riesgo de alucinación bajo en la clasificación, pero las clases erróneas pueden propagar decisiones incorrectas en el pipeline del asistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/41vi4p/karma-laya
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
