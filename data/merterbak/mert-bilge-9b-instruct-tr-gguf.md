# merterbak/Mert-Bilge-9B-Instruct-TR-GGUF

## Resumen

Mert-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo Kivilcim-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parametros afinado para instrucciones y conversacion en turco. Lo publica el usuario merterbak como derivado de Bilge-9B-Base, un modelo base desarrollado por TUBITAK BILGEM, y se distribuye bajo la licencia Bilge Community License 1.0.

El modelo resuelve la necesidad de ejecutar localmente un LLM conversacional en turco sin depender de APIs en la nube, ofreciendo cuantizaciones desde Q4_K_M (5,5 GB) hasta BF16 (18,1 GB) compatibles con llama.cpp, Ollama y LM Studio. Su relevancia actual radica en que cubre un nicho poco poblado, el de modelos instructivos de calidad en turco, con un tamano de 9B que cabe en GPU de consumo.

La ficha se centra en la variante GGUF; los detalles de entrenamiento y arquitectura del modelo base no estan documentados en la informacion proporcionada y se remiten a la pagina del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-Base, arquitectura no especificada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (pre-tokenizer `llama-bpe`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Bilge-9B-Base ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card remite a la pagina del modelo original Kivilcim-Bilge-9B-Instruct-TR para conocer el metodo de entrenamiento y los datos utilizados.

Lo que si se documenta es el proceso de conversion a GGUF mediante llama.cpp, con el ajuste de pre-tokenizer `llama-bpe` para garantizar compatibilidad con LM Studio, Ollama y las versiones actuales de llama.cpp. El modelo esta etiquetado como derivado cuantizado de Kivilcim-Bilge-9B-Instruct-TR, que a su vez procede de Bilge-9B-Base de TUBITAK BILGEM.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con formato instruct/chat.
- Afinado para instrucciones (instruct) y uso conversacional.
- Capacidad de generar tablas y formulas, segun las advertencias de la model card sobre el parametro `repeat_penalty`.
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en turco autoalojados: el modelo puede gestionar dialogos multi-turno en turco ejecutandose en local con llama.cpp u Ollama, evitando el envio de datos a APIs externas.
- Generacion de contenido en turco: redaccion de textos, resumenes y respuestas en turco para aplicaciones editoriales o de soporte, aprovechando su afinado instruct.
- Integracion en entornos de escritorio con LM Studio: usuarios finales pueden descargar la cuantizacion Q4_K_M (5,5 GB) y ejecutar el modelo en equipos con GPU de consumo.
- Prototipado de chatbots en turco: desarrolladores pueden levantar un servidor con `llama-server -hf ... --jinja -c 8192` para probar flujos conversacionales antes de escalar.
- Generacion de tablas y formulas tecnicas: la model card advierte que con `repeat_penalty=1.0` se preservan mejor las salidas de tablas y formulas, lo que lo hace util para documentacion tecnica estructurada en turco.
- Evaluacion comparativa de modelos turcos: sirve como referencia local para comparar calidad de generacion en turco frente a modelos multilingues genericos en tareas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q4_K_M, 6,4 GB para Q5_K_M, 7,4 GB para Q6_K, 9,6 GB para Q8_0 y 18,1 GB para BF16 (tamanos de fichero indicados en la model card; la VRAM real depende del contexto y del backend).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, las cuantizaciones Q4_K_M a Q6_K caben en GPU de consumo de 8-12 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para Q4_K_M/Q5_K_M; Q8_0 requiere ~10 GB y BF16 ~18 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio; cualquier herramienta compatible con GGUF.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados de generacion: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0`; el ejemplo de servidor usa `-c 8192` y `--jinja`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (9B, instruct, cuantizado GGUF) con otros LLM de ~9B, pero no se aportan metricas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | bilge-community-1.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma restringido: el modelo esta etiquetado unicamente para turco (`tr`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: Bilge Community License 1.0 (`bilge-community-1.0`), con ficheros LICENSE, NOTICE y TRADEMARK.md; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- Aviso de autoria: la model card indica que es un trabajo comunitario independiente y no esta afiliado a TUBITAK ni a TUBITAK BILGEM.
- Riesgo de alucinacion: no se documenta; como cualquier LLM, existe riesgo inherente no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Parametro `repeat_penalty`: valores superiores a 1.0 pueden degradar salidas de tablas y formulas.
- Longitud de contexto: no documentada de forma oficial; el ejemplo de uso emplea 8192 tokens.
- Detalles de entrenamiento y arquitectura no disponibles en esta ficha; consultar la pagina del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF
- Modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
