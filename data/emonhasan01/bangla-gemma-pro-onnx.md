# emonHasan01/bangla-gemma-pro-ONNX

## Resumen

BanglaGPT-Pro-ONNX es una conversión al formato ONNX del modelo emonHasan01/BanglaGPT-Pro, un ajuste fino completo de Gemma-3-1B orientado al idioma bengalí (bangla). Lo desarrolla el usuario emonHasan01 y su propósito principal es ofrecer una variante lista para ejecutarse en el navegador mediante transformers.js, sin necesidad de infraestructura de servidor dedicada. El repositorio incluye un único archivo cuantizado de aproximadamente 1305 MB.

El modelo hereda la arquitectura de Gemma 3 en su variante de texto (gemma3_text) y está entrenado para generación de texto conversacional en bengalí e inglés. La relevancia de esta versión radica en su empaquetado ligero y compatible con WebGPU/WebAssembly, lo que permite desplegar un modelo de lenguaje en aplicaciones web del lado del cliente. El autor reporta una mejora sustancial en perplejidad sobre el modelo base, de 24,30 a 12,70 en un conjunto de validación en bengalí.

Se trata de un modelo pequeño (1B parámetros en su origen), con licencia Gemma, y pensado para tareas de generación y conversación en bengalí. La información pública disponible es limitada: la model card es muy escueta y remite a la ficha del modelo base para la evaluación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 1B (heredados de Gemma-3-1B; no confirmado de forma explícita en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (archivo model_quantized.onnx) |
| Idiomas soportados | bn (bengalí), en (inglés) |
| Licencia | gemma |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 3 en su componente de texto (gemma3_text), un transformer decoder-only. Según la model card, BanglaGPT-Pro es un ajuste fino completo (full fine-tune) de Gemma-3-1B para bengalí, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación destacable de este repositorio concreto es el empaquetado: la conversión a ONNX cuantizado permite la ejecución en el navegador con transformers.js. El autor reporta que la perplejidad en un conjunto de validación en bengalí baja de 24,30 (modelo base) a 12,70 (modelo ajustado), lo que indica una mejora clara en la modelización del idioma. No se dispone de más detalles técnicos sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en bengalí e inglés.
- Modelización mejorada del bengalí respecto a Gemma-3-1B, con reducción de perplejidad reportada.
- Ejecución en navegador mediante transformers.js y ONNX (WebGPU/WASM).
- Soporte de conversaciones multi-turno (pipeline text-generation).
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Chat en bengalí integrado en aplicaciones web: al ejecutarse con transformers.js en el navegador, permite ofrecer un asistente conversacional sin backend, reduciendo costes de infraestructura y mejorando la privacidad del usuario.
- Traducción asistida bn-en en herramientas de escritorio web: el modelo puede generar borradores de traducción o reformulaciones en ambos idiomas dentro de editores en línea.
- Generación de contenido en bengalí para blogs o redes: útil para redactar borradores de texto en bengalí con un modelo ajustado específicamente a ese idioma.
- Prototipado rápido de demos de IA en el navegador: gracias al formato ONNX cuantizado (1305 MB), se puede desplegar una demo funcional en una página estática.
- Asistencia educativa en bengalí: respuestas a preguntas y explicaciones en bengalí en plataformas de aprendizaje en línea.
- Procesamiento de texto local sin conexión: al ejecutarse del lado del cliente, es adecuado para aplicaciones que requieren funcionamiento offline o con datos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

| Metrica | Modelo base (Gemma-3-1B) | BanglaGPT-Pro |
|---|---|---|
| Perplejidad en validación bengalí | 24,30 | 12,70 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX cuantizado ocupa 1305 MB; se requiere memoria suficiente para cargarlo, aproximadamente 1,5-2 GB en el navegador o en GPU.
- GPU recomendadas: no disponible; al ser una build para navegador, depende de WebGPU del cliente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño cuantizado, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime; otras opciones como vLLM, llama.cpp u Ollama no están soportadas por este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BanglaGPT-Pro-ONNX | 1B (heredados) | no disponible | gemma | Hugging Face (ONNX) |
| Gemma-3-1B | 1B | no disponible | gemma | Hugging Face |
| BanglaGPT-Pro | 1B (heredados) | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card es muy escueta; no se detallan sesgos conocidos ni evaluación de seguridad.
- Riesgo de alucinación inherente a modelos de 1B, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: solo se declaran bn y en; el rendimiento fuera de estos idiomas no está documentado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial que deben revisarse antes de un despliegue en producción.
- El formato ONNX cuantizado puede degradar ligeramente la calidad respecto al modelo original en safetensors.
- No hay información sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.
- El repositorio tiene muy pocas descargas (42) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/emonHasan01/bangla-gemma-pro-ONNX
- Modelo base: https://huggingface.co/emonHasan01/BanglaGPT-Pro
