# lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF es una cuantización en formato GGUF del modelo base nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario lavendercomputing. Se trata de una variante experimental (etiquetada como v3.1) generada mediante un esquema de cuantización propio denominado GSQ40-RCO, orientado a reducir el peso del modelo manteniendo la fidelidad de los pesos originales. El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0.

El modelo está etiquetado como text-generation y soporta únicamente inglés según los metadatos de Hugging Face. La model card es mínima: remite al repositorio original de la serie GSQ-RCO para obtener checksums, evaluaciones y la versión actual recomendada (un GGUF Q2_0 con NVFP4 nativo de 2,75 GB). No se publican detalles sobre arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento en la información disponible.

Su relevancia radica en que ofrece una alternativa cuantizada y ligera para ejecutar el modelo Inkling-2-Mini-Unbound en entornos con recursos limitados mediante llama.cpp y derivados, aunque al tratarse de una cuantización experimental con pocas descargas (275) y sin métricas publicadas, debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ40-RCO (esquema propio del autor); el repositorio original ofrece además Q2_0 + NVFP4 nativo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | nokeepai/Inkling-2-Mini-Unbound |
| Tamano del repositorio | 8,9 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base nokeepai/Inkling-2-Mini-Unbound en la documentación proporcionada: no se indica si es un transformer denso, un modelo MoE, híbrido o SSM, ni el número de capas, cabezas de atención o dimensión oculta. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o instruction tuning.

La única información técnica relevante es que esta variante aplica una cuantización denominada GSQ40-RCO (presumiblemente una cuantización de grupo con escalado y corrección de rango, según la nomenclatura), generada por lavendercomputing sobre el modelo base. La model card indica que la versión v3.1 es experimental y que los checksums y evaluaciones se publican en el repositorio original de la serie GSQ-RCO, no en este. Existe también una versión anterior v2 disponible bajo la etiqueta v2-u575.

## Capacidades

- Generación de texto en inglés, según el pipeline declarado (text-generation).
- No se documentan capacidades específicas de razonamiento, matemáticas, generación de código, visión, audio ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- Capacidades multilingües: únicamente inglés según los metadatos; no se declaran otros idiomas.
- Al ser un GGUF, es compatible con motores de inferencia locales basados en llama.cpp (llama.cpp, Ollama, LM Studio, entre otros), lo que permite ejecución en CPU y GPU.

## Casos de uso

- Inferencia local en equipos de sobremesa: al distribuirse como GGUF de 8,9 GB, el modelo puede cargarse con llama.cpp u Ollama en máquinas con GPU de consumo (por ejemplo, RTX 3090/4090 con 24 GB de VRAM) o incluso en CPU con suficiente RAM, lo que facilita prototipado sin depender de la nube.
- Evaluación de esquemas de cuantización: investigadores interesados en comparar el impacto de GSQ40-RCO frente a otras cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) pueden usar este repositorio como punto de partida para medir perplejidad y calidad de generación.
- Integración en pipelines de generación de texto en inglés: el modelo puede servir como componente de generación en aplicaciones donde el idioma de trabajo sea exclusivamente inglés y el presupuesto de cómputo sea reducido.
- Experimentación con modelos derivados: al estar bajo Apache 2.0, puede utilizarse como base para fine-tuning o destilación en proyectos de investigación que necesiten un modelo ligero en formato GGUF.
- Despliegue en entornos air-gapped: el formato GGUF y la licencia permisiva permiten distribuirlo en infraestructuras sin conexión a internet, siempre que se verifiquen los checksums del repositorio original.
- Benchmarking de motores de inferencia: útil para comparar el rendimiento (tokens por segundo, latencia) de distintos backends (llama.cpp, Ollama, vLLM con soporte GGUF) sobre un mismo artefacto cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio original de la serie GSQ-RCO para consultar las evaluaciones, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 8,9 GB, por lo que se necesitaría al menos esa cantidad de memoria (VRAM o RAM) para cargar los pesos completos, más el overhead del contexto y del motor de inferencia.
- GPU recomendadas: no disponibles. Por el tamaño del artefacto, cabría esperar que funcione en GPU de consumo con 12-24 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090), pero no hay confirmación en la documentación.
- Cabe en GPU de consumo: probablemente sí, en función de la cuantización efectiva de los pesos, aunque no se especifica.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no se conocen los parámetros del modelo base, su contexto ni sus resultados de benchmarks, y la información proporcionada no incluye modelos comparables de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Cuantización experimental GSQ40-RCO |
| Inkling-2-Mini-Unbound (base) | no disponible | no disponible | no disponible | no disponible | Modelo original de nokeepai |
| Inkling-2-Mini-Unbound-GSQ-RCO-GGUF (v3.1 Q2_0 + NVFP4) | no disponible | no disponible | Apache 2.0 | GGUF | Versión recomendada por el autor, 2,75 GB |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo entrenado únicamente en inglés, es probable que presente sesgos propios de los corpus anglosajones, pero no hay evidencia publicada.
- Riesgo de alucinación: no evaluado en la documentación proporcionada.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; no se especifica la longitud de contexto, por lo que no puede asumirse una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia. No obstante, debe verificarse la licencia del modelo base nokeepai/Inkling-2-Mini-Unbound, que no se detalla en la información disponible.
- Cuantización experimental: la model card califica explícitamente la v3.1 como experimental y remite al repositorio original para obtener la versión actual recomendada (Q2_0 + NVFP4 de 2,75 GB). Este repositorio concreto puede estar desactualizado o contener artefactos no verificados.
- Falta de evaluaciones: no hay benchmarks, checksums ni métricas de calidad publicadas en este repositorio, lo que dificulta validar el impacto de la cuantización GSQ40-RCO frente al modelo base.
- Popularidad muy baja: 275 descargas y 0 likes en el momento de la consulta; conviene contrastar con el repositorio principal de la serie antes de adoptarlo.
- Recuento de parámetros sin verificar: el tamaño del repositorio (8,9 GB) no debe usarse para inferir el número de parámetros ni los requisitos de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF
- Repositorio original de la serie GSQ-RCO: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- GGUF recomendado (Q2_0 + NVFP4, 2,75 GB): https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/blob/main/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-u300-Q2Fix-NVFP4-2.75.gguf
- Versión anterior v2 (etiqueta v2-u575): https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
