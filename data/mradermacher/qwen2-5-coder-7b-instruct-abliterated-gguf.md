# mradermacher/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct-abliterated-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo Qwen2.5-Coder-7B-Instruct-abliterated, publicado por el usuario mradermacher. El modelo original es un derivado del Qwen2.5-Coder-7B-Instruct de Alibaba, al que se le ha aplicado la tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir los filtros de seguridad y el comportamiento de negativa, dando lugar a una variante "uncensored". Este repositorio concreto no entrena ni modifica el modelo: empaqueta el modelo base en multiples niveles de cuantizacion GGUF para su uso con llama.cpp y herramientas derivadas.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parametros totales segun los safetensors del modelo base, y esta especializado en tareas de generacion de codigo, razonamiento programatico y conversacion tecnica. La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de codigo de 7B en hardware de consumo, con cuantizaciones que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), y con licencia Apache 2.0 que permite uso comercial.

La fecha de creacion del repositorio es octubre de 2024 y la ultima actualizacion registrada es de diciembre de 2026, lo que indica mantenimiento continuado del catalogo de cuantizaciones. El autor mantiene ademas una variante con cuantizaciones ponderadas/imatrix en un repositorio separado, orientada a mejor calidad por bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 entrenado por Alibaba sobre un corpus orientado a codigo y texto tecnico. Sobre esa base, el autor huihui-ai aplico abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Este repositorio de mradermacher no reentrena el modelo: realiza la conversion a formato GGUF y genera las distintas cuantizaciones (estaticas en este repo, ponderadas/imatrix en el repo i1). Las cuantizaciones IQ emplean imatrix para mejorar la calidad por bit; el autor indica que IQ3_S supera a Q3_K* en su grafica de perplejidad. No se documentan innovaciones adicionales de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion y explicacion de codigo, dada la base Qwen2.5-Coder.
- Razonamiento programatico y resolucion de problemas tecnicos.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones por filtros de seguridad.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante abliterated.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (en); no se confirman otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y explicar fragmentos de codigo en ingles, ejecutable en un portatil con GPU de consumo usando la cuantizacion Q4_K_M (4,8 GB).
- Autocompletado y refactorizacion en editores: integrable via llama.cpp u Ollama para sugerencias de codigo en tiempo real, con latencia baja gracias al tamano de 7B y cuantizaciones Q4/Q5.
- Generacion de documentacion tecnica: redaccion de docstrings, READMEs y comentarios de codigo, aprovechando su especializacion en codigo.
- Chatbot tecnico interno sin filtros de rechazo: util en entornos controlados donde se necesita que el modelo no bloquee consultas tecnicas legitimas (por ejemplo, analisis de seguridad ofensiva autorizado).
- Prototipado rapido de pipelines de NLP: al ser compatible con transformers y GGUF, permite experimentar en estaciones de trabajo sin GPU de datacenter.
- Educacion y formacion en programacion: explicacion de conceptos y correccion de ejercicios en ingles, con despliegue en hardware modesto.
- Pruebas de robustez y evaluacion de sesgos: la variante abliterated sirve para estudiar el efecto de eliminar direcciones de rechazo en el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo se aporta una grafica de perplejidad para comparar tipos de cuantizacion de baja calidad.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100/H100 solo si se necesita throughput elevado o contexto muy largo.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; Q4_K_M es la opcion recomendada por el autor por equilibrio velocidad/calidad.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI mediante llama.cpp server. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-abliterated-GGUF (este) | 7,6B | no disponible | Apache 2.0 | GGUF | Variante uncensored, cuantizaciones multiples |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6B | no disponible | Apache 2.0 | safetensors, GGUF | Con filtros de seguridad; referencia de calidad |
| Qwen2.5-Coder-7B-Instruct-abliterated (base de este repo) | 7,6B | no disponible | Apache 2.0 | safetensors | Modelo abliterated sin cuantizar |
| Otros modelos de codigo 7B (p. ej. CodeLlama-7B) | ~6,7B | no disponible | licencia propia | safetensors, GGUF | Alternativa de la misma categoria; no se dispone de datos comparativos en esta informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- La abliteration reduce los filtros de rechazo, lo que puede producir contenido inapropiado, peligroso o sesgado; no se recomienda su despliegue publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en codigo y hechos tecnicos; requiere validacion humana.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no confirmada en esta ficha; verificar en el modelo base antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base (Alibaba) y el de la abliteration (huihui-ai) deben ser citados segun sus terminos.
- El repositorio pesa 78,6 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- La fecha de actualizacion (2026) sugiere posible mantenimiento, pero no se documentan cambios funcionales en la model card.
- No se confirman capacidades de tool calling ni de agente para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
- Licencia del modelo base: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated/blob/main/LICENSE
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen2.5-Coder-7B-Instruct-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
