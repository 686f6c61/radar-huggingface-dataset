# DeTars/DeTars-PII-v1

## Resumen

DeTars-PII-v1 es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII). Lo desarrolla DeTars, el equipo detrás de la aplicación de escritorio DeTars, y se distribuye como un adaptador LoRA sobre el modelo base `fastino/gliner2-privacy-filter-PII-multi`, empaquetado principalmente como un bundle ONNX con cabezas NumPy para inferencia en CPU. Resuelve un problema concreto: eliminar nombres, empresas, direcciones, teléfonos, correos, identificadores y números de tarjeta antes de que el texto salga del dispositivo del usuario hacia un modelo en la nube.

La propuesta diferencial es la ejecución local sin GPU ni llamadas de red, con un pico de memoria de aproximadamente 0,8 GB y un rendimiento de unos 850 caracteres por segundo en una CPU Apple M2. Cubre 27 idiomas con un único encoder compartido y se integra con Presidio, con un servidor MCP y con la librería propia `detars-pii`. Su licencia Apache-2.0 facilita el uso comercial y la auditoría del código.

El modelo se presenta como la versión 3.1 de la familia DeTars-PII y está pensado para el flujo "Auto-Privacy" de la app DeTars: sustituir nombres reales por marcadores de posición antes de enviar una petición y restaurarlos cuando llega la respuesta. La relevancia actual radica en que ofrece una alternativa open source y on-device a los filtros de privacidad propietarios, con métricas de fuga de PII y de sobremascarado publicadas frente a competidores como Fastino, NVIDIA, Urchade y OpenAI Privacy Filter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo GLiNER2 (token classification) con adaptador LoRA; bundle ONNX con cabezas NumPy |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como bundle ONNX) |
| Idiomas soportados | 27: en, de, fr, es, it, nl, pt, bg, pl, cs, sv, ro, lt, et, hr, fi, lv, hu, sk, sl, da, el, sr, ja, ko, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (bundle principal), safetensors (checkpoints GLiNER2), adaptador LoRA sobre el modelo base |

## Arquitectura y entrenamiento

El modelo parte de `fastino/gliner2-privacy-filter-PII-multi` y se distribuye como un adaptador LoRA afinado para la tarea de detección de PII. La inferencia en producción se realiza mediante un encoder ONNX compartido para todos los idiomas más cabezas implementadas en NumPy, lo que permite ejecución en CPU con un pico de memoria de aproximadamente 0,8 GB y sin dependencia de GPU ni de red. El repositorio incluye además checkpoints GLiNER2 en formato safetensors con dos rutas: `multilingual` y `han-address`, esta última ajustada específicamente para direcciones en escrituras han y con un divisor de palabras por carácter (`word_splitter: char`).

El entrenamiento utiliza el dataset `ai4privacy/pii-masking-openpii-1.5m`. La model card no detalla el número exacto de tokens, la composición interna del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta un proceso de evaluación riguroso con conjuntos retenidos y un test independiente de 600 documentos en 10 idiomas, con etiquetado desde cero por dos LLM de proveedores distintos y congelado antes de puntuar. La innovación técnica destacable es el enrutamiento multiidioma con un único encoder y el diseño orientado a escritorio (ONNX + NumPy, ~850 caracteres/s en Apple M2).

## Capacidades

- Detección y redacción de PII: nombres, empresas, direcciones, teléfonos, correos electrónicos, identificadores y números de tarjeta.
- Clasificación de tokens multilingüe en 27 idiomas con un encoder compartido.
- Ejecución on-device en CPU, sin GPU y sin llamadas de red, con ~0,8 GB de memoria pico.
- Integración con Presidio mediante `DeTarsRecognizer` para pipelines de análisis y anonimización existentes.
- Servidor MCP (`detars-pii-mcp`) como herramienta explícita invocable por clientes MCP.
- Flujo de sustitución y restauración de marcadores de posición (Auto-Privacy): reemplaza entidades por placeholders antes de enviar y las restaura al recibir la respuesta.
- API Python (`Detector.from_pretrained()`, `detector.redact(text)`) y checkpoints GLiNER2 con API estándar.
- Capacidad de distinguir documentos señuelo que parecen sensibles pero no contienen datos personales (según el conjunto de test independiente).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión ni audio: es un modelo exclusivamente de token classification.

## Casos de uso

- Redacción previa a la nube en asistentes de escritorio: el modelo sustituye nombres, correos y direcciones por placeholders antes de enviar una petición a un LLM remoto y los restaura al recibir la respuesta, gracias a su ejecución local en CPU y su bajo consumo de memoria (~0,8 GB).
- Cumplimiento de RGPD en pipelines de datos: integrado con Presidio, permite anonimizar textos de clientes en 23 lenguas europeas antes de almacenarlos o procesarlos, con una tasa de fuga reportada del 1,7 % en el conjunto retenido europeo.
- Atención al cliente automatizada: filtra PII de tickets y conversaciones multi-turno antes de que se registren en sistemas de terceros, usando el reconocedor de Presidio para etiquetar entidades como `EMAIL_ADDRESS` o `PHONE_NUMBER`.
- Procesamiento de documentación clínica y de RR. HH.: redacta notas de clínicas y expedientes de recursos humanos (casos incluidos en el test independiente) para compartir datos sin exponer identidades.
- Anonimización de logs y código: detecta datos personales en logs de aplicaciones y en registros de código antes de enviarlos a herramientas de observabilidad o de soporte.
- Despliegue en entornos sin conectividad o con requisitos de soberanía del dato: al no requerir red ni GPU, encaja en portátiles, estaciones de trabajo y entornos air-gapped.
- Integración como herramienta MCP en agentes: un cliente MCP puede invocar `detars-pii-mcp` como paso explícito de saneamiento antes de que el agente procese texto del usuario.
- Preprocesado para datasets de entrenamiento: limpieza de PII en corpus multilingües antes de reutilizarlos, con soporte para 27 idiomas y un único modelo.

## Benchmarks y rendimiento

Test independiente con 600 documentos nuevos (10 idiomas × 60, más 100 señuelos), nunca vistos en entrenamiento:

| Idioma | F1 estricto DeTars-PII | Mejor F1 estricto alternativo | Ventaja | Fuga DeTars-PII % | Menor fuga alternativa % |
|---|---:|---:|---:|---:|---:|
| Chino | 78,9 | 69,8 (OpenAI PF) | +9,1 | 4,4 | 16,7 (Urchade) |
| Japonés | 75,8 | 63,5 (Urchade) | +12,2 | 4,3 | 16,0 (Urchade) |
| Coreano | 68,3 | 61,4 (OpenAI PF) | +7,0 | 15,5 | 8,6 (Urchade) |
| Inglés | 89,7 | 79,8 (OpenAI PF) | +9,9 | 3,5 | 4,6 (Urchade) |
| Alemán | 90,4 | 86,2 (Urchade) | +4,2 | no disponible | no disponible |

Resultados agregados publicados en la model card:

| Prueba | DeTars-PII | Mejor alternativa open |
|---|---|---|
| Test independiente, 10 idiomas (F1 estricto medio) | 86,0 | 77,0 (Urchade) |
| Test independiente, fuga media | 4,0 % | 7,2 % (Urchade), que además sobremascara 2,5× más texto |
| 23 lenguas europeas, 2.300 documentos retenidos (F1 estricto) | 91,5 | 68,2 (Fastino) |
| 23 lenguas europeas, fuga | 1,7 % | 6,0 % (Fastino) |
| Chino, `wan9yu/pii-bench-zh` (F1 estricto) | 92,1 | 56,2 (OpenAI PF) |

Rendimiento medido: ~850 caracteres/s en CPU Apple M2 y ~0,8 GB de memoria pico. La model card afirma el menor nivel de fuga y el mayor F1 estricto en los 26 idiomas evaluados, pero no se publican resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de token classification.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia principal es en CPU con ~0,8 GB de memoria RAM pico.
- GPU: no requerida. No se documentan requisitos ni aceleraciones por GPU.
- Cabe en cualquier equipo de consumo: probado en Apple M2; por su huella de memoria, es apto para portátiles y estaciones de trabajo convencionales.
- Opciones de despliegue: bundle ONNX con cabezas NumPy vía `detars-pii`, integración con Presidio (`detars-pii[presidio]`), servidor MCP (`uvx --from "detars-pii[mcp]" detars-pii-mcp`) y checkpoints GLiNER2 con `gliner2[local]==2.1.0` y `sentencepiece`.
- Latencia y throughput: ~850 caracteres/s en Apple M2; no se publican cifras para otras plataformas.
- El `config.json` raíz describe el bundle ONNX, no un checkpoint de Transformers ni de GLiNER2; el contrato de ejecución está en `manifest.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 estricto (test independiente, media) | Fuga media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeTars-PII-v1 | no disponible | no disponible | 86,0 | 4,0 % | Apache-2.0 | Hugging Face, ONNX, GLiNER2, Presidio, MCP |
| Urchade GLiNER multi-PII | no disponible | no disponible | 77,0 | 7,2 % (sobremascara 2,5× más) | no disponible | Hugging Face |
| Fastino GLiNER2-PII | no disponible | no disponible | 68,2 (en 23 lenguas europeas) | 6,0 % (en 23 lenguas europeas) | no disponible | Hugging Face (modelo base de DeTars-PII) |
| OpenAI Privacy Filter | no disponible | no disponible | no disponible (mejor en varias lenguas del test) | 21,3 % en el test independiente | no disponible | no disponible |

Los datos de la comparativa proceden de la model card del autor; no se dispone de parámetros, contexto ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza token classification: no genera texto, no razona ni responde preguntas; debe combinarse con otro modelo para tareas generativas.
- Riesgo de fuga residual: incluso en el mejor caso se reporta un 1,7 % de fuga en lenguas europeas y hasta un 15,5 % en coreano en el test independiente; no es un filtro infalible.
- Riesgo de sobremascarado: puede marcar texto ordinario como PII, lo que degrada la utilidad del texto redactado.
- Los conjuntos de validación europeo y japonés/coreano provienen de la misma familia de fuentes que parte del entrenamiento, lo que puede inflar los resultados frente al test independiente.
- No se documentan sesgos por idioma, género o dominio; la cobertura de 27 idiomas no garantiza el mismo rendimiento en todos ellos (el coreano muestra una fuga notablemente superior).
- El `config.json` raíz no es un checkpoint de Transformers ni de GLiNER2; usarlo con esas librerías directamente no funcionará. Hay que respetar el contrato de `manifest.json` o usar los checkpoints GLiNER2.
- El checkpoint `han-address` es solo el componente ajustado a direcciones, no la ruta Han completa; la lógica de enrutamiento de producción vive en el paquete `detars-pii`.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y del dataset de entrenamiento antes de redistribuir.
- No se publican datos de entrenamiento (tokens, composición) ni detalles de alineación, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeTars/DeTars-PII-v1
- Demo Leak Test (Space): https://huggingface.co/spaces/DeTars/DeTars-PII-Compare
- Aplicación DeTars: https://detars.xyz
- Código fuente, integraciones y benchmarks: https://github.com/rrmars/detars-pii
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Benchmark chino público: https://huggingface.co/datasets/wan9yu/pii-bench-zh
- Manifiesto de ejecución: https://huggingface.co/DeTars/DeTars-PII-v1/blob/main/manifest.json
