# bonsaiai/plamo-3-translate-2b

## Resumen

plamo-3-translate-2b es un modelo de traducción desarrollado por Preferred Networks (PFN), empaquetado y cuantizado por bonsaiai para su ejecución sobre unidades de procesamiento neuronal (NPU) en hardware de consumo. El modelo original traduce entre japonés, inglés y otros idiomas, y esta versión concreta contiene los pesos convertidos a tablas de 8 bits para su despliegue en NPUs de AMD (XDNA2), Apple (Neural Engine) y Qualcomm (Hexagon).

La relevancia de esta ficha radica en que no se trata de un modelo en formato transformers, llama.cpp u ONNX, sino de un paquete específico para el runtime bonsaiai, que distribuye únicamente los artefactos necesarios para cada arquitectura de NPU. Esto lo convierte en una opción interesante para escenarios de traducción local en equipos con NPU dedicada, sin necesidad de GPU ni de conversión previa por parte del usuario.

El repositorio ocupa 17,4 GB en total, pero cada máquina descarga solo la carpeta correspondiente a su NPU (entre 3,03 GB y 3,18 GB según el caso). El modelo base es pfnet/plamo-3-translate-2b, con 2 mil millones de parámetros, y la licencia es la plamo-community-license, que exige registro previo para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base PLaMo 3 Translate 2B; pesos convertidos a tablas de 8 bits para NPU) |
| Parámetros totales | 2 mil millones (2B, según el nombre del modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Tablas de 8 bits (q8); exportaciones LUT8 para Core AI; q4 en el nombre del export AMD |
| Idiomas soportados | Japonés, inglés y otros idiomas (según la model card) |
| Licencia | plamo-community-license (uso comercial tras registro en PFN) |
| Formato de pesos | safetensors (tablas), exportaciones propietarias para NPU (IRON, Core AI, QNN) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de PLaMo 3 Translate 2B, un modelo de traducción de 2 mil millones de parámetros. El paquete de bonsaiai no incluye el checkpoint original, sino los pesos convertidos a tablas de 8 bits y exportaciones específicas para cada NPU: IRON para AMD XDNA2, Core AI para Apple Neural Engine y paquetes QNN para Qualcomm Hexagon (v73 y v81).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del paquete se limita a indicar que el modelo traduce entre japonés, inglés y otros idiomas, y que mantiene el historial de la conversación como contexto para las traducciones. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción entre japonés, inglés y otros idiomas.
- Uso del historial de la conversación (textos y traducciones previas) como contexto para mantener coherencia en traducciones multi-turno.
- Ejecución sobre NPU sin necesidad de conversión previa por parte del usuario.
- Soporte de múltiples arquitecturas de NPU: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI, macOS 27+) y Qualcomm Hexagon (Snapdragon X y X2, Windows on Arm).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción local en portátiles con NPU: el modelo se ejecuta íntegramente en la NPU del equipo (AMD Ryzen AI, Apple Silicon o Snapdragon X), liberando la CPU y la GPU para otras tareas y permitiendo traducción sin conexión a internet.
- Traducción de documentación técnica japonés-inglés: el modelo puede procesar textos largos manteniendo el contexto de la conversación, útil para equipos que trabajan con documentación de proveedores japoneses.
- Asistentes de chat multilingües en entornos empresariales: al conservar el historial de textos y traducciones, permite conversaciones multi-turno donde la coherencia terminológica es importante.
- Traducción en dispositivos con restricciones de privacidad: al ejecutarse en local sobre NPU, los textos no salen del dispositivo, adecuado para contenido confidencial o regulado.
- Integración en herramientas de escritorio para Windows on Arm: mediante los paquetes QNN para Snapdragon X y X2, se puede desplegar en portátiles ARM sin GPU dedicada.
- Prototipado de pipelines de traducción en Mac: la exportación Core AI permite compilar el modelo para el Neural Engine del chip concreto (M1 a M5), facilitando pruebas de rendimiento en hardware Apple.
- Traducción de soporte al cliente: el modelo puede gestionar conversaciones con contexto histórico, aunque su ventana de contexto no está documentada, por lo que habría que validar el límite práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica VRAM de GPU; el modelo se ejecuta en NPU con un consumo de memoria de aproximadamente 2,7 GB (AMD XDNA2) o 3,4 GB (Apple Neural Engine y Qualcomm Hexagon).
- Memoria mínima de máquina: 16 GB según la tabla de compatibilidad.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU, no para GPU.
- ¿Cabe en GPU de consumo? No es su objetivo; requiere NPU compatible (AMD XDNA2, Apple Neural Engine o Qualcomm Hexagon).
- Opciones de despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-chat -m plamo-3-translate-2b`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Descarga por máquina: 3,03 GB (AMD XDNA2), 3,18 GB (Apple Core AI) o 3,18 GB (Qualcomm QNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de traducción de 2B parámetros con soporte de NPU en la información disponible.

## Limitaciones y advertencias

- El modelo solo funciona con el runtime bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y su `config.json` no es un fichero de configuración de transformers.
- La licencia plamo-community-license exige registro previo en PFN para uso comercial, con condiciones basadas en grupos de hasta 1.000 millones de yenes de ingresos anuales, y obliga a mostrar "Built with PLaMo".
- Los pesos de este repositorio son una versión cuantizada del modelo base y están sujetos a la misma licencia.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, pero al ser un modelo de traducción cuantizado a 8 bits, la calidad puede diferir de la versión original en precisión completa.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas de trabajo con textos largos.
- La lista de idiomas soportados no es exhaustiva ("japonés, inglés y otros idiomas"), por lo que conviene validar el par de idiomas concreto antes de producción.
- Compatibilidad de sistema operativo: AMD XDNA2 verificado en Linux (Windows mediante XRT no verificado); Apple Neural Engine requiere macOS 27 o posterior; Qualcomm Hexagon requiere Windows on Arm.
- El modelo base se encuentra en el commit `cf66d22fbe6202c56b8e5d283691aa1da53d05af`; cambios posteriores en el modelo original no se reflejan automáticamente en este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-2b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Licencia: https://huggingface.co/pfnet/plamo-3-translate-2b/blob/main/LICENSE/en
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
