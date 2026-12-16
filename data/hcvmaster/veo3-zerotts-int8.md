# hcvmaster/veo3-zerotts-int8

## Resumen

`hcvmaster/veo3-zerotts-int8` es un espejo en formato ONNX con cuantización dinámica a int8 del modelo de síntesis de voz ZeroTTS, desarrollado originalmente por ZeroWeight AI y redistribuido por el usuario hcvmaster. El modelo resuelve la generación de voz de alta calidad (48 kHz) de forma completamente offline, incluyendo clonación de voz zero-shot sin necesidad de conexión a servicios en la nube. Está empaquetado específicamente como fallback de TTS offline para la aplicación Viral Studio One.

La relevancia de este espejo radica en su formato: los pesos originales se han convertido a ONNX con nodos MatMul cuantizados a int8 (`QuantType.QInt8`) y nodos `Identity` plegados (`ORT_ENABLE_BASIC`), lo que reduce el tamaño total del repositorio a unos 0,4 GB y facilita el despliegue en entornos de inferencia ligeros. Incluye además compatibilidad con las 486 voces de VieNeu-TTS v3 Turbo pre-codificadas como latentes de ZeroTTS, y 8 presets de voz integrados orientados al idioma vietnamita.

El modelo está orientado principalmente a vietnamita, con soporte declarado también para inglés, y se distribuye bajo licencia MIT. No se dispone de información sobre descargas, likes ni pipeline declarado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZeroTTS (arquitectura de síntesis de voz con codificador de texto, codificador de voz y decodificador de frames; detalles internos no disponibles) |
| Parametros totales | No disponible (tamaño del repo: ~0,4 GB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámico (QuantType.QInt8 en nodos MatMul) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un espejo cuantizado del ZeroTTS original de ZeroWeight AI. La arquitectura se compone de varios módulos ONNX separados: `text_encoder.onnx` (~100 MB, int8), `prefix_step.onnx` (~125 MB, int8), `local_frame_decode.onnx` (~83 MB, int8, con 425 nodos `MatMulInteger`) y `voice_encoder.onnx` (~74 MB, int8). Este último permite clonación de voz zero-shot completamente offline mediante el codificador del códec MOSS, con una similitud coseno de 0,999978 frente a la versión fp32 según la model card.

El proceso de cuantización aplica cuantización dinámica int8 sobre las operaciones MatMul y pliega nodos `Identity` mediante el modo `ORT_ENABLE_BASIC` de ONNX Runtime. El decodificador del códec MOSS-Audio-Tokenizer-Nano (Apache-2.0, OpenMOSS Team) se incluye en el subdirectorio `onnx/codec/` y se omite automáticamente si Viral Studio One ya dispone del códec MOSS compartido en caché. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz (TTS) de alta calidad a 48 kHz en modo offline.
- Clonación de voz zero-shot completamente offline mediante el codificador de voz y el códec MOSS.
- Compatibilidad con 486 voces de VieNeu-TTS v3 Turbo, pre-codificadas como latentes de ZeroTTS en `vieneu_486_voices.npz` (~7 MB).
- 8 presets de voz integrados: `maichi`, `baotrang`, `kimoanh`, `hamy`, `giahuy`, `huuduc`, `quangminh` y `tiendat`.
- Soporte para vietnamita e inglés según los metadatos del repositorio.
- Ejecución mediante ONNX Runtime con pesos cuantizados a int8.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- **Fallback de TTS offline en Viral Studio One**: el modelo está empaquetado específicamente para actuar como respaldo de síntesis de voz cuando no hay conexión a servicios en la nube, garantizando generación a 48 kHz con los presets integrados.
- **Clonación de voz zero-shot en local**: el `voice_encoder.onnx` permite generar una voz clonada a partir de una muestra de referencia sin enviar datos a servidores externos, adecuado para aplicaciones con requisitos de privacidad.
- **Doblaje y locución en vietnamita**: con 486 voces pre-codificadas de VieNeu-TTS v3 Turbo, el modelo puede generar locuciones con distintas voces para vídeo, audiolibros o contenido educativo en vietnamita.
- **Integración en pipelines de producción con ONNX Runtime**: al estar dividido en módulos ONNX independientes y cuantizado a int8, puede integrarse en servicios de inferencia ligeros con requisitos de memoria reducidos.
- **Generación de voz en dispositivos con recursos limitados**: el tamaño total de ~0,4 GB en int8 y la ausencia de dependencias de red lo hacen apto para entornos de borde o máquinas sin GPU dedicada, siempre que el rendimiento de ONNX Runtime sea suficiente.
- **Prototipado de aplicaciones de voz multilingüe (vi/en)**: permite probar flujos de TTS en vietnamita e inglés de forma local antes de escalar a soluciones en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una similitud coseno de 0,999978 del `voice_encoder.onnx` cuantizado a int8 frente a la versión fp32, como métrica de fidelidad de la cuantización.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el tamaño total de los módulos ONNX en int8 es de aproximadamente 382 MB (100 + 125 + 83 + 74 MB), por lo que la huella de memoria en inferencia debería ser del orden de cientos de MB, aunque no se confirma en la documentación.
- **GPU recomendadas**: no disponible. Al ser un modelo ONNX int8 de pequeño tamaño, es probable que funcione en CPU y en GPUs consumer, pero no se especifican modelos concretos.
- **Compatibilidad con GPU consumer**: no confirmada explícitamente; el formato ONNX Runtime permite ejecución en CPU y en GPUs compatibles con ONNX Runtime, pero no hay datos de rendimiento.
- **Opciones de despliegue**: ONNX Runtime (el formato nativo del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (TTS zero-shot offline). Como referencia cualitativa, el modelo original ZeroTTS de ZeroWeight AI sería el equivalente en fp32, y VieNeu-TTS v3 Turbo es la fuente de las 486 voces compatibles, pero no se han proporcionado parámetros, contexto ni benchmarks de estos modelos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| veo3-zerotts-int8 | No disponible (~0,4 GB int8) | No disponible | MIT | ONNX int8 | Espejo cuantizado de ZeroTTS |
| ZeroTTS (original) | No disponible | No disponible | MIT | No disponible | Modelo base fp32 de ZeroWeight AI |
| VieNeu-TTS v3 Turbo | No disponible | No disponible | No disponible | No disponible | Fuente de las 486 voces compatibles |

## Limitaciones y advertencias

- **Idiomas limitados**: solo se declaran vietnamita e inglés; no hay soporte documentado para castellano ni otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos, pero al estar entrenado principalmente para vietnamita, la calidad en inglés puede ser inferior.
- **Riesgo de alucinación**: en TTS, el riesgo se traduce en artefactos de pronunciación o prosodia incorrecta, especialmente en textos fuera del dominio de entrenamiento; no se reportan métricas de calidad subjetiva (MOS).
- **Restricciones de licencia**: el modelo se distribuye bajo MIT, pero el decodificador del códec MOSS-Audio-Tokenizer-Nano incluido en `onnx/codec/` está bajo Apache-2.0 (OpenMOSS Team); es necesario respetar ambas licencias en uso comercial.
- **Cuantización int8**: aunque la similitud coseno del codificador de voz es muy alta (0,999978), no se reportan métricas equivalentes para el resto de módulos, por lo que puede haber degradación de calidad no cuantificada.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta; es un espejo de terceros, no el repositorio oficial de ZeroWeight AI, lo que implica que las actualizaciones dependen del mantenedor del espejo.
- **Dependencia del códec MOSS**: la clonación de voz zero-shot requiere el códec MOSS-Audio-Tokenizer-Nano, que se incluye en el repo pero puede omitirse si ya está en caché; su ausencia afectaría a la funcionalidad de clonación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hcvmaster/veo3-zerotts-int8
- Modelo original ZeroTTS (ZeroWeight AI): https://huggingface.co/zeroweight-ai/ZeroTTS
- Códec MOSS-Audio-Tokenizer-Nano (OpenMOSS Team): no se proporciona URL directa en la información disponible.
