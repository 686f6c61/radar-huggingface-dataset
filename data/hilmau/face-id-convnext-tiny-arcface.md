# hilmau/face-id-convnext-tiny-arcface

## Resumen

Face-id-convnext-tiny-arcface es un modelo de verificacion facial (face verification) desarrollado por el usuario hilmau como trabajo practico final del proyecto face-id. Se trata de un backbone ConvNeXt-Tiny adaptado mediante la funcion de perdida ArcFace para producir embeddings faciales de 512 dimensiones, pensados para compararse mediante similitud coseno tras normalizacion L2. El modelo se entrena sobre el dataset CASIA-WebFace y se evalua sobre LFW.

El modelo resuelve la tarea de verificar si dos imagenes de caras pertenecen a la misma identidad, un problema clasico de biometria y vision por computador. Su interes radica en que combina una arquitectura moderna de CNN (ConvNeXt) con una perdida de margen angular (ArcFace) en un paquete pequeno (0.1 GB) y ligero, apto para experimentacion academica.

Se trata de un artefacto de investigacion con escasa documentacion publica: no se declara licencia, no hay pipeline definido en Hugging Face y no constan resultados numericos de benchmarks en la informacion disponible. Su uso previsto por el autor es demostracion academica e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN) con cabeza de embedding ArcFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension del embedding | 512 |
| Entrada | caras RGB alineadas a 5 puntos, recorte 112 x 112, normalizadas a [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace (SaffalPoosh/casia_web_face) |
| Dataset de evaluacion | LFW |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt-Tiny como extractor de caracteristicas, sobre el que se aplica una cabeza de clasificacion con perdida ArcFace para aprender representaciones discriminativas por identidad. La salida es un vector de 512 dimensiones por cara. El entrenamiento se realizo sobre CASIA-WebFace con semilla 0, y el checkpoint se selecciono por el menor EER (Equal Error Rate) en la particion de validacion por identidad de CASIA. El margen de ArcFace se incrementa de forma progresiva durante las primeras epocas (estrategia de warm-up del margen).

El preprocesado es estandar en reconocimiento facial: deteccion y alineacion a cinco puntos, recorte a 112 x 112 y normalizacion de pixeles a [−1, 1]. La verificacion de pares se realiza normalizando L2 ambos embeddings y calculando la similitud coseno. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de refinamiento adicionales. Los pesos corresponden al artefacto de W&B `watch-wizards/face-recognition/convnext_t-arcface-mwarm-afin-s0:v0`, con SHA-256 `d4be8f681b513d2d98516228c63dce91298491ae807bd7495e3325c7b637b732`.

## Capacidades

- Extraccion de embeddings faciales de 512 dimensiones a partir de caras alineadas de 112 x 112.
- Verificacion de identidad por pares mediante similitud coseno sobre embeddings normalizados L2.
- Reconocimiento facial (face recognition) en tareas de comparacion 1:1.
- Seleccion de checkpoint por EER en validacion, orientada a umbrales de decision calibrados.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (modelo puramente visual).
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Verificacion de acceso en aplicaciones de control biometrico: dado un par de imagenes alineadas, el modelo calcula similitud coseno y permite aceptar o rechazar la identidad con un umbral calibrado por EER.
- Autenticacion en dispositivos o aplicaciones moviles: el tamano reducido del modelo (0.1 GB) y el recorte de 112 x 112 permiten inferencia en dispositivos con recursos limitados.
- Deduplicacion de rostros en bases de datos de imagenes: agrupando embeddings por similitud coseno se pueden detectar identidades duplicadas en catalogos o archivos fotograficos.
- Prototipado academico y docencia: sirve como base reproducible (semilla 0, artefacto W&B con SHA-256) para experimentos de perdidas metricas como ArcFace.
- Etiquetado asistido en anotacion de datasets: el modelo puede proponer candidatos de misma identidad para revision humana en flujos de curacion de datos.
- Sistemas de verificacion en kioscos o terminales de atencion: con preprocesado de alineacion a cinco puntos, se integra en pipelines de captura y comparacion en tiempo real.
- Investigacion en biometria: comparacion de estrategias de margen (warm-up de ArcFace) y evaluacion en LFW como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que LFW se uso como conjunto de prueba en las evaluaciones reportadas y que la seleccion del checkpoint se baso en el menor EER en la particion de validacion de CASIA, pero no se incluyen cifras concretas (accuracy, EER, TAR@FAR) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pero al tratarse de ConvNeXt-Tiny (repo de 0.1 GB) es esperable que quepa en GPUs consumer con pocos GB de VRAM; la cifra exacta no consta en la informacion.
- GPU recomendadas: no disponible. Por tamano, una RTX 3060/4060 o superior deberia ser suficiente para inferencia por lotes, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del artefacto, pero no se especifica en la informacion disponible.
- Opciones de despliegue: al ser un modelo PyTorch (`best.pt`) cargado con `faceid.train.models.load_backbone`, el despliegue se realiza mediante PyTorch nativo y el repositorio del proyecto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de verificacion facial (por ejemplo, ArcFace con ResNet, FaceNet, CosFace) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial; el autor indica que los pesos se comparten para demostracion academica e investigacion, lo que desaconseja su uso en produccion sin aclaracion legal.
- Sesgos desconocidos: no se documenta la demografia de CASIA-WebFace ni evaluaciones de equidad por genero, edad o etnia; el rendimiento puede degradarse en grupos subrepresentados.
- Riesgo de falsos positivos/negativos: al no publicarse curvas ROC ni umbrales de operacion, la calibracion en produccion requeriria validacion propia.
- Dependencia del preprocesado: requiere alineacion a cinco puntos y recorte exacto de 112 x 112 con normalizacion [−1, 1]; desviaciones en la captura degradan los embeddings.
- Evaluacion limitada: solo se reporta LFW como conjunto de prueba, un benchmark saturado y poco representativo de condiciones reales (pose, iluminacion, oclusion).
- Documentacion escasa: sin pipeline en Hugging Face, sin ficha de modelo estandar y con 0 descargas y 0 likes, lo que limita la trazabilidad y el soporte comunitario.
- Uso etico y legal: la verificacion facial esta sujeta a regulacion de proteccion de datos (RGPD) y a requisitos de consentimiento; su uso biometrico en produccion exige evaluacion de impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-convnext-tiny-arcface
- Codigo y preprocesado (repositorio del proyecto): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/convnext_t-arcface-mwarm-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
