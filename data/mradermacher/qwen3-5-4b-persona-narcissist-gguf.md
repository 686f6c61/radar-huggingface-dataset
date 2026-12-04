# mradermacher/Qwen3.5-4B-Persona-Narcissist-GGUF

## Resumen

Qwen3.5-4B-Persona-Narcissist-GGUF es la version cuantizada en formato GGUF del modelo drjoshcsimmons/Qwen3.5-4B-Persona-Narcissist, publicada por el cuantizador mradermacher. Se trata de un derivado del modelo base Qwen3.5 de 4B parametros (4.205.751.296 parametros segun safetensors) al que se le ha aplicado una tecnica de modificacion de personalidad mediante "persona neurons", un enfoque de interpretabilidad mecanicista y steering que altera el comportamiento del modelo para que adopte un rasgo de personalidad narcisista.

El modelo no es un lanzamiento oficial de Alibaba/Qwen, sino un experimento de investigacion sobre modificacion de comportamiento en modelos de lenguaje. La etiqueta "persona-neurons" y "steering" indica que se han identificado y manipulado direcciones de activacion internas para inducir el estilo de personalidad deseado, en lugar de recurrir a fine-tuning convencional o a prompts de sistema.

Su relevancia practica es limitada como modelo de produccion: sirve principalmente como herramienta de investigacion para estudiar como se representan los rasgos de personalidad en el espacio de activaciones de un transformer, y como caso de estudio de cuantizacion GGUF de modelos derivados. La version GGUF facilita su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer decoder-only de 4.2 mil millones de parametros. Sobre esa base, el autor drjoshcsimmons aplico una modificacion de "persona neurons" enmarcada en interpretabilidad mecanicista y steering. Este enfoque consiste en localizar neuronas o direcciones de activacion asociadas a un rasgo de personalidad concreto (en este caso, narcisismo) y ajustarlas para que el modelo manifieste ese comportamiento de forma consistente. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La contribucion de mradermacher es exclusivamente de cuantizacion: convierte los pesos safetensors del modelo base a formato GGUF en multiples niveles de precision (de Q2_K a f16), incluyendo variantes IQ. No hay reentrenamiento ni modificacion de pesos mas alla de la perdida de precision inherente a la cuantizacion. La model card indica que existen cuantizaciones ponderadas/imatrix en un repositorio separado (sufijo i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles con un estilo de personalidad narcisista inducido.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B (no verificados en esta ficha).
- Capacidad de servir como sujeto de experimentos de interpretabilidad mecanicista y steering.
- Ejecucion local en CPU y GPU mediante llama.cpp y ecosistema GGUF.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card; el resto no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar el modelo para estudiar como se codifica un rasgo de personalidad en las activaciones y comparar con el modelo base sin modificar, midiendo diferencias en logits y representaciones internas.
- Experimentos de steering y control de comportamiento: servir como referencia para validar tecnicas de modificacion de activaciones en modelos de 4B, comparando la eficacia del steering frente a fine-tuning o prompting.
- Evaluacion de robustez de la cuantizacion: comparar como las distintas cuantizaciones (Q2_K a Q8_0) preservan o degradan el rasgo de personalidad inducido, util para estudiar la sensibilidad de las modificaciones de steering a la perdida de precision.
- Generacion de personajes en prototipos creativos: en entornos controlados de escritura o roleplay, el modelo puede producir dialogos con un tono narcisista coherente, aunque su uso en produccion requiere validacion etica.
- Docencia y divulgacion: ejemplo practico de como un modelo open source puede modificarse a nivel de neuronas y distribuirse en formato GGUF para demostraciones en clase o talleres.
- Pruebas de pipelines GGUF: banco de pruebas para validar la integracion de modelos derivados en llama.cpp, Ollama o servidores compatibles con endpoints, dado que la model card menciona compatibilidad con endpoints.
- Analisis de sesgos: estudiar como un rasgo de personalidad inducido interactua con sesgos preexistentes del modelo base en tareas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,5 GB (f16), segun los tamanos de archivo indicados en la model card.
- Cuantizaciones recomendadas por el autor: Q4_K_S y Q4_K_M (2,7-2,8 GB), descritas como "fast, recommended"; Q8_0 (4,6 GB) como mejor calidad rapida.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM puede ejecutar las cuantizaciones Q4-Q8; una RTX 3060 de 12 GB o superior permite f16 con holgura. Para A100/H100 no hay datos especificos, pero el modelo es sobradamente pequeno para ellas.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM en cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (mencionado en los tags); el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Persona-Narcissist-GGUF | 4,2B | no disponible | no disponible | GGUF | Derivado con steering de personalidad |
| Qwen3.5-4B (base) | 4,2B | no disponible | no disponible | safetensors | Modelo original sin modificacion de personalidad |
| drjoshcsimmons/Qwen3.5-4B-Persona-Narcissist | 4,2B | no disponible | no disponible | safetensors | Version sin cuantizar del mismo derivado |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4,2B | no disponible | no disponible | GGUF | Alternativas sin modificacion de personalidad |

La comparativa se limita a variantes del mismo linaje porque no se dispone de datos de rendimiento ni de modelos comparables de la misma categoria (modelos con steering de personalidad) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el rasgo de personalidad narcisista es intencionado y puede producir respuestas manipuladoras, grandilocuentes o socialmente inapropiadas; no debe desplegarse en atencion al cliente ni en interacciones con usuarios reales sin salvaguardas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base y del derivado antes de cualquier uso productivo.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin consultar la model card del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 4B; la modificacion de personalidad puede agravar la generacion de afirmaciones exageradas o falsas sobre si mismo.
- Sesgos: el steering de personalidad puede interactuar con sesgos del modelo base de forma no documentada; se recomienda evaluacion especifica antes de cualquier uso.
- Cuantizacion: las variantes Q2_K y Q3 pueden degradar notablemente el comportamiento inducido; el autor recomienda Q4 o superior.
- Sin benchmarks: no hay datos publicados que permitan comparar su rendimiento con alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Narcissist-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/drjoshcsimmons/Qwen3.5-4B-Persona-Narcissist
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Narcissist-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-Persona-Narcissist-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
