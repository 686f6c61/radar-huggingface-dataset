# mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un modelo multimodal de generacion de imagenes a partir de texto (pipeline text-to-image), derivado del modelo base Qwen4-MoE y post-entrenado por el usuario master-is-six. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para llama.cpp. El modelo esta disenado especificamente para la generacion de prompts detallados orientados a motores de sintesis de imagen como NovelAI (NAI5), Krea, Anima y Moss-Image, ademas de la composicion de layouts de comic.

La arquitectura es un transformer con mezcla de expertos (MoE) bajo la familia Qwen4, con 55.518.065.792 parametros totales segun los pesos en safetensors y una designacion comercial de "35B-A3B" que sugiere aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token. El modelo ha sido sometido a un post-entrenamiento con SFT (supervised fine-tuning) y se distribuye sin filtros de censura, lo que lo hace relevante para flujos creativos que requieren libertad expresiva en la generacion de prompts.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y los idiomas declarados son ingles y chino. El repositorio ocupa 406,9 GB e incluye 13 cuantizaciones GGUF estaticas mas dos ficheros mmproj para el componente multimodal, lo que facilita el despliegue en hardware de consumo mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE), multimodal |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | ~3 B (designacion 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-MoE, una mezcla de expertos con 55,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Incorpora un componente multimodal (ficheros mmproj en GGUF) que permite procesar entradas de imagen ademas de texto, coherente con su etiquetado como modelo multimodal y su uso en generacion de imagenes.

El post-entrenamiento incluye una fase de SFT (supervised fine-tuning) sobre el modelo base Qwen4, orientada especificamente a la generacion de prompts para motores de sintesis de imagen (NovelAI NAI5, Krea, Anima, Moss-Image) y a la composicion de layouts de comic. El autor declara el modelo como "uncensored", lo que implica la ausencia de alineamiento restrictivo en las respuestas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de prompts detallados y estructurados para motores text-to-image (NovelAI, Krea, Anima, Moss-Image).
- Composicion de layouts de comic y descripcion de escenas multi-panel.
- Procesamiento multimodal de entrada gracias al componente mmproj (vision).
- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos para construir prompts complejos con atributos de estilo, iluminacion y composicion.
- Capacidad de "enhanced reference": enriquecimiento de referencias visuales o descripciones base.
- Modo sin censura que permite tematicas creativas sin filtros de contenido.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Generacion automatizada de prompts para NovelAI: el modelo transforma una idea breve en un prompt largo y detallado con etiquetas de estilo, pesos y negativos, adecuado para pipelines de generacion de ilustracion anime.
- Composicion de layouts de comic: dado un guion, el modelo produce descripciones panel a panel con encuadre, personajes y fondo, integrable en herramientas de maquetacion.
- Enriquecimiento de referencias visuales: a partir de una imagen de entrada (via mmproj) el modelo genera una descripcion textual enriquecida que sirve como prompt para Krea o Anima.
- Asistente creativo para artistas: conversacion multi-turno para iterar sobre un concepto visual, ajustando estilo e iluminacion hasta obtener el prompt definitivo.
- Generacion de descripciones para catalogos de imagen: producir metadatos textuales ricos para bancos de imagenes o datasets de entrenamiento de modelos de difusion.
- Prototipado rapido de ideas visuales: dado que corre en GGUF sobre hardware de consumo, permite iterar localmente sin depender de APIs de pago.
- Localizacion de prompts entre ingles y chino: traduccion y adaptacion cultural de descripciones visuales para comunidades de habla china.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~25,3 GB (Q2_K) hasta ~59,5 GB (Q8_0); la cuantizacion recomendada Q4_K_M ocupa ~36,1 GB.
- El componente multimodal anade 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); RTX 4090 (24 GB) solo admite Q2_K con offloading parcial o requiere CPU+GPU hibrido.
- En consumer GPU: posible con Q2_K en RTX 4090/3090 con offloading de capas a RAM; el resto de cuantizaciones exigen multiples GPU o mucha RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base admite transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (este) | 55,5 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en prompts text-to-image, sin censura |
| Qwen4-MoE base | no disponible | no disponible | no disponible | safetensors | Modelo fundacional del que deriva |
| Modelos de prompt-engineering genericos | variable | variable | variable | variable | No especializados en motores de imagen concretos |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o para adultos sin filtros; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion en la generacion de prompts: puede inventar etiquetas o sintaxis no validas para el motor de imagen destino.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificacion empirica.
- El repo de 406,9 GB exige espacio de almacenamiento considerable y descargas por partes.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y de las politicas del motor de imagen destino.
- No se documenta soporte de tool calling, lo que limita su integracion en agentes automatizados.
- El etiquetado "35B-A3B" no coincide exactamente con los 55,5 B totales en safetensors; conviene verificar la configuracion real antes de dimensionar infraestructura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Cuantizaciones i1 (weighted/imatrix): https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
