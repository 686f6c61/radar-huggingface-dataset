# bindx-dev/lfm3-tts-sm8650

## Resumen

El repositorio `bindx-dev/lfm3-tts-sm8650` contiene un artefacto compilado de síntesis de voz (text-to-speech) derivado de la familia LFM3 de Liquid AI, empaquetado como depthformer para el acelerador Hexagon HTP del SoC Qualcomm Snapdragon 8 Gen 3 (SM8650). No se trata de un modelo completo listo para usar, sino de una pieza de un pipeline mayor: el autor indica explícitamente que el repositorio incluye únicamente el depthformer para Hexagon y no contiene ni el GGUF de LFM3 ni el mmproj necesarios para la inferencia de extremo a extremo.

El binario, de 218.820.608 bytes (aproximadamente 208,7 MiB), está compilado con QAIRT 2.52.1.261105 y apunta al HTP v75 con `soc_model=57`. El repositorio ocupa 0,2 GB y se distribuye bajo la LFM Open License v1.0, una licencia propietaria de Liquid AI que no es de código abierto en sentido estricto.

Su relevancia es acotada pero específica: sirve como referencia para quien quiera ejecutar la parte de decodificación acústica de un modelo TTS de Liquid AI sobre el NPU Hexagon de un dispositivo Android con Snapdragon 8 Gen 3, en lugar de hacerlo sobre CPU o GPU. Al no publicarse la model card completa con especificaciones del modelo base, buena parte de los datos técnicos habituales quedan sin confirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depthformer (componente de decodificación de un pipeline TTS de LFM3); arquitectura del modelo base no disponible |
| Parámetros totales | no disponible (solo se conoce el tamaño del binario: 218.820.608 bytes) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (artefacto precompilado para Hexagon HTP; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia propietaria de Liquid AI) |
| Formato de pesos | Binario compilado para Qualcomm Hexagon HTP (QAIRT 2.52.1.261105); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base LFM3 ni su proceso de entrenamiento. Lo único documentado es el artefacto entregado: un depthformer compilado para el acelerador Hexagon HTP v75 del Snapdragon 8 Gen 3 (`soc_model=57`), generado con el toolchain QAIRT 2.52.1.261105. El término "depthformer" sugiere un componente de profundidad dentro de un esquema de decodificación por capas o iterativo, habitual en pipelines TTS neuronales, pero la model card no detalla su función exacta ni cómo se combina con el resto del sistema.

No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo más allá de la propia compilación para NPU. Cualquier afirmación sobre la arquitectura del transformer subyacente, el vocoder o el codificador de texto sería especulativa y no se incluye aquí.

## Capacidades

- Síntesis de voz (text-to-speech): el repositorio está etiquetado con el pipeline `text-to-speech`, aunque solo contiene un componente del pipeline completo.
- Ejecución sobre NPU Hexagon: el binario está compilado específicamente para el HTP v75 del Snapdragon 8 Gen 3, lo que permite descargar parte del cómputo del pipeline TTS a la NPU.
- Integración con LFM3: requiere el GGUF de LFM3 y el mmproj (no incluidos) para funcionar como sistema completo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Inferencia TTS en dispositivo Android de gama alta: el binario permite ejecutar la etapa de decodificación acústica sobre la NPU Hexagon de un Snapdragon 8 Gen 3, reduciendo la carga sobre CPU y GPU en aplicaciones de lectura en voz alta o asistentes locales.
- Evaluación de despliegue en NPU para TTS: sirve como referencia para medir latencia y consumo energético de un depthformer TTS compilado con QAIRT frente a una ejecución en CPU.
- Prototipado de asistentes de voz offline: combinado con el GGUF y el mmproj de LFM3 (aportados por el integrador), permitiría construir un pipeline de voz completamente local en un dispositivo móvil.
- Investigación sobre compilación QAIRT: útil para estudiar cómo se traduce un componente de un modelo generativo a un binario Hexagon y qué restricciones impone el toolchain.
- Integración en aplicaciones de accesibilidad: lectura de texto a voz en tiempo real en dispositivos con este SoC, siempre que se complete el pipeline con los artefactos restantes.
- Benchmarking de TTS en hardware móvil: permite comparar el rendimiento del depthformer en HTP v75 frente a alternativas ejecutadas en CPU o GPU dentro del mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Gen 3 (SM8650), Hexagon HTP v75, `soc_model=57`. El binario no está pensado para otros SoC ni para ejecución en CPU/GPU genérica.
- Compilador requerido: QAIRT 2.52.1.261105 (o compatible) para el runtime de Hexagon.
- VRAM estimada: no aplica en el sentido habitual; el binario ocupa 218.820.608 bytes y se ejecuta sobre la NPU del SoC, compartiendo memoria del sistema.
- GPU recomendadas: no aplica; el artefacto es específico de NPU Hexagon.
- ¿Cabe en GPU de consumo? No es el formato adecuado; para GPU habría que usar el GGUF de LFM3, no incluido en este repositorio.
- Opciones de despliegue: runtime de Qualcomm Hexagon (QAIRT) en Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| bindx-dev/lfm3-tts-sm8650 | no disponible | no disponible | LFM Open License v1.0 | Binario Hexagon HTP | Repositorio HF (0 descargas) |
| Modelos TTS en GGUF para llama.cpp | no disponible | no disponible | variable | GGUF | no disponible |
| Modelos TTS en ONNX runtime | no disponible | no disponible | variable | ONNX | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene el modelo completo: falta el GGUF de LFM3 y el mmproj, por lo que no es utilizable de forma autónoma.
- Dependencia estricta de hardware: solo funciona en Snapdragon 8 Gen 3 con Hexagon HTP v75; no es portable a otros SoC, CPU o GPU.
- Licencia propietaria: la LFM Open License v1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia de código abierto.
- Ausencia de documentación: no se publican idiomas, parámetros, contexto ni datos de entrenamiento, lo que impide evaluar sesgos o calidad.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Fecha de creación futura (2026-11-30) en los metadatos, lo que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bindx-dev/lfm3-tts-sm8650
- Licencia LFM Open License v1.0: https://www.liquid.ai/lfm-license
