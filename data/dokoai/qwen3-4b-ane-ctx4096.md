# DokoAi/Qwen3-4B-ANE-ctx4096

## Resumen

Qwen3-4B-ANE-ctx4096 es una conversión del modelo Qwen3-4B de Alibaba Cloud al formato Core ML para su ejecución en el Apple Neural Engine (ANE), realizada por el desarrollador DokoAi con la herramienta ANEMLL 0.3.5. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los originales de Qwen3-4B, únicamente transformados y comprimidos para que funcionen de forma nativa en el hardware de los dispositivos Apple, concretamente en iPhone.

El propósito es muy específico: permitir que la aplicación Doko para iPhone siga generando respuestas mientras el teléfono está bloqueado. iOS no permite a las aplicaciones usar la GPU en segundo plano, pero sí autoriza el uso del Neural Engine, de ahí la necesidad de esta conversión. El modelo mantiene una ventana de contexto de 4.096 tokens y emplea cuantización por paletización LUT de 4 bits en las capas FFN y de 6 bits en la cabeza LM.

Por su naturaleza, esta ficha describe un artefacto de despliegue más que un modelo de propósito general: es relevante para desarrolladores de aplicaciones iOS que quieran integrar generación de texto on-device con aceleración por hardware, y para quienes necesiten ejecutar un modelo de 4.000 millones de parámetros en un teléfono sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 4.000 millones (heredados de Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Paletizacion LUT de 4 bits en FFN, 6 bits en LM head (dividida en 16), embeddings sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados de Qwen3-4B, no detallados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles `.mlmodelc` compilados, mas `meta.yaml` y tokenizer |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba Cloud. Esta versión concreta no introduce ningún cambio en la arquitectura ni en el entrenamiento: los pesos son los de Qwen3-4B en la revisión `1cfa9a7208912126459214e8b04321603b3df60c`, sin ajuste fino adicional. La conversión se realizó con ANEMLL 0.3.5 (etiqueta `0.3.5_beta`) mediante el script `convert_model.sh` con los parámetros `--context 4096 --batch 64 --lut2 4 --lut3 6 --chunk 2`.

La innovación técnica reside en el proceso de conversión y compresión: se aplica paletización LUT de 4 bits a las capas feed-forward y de 6 bits a la cabeza de lenguaje (dividida en 16 fragmentos), mientras que los embeddings se mantienen sin cuantizar. El resultado son bundles `.mlmodelc` compilados que se ejecutan a través del runtime Swift o Python de ANEMLL, cuyo diseño viene descrito en el archivo `meta.yaml`. El prefill se procesa en lotes de 64 tokens y las FFN se dividen en 2 fragmentos para ajustarse a las restricciones del Neural Engine.

## Capacidades

- Generación de texto conversacional en formato ChatML, el formato nativo de Qwen3.
- Modo de razonamiento de Qwen3: la model card indica que, para obtener respuestas sin razonamiento, debe iniciarse cada turno del asistente con un bloque vacío de etiquetas think.
- Ejecución on-device en el Apple Neural Engine, incluyendo generación en segundo plano con el teléfono bloqueado.
- Conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- Capacidades multilingües heredadas de Qwen3-4B (no detalladas en la información disponible).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en apps iOS: el modelo puede gestionar diálogos multi-turno dentro de sus 4.096 tokens de contexto, ejecutándose íntegramente en el Neural Engine sin enviar datos a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Generación de texto en segundo plano: es el caso de uso original de la app Doko; el modelo sigue respondiendo con el iPhone bloqueado (a unas 3 tokens/s), algo imposible con la GPU en segundo plano según las restricciones de iOS.
- Respuestas sin conexión: al ejecutarse on-device, permite ofrecer generación de texto en modo avión o en entornos sin cobertura, con la ventana de contexto como límite práctico para conversaciones largas.
- Prototipado de funciones de IA en apps móviles: desarrolladores que quieran validar flujos conversacionales en un iPhone antes de invertir en infraestructura de servidor pueden usar este bundle con el runtime Swift de ANEMLL.
- Procesamiento de notas o texto local: con 4.096 tokens de contexto, el modelo puede resumir, reescribir o extraer información de fragmentos de texto moderados directamente en el dispositivo.
- Demos y experimentación con ANEMLL: sirve como referencia funcional de conversión de un modelo Qwen3 de 4B al formato Core ML, útil para quienes quieran replicar el pipeline con otros modelos o contextos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por la model card son de velocidad de inferencia en un iPhone 18 Pro Max: aproximadamente 10 tokens/s con la pantalla encendida y aproximadamente 3 tokens/s con el teléfono bloqueado. La primera carga del modelo en iOS conlleva una optimización para el dispositivo de unos 2 minutos; las cargas posteriores tardan segundos.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine de iPhone (la model card cita un iPhone 18 Pro Max como referencia de rendimiento).
- VRAM estimada: no disponible; el modelo se ejecuta en el Neural Engine con memoria unificada del dispositivo, no en una GPU dedicada.
- GPU recomendadas: no aplica; el artefacto está diseñado para el ANE, no para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no aplica; el formato `.mlmodelc` y el runtime de ANEMLL están orientados a dispositivos Apple.
- Opciones de despliegue: runtime Swift o Python de ANEMLL, cargando `meta.yaml`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 tokens/s en pantalla y 3 tokens/s en segundo plano en un iPhone 18 Pro Max; el prefill usa lotes de 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-ANE-ctx4096 | 4.000 M | 4.096 | Core ML (`.mlmodelc`) | Apache 2.0 | Hugging Face (DokoAi) |
| Qwen/Qwen3-4B | 4.000 M | Mayor que 4.096 (no detallado aqui) | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Otras conversiones ANEMLL de Qwen3 | No disponible | No disponible | Core ML | Apache 2.0 | Repositorio ANEMLL |

La comparación más directa es con el modelo base Qwen3-4B: misma arquitectura y pesos, pero esta versión sacrifica contexto (4.096 tokens) y precisión (cuantización LUT de 4 y 6 bits) a cambio de ejecución nativa en el Neural Engine. No se dispone de datos de benchmarks que permitan comparar la calidad de esta conversión frente al original ni frente a otras alternativas on-device.

## Limitaciones y advertencias

- La cuantización LUT de 4 bits en las FFN y de 6 bits en la LM head puede degradar la calidad respecto a los pesos originales de Qwen3-4B; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El contexto está limitado a 4.096 tokens, inferior al del modelo base, lo que restringe conversaciones largas y documentos extensos.
- El modelo está atado al ecosistema Apple: requiere el Neural Engine, el formato Core ML y el runtime de ANEMLL; no es portable a otras plataformas.
- El rendimiento en segundo plano es bajo (aproximadamente 3 tokens/s), poco adecuado para respuestas largas con el teléfono bloqueado.
- La primera carga impone una optimización de unos 2 minutos en el dispositivo, lo que afecta a la experiencia de primer uso.
- Riesgo de alucinación y sesgos heredados de Qwen3-4B; no se documentan evaluaciones de seguridad específicas para esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones aplicables al modelo base Qwen3-4B.
- La model card no detalla los idiomas soportados ni capacidades de tool calling; conviene verificar el comportamiento real antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DokoAi/Qwen3-4B-ANE-ctx4096
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio ANEMLL: https://github.com/Anemll/Anemll
- App Doko: https://doko.chaoticneutral.cafe
