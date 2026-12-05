# asahi-jp/MiniCPM5-15B-A2.5B-int4-cw-ov

## Resumen

MiniCPM5-15B-A2.5B-int4-cw-ov es la version cuantizada a INT4 en formato OpenVINO IR del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenBMB con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. Esta ficha concreta la publica el usuario asahi-jp y su proposito es ofrecer una distribucion lista para inferencia en hardware Intel mediante el runtime de OpenVINO, reduciendo el peso del repositorio a 7,82 GB.

El modelo resuelve el problema de desplegar un MoE de 15B en entornos sin GPUs de gran VRAM, aprovechando la cuantizacion weight-only INT4 asimetrica por canal (INT4_ASYM, group_size=-1) aplicada con NNCF y Optimum-Intel. La relacion de parametros activos (2,5B) frente a totales (15B) implica que el coste computacional por token es cercano al de un modelo de 2,5B, mientras que la calidad se acerca a la de un modelo denso de mayor tamano.

Es relevante ahora porque OpenVINO permite ejecutar el modelo en CPUs Intel modernas, iGPUs y NPUs sin necesidad de CUDA, lo que amplia el abanico de despliegue en portatiles, mini-PCs y servidores de borde. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tag `minicpm5_moe` |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only asimetrica por canal (INT4_ASYM, group_size=-1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`), repositorio de 7,82 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) segun la etiqueta `minicpm5_moe` del repositorio. La arquitectura MoE con 15B totales y 2,5B activos implica un enrutador que selecciona un subconjunto de expertos por token, de modo que el coste de inferencia por token se aproxima al de un modelo denso de 2,5B mientras que la capacidad representacional corresponde a 15B. No se dispone de informacion sobre el numero de capas, dimension oculta, numero de expertos, top-k de enrutamiento ni atencion (estandar o lineal) en la informacion proporcionada.

Respecto al entrenamiento, no se dispone de datos sobre el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar. Esta ficha corresponde exclusivamente a la version cuantizada; para detalles de entrenamiento del modelo original debe consultarse la model card de openbmb/MiniCPM5-15B-A2.5B. La innovacion tecnica de esta version es la cuantizacion INT4 por canal aplicada con NNCF y Optimum-Intel, que reduce el peso a 7,82 GB manteniendo los pesos en precision de 4 bits con escala asimetrica por canal.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base MiniCPM5, aunque no se detallan en la informacion disponible.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizer, con formato de mensajes `role`/`content`.
- Compatibilidad con el ecosistema Transformers a traves de `OVModelForCausalLM` de Optimum-Intel.
- Ejecucion en hardware Intel (CPU, iGPU, NPU) mediante OpenVINO.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU Intel para atencion al cliente: el modelo puede ejecutarse con OpenVINO en servidores sin GPU, gestionando conversaciones multi-turno con la plantilla de chat incluida en el tokenizer.
- Inferencia en portatiles y mini-PCs con iGPU Intel: el repositorio de 7,82 GB en INT4 permite cargar el modelo en equipos con 16 GB de RAM, habilitando asistentes locales sin conexion.
- Prototipado rapido en entornos de investigacion: la integracion con Transformers y Optimum-Intel permite sustituir el modelo por otro `OVModelForCausalLM` con cambios minimos en el codigo.
- Procesamiento por lotes en servidores de borde: la relacion 2,5B activos / 15B totales reduce el coste computacional por token, adecuado para tareas de generacion de texto a gran escala con presupuesto de CPU.
- Evaluacion comparativa de cuantizaciones: util como referencia INT4 frente al modelo base en FP16/BF16 para medir la perdida de calidad en tareas concretas.
- Integracion en pipelines de CI/CD para generacion de texto: la licencia Apache-2.0 y el formato OpenVINO permiten empaquetar el modelo en contenedores sin restricciones de uso comercial.
- Despliegue en dispositivos con NPU Intel: OpenVINO soporta aceleracion por NPU en plataformas compatibles, lo que permite ejecutar el modelo con bajo consumo energetico en entornos empotrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 7,82 GB en INT4; se recomienda al menos 8-10 GB de memoria disponible para cargar pesos y buffers de inferencia, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no se especifican en la model card; el modelo esta optimizado para hardware Intel (CPU, iGPU, NPU) mediante OpenVINO.
- Cabe en GPU consumer: si, siempre que se ejecute via OpenVINO en GPUs Intel integradas o discretas compatibles; no se documenta soporte para GPUs NVIDIA o AMD en esta version.
- Opciones de despliegue: OpenVINO Runtime con Optimum-Intel (`OVModelForCausalLM`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput: no disponibles.
- Versiones probadas: transformers 5.25.1, optimum-intel 2.3.0, OpenVINO 2026.4.1, NNCF 3.4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-int4-cw-ov (esta ficha) | 15B | 2,5B | no disponible | OpenVINO IR INT4 | Apache-2.0 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | safetensors (presumiblemente) | Apache-2.0 |
| Otras cuantizaciones del mismo modelo base | 15B | 2,5B | no disponible | no disponible | Apache-2.0 |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad respecto al modelo base en FP16/BF16; no se han publicado evaluaciones de la perdida de precision.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta documentada en esta ficha; debe consultarse la model card del modelo base.
- Los idiomas soportados no estan documentados.
- El formato OpenVINO IR limita el despliegue a hardware y runtime Intel; no es directamente compatible con vLLM, llama.cpp u otros motores CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asahi-jp/MiniCPM5-15B-A2.5B-int4-cw-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Optimum-Intel: https://github.com/huggingface/optimum-intel
