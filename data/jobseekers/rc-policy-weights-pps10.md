# JobSeekers/rc-policy-weights-pps10

## Resumen

`rc-policy-weights-pps10` es un checkpoint de pesos publicado por el usuario JobSeekers bajo el identificador interno "perception-fixture-v1". No es un modelo de lenguaje: es una red de percepción para robótica que estima la pose 2-D de una pieza (fixture) a partir de una imagen de muñeca de cámara, detectando 10 puntos clave en su cara superior. Se enmarca en el pipeline `policy/perception/learned_fixture.py` de un sistema de control robótico denominado rc_engine.

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision y un cabezal FPN con decodificación DSNT (soft-argmax) para localizar los keypoints: tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque. La entrada es una imagen de 480x270 píxeles y la salida se retroproyecta sobre el plano superior de 115 mm para ajustar una pose rígida 2-D (traslación XY y guiñada).

Es relevante como ejemplo de modelo de percepción compacto y especializado, con validación cuantitativa explícita sobre semillas retenidas: 930 de 930 detecciones encontradas, error mediano de 0,188 mm en XY y 0,022 grados en guiñada, sin casos de confianza errónea. El repositorio es pequeño (0,2 GB) y la licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone) + FPN con cabezal de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; el dato parece incompleto o referido a un tensor concreto, no al total real de la red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es un detector de keypoints de una sola etapa: un ResNet-18 preentrenado en ImageNet actúa como extractor de características, sobre el que se monta una FPN (Feature Pyramid Network) que alimenta un cabezal de mapas de calor con decodificación DSNT. DSNT sustituye el argmax discreto por una soft-argmax diferenciable, lo que permite entrenar el modelo de extremo a extremo con supervisión sobre coordenadas continuas y obtener estimaciones subpíxel. El modelo procesa una imagen de muñeca de 480x270 y produce 10 keypoints, que el código de integración retroproyecta sobre el plano superior de 115 mm y ajusta a una pose rígida 2-D.

Los datos de entrenamiento fueron generados por el motor de render rc_engine (pack de concursante a4979fcf) con `record_gt` de la versión B35, cubriendo 31 tareas públicas más `tasks_extra`, cuatro habitaciones y perfiles de evaluación público y ampliado, incluyendo el escenario `real_cell`. El checkpoint corresponde a la época 28. El backbone se inicializó desde los pesos ImageNet de ResNet-18 de torchvision (BSD-3-Clause). No se especifican en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica a un modelo de percepción).

## Capacidades

- Detección de 10 keypoints sobre la cara superior del fixture: tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque.
- Estimación de pose rígida 2-D (traslación XY en milímetros y guiñada en grados) mediante retroproyección sobre el plano de 115 mm.
- Funcionamiento sobre imágenes de muñeca de cámara de 480x270 píxeles.
- Integración con el pipeline de control robótico a través de `LearnedFixtureEstimator("/weights")`, con los archivos bajo `perception/fixture/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un módulo de percepción visual, no un modelo generativo.
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades especiales más allá de la detección de keypoints descrita.

## Casos de uso

- Localización de piezas en cadena de montaje: el modelo estima la pose 2-D del fixture en la imagen de muñeca para que el brazo robótico calcule el punto de agarre; su error mediano de 0,188 mm en XY es adecuado para operaciones de precisión submilimétrica.
- Alineación de herramientas en celdas de mecanizado: la detección de los tres centros de taladro y los tres bolsillos hexagonales permite corregir la guiñada (0,022 grados de mediana) antes de insertar una herramienta.
- Verificación de presencia y orientación de piezas: la tasa de detección del 100 % sobre 930 muestras retenidas y la ausencia de casos de confianza errónea lo hacen apto como comprobación previa a la manipulación.
- Calibración y ajuste de efector final: la pose rígida 2-D estimada sirve para corregir desviaciones entre la cámara de muñeca y la pinza en cada ciclo.
- Reconstrucción de escena en simulación: al estar entrenado con renders de rc_engine, puede reutilizarse para validar el propio simulador comparando la pose estimada con la verdad de referencia.
- Prototipado rápido de percepción en robótica de bajo coste: con un repo de 0,2 GB y un backbone ResNet-18, cabe en GPUs de consumo y permite iterar en local sin infraestructura pesada.
- Integración en pipelines de control en tiempo real: la entrada de 480x270 y la arquitectura ligera permiten inferencia por ciclo de control en GPUs modestas, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

Los únicos datos de validación publicados en la model card son los siguientes, medidos sobre semillas de entrenamiento retenidas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Detecciones encontradas | 930 (tasa 1,0) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error de guiñada mediano | 0,0217 grados |
| Error de guiñada p95 | 0,1582 grados |
| Error de guiñada maximo | 0,2082 grados |
| Casos de confianza errónea | 0 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y un backbone ResNet-18, la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, aunque esta cifra es una estimación y no un dato publicado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 4090 o A100 están sobredimensionadas para este modelo, que cabe holgadamente en GPUs de consumo como GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, se carga con PyTorch/TorchVision a través de `LearnedFixtureEstimator("/weights")`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de keypoints para fixtures robóticos ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo detecta los 10 keypoints del fixture concreto para el que fue entrenado; no generaliza a otras piezas ni a otras cámaras sin reentrenamiento.
- Entrenado exclusivamente con renders sintéticos de rc_engine; el salto al dominio real (iluminación, oclusiones, ruido de sensor) no está cuantificado en la model card, aunque se menciona que el escenario `real_cell` está incluido en los datos.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente de otro dominio, lo que puede sobreestimar el rendimiento en producción.
- El dato de "parámetros totales: 49" procede de los metadatos de safetensors y probablemente no refleja el total real de la red; debe tratarse con cautela.
- No se documentan sesgos conocidos ni riesgo de alucinación en el sentido habitual, pero sí existe riesgo de detecciones erróneas con alta confianza fuera de la distribución de entrenamiento (la métrica `confidently_wrong` es 0 solo en el conjunto de validación).
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar el trabajo de projectsim (SimReady Hardware) y los pesos ImageNet de torchvision (BSD-3-Clause) según la sección de atribución.
- No se especifican requisitos de versión de PyTorch, dependencias del pipeline rc_engine ni compatibilidad con otras versiones del motor, lo que puede complicar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pps10
- Dataset de atribución (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de ResNet-18 (torchvision, BSD-3-Clause): no se proporciona URL directa en la información disponible.
