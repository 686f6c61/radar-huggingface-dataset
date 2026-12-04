# moonbox-dev/VoxCPM2-TensorRT

## Resumen

VoxCPM2-TensorRT es una compilación de motores TensorRT de VoxCPM2, el generador de voz sin tokenizador desarrollado por OpenBMB. La conversión la firma moonbox-dev y está orientada a GPUs NVIDIA RTX de las series 30, 40 y 50. El paquete incluye los motores en precisión fp16, un runner mínimo en numpy (TensorRT más Polygraphy, sin dependencia de PyTorch) y los scripts que orquestan el pipeline completo de síntesis y clonación de voz.

El modelo resuelve el problema de desplegar un sistema de text-to-speech de alta fidelidad con clonación de voz en hardware de consumo, reduciendo el coste computacional gracias a la compilación TensorRT. Según los datos del autor, el RTF (real-time factor) baja a 0,58 frente a 0,85 del mismo modelo exportado a ONNX fp16, manteniendo la calidad objective (WER 0,3 %, CER 0,0 %, DNSMOS 3,05).

La relevancia actual reside en que permite ejecutar un TTS de 48 kHz con clonación de voz sobre una única GPU RTX, sin necesidad de recompilar motores por GPU y con compatibilidad de versión desde TensorRT 10.13 en adelante. El repositorio ocupa 6,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de voz sin tokenizador (tokenizer-free) basado en LM y VAE, exportado a TensorRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (motores TensorRT); el modelo base admite otras precisiones, no detalladas |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | motores TensorRT (.engine), JSON de tokenizer y splits, scripts Python |

## Arquitectura y entrenamiento

El modelo base VoxCPM2 es un generador de voz sin tokenizador que combina un modelo de lenguaje (base_lm y residual_lm) con un estimador, un encoder/decoder VAE, un módulo FSQ, un encoder de características y cabezas de salida. La salida se genera a 48 kHz. La clonación de voz se realiza a partir de una grabación de referencia y su transcripción.

La versión TensorRT no reentrena el modelo: parte de los grafos ONNX en fp16 del modelo original y los compila a motores TensorRT. Los motores se construyen con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13), lo que implica una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta, pero evita reconstrucciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a 48 kHz.
- Clonación de voz a partir de una grabación de referencia y su transcripción.
- Generación multilingüe limitada a inglés y chino.
- Inferencia sin PyTorch: el runner usa TensorRT más Polygraphy y numpy.
- Compatibilidad con GPUs NVIDIA Ampere y posteriores (RTX 30, 40 y 50).
- Compatibilidad de versión con TensorRT 10.x desde 10.13 mediante el runtime lean.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para doblaje: el modelo toma una grabación de referencia y su transcripción y genera voz sintética a 48 kHz, adecuada para sustituir locuciones en vídeo sin re-grabar al actor.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse sobre GPUs RTX de consumo con un RTF de 0,58, permite respuestas habladas en tiempo casi real en un equipo local.
- Generación de audiolibros: la salida a 48 kHz y la clonación permiten mantener una voz consistente a lo largo de capítulos largos en inglés o chino.
- Accesibilidad: conversión de texto a voz para lectores de pantalla en aplicaciones que requieran una voz personalizada y baja latencia.
- Prototipado de productos de voz: el runner sin PyTorch simplifica el despliegue en entornos donde no se quiere instalar el stack de PyTorch.
- Pruebas A/B de locuciones: la velocidad de inferencia (RTF 0,58) permite generar múltiples variantes de una misma frase con distintas referencias de voz en poco tiempo.

## Benchmarks y rendimiento

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 0,3 % | 0,3 % |
| CER | 0,0 % | 0,0 % |
| Similitud de voz | 0,971 / 0,968 | 0,971 / 0,967 |
| DNSMOS | 3,05 / 2,07 | 3,04 / 2,07 |
| RTF | 0,58 | 0,85 (ajustes por defecto) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el conjunto de motores suma aproximadamente 4,6 GB en disco, por lo que se recomienda al menos 6-8 GB de VRAM libre para inferencia.
- GPU recomendadas: NVIDIA RTX 30, 40 y 50 (Ampere y posteriores). No se garantiza compatibilidad con GPUs anteriores.
- Cabe en GPUs de consumo: sí, en las series RTX 30/40/50 compatibles.
- Opciones de despliegue: TensorRT 10.x desde 10.13 con el runtime lean (`tensorrt-cu12`, `tensorrt-lean-cu12`), Polygraphy y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,58 en la configuración medida por el autor, lo que implica inferencia más rápida que tiempo real en la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| VoxCPM2-TensorRT | TTS con clonación | ingles, chino | 48 kHz | Apache 2.0 | TensorRT |
| VoxCPM2 (ONNX fp16) | TTS con clonación | ingles, chino | 48 kHz | Apache 2.0 | ONNX |
| VoxCPM2 (original OpenBMB) | TTS con clonación | ingles, chino | 48 kHz | Apache 2.0 | safetensors/PyTorch |

No se dispone de datos de benchmarks frente a otros modelos de TTS distintos de las variantes del propio VoxCPM2.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documentan otros idiomas.
- La clonación de voz requiere una grabación de referencia y su transcripción, lo que añade un paso previo.
- Los motores están compilados para Ampere y posteriores; no funcionan en GPUs más antiguas.
- La compatibilidad de versión exige TensorRT 10.x desde 10.13; versiones anteriores no son válidas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del funcionamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación o restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El uso de clonación de voz conlleva riesgos de suplantación; se recomienda verificar el consentimiento de la voz de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/VoxCPM2-TensorRT
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Paper referenciado: https://arxiv.org/abs/2509.24650
