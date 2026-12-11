# eduardoworrel/Jurema-7B-LGPD-LoRA

## Resumen

Jurema-7B-LGPD-LoRA es un adaptador LoRA (PEFT) publicado por el usuario eduardoworrel sobre el modelo base Jurema-br/Jurema-7B, un transformer de 7.000 millones de parametros. El adaptador esta especializado en la clasificacion de textos relacionados con politicas de privacidad y cumplimiento de la LGPD (Lei Geral de Protecao de Dados, la ley brasilena de proteccion de datos), con soporte para portugues e ingles. El repositorio tiene un tamano de 0,2 GB, coherente con un adaptador de bajo rango que no replica los pesos completos del modelo base.

La propuesta tecnica del autor combina un "pointer head" con un enfoque de "system-1" y "typed-decisions": en lugar de generar texto libre, el adaptador produce decisiones tipadas sobre fragmentos de politica de privacidad, lo que lo orienta a tareas de clasificacion y extraccion estructurada mas que a generacion abierta. El pipeline declarado en Hugging Face es text-classification y los tags incluyen privacy-policy, lgpd, pointer-head, system-1 y typed-decisions, lo que delimita claramente su dominio de aplicacion.

El modelo es relevante para equipos de cumplimiento normativo y legal tech que necesiten automatizar la revision de politicas de privacidad en portugues, un idioma con menos cobertura en herramientas de clasificacion especializadas. La licencia es CC-BY-4.0 y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El numero de descargas (4) y de likes (1) indica que se trata de una publicacion muy reciente y de adopcion todavia marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Jurema-br/Jurema-7B |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Jurema-br/Jurema-7B, un transformer decoder-only de 7.000 millones de parametros, mediante Low-Rank Adaptation (LoRA). Los pesos distribuidos son unicamente los del adaptador (0,2 GB), no los del modelo base, por lo que la inferencia requiere cargar Jurema-7B y aplicar el adaptador con la libreria PEFT. Los tags pointer-head, system-1 y typed-decisions sugieren una cabeza de prediccion de punteros sobre el texto de entrada y una formulacion de la tarea como decision tipada de baja latencia (estilo "system-1"), en lugar de razonamiento multi-paso generativo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del proceso de ajuste. El unico dato documental es la referencia arXiv:2611.15302 incluida en los tags del repositorio, que presumiblemente describe el metodo, pero su contenido no se ha proporcionado.

## Capacidades

- Clasificacion de textos de politicas de privacidad en portugues e ingles, orientada a identificar clausulas y categorias relevantes para la LGPD.
- Decisiones tipadas (typed-decisions) sobre fragmentos de texto, en lugar de generacion libre.
- Uso de pointer head para senalar tramos concretos del texto de entrada.
- Enfoque "system-1": inferencia directa de baja latencia, sin cadena de razonamiento explicita.
- Soporte bilingue portugues-ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Revision automatizada de politicas de privacidad: el adaptador clasifica secciones de una politica y senala con pointer head los fragmentos que abordan bases legales, derechos del titular o transferencias internacionales, agilizando la revision de cumplimiento LGPD.
- Auditoria de contratos y avisos de privacidad en portugues: integrado en un pipeline de extraccion, permite etiquetar clausulas y priorizar las que requieren revision humana.
- Enriquecimiento de bases de datos de cumplimiento: clasificar grandes volumenes de documentos legales para poblar un registro de tratamientos o un inventario de datos personales.
- Filtrado previo en plataformas de atencion al ciudadano: detectar consultas o documentos que tratan sobre proteccion de datos y enrutarlos al equipo legal correspondiente.
- Cumplimiento en entornos bilingues Brasil-Internacional: al soportar pt y en, permite procesar politicas de empresas multinacionales que publican versiones en ambos idiomas.
- Investigacion academica en NLP juridico: servir como baseline especializado para experimentos de clasificacion de politicas de privacidad y comparacion con modelos genericos.
- Deteccion de riesgos en due diligence: marcar secciones de una politica que puedan incumplir requisitos de la LGPD antes de una fusion o adquisicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0,2 GB; el requisito real lo determina el modelo base Jurema-7B.
- Inferencia en FP16 del modelo base: aproximadamente 14 GB de VRAM, mas overhead de activaciones y del adaptador.
- Cuantizacion a 8 bits: en torno a 8 GB de VRAM; a 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para despliegue de alta concurrencia en FP16; RTX 4090 (24 GB) o A10G (24 GB) para FP16 en una sola GPU; RTX 3090/4090 con cuantizacion 4-8 bits para entornos de desarrollo.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) si se aplica cuantizacion de 4 u 8 bits al modelo base.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama con el adaptador convertido a GGUF, o transformers + PEFT para prototipado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Jurema-7B-LGPD-LoRA | 7B (base) + LoRA | no disponible | Clasificacion LGPD con pointer head | CC-BY-4.0 | Gated |
| Jurema-br/Jurema-7B | 7B | no disponible | Modelo base generico en portugues | no disponible | Publico |
| Modelos legales BERT portugueses (p. ej. juridicos) | 100-500M | 512 | Clasificacion/extraccion legal | variable | Publico |

La comparacion con alternativas especializadas en clasificacion legal en portugues es limitada porque no se han publicado metricas del adaptador que permitan contrastar rendimiento. Frente al modelo base, la ventaja es la especializacion en la tarea LGPD; frente a clasificadores BERT, la ventaja potencial es mayor capacidad semantica a costa de mas recursos.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del repositorio en Hugging Face para descargar los pesos.
- Solo se distribuye el adaptador; es imprescindible descargar y cargar Jurema-br/Jurema-7B, lo que multiplica los requisitos de hardware.
- No hay informacion publica sobre el dataset de entrenamiento, por lo que no se puede evaluar el sesgo ni la representatividad de las categorias aprendidas.
- Riesgo de alucinacion y de falsos positivos/negativos en la clasificacion: no debe usarse como sustituto de la revision legal humana.
- Cobertura limitada a portugues e ingles; otros idiomas no estan soportados.
- El enfoque "system-1" y de decisiones tipadas puede ser menos adecuado para tareas que requieran razonamiento complejo o explicaciones.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Jurema-7B, cuya licencia no se detalla en la informacion disponible.
- Adopcion muy baja (4 descargas, 1 like) y publicacion reciente: no hay validacion independiente del rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/Jurema-7B-LGPD-LoRA
- Modelo base: https://huggingface.co/Jurema-br/Jurema-7B
- Referencia arXiv citada en los tags: arxiv:2611.15302 (no se ha verificado el contenido)
