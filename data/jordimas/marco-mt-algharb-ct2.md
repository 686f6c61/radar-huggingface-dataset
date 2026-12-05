# jordimas/Marco-MT-Algharb-ct2

## Resumen

Marco-MT-Algharb-ct2 es la conversion a CTranslate2 del modelo de traduccion automatica ATH-MaaS/Marco-MT-Algharb, desarrollado en el marco del proyecto ATH-MaaS (Athena). Se trata de un modelo de traduccion neuronal multilingue construido sobre una arquitectura de la familia Qwen3, segun indican las etiquetas del repositorio, y distribuido en formato CTranslate2 para inferencia eficiente en CPU y GPU. El autor de la conversion es Jordi Mas (jordimas), conocido por su trabajo en herramientas de traduccion automatica open source.

El modelo cubre doce idiomas (ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman) y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La conversion se ha realizado manteniendo la precision original en bfloat16, sin cuantizacion, y requiere CTranslate2 4.9.2 o superior.

Su relevancia radica en que ofrece una alternativa de traduccion multilingue con pesos abiertos y un runtime optimizado (CTranslate2) que reduce los requisitos de memoria y latencia frente a la inferencia directa con transformers, facilitando su integracion en servicios de traduccion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (segun etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (precision original); int8 e int8_float16 disponibles en CTranslate2 |
| Idiomas soportados | en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base ATH-MaaS/Marco-MT-Algharb esta construido sobre una arquitectura de la familia Qwen3, segun la etiqueta `qwen3` del repositorio. Se trata de un modelo de traduccion condicionado por instrucciones (prompt con formato de chat y una frase del tipo "Please translate the following text into X"), lo que sugiere un ajuste supervisado sobre pares de traduccion con plantilla conversacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La conversion a CTranslate2 se realizo con `ct2-transformers-converter` manteniendo bfloat16 como tipo de computo, sin cuantizacion adicional. La model card reporta una evaluacion en FLORES-200 devtest (primeras 400 frases, decodificacion greedy) para la direccion ingles-ucraniano: BLEU 29.86 y chrF 58.89.

## Capacidades

- Traduccion automatica multilingue entre doce idiomas: ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman.
- Traduccion condicionada por prompt de chat: el idioma destino se especifica en el mensaje del usuario.
- Inferencia eficiente mediante CTranslate2 con soporte de CPU y GPU (`device="auto"`, `compute_type="auto"`).
- Decodificacion greedy (`sampling_topk=1`) y generacion por lotes (`generate_batch`).
- Soporte de cuantizacion en tiempo de inferencia a int8 e int8_float16 para reducir el consumo de memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre los doce idiomas soportados, con un runtime CTranslate2 que permite desplegarlo en servidores sin GPU dedicada usando int8.
- Localizacion de interfaces de software: integracion en pipelines de CI/CD para generar cadenas traducidas de aplicaciones, aprovechando la licencia Apache 2.0 y el bajo coste de inferencia en CPU.
- Traduccion de contenido editorial y noticias: el modelo maneja direcciones como ingles-ucraniano con calidad medida (BLEU 29.86 en FLORES-200), adecuada para borradores que luego revisa un editor humano.
- Atencion al cliente multilingue: traduccion en tiempo real de mensajes de soporte entre ingles, arabe, ruso, chino y otros idiomas, con latencia reducida gracias a CTranslate2.
- Procesamiento de corpus academicos y de investigacion: traduccion por lotes de grandes volumenes de texto con `generate_batch`, apropiado para estudios comparativos o creacion de datasets multilingues.
- Subtitulado y transcripcion: traduccion de subtitulos entre pares de idiomas europeos y asiaticos, con la ventaja de que el modelo cabe en infraestructura modesta al usar cuantizacion int8.
- Servicios de traduccion on-premise: despliegue en entornos con requisitos de soberania de datos, ya que los pesos son abiertos y no requieren llamadas a APIs externas.

## Benchmarks y rendimiento

| Evaluacion | Direccion | Dataset | Metrica | Resultado |
|---|---|---|---|---|
| Traduccion | en → uk | FLORES-200 devtest (primeras 400 frases, greedy) | BLEU | 29.86 |
| Traduccion | en → uk | FLORES-200 devtest (primeras 400 frases, greedy) | chrF | 58.89 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 29.5 GB en bfloat16, lo que sugiere un modelo de gran tamano; el peso real de los parametros no se detalla.
- VRAM estimada para inferencia en bfloat16: no disponible con precision; el tamano del repo (29.5 GB) da una referencia del orden de magnitud de memoria necesaria en GPU.
- Con `compute_type="int8"` o `int8_float16` se reduce el consumo de memoria a costa de cierta perdida de precision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio, se requiere una GPU con al menos 32-40 GB de VRAM para bfloat16, o bien usar cuantizacion para GPUs consumer.
- Despliegue: CTranslate2 (>= 4.9.2) con `ctranslate2.Generator`; compatible con CPU y GPU mediante `device="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Marco-MT-Algharb-ct2 | no disponible | no disponible | 12 | Apache 2.0 | CTranslate2 |
| NLLB-200 (Meta) | 600M-54B (segun variante) | 512 tokens | 200 | CC-BY-NC 4.0 (no comercial) | safetensors, CTranslate2 |
| M2M-100 (Meta) | 418M-12B | 1024 tokens | 100 | MIT | safetensors |
| Qwen3 (base) | no disponible | no disponible | multilingue | Apache 2.0 | safetensors |

La comparativa se ofrece a titulo orientativo: no se dispone de datos de rendimiento comparables para Marco-MT-Algharb frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al ser un modelo de traduccion entrenado con datos posiblemente desequilibrados, puede reflejar sesgos de genero, culturales o geopoliticos.
- Riesgo de alucinacion y de traducciones infieles, especialmente en idiomas de bajos recursos como el bhojpuri o el estonio.
- El modelo solo cubre doce idiomas; no se garantiza calidad fuera de las direcciones documentadas.
- La longitud de contexto no esta documentada, lo que limita la traduccion de documentos largos sin segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base ATH-MaaS/Marco-MT-Algharb debe verificarse por si tuviera condiciones adicionales.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores pueden no cargar el modelo correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- La evaluacion reportada se limita a una unica direccion (en → uk) y a 400 frases, lo que no permite extrapolar la calidad al resto de pares de idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordimas/Marco-MT-Algharb-ct2
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-MT-Algharb
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Dataset FLORES-200: https://github.com/facebookresearch/flores
