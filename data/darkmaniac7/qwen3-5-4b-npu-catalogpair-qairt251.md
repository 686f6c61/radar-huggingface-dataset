# darkmaniac7/Qwen3.5-4B-NPU-catalogpair-qairt251

## Resumen

Qwen3.5-4B-NPU-catalogpair-qairt251 es un paquete de inferencia para el NPU Hexagon de Qualcomm, no un modelo de pesos completo. Lo publica darkmaniac7 (bajo la marca TokForge) y deriva del modelo base Qwen/Qwen3.5-4B, pasando por la conversion MNN taobao-mnn/Qwen3.5-4B-MNN. Su proposito es acelerar la fase de lectura de prompts largos en telefonos Snapdragon, delegando la generacion de respuestas a la CPU.

Tecnicamente contiene binarios de contexto QNN (49 grafos por chip) compilados con QAIRT 2.51.40.260930 para tres generaciones de Hexagon (V81, V79 y V75), junto con un pequeno grafo MNN que los orquesta. Los pesos int4 originales del modelo base se conservan en bloques de 64, con solo las escalas y offsets redondeados a fp16. Cada carpeta de chip ocupa aproximadamente 2,1 GB y el repositorio completo suma 6,25 GB en 158 ficheros.

Es relevante porque ejemplifica el despliegue on-device de un LLM de 4B parametros en hardware movil de gama alta, con un reparto heterogeneo NPU/CPU. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B), empaquetado como binarios de contexto QNN para Hexagon NPU mas grafo MNN |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en bloques de 64 (pesos del NPU); escalas y offsets en fp16 |
| Idiomas soportados | multilingue (segun tag de la model card; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (.bin), grafo MNN (.mnn), JSON de configuracion |
| Chips soportados | Snapdragon 8 Elite Gen 5 (SM8850, Hexagon V81), Snapdragon 8 Elite (SM8750, V79), Snapdragon 8 Gen 3 (SM8650, V75) |
| Runtime requerido | QAIRT 2.51.40.260930 |
| Tamano del repositorio | 6,25 GB (158 ficheros) |
| Tamano por chip | ~2,08-2,09 GB por carpeta |
| Memoria adicional en NPU | ~4,6 GB (4,63 GB en 8 Elite Gen 5; 4,34 GB en 8 Elite) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer denso de 4B parametros desarrollado por el equipo Qwen. Este repositorio no incluye el entrenamiento: es un artefacto de exportacion que recompila las capas del modelo para el NPU Hexagon mediante QAIRT 2.51, partiendo de la conversion MNN de taobao. La innovacion tecnica del paquete es el reparto de computo: el NPU procesa la fase de prefill (lectura de prompts largos) y la CPU ejecuta la decodificacion token a token.

Los pesos int4 del modelo base se preservan integramente en los 32 layers; unicamente las escalas y offsets de cuantizacion se redondean a fp16 para adaptarse al formato del NPU. Cada carpeta de chip contiene 49 binarios de contexto (graph0.bin a graph48.bin), el grafo MNN llm.mnn, llm_config.json y config_qnn.json. El repositorio incluye un MANIFEST.json con sha256 y tamano por fichero, y un SHA256SUMS global. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en dispositivos moviles, con la fase de respuesta ejecutada en CPU.
- Procesamiento de prompts largos acelerado por NPU (prefill en Hexagon).
- Soporte multilingue segun el modelo base Qwen3.5-4B (idiomas concretos no detallados).
- Inferencia on-device sin conexion, integrada en la app TokForge.
- Verificacion de integridad por sha256 de cada fichero antes de la carga.
- Comprobacion automatica NPU vs CPU en el dispositivo antes de activar el NPU.
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales offline en Android: el paquete permite ejecutar Qwen3.5-4B en el telefono sin enviar datos a la nube, con el NPU acelerando la lectura de prompts largos y la CPU generando la respuesta.
- Procesamiento de documentos extensos en movilidad: gracias al prefill en NPU, el usuario puede pegar articulos o contratos largos y obtener resumenes o respuestas sin esperar tiempos de lectura excesivos.
- Privacidad en sectores regulados: al ejecutarse integramente en el dispositivo, evita la transmision de datos sensibles (sanitario, legal, financiero) a servidores externos.
- Aplicaciones de campo sin conectividad: tecnicos en entornos sin red pueden consultar manuales y mantener dialogos multi-turno con el modelo local.
- Prototipado de experiencias IA en hardware movil: desarrolladores que integran TokForge pueden validar el rendimiento de un LLM de 4B sobre Hexagon V75/V79/V81.
- Evaluacion de despliegues heterogeneos NPU/CPU: sirve como referencia para medir el reparto de carga entre acelerador y CPU en telefonos de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Telefono con Snapdragon 8 Elite Gen 5 (SM8850), Snapdragon 8 Elite (SM8750) o Snapdragon 8 Gen 3 (SM8650).
- Memoria adicional necesaria: aproximadamente 4,6 GB para la parte NPU por encima del modelo (4,63 GB medidos en 8 Elite Gen 5; 4,34 GB en 8 Elite; el dato de 8 Gen 3 es provisional).
- RAM del dispositivo: TokForge lista el modelo en telefonos con 8 GB o mas.
- Runtime Qualcomm QAIRT 2.51.40.260930 obligatorio, incluido en la app TokForge (no en este repositorio).
- Version minima de la app: TokForge 1.3.9.6 o posterior; versiones anteriores no pueden usar este paquete.
- Descarga por dispositivo: solo el MANIFEST.json y la carpeta del chip correspondiente (~2,1 GB).
- Opciones de despliegue: exclusivamente la app TokForge (Google Play en Android, TestFlight en iOS). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato QNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-NPU-catalogpair-qairt251 | 4B | no disponible | QNN + MNN (int4) | Apache-2.0 | Hugging Face, solo via TokForge |
| Qwen3.5-4B (base) | 4B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-MNN | 4B | no disponible | MNN | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-NPU-catalogpair (QAIRT 2.40) | 4B | no disponible | QNN + MNN (int8) | Apache-2.0 | Hugging Face, solo via TokForge |

La diferencia principal frente a las alternativas es el formato de ejecucion: los dos paquetes NPU solo funcionan dentro de TokForge sobre Snapdragon, mientras que el modelo base y la conversion MNN son portables a otros entornos. La variante QAIRT 2.40 usa pesos int8 y requiere un runtime distinto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere la app TokForge y el runtime QAIRT 2.51.40.260930; sin ellos los binarios no son utilizables.
- Solo funciona en tres chips concretos (SM8850, SM8750, SM8650); otros Snapdragon no estan soportados.
- Consumo de memoria elevado: ~4,6 GB adicionales para el NPU, lo que restringe su uso a telefonos con RAM abundante.
- Solo acelera el prefill; la generacion de respuestas ocurre en CPU, por lo que la latencia de decodificacion depende del procesador.
- El paquete se empareja con una descarga exacta del modelo MNN; usar otra version rompe la compatibilidad.
- Riesgo de alucinacion y sesgos inherentes al modelo base Qwen3.5-4B, no evaluados en esta ficha.
- Idiomas concretos no documentados; la model card solo indica "multilingual".
- Aunque la licencia es Apache-2.0, el uso comercial esta condicionado a la integracion via TokForge y a las condiciones de la app.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria ni evidencia de uso en produccion.
- El SHA256SUMS incluye una linea de README.md correspondiente a una version anterior de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darkmaniac7/Qwen3.5-4B-NPU-catalogpair-qairt251
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversion MNN: https://huggingface.co/taobao-mnn/Qwen3.5-4B-MNN
- Variante QAIRT 2.40: https://huggingface.co/darkmaniac7/Qwen3.5-4B-NPU-catalogpair
- Lista de paquetes NPU: https://huggingface.co/darkmaniac7/TokForge-NPU-packs
- Coleccion TokForge NPU Packs: https://huggingface.co/collections/darkmaniac7/tokforge-npu-packs-6ace2a2701fa913ff8ff1515
- Web de TokForge: https://tokforge.ai
- Discord: https://discord.gg/Acv3CBtfVm
- Google Play: https://play.google.com/store/apps/details?id=dev.tokforge
- iOS TestFlight: https://testflight.apple.com/join/jnufjzRr
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
