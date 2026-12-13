# heabsy/Hy4-flash-Uncensored

## Resumen

Hy4-flash-Uncensored es una variante afinada (finetune) del modelo tencent/Hy4-flash, publicada por el usuario heabsy en Hugging Face. Se presenta como una version "abliterated" y "uncensored" del modelo base, es decir, con los mecanismos de rechazo y alineacion de seguridad atenuados o eliminados mediante tecnicas de abliteration. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con aproximadamente 220.000 millones de parametros totales segun los pesos en safetensors.

El modelo esta orientado a generacion de texto y a tareas image-text-to-text, e incorpora capacidades declaradas de razonamiento, tool calling y contexto largo. Los tags indican soporte para ingles, chino y uso multilingue. El repositorio ocupa 440,5 GB, lo que refleja pesos en precision alta (probablemente bf16/fp16) para un modelo de este tamano.

Es relevante en el contexto actual porque combina tres tendencias: modelos MoE de gran escala con activacion dispersa, modelos multimodales con entrada de imagen y modelos "sin censura" que buscan eliminar restricciones de rechazo para usos de investigacion. El acceso esta restringido (gated) y la licencia es propia (heabsy-model-license), no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun tags del modelo base |
| Parametros totales | 220.251.201.958 (aprox. 220 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra concreta) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | heabsy-model-license (licencia propia, "other") |
| Formato de pesos | safetensors |
| Modelo base | tencent/Hy4-flash |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 440,5 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base tencent/Hy4-flash, que por los tags y el nombre corresponde a la familia Hunyuan y emplea un esquema Mixture-of-Experts (tag "moe"). Con 220.000 millones de parametros totales, se trata de un modelo de gran escala con activacion dispersa, aunque el numero de parametros activos por token no se especifica en la informacion disponible.

El proceso de entrenamiento especifico de esta variante no esta documentado en los metadatos: no se indica el volumen de tokens, la composicion del dataset, ni si se aplico RLHF o DPO. Lo que si se declara es el caracter "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a suprimir la direccion de rechazo aprendida durante la alineacion del modelo original. Tampoco se detalla la tecnica concreta de abliteration empleada ni el dataset de calibracion. Las capacidades de razonamiento y tool calling provienen del modelo base y se conservan en el finetune segun los tags.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag "reasoning"), presumiblemente con etiquetas think heredadas del base.
- Tool calling / function calling (tag "tool-calling").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Contexto largo (tag "long-context", sin cifra publicada).
- Multilingue, con soporte declarado de ingles y chino y tag "multilingual".
- Modo "uncensored"/abliterated: menor tendencia a rechazar peticiones.
- Uso en agentes y razonamiento multi-paso, derivado del soporte de tool calling.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo MoE de gran escala tras eliminar los mecanismos de rechazo, comparandolo con el base tencent/Hy4-flash para analizar como se distribuyen las representaciones de seguridad.
- Generacion de codigo en pipelines internos: el soporte de tool calling y contexto largo facilita integrarlo en flujos de CI/CD donde el modelo invoca herramientas externas (linters, ejecutores de tests) y razona sobre la salida.
- Procesamiento de documentos con imagen y texto: al aceptar entrada image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o formularios combinados con texto.
- Asistente conversacional sin filtros para entornos controlados: util en prototipos de investigacion donde se necesita que el modelo no rechace temas sensibles por defecto, siempre con supervision humana.
- Analisis de corpus en ingles y chino: el soporte bilingue permite tareas de resumen, extraccion y clasificacion sobre documentacion tecnica en ambos idiomas.
- Agentes multi-paso: combinando razonamiento y tool calling, puede orquestar tareas que requieren varias llamadas a herramientas y mantener el estado a lo largo de un contexto extenso.
- Evaluacion comparativa de modelos abliterated: sirve como referencia para medir la perdida de capacidades (benchmarks) tras la ablacion frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 220.000 millones de parametros, en bf16/fp16 se requieren del orden de 440 GB de memoria, lo que exige multiples GPU. En cuantizacion de 8 bits rondaria los 220 GB y en 4 bits unos 110-120 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: para precision completa, nodos multi-GPU con A100 80 GB o H100 80 GB (varias unidades). Para cuantizaciones bajas, podria desplegarse en configuraciones de 2-4 GPU de 80 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de forma directa, salvo cuantizaciones extremas no publicadas y con perdida notable de calidad.
- Opciones de despliegue: vLLM o TGI para servir en multi-GPU; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no se listan en el repo. El formato disponible es safetensors para transformers.
- Latencia y throughput: no disponible. Al ser MoE, el throughput dependera del numero de expertos activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored (heabsy) | ~220 mil M (MoE) | no disponible | heabsy-model-license | Gated | Variante abliterated del base |
| tencent/Hy4-flash | ~220 mil M (MoE) | no disponible | no disponible | no disponible | Modelo base original con alineacion |
| Alternativas abliterated de gran escala | variable | variable | variable | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser "uncensored"/abliterated, se reduce la negativa a generar contenido danino, lo que aumenta el riesgo en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de gran escala; la ablacion puede afectar tambien a la calibracion y aumentar respuestas erroneas con alta confianza.
- No se documentan sesgos especificos, pero el modelo base y los datos de entrenamiento pueden introducirlos; no hay evaluacion publicada.
- Idiomas: soporte declarado de ingles y chino; el rendimiento en castellano no esta garantizado ni medido.
- Licencia propia (heabsy-model-license) con acceso restringido: es imprescindible revisar las condiciones antes de cualquier uso comercial, ya que no es una licencia open source estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria del comportamiento real del modelo.
- No se publican cuantizaciones ni datos de parametros activos, lo que dificulta planificar el despliegue.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Hy4-flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
