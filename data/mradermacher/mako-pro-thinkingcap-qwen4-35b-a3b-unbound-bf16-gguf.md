# mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF es una coleccion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16. El modelo subyacente es un merge de arquitectura Qwen4 MoE (mixture of experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B, orientado a generacion de codigo, capacidades multimodales y eficiencia de tokens.

El paquete incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de los ficheros mmproj necesarios para el soporte multimodal (vision). La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El repositorio ocupa 339,8 GB en total y los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion GGUF, manteniendo la activacion dispersa (solo ~3B parametros activos) para reducir coste computacional por token, y con soporte de proyector multimodal para tareas de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4, segun tags `qwen4_moe` y `moe` |
| Parametros totales | 56.376.690.560 (metadatos Hub); nomenclatura del modelo: ~35B (A3B) |
| Parametros activos | ~3B (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_S, Q6_K, Q8_0 (estaticas); mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base es un merge identificado con los tags `merge` y `delta-transplant`, construido sobre una arquitectura Qwen4 MoE. La nomenclatura "35B-A3B" indica un modelo de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Los tags `thinkingcap` y `token-efficient` sugieren optimizaciones orientadas a razonamiento con etiquetas think y eficiencia de tokens, aunque la model card no detalla la metodologia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de las implicitas en el merge delta-transplant y la arquitectura MoE. El autor de las cuantizaciones (mradermacher) no aporta detalles adicionales sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Generacion y asistencia de codigo (tag `coding`).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16) para procesamiento de vision.
- Razonamiento con etiquetas think (segun tag `thinkingcap`).
- Eficiencia de tokens en generacion (tag `token-efficient`).
- Soporte de arquitectura MoE con activacion dispersa.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo integrados mediante llama.cpp u Ollama, aprovechando la activacion MoE (~3B parametros activos) para mantener velocidad en GPU de consumo.
- Analisis de imagenes y documentos con vision: los ficheros mmproj permiten procesar imagenes junto con texto, util para extraer informacion de capturas, diagramas o documentos escaneados.
- Razonamiento paso a paso con etiquetas think: adecuado para tareas que requieren descomposicion explicita de problemas, como depuracion de codigo o resolucion de incidencias tecnicas.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_S (35,3 GB) y Q3_K_M (29,6 GB) permiten ejecutar el modelo en GPUs consumer de gama alta o en configuraciones con memoria unificada.
- Prototipado de pipelines conversacionales: la compatibilidad con endpoints y el formato GGUF facilitan integrarlo en servidores locales tipo llama.cpp server para pruebas de chatbots.
- Generacion de codigo en entornos con restricciones de conectividad: al ejecutarse en local, evita enviar codigo propietario a servicios en la nube, relevante para entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece multiples niveles de cuantizacion para medir el compromiso entre calidad y tamano en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~25,7 GB.
  - Q3_K_M: ~29,6 GB.
  - Q4_K_S: ~35,3 GB.
  - Q6_K: ~51,8 GB.
  - Q8_0: ~60,4 GB.
  - mmproj adicional: 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, Q4_K_S requiere GPUs con al menos 40 GB de VRAM (A100 40GB, A6000) o configuraciones multi-GPU; Q2_K podria caber en GPUs de 32 GB.
- GPU consumer: las cuantizaciones Q2_K y Q3_K_M podrian ejecutarse en GPUs consumer de 24-32 GB solo con offloading parcial a CPU; no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real en codigo, razonamiento o vision no esta verificado.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card ("lower quality" para Q3_K_M).
- El modelo es un merge con delta-transplant; no hay documentacion sobre posibles artefactos de fusion ni sobre la calidad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados, lo que puede afectar a la trazabilidad legal en produccion.
- Riesgo de alucinacion no evaluado; no hay informacion sobre sesgos conocidos.
- El repositorio ocupa 339,8 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las cuantizaciones.
- Los ficheros mmproj son necesarios para vision; sin ellos, el modelo solo procesa texto.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Pagina de descargas del autor: https://hf.tst.eu/model#Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
