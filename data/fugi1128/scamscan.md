# Fugi1128/ScamScan

## Resumen

ScamScan es un modelo publicado por el usuario Fugi1128 en Hugging Face bajo un repositorio de acceso restringido (gated) de 2,4 GB. Por sus etiquetas, se trata de un artefacto orientado a la detección de fraudes o estafas (scam) que combina dos pipelines: clasificación de texto (`text-classification`) y reconocimiento automático del habla (`automatic-speech-recognition`). Los formatos declarados incluyen ONNX, safetensors, además de artefactos específicos para Android (QNN, el backend de Qualcomm para aceleración NPU), lo que sugiere un despliegue previsto en dispositivos móviles.

La información pública disponible es muy escasa: no hay model card descriptiva, no se especifican parámetros, arquitectura concreta, longitud de contexto ni idiomas soportados más allá de la etiqueta `en`. El repositorio no registra descargas ni interacciones, y su fecha de creación (2026-09-25) es posterior a la mayoría de los modelos de referencia actuales, lo que impide situarlo con certeza en una familia conocida.

Por tanto, esta ficha se limita a describir lo que puede inferirse de los metadatos y advierte explícitamente de que la mayor parte de las especificaciones técnicas no están disponibles. Cualquier evaluación de idoneidad para producción debe hacerse tras solicitar acceso al repositorio y revisar su contenido real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen artefactos ONNX y QNN, habitualmente cuantizados, pero no se detalla el esquema) |
| Idiomas soportados | inglés (etiqueta `en`); resto no disponible |
| Licencia | `other` / component-specific (requiere revisión de los términos del repositorio) |
| Formato de pesos | safetensors, ONNX, artefactos QNN para Android |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. Las etiquetas indican que el repositorio contiene al menos dos componentes funcionales: un clasificador de texto y un sistema de reconocimiento de voz, lo que apunta a un pipeline compuesto (probablemente un ASR que transcribe audio y un clasificador que evalúa el texto resultante en busca de indicios de estafa). No obstante, se desconoce si ambos componentes comparten tronco, si son modelos independientes empaquetados conjuntamente o si uno de ellos actúa como preprocesador del otro.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas (atención lineal, decodificación especulativa, etc.). La presencia de artefactos QNN y ONNX sugiere que el autor ha priorizado la inferencia en dispositivos Android con aceleración por NPU, pero no se detalla el proceso de conversión ni las técnicas de cuantización aplicadas.

## Capacidades

- Clasificación de texto orientada a la detección de mensajes fraudulentos o sospechosos (inferido del nombre y del pipeline declarado).
- Reconocimiento automático del habla en inglés (etiqueta `automatic-speech-recognition`), presumiblemente para transcribir llamadas o audios y analizarlos.
- Despliegue en Android mediante artefactos QNN y ONNX, lo que permite ejecución local en dispositivos móviles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): audio sí (ASR); visión y modo thinking no disponibles.

## Casos de uso

- Filtrado de SMS y mensajes de aplicaciones de mensajería: el clasificador de texto puede puntuar mensajes entrantes y marcar aquellos con patrones de phishing o fraude antes de que el usuario interactúe con ellos, aprovechando el despliegue ONNX en el propio dispositivo.
- Detección de llamadas fraudulentas en tiempo real: el componente ASR transcribe el audio de la llamada y el clasificador evalúa el texto resultante para alertar al usuario, con la ventaja de que los artefactos QNN permiten ejecución local sin enviar audio a la nube.
- Moderación en plataformas de segunda mano o clasificados: integración del clasificador en el backend para revisar automáticamente anuncios y descripciones sospechosas antes de su publicación.
- Protección de usuarios mayores en aplicaciones bancarias: análisis de transcripciones de conversaciones o mensajes reenviados por el usuario para detectar intentos de ingeniería social, con inferencia en el dispositivo para preservar la privacidad.
- Análisis forense de audios aportados como evidencia: transcripción y clasificación por lotes de grabaciones para priorizar casos que presenten indicios de estafa.
- Filtro antispam en correo electrónico: clasificación de cuerpos de correo con contexto limitado, adecuada para un modelo de clasificación ligero desplegado en servidor o en el cliente.
- Investigación académica sobre detección de fraude: uso del modelo como línea base para comparar con clasificadores específicos, siempre que se obtenga acceso al repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (2,4 GB) incluye pesos en varios formatos y artefactos auxiliares, por lo que no permite deducir el tamaño del modelo en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la presencia de artefactos QNN sugiere que el objetivo principal es la NPU de Qualcomm en dispositivos Android más que GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (incluido el execution provider de QNN para Android), y presumiblemente llama.cpp o vLLM no aplican al no tratarse de un modelo generativo de pesos estándar; no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y la falta de especificaciones impide establecer una comparación rigurosa con clasificadores de texto o pipelines de ASR+clasificación de referencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos; no es posible evaluarlo sin solicitar acceso.
- Ausencia de model card: no hay documentación sobre entrenamiento, datos, sesgos ni evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación y falsos positivos: al ser un clasificador, puede marcar como fraudulentos mensajes legítimos; no se han publicado métricas de precisión, recall ni tasas de error.
- Sesgos desconocidos: sin información sobre la composición del dataset de entrenamiento, no pueden evaluarse sesgos lingüísticos, culturales o demográficos.
- Limitación de idioma: solo se declara inglés; su comportamiento en castellano u otros idiomas es desconocido.
- Licencia ambigua: la licencia `other` / component-specific obliga a revisar los términos exactos antes de cualquier uso comercial; no se garantiza permiso de uso en producción.
- Fecha de publicación y actividad nulas: cero descargas y cero likes, sin evidencia de mantenimiento o validación por la comunidad.
- Uso responsable: un sistema de detección de fraude no debe sustituir la revisión humana en decisiones con consecuencias legales o económicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fugi1128/ScamScan
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
