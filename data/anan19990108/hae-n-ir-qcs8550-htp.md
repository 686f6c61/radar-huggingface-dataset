# anan19990108/hae-n-ir-qcs8550-htp

## Resumen

HAE Nano IR es un detector de objetos ultraligero especializado en la detección de personas en imágenes térmicas (LWIR) de 640 × 512 píxeles en escala de grises. Lo publica el usuario anan19990108 en Hugging Face y deriva del checkpoint `hae-n-ir-ext-kdf_lwir.onnx` de alexshynkarenk0, distribuido bajo licencia MIT. No es un modelo de lenguaje: es un modelo de visión por computador orientado a despliegue en el borde (edge AI), concretamente en el acelerador HTP v73 del SoC Qualcomm QCS8550.

Su relevancia radica en el empaquetado multi-formato y la cuantización agresiva: el modelo completo ocupa entre 0,08 MB (TFLite INT8) y 0,36 MB (contexto QNN), lo que permite ejecutarlo íntegramente en hardware embebido Android o Linux aarch64. La model card reporta latencias de inferencia (invoke) de 0,439 ms en p50 con INT8 frente a 0,671 ms en FP32 sobre el HTP del QCS8550, con una pérdida de precisión moderada (AP 0,2260 frente a 0,2345).

El modelo está pensado para casos de vigilancia, robótica o domótica que requieran detección de personas en condiciones de baja visibilidad, sin depender de la nube. El preprocesado de imagen y la decodificación de cajas se ejecutan en el host, no en el acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; probablemente CNN tipo anchor-free con heatmap, no confirmado) |
| Parametros totales | no disponible (pesos entre 0,08 MB y 0,36 MB según formato) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 640 × 512 × 1 canal) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 QDQ (ONNX INT8, TFLite INT8, QNN nativo INT8) |
| Idiomas soportados | en (solo etiquetas/clase "persona"; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context binary (.bin) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de backbone, mecanismo de detección). La model card indica únicamente que se trata de un detector de objetos con decodificación de heatmap ("matched heatmap decoding", "matched plateau decoding"), lo que sugiere una salida densa por píxel o por celda que se post-procesa en el host. La entrada es una imagen térmica en escala de grises de 640 × 512 y la salida son cajas, puntuaciones y un único ID de clase (persona).

No se especifican datos de entrenamiento (número de imágenes, composición del dataset, si hubo aumento de datos o fine-tuning). El checkpoint base es `hae-n-ir-ext-kdf_lwir.onnx` de alexshynkarenk0, revisión `fe90c50eebb6f3afd3d1277d151edff489b84eb5`, con verificación SHA-256 documentada en `evaluation/results.json`. La innovación técnica principal de esta ficha no está en el modelo en sí, sino en el pipeline de cuantización y empaquetado para el HTP v73 del QCS8550 mediante QAIRT 2.47 (Qualcomm AI Runtime), con variantes para Android y Linux aarch64.

## Capacidades

- Detección de personas en imágenes térmicas LWIR de 640 × 512 en escala de grises.
- Salida de cajas delimitadoras, puntuaciones de confianza e IDs de clase (una sola clase: persona).
- Ejecución en el acelerador HTP v73 del Qualcomm QCS8550 (Android y Linux aarch64).
- Variantes FP32 (ONNX Runtime CPU), FP16 (TFLite CPU) e INT8 W8A8 (ONNX QNN EP, TFLite con delegado QNN, QNN context nativo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la imagen térmica.

## Casos de uso

- Vigilancia perimetral nocturna: el modelo detecta personas en imágenes térmicas donde la visión RGB falla por falta de luz; su tamaño (0,08–0,36 MB) permite integrarlo en cámaras IP con SoC QCS8550 sin coste apreciable de memoria.
- Domótica y detección de presencia: ejecutado en un hub Android o Linux aarch64, permite activar luces o climatización solo cuando hay una persona real, reduciendo falsos positivos frente a sensores PIR.
- Robótica móvil y AGV: la latencia de 0,44 ms p50 en INT8 sobre HTP permite procesar decenas de fotogramas por segundo en un robot con cámara térmica, útil para evitación de colisiones con personas.
- Aforo y conteo en interiores: combinado con un tracker en el host, el modelo sirve para estimar ocupación en pasillos o salas con iluminación variable.
- Búsqueda y rescate: despliegue en drones o dispositivos portátiles con QCS8550 para localizar personas en entornos con humo o poca visibilidad.
- Wearables y dispositivos de seguridad personal: al caber en menos de 1 MB, se integra en cámaras corporales o cascos con procesador Qualcomm para alertar de presencia humana cercana.
- Investigación en edge AI: sirve como referencia reproducible de cuantización W8A8 y despliegue QNN para comparar pipelines (ONNX Runtime, TFLite, QNN nativo) sobre el mismo modelo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un subconjunto de 100 imágenes de HIT-UAV con decodificación de heatmap emparejada:

| Variante | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Float baseline | 0,2345 | 0,4937 | 0,2093 | 0,671 | 0,679 |
| Full INT8 | 0,2260 | 0,4799 | 0,1930 | 0,439 | 0,446 |

Medición sobre Linux HTP TFLite `Invoke`, 10 warmups, 100 fotogramas de HIT-UAV. La model card indica que los resultados archivados cubren también las rutas Android INT8 ONNX y nativa. No se han publicado resultados comparativos con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM/ memoria: el modelo ocupa entre 0,08 MB (TFLite INT8) y 0,36 MB (contexto QNN), por lo que cabe holgadamente en cualquier dispositivo con unos pocos MB libres.
- Hardware objetivo: Qualcomm QCS8550 con HTP v73 y QAIRT 2.47 (Android o Linux aarch64). Las variantes ONNX FP32 y TFLite FP16 pueden ejecutarse en CPU convencional.
- GPU de escritorio: no se requieren; el modelo está pensado para CPU o NPU embebida. Cualquier RTX o A100 lo ejecutaría sin problema, pero no es su caso de uso.
- Cabe en GPU consumer y en SoC de gama baja; no necesita aceleración dedicada para las variantes FP32/FP16.
- Opciones de despliegue: ONNX Runtime (CPU o QNN Execution Provider), TFLite con delegado QNN, QNN nativo (context binary). No aplica vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia: 0,439 ms p50 / 0,446 ms p95 en INT8 sobre HTP; 0,671 ms p50 en FP32. El throughput no se reporta explícitamente, pero a ~0,44 ms por inferencia el límite práctico supera los 2000 FPS en el acelerador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Por categoría (detección de personas en térmicas para edge), podrían considerarse detectores genéricos como YOLOv8n o MobileNet-SSD, pero no se han aportado métricas que permitan una comparación rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Entrenado exclusivamente para imágenes térmicas LWIR en escala de grises de 640 × 512; no funciona con imágenes RGB ni con otras resoluciones sin reescalado.
- Una sola clase (persona); no detecta otros objetos.
- AP global bajo (0,2260 INT8, 0,2345 FP32) sobre el subconjunto evaluado; adecuado para aplicaciones de presencia, no para localización precisa.
- La cuantización INT8 degrada AP en ~0,0085 puntos y AP75 en ~0,016 puntos respecto a FP32; verificar tolerancia en producción.
- El preprocesado y la decodificación de cajas se ejecutan en el host, por lo que la latencia total del sistema es mayor que el invoke reportado.
- Dependencia fuerte de QAIRT 2.47 y del HTP v73; otras versiones de runtime o de SoC pueden requerir recompilación del contexto QNN.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright y las licencias de terceros (`THIRD_PARTY_LICENSES.txt`).
- Riesgo de sesgo por el dataset de entrenamiento no documentado (posibles sesgos de pose, distancia, temperatura ambiental o tipo de cámara térmica).
- No apto para identificación biométrica ni para decisiones automatizadas de alto impacto sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/hae-n-ir-qcs8550-htp
- Modelo base: https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf
- Checkpoint base (ONNX): https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf/blob/fe90c50eebb6f3afd3d1277d151edff489b84eb5/hae-n-ir-ext-kdf_lwir.onnx
- Resultados completos: https://huggingface.co/anan19990108/hae-n-ir-qcs8550-htp/blob/main/evaluation/results.json
- README detallado (versión previa): https://huggingface.co/anan19990108/hae-n-ir-htp/blob/8d952550af3365d5f6ca80a4765fafc63b5a7e2a/README.md
