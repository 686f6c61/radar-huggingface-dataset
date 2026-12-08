# DeTars/DeTars-PII

## Resumen

DeTars-PII es un modelo de deteccion y redaccion de informacion personal identificable (PII) desarrollado por DeTars, disenado para ejecutarse localmente en CPU sin necesidad de GPU ni conexion de red. Se distribuye como un encoder ONNX acompanado de cabezas de clasificacion implementadas en NumPy, con un pico de memoria de aproximadamente 0,8 GB, y deriva del modelo base fastino/gliner2-privacy-filter-PII-multi mediante adaptadores LoRA. Su proposito es detectar y enmascarar nombres, empresas, direcciones, telefonos, correos electronicos, identificadores y numeros de tarjeta antes de que el texto salga del dispositivo del usuario.

La version 3.1 cubre 27 idiomas (incluyendo las 23 lenguas oficiales de la UE, mas japones, coreano, chino y ruso) con un unico encoder compartido, y se integra en la aplicacion de escritorio DeTars como funcionalidad Auto-Privacy: los datos reales se sustituyen por marcadores de posicion antes de enviar una peticion a un modelo en la nube y se restauran al recibir la respuesta. Se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo es relevante porque aborda el problema de la fuga de datos personales en pipelines de IA en la nube con un enfoque de privacidad por diseno: inferencia local, sin llamadas de red y con un consumo de recursos compatible con equipos de sobremesa convencionales. Segun la model card, obtiene el mejor F1 estricto en los 26 idiomas evaluados y la menor tasa de fuga de PII entre los modelos abiertos comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ONNX con cabezas de clasificacion NumPy; derivado de GLiNER2 (base fastino/gliner2-privacy-filter-PII-multi) mediante adaptadores LoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (bundle ONNX fijado; no se documentan variantes de cuantizacion) |
| Idiomas soportados | 27: en, de, fr, es, it, nl, pt, bg, pl, cs, sv, ro, lt, et, hr, fi, lv, hu, sk, sl, da, el, sr, ja, ko, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (bundle principal), safetensors (checkpoints GLiNER2 en subdirectorios `gliner2/multilingual` y `gliner2/han-address`) |

## Arquitectura y entrenamiento

DeTars-PII se construye sobre el modelo base fastino/gliner2-privacy-filter-PII-multi, un modelo GLiNER2 orientado a la deteccion de PII, al que se anaden adaptadores LoRA. El artefacto de produccion es un encoder ONNX acompanado de cabezas de clasificacion en NumPy, con un unico encoder compartido para los 27 idiomas. El paquete `detars-pii` implementa el enrutamiento completo de produccion, que incluye una ruta `multilingual` y una ruta especifica `han-address` para direcciones en escrituras han (con `word_splitter: char`); el checkpoint Han publicado es solo el componente ajustado para direcciones, no la ruta Han completa.

El entrenamiento utiliza el dataset ai4privacy/pii-masking-openpii-1.5m. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica principal es el diseno orientado a escritorio: inferencia exclusivamente en CPU, sin GPU ni llamadas de red, con un pico de memoria de unos 0,8 GB y un rendimiento de aproximadamente 850 caracteres por segundo en una CPU Apple M2. La comparacion con otros modelos se realizo con los pesos publicados de cada sistema y con puntos de operacion fijados antes de puntuar cualquier prueba.

## Capacidades

- Deteccion y redaccion de PII: nombres, empresas, direcciones, numeros de telefono, correos electronicos, identificadores y numeros de tarjeta.
- Clasificacion de tokens (pipeline `token-classification`) orientada a entidades de privacidad.
- Soporte multilingue en 27 idiomas con un unico encoder compartido.
- Ejecucion on-device en CPU, sin GPU y sin llamadas de red.
- Integracion con Presidio mediante `DeTarsRecognizer` para pipelines de anonimizacion existentes.
- Servidor MCP (`detars-pii-mcp`) para su uso como herramienta explicita invocada por clientes MCP.
- Redaccion con restauracion: sustitucion de datos reales por marcadores de posicion antes de enviar texto a un modelo en la nube y restauracion al recibir la respuesta (funcionalidad Auto-Privacy de la app DeTars).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling generativo ni modo thinking; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Redaccion de PII antes de enviar prompts a APIs de modelos en la nube: el modelo se ejecuta localmente sobre el texto del usuario y sustituye nombres, correos y telefonos por marcadores antes de que la peticion salga del equipo, lo que reduce la exposicion de datos personales a terceros.
- Cumplimiento del RGPD en pipelines de datos: integrado con Presidio mediante `DeTarsRecognizer`, permite anonimizar registros de atencion al cliente, formularios y correos antes de almacenarlos o procesarlos en sistemas analiticos.
- Atencion al cliente automatizada: se puede aplicar como capa de preprocesado sobre conversaciones multi-turno para eliminar datos personales antes de que se registren en logs o se envien a un modelo generativo.
- Procesamiento de documentos en escritorio: facturas, cartas, notas de RRHH y notas clinicas pueden redactarse localmente en equipos sin GPU, gracias a su pico de memoria de 0,8 GB y su velocidad de unos 850 caracteres por segundo en CPU.
- Integracion en agentes via MCP: un cliente MCP puede invocar `detars-pii-mcp` como herramienta explicita para redactar texto antes de pasarlo a otras herramientas o modelos del agente.
- Anonimizacion de logs y codigo: la model card menciona logs de codigo entre los tipos de documento evaluados, por lo que puede usarse para limpiar trazas y registros de aplicacion antes de compartirlos con terceros o subirlos a plataformas de observabilidad.
- Aplicaciones de escritorio con privacidad por diseno: la app DeTars lo usa para Auto-Privacy, un caso replicable en cualquier cliente de IA de escritorio que quiera garantizar que los datos reales no abandonan la maquina.

## Benchmarks y rendimiento

Prueba independiente con 600 documentos nuevos (10 idiomas x 60, nunca usados en entrenamiento, con 100 documentos senuelo sin datos personales):

| Idioma | F1 estricto DeTars-PII | Mejor F1 estricto de otro modelo | Diferencia | Fuga DeTars-PII (%) | Menor fuga de otro modelo (%) |
|---|---:|---:|---:|---:|---:|
| Chino | 78,9 | 69,8 (OpenAI PF) | +9,1 | 4,4 | 16,7 (Urchade) |
| Japones | 75,8 | 63,5 (Urchade) | +12,2 | 4,3 | 16,0 (Urchade) |
| Coreano | 68,3 | 61,4 (OpenAI PF) | +7,0 | 15,5 | 8,6 (Urchade) |
| Ingles | 89,7 | 79,8 (OpenAI PF) | +9,9 | 3,5 | 4,6 (Urchade) |
| Aleman | 90,4 | 86,2 (Urchade) | +4,2 | no disponible | no disponible |

La model card indica que el modelo obtiene el mejor F1 estricto en los 10 idiomas de esta prueba, con un promedio de 86,0 frente a 77,0 del mejor modelo alternativo, y una fuga del 4,0% frente al 7,2% de Urchade, que ademas enmascara 2,5 veces mas texto ordinario.

Resultados en conjuntos retenidos adicionales:

| Prueba | DeTars-PII | Mejor alternativa |
|---|---|---|
| 23 lenguas europeas, 2.300 documentos retenidos | Fuga 1,7%, F1 estricto 91,5 | Fuga 6,0%, F1 68,2 (Fastino): 3,5 veces menos fuga y +23 F1 |
| Chino, `wan9yu/pii-bench-zh` publico | F1 estricto 92,1 | 56,2 (OpenAI Privacy Filter): +36 F1 |

Rendimiento de inferencia declarado: aproximadamente 850 caracteres por segundo en CPU Apple M2, con un pico de memoria de unos 0,8 GB. No se publican datos de latencia por documento ni de throughput en otras CPUs.

## Requisitos de hardware

- Memoria: pico de aproximadamente 0,8 GB, compatible con equipos de escritorio convencionales.
- GPU: no requiere GPU; la inferencia se ejecuta en CPU.
- Cabe en cualquier consumer GPU y tambien en equipos sin GPU dedicada.
- Opciones de despliegue: paquete Python `detars-pii` (`Detector.from_pretrained()`), integracion con Presidio (`detars-pii[presidio]`), servidor MCP (`uvx --from "detars-pii[mcp]" detars-pii-mcp`), y checkpoints GLiNER2 via `gliner2[local]==2.1.0` con `sentencepiece`.
- Latencia y throughput: aproximadamente 850 caracteres por segundo en CPU Apple M2; no se publican cifras para otras plataformas.
- La primera carga descarga el bundle ONNX fijado; la inferencia posterior es completamente local y sin llamadas de red.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | F1 estricto (prueba independiente, promedio) | Fuga de PII | Licencia |
|---|---|---|---|---|---|
| DeTars-PII | Encoder ONNX + LoRA sobre GLiNER2 | 27 | 86,0 | 4,0% | Apache-2.0 |
| Fastino GLiNER2-PII | GLiNER2 | no disponible | no disponible | 6,0% (prueba UE) | no disponible |
| NVIDIA GLiNER-PII | GLiNER | no disponible | no disponible | no disponible | no disponible |
| Urchade GLiNER multi-PII | GLiNER | no disponible | 77,0 | 7,2% | no disponible |
| OpenAI Privacy Filter | no disponible | no disponible | no disponible | 21,3% (prueba independiente) | no disponible |

Segun la model card, DeTars-PII fuga menos y enmascara menos texto ordinario que Fastino, NVIDIA y Urchade; el unico modelo que enmascara menos texto es OpenAI Privacy Filter, pero fuga 5 veces mas PII (21,3%). Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos especificos del modelo; al entrenarse sobre ai4privacy/pii-masking-openpii-1.5m, puede heredar los sesgos de composicion de ese dataset.
- Riesgo de fuga residual: incluso en sus mejores resultados retiene entre el 1,7% y el 4,4% de la PII en las pruebas citadas, y en coreano la fuga asciende al 15,5% en la prueba independiente, superior al 8,6% de Urchade en ese idioma.
- Cobertura desigual por idioma: el F1 estricto varia entre 68,3 (coreano) y 90,4 (aleman) en la prueba independiente; los idiomas con escritura no latina muestran rendimientos mas bajos.
- El modelo es exclusivamente de etiquetado de tokens: no genera texto ni razona, por lo que no sustituye a un modelo generativo.
- La configuracion raiz `config.json` describe el bundle ONNX y no es una configuracion de Transformers ni de GLiNER2; el contrato de ejecucion esta en `manifest.json`.
- El checkpoint Han publicado es solo el componente ajustado para direcciones, no la ruta Han completa; el enrutamiento de produccion completo vive en el paquete `detars-pii`.
- Parte de los conjuntos retenidos (europeo y japones/coreano) provienen de la misma familia de fuentes que parte de los datos de entrenamiento, lo que puede inflar los resultados frente a datos completamente nuevos.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las licencias de los modelos base y datasets empleados.
- Para produccion, conviene fijar el punto de operacion y validar la tasa de fuga y de sobremascaramiento sobre datos propios del dominio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeTars/DeTars-PII
- Demo The Leak Test: https://huggingface.co/spaces/DeTars/DeTars-PII-Compare
- Codigo fuente, integraciones y codigo de benchmarks: https://github.com/rrmars/detars-pii
- Aplicacion DeTars: https://detars.xyz
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Benchmark publico en chino: https://huggingface.co/datasets/wan9yu/pii-bench-zh
