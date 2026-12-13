# dawahealth/best_gatekeeper_v2

## Resumen

Gatekeeper es un clasificador binario de imágenes desarrollado por Dawa Health que determina si una imagen de entrada es una imagen de colposcopia válida antes de pasarla a su sistema de triaje CerviTriage AI. Se trata de un ResNet50 afinado (con las capas layer3 y layer4 descongeladas) que actúa como puerta de control de calidad, rechazando imágenes que no son de colposcopia para evitar predicciones espurias del modelo principal. El modelo se distribuye en formato ONNX y está pensado para desplegarse en el contexto de la aplicación de borde (edge) CerviTriage de Dawa Health.

A diferencia de los modelos generativos, Gatekeeper es un modelo discriminativo de clasificación de imágenes con dos clases: `cervix` (imagen de colposcopia válida) y `not_cervix` (imagen inválida, que debe rechazarse y solicitar una nueva captura). Su relevancia radica en que resuelve un problema concreto de fiabilidad en pipelines médicos de cribado: garantizar que solo imágenes aptas lleguen al modelo de triaje, reduciendo falsos positivos y errores derivados de entradas no válidas.

El modelo tiene un tamaño de repositorio de 0,2 GB, se distribuye bajo licencia AGPL-3.0 y está etiquetado para el idioma inglés. No se dispone de información sobre el número de parámetros totales más allá de su base ResNet50, ni sobre el volumen o composición del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet50 (layer3 + layer4 descongeladas) |
| Parámetros totales | no disponible (base ResNet50, ~25,6 M en la versión estándar) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | ONNX (`gatekeeper.onnx`, `gatekeeper_direct.onnx`) |

## Arquitectura y entrenamiento

Gatekeeper se basa en una red convolucional ResNet50 preentrenada en ImageNet y afinada para clasificación binaria. Del backbone original se descongelan las capas layer3 y layer4, lo que permite adaptar representaciones de alto nivel al dominio de la colposcopia manteniendo congeladas las capas iniciales. La entrada es una imagen RGB de 224 × 224 píxeles, normalizada con la media y desviación estándar de ImageNet, y la salida es un vector de probabilidades softmax de dos clases.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición del dataset, el uso de técnicas de aumento de datos, ni sobre si se aplicaron procesos de ajuste fino adicionales como RLHF o DPO (no aplicables a este tipo de modelo). La model card indica que el modelo se distribuye en formato ONNX y es compatible con Arduino Uno Q, lo que sugiere una orientación a despliegue en dispositivos de borde con recursos limitados. Se incluye una suite de tests automatizados con pytest y pytest-cov que cubre carga del modelo, forma de entrada (1×3×224×224), salida binaria, casos límite (imágenes en blanco, negro y gris), postprocesado softmax, puntuación de confianza y determinismo en CPU, con 20/20 tests superados y 100 % de cobertura según la model card (noviembre de 2026).

## Capacidades

- Clasificación binaria de imágenes: distingue entre imágenes de colposcopia válidas (`cervix`) e inválidas (`not_cervix`).
- Control de calidad previo a inferencia: actúa como puerta de validación antes de pasar la imagen al modelo de triaje CerviTriage AI.
- Salida con puntuación de confianza: proporciona probabilidades softmax que permiten umbralizar la decisión.
- Preprocesado integrado documentado: redimensionado a 224×224 y normalización ImageNet.
- Inferencia en CPU determinista: los tests validan reproducibilidad en CPU.
- Compatibilidad con ONNX Runtime y despliegue en dispositivos de borde (mencionado Arduino Uno Q).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking; es un clasificador de imagen especializado.

## Casos de uso

- Control de calidad en pipelines de cribado de cáncer de cérvix: el modelo se coloca antes de CerviTriage AI para rechazar imágenes que no son de colposcopia y evitar predicciones sobre entradas no válidas.
- Aplicaciones de captura guiada en dispositivos de borde: al integrarse en la app CerviTriage, puede indicar al usuario que recapture la imagen cuando la entrada no es válida, mejorando la calidad del dato en campo.
- Despliegue en hardware de recursos limitados: su formato ONNX y su tamaño contenido permiten ejecutarlo en dispositivos de borde o en CPU sin GPU dedicada.
- Filtrado previo en datasets de investigación: útil para descartar imágenes no pertinentes al construir o curar conjuntos de datos de colposcopia.
- Integración en sistemas de telemedicina: como paso de validación automática antes de enviar imágenes a un especialista o a un modelo de triaje remoto.
- Pruebas de regresión en CI/CD de pipelines médicos: la suite de tests incluida (20 tests, 100 % de cobertura) permite verificar que el modelo sigue comportándose de forma determinista tras cambios en el pipeline.
- Módulo de validación en prototipos de investigación con Arduino Uno Q: la model card indica compatibilidad con esta plataforma, lo que facilita prototipos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet50 en ONNX, la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (p. ej. RTX 3060 o superior); no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (documentado en la model card); compatible con Arduino Uno Q según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; los tests validan inferencia en CPU determinista, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un clasificador binario especializado en validación de imágenes de colposcopia, una tarea de nicho para la que no se identifican alternativas públicas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gatekeeper (dawahealth/best_gatekeeper_v2) | no disponible (base ResNet50) | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: solo distingue entre imágenes de colposcopia válidas e inválidas; no realiza diagnóstico ni triaje por sí mismo.
- Sesgos conocidos: no se documentan en la model card; al estar entrenado presumiblemente con datos de un contexto concreto, podría generalizar peor en poblaciones o equipos de captura distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o falsos negativos en la clasificación (aceptar una imagen no válida o rechazar una válida).
- Limitaciones de idioma: la model card etiqueta el modelo para inglés; no se documentan otros idiomas.
- Restricciones de licencia: AGPL-3.0 implica que, si se despliega como servicio en red, debe liberarse el código fuente modificado bajo la misma licencia; para uso comercial o propietario es necesario contactar con Dawa Health (hello@dawahealth.co).
- Caveat para producción: no se publican métricas de precisión, sensibilidad ni especificidad, ni detalles del dataset de entrenamiento, lo que dificulta evaluar su robustez antes de desplegarlo en un contexto clínico.
- No es un dispositivo médico validado: la información disponible no indica certificación regulatoria; su uso en cribado clínico debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawahealth/best_gatekeeper_v2
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Sitio web de Dawa Health: https://dawahealth.co
- Contacto: hello@dawahealth.co
