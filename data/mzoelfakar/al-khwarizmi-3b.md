# mzoelfakar/Al-Khwarizmi-3B

## Resumen

Al-Khwarizmi-3B es un ajuste fino de HuggingFaceTB/SmolLM3-3B-Base, desarrollado por el usuario mzoelfakar, orientado a la resolucion de problemas matematicos de primaria y secundaria (word problems) con razonamiento paso a paso. El modelo toma su nombre de Muhammad al-Khwarizmi, matematico del siglo IX del que deriva la palabra "algoritmo", y se presenta como un tutor matematico conversacional.

El entrenamiento se realizo en tres etapas sucesivas: un ajuste fino completo sobre el conjunto `main` de GSM8K, dos pasadas de LoRA sobre el GSM8K completo (estilos `main` y `socratic`), y una etapa final de DPO con un dataset multilingue propio para favorecer respuestas razonadas frente a respuestas escuetas. El modelo declara soporte para nueve idiomas (ingles, arabe, frances, espanol, aleman, italiano, portugues, chino y ruso) y se distribuye bajo licencia Apache 2.0, con una version GGUF cuantizada en un repositorio separado.

Su relevancia practica reside en que demuestra un pipeline de alineacion reproducible sobre un modelo base de 3B, con metricas de validacion documentadas y una cuantizacion de 4 bits que reduce el peso a 1,92 GB manteniendo el 97% de la precision del modelo completo en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B-Base); detalles internos no disponibles |
| Parametros totales | 3B (segun el nombre del modelo y el modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, i1-Q4_K_M (GGUF) |
| Idiomas soportados | en, ar, fr, es, de, it, pt, zh, ru (segun la model card; el campo `language` de los metadatos solo lista `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer de 3B parametros. Sobre esa base se aplico un pipeline de tres fases documentado en la model card:

- **Fase 1, ajuste fino completo:** 1.000 muestras del split `main` de OpenAI/GSM8K con particion 90/10 train/val, 450 pasos (1 epoca), learning rate 5e-5 con schedule coseno. Perdida de validacion final 0,569 y precision del 84,75%.
- **Fase 2, LoRA:** r=16 sobre todos los modulos lineales, GSM8K completo (estilos `main` y `socratic`), 3.550 pasos combinados en dos pasadas con los estilos intercambiados para que cada problema se viera en ambos formatos. Perdida de validacion 0,462 y precision del 87,21%.
- **Fase 3, DPO:** LoRA con r=16, alpha=32, capas objetivo q_proj, k_proj, v_proj y o_proj, beta=0,5. Dataset `mzoelfakar/Mini-GSM8K-Multilingual-Alignment` con 480 muestras, 30 pasos (1 epoca), learning rate pico 2e-5. Las respuestas "chosen" contienen pasos explicados y las "rejected" solo digitos sin explicacion. La reward accuracy reportada es del 100%.

La perdida de validacion se redujo aproximadamente un 19% a lo largo del pipeline (de 0,678 a 0,462) sin senales de sobreajuste segun el autor. No se documentan innovaciones arquitectonicas propias: el trabajo es integramente de ajuste fino y alineacion.

## Capacidades

- Generacion de texto conversacional orientada a la resolucion de problemas matematicos verbales con razonamiento paso a paso.
- Razonamiento matematico de nivel escolar (aritmetica, problemas de varios pasos), entrenado sobre GSM8K en estilos `main` y `socratic`.
- Capacidad multilingue declarada en nueve idiomas, reforzada mediante la etapa de DPO con el dataset multilingue de alineacion.
- Formato de chat instructivo heredado del pipeline de ajuste (no se detallan plantillas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso fuera del dominio matematico: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- **Tutoria matematica escolar:** el modelo genera explicaciones paso a paso de problemas verbales, y la etapa de DPO penaliza explicitamente las respuestas que solo dan el resultado numerico, lo que lo hace adecuado para uso educativo donde se valora el procedimiento.
- **Asistente de refuerzo en nueve idiomas:** la alineacion multilingue permite atender consultas matematicas en espanol, arabe, frances, aleman, italiano, portugues, chino y ruso, util en plataformas educativas con alumnado plurilingue.
- **Generacion de ejercicios resueltos:** puede producir soluciones detalladas para bancos de problemas, aprovechando los estilos `main` y `socratic` vistos durante el entrenamiento.
- **Despliegue en dispositivos con recursos limitados:** la variante GGUF i1-Q4_K_M de 1,92 GB permite ejecutar el modelo en CPU o en GPU de consumo con llama.cpp u Ollama, manteniendo el 97% de la precision GSM8K del modelo completo.
- **Evaluacion de pipelines de alineacion:** el repositorio documenta perdidas, precision y reward accuracy por etapa, por lo que sirve como referencia reproducible para quien disene pipelines DPO/LoRA sobre modelos de 3B.
- **Integracion en aplicaciones de chat con TGI:** el modelo esta etiquetado para text-generation-inference y se distribuye en safetensors, lo que facilita su servicio detras de una API compatible con OpenAI en infraestructura propia.

## Benchmarks y rendimiento

Resultados de GSM8K (0-shot) por variante, segun la model card:

| Variante | Tamano | GSM8K (0-shot) | Recuperacion | Notas |
|---|---|---|---|---|
| BF16 | 6,16 GB | 62,9% | N/A | Modelo completo |
| Q8_0 | 3,28 GB | 61,3% | 97,4% | Cuantizacion de 8 bits |
| i1-Q4_K_M | 1,92 GB | 61,0% | 97,0% | Cuantizacion de 4 bits con imatrix |

Metricas de entrenamiento: precision media de tokens del 87,21% en validacion retenida (frente al 84,75% tras el ajuste fino completo y el 82,4% en el primer checkpoint); perdida de validacion de 0,678 a 0,462; reward accuracy del 100% en la etapa DPO.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** aproximadamente 6,16 GB en BF16 (peso del modelo completo segun la model card); 3,28 GB en Q8_0; 1,92 GB en i1-Q4_K_M.
- **GPU recomendadas:** no disponibles de forma explicita; por tamano, el modelo en BF16 cabe en GPU de 8 GB o superiores, y las cuantizaciones GGUF permiten ejecucion en CPU y GPU de consumo.
- **GPU de consumo:** si, cabe en tarjetas consumer de 8 GB en BF16 y en tarjetas de 4 GB o menos con la cuantizacion Q4_K_M.
- **Opciones de despliegue:** text-generation-inference (etiqueta del repositorio), llama.cpp y Ollama para GGUF, y frameworks estandar de Hugging Face para safetensors.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Al-Khwarizmi-3B | 3B | no disponible | 62,9% (BF16, 0-shot) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SmolLM3-3B-Base (modelo base) | 3B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de 3B especializadas en matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a su propio modelo base y frente a sus propias cuantizaciones; no hay datos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se limita a GSM8K (problemas de nivel escolar) y a un dataset de alineacion de 480 muestras; no hay evidencia de generalizacion a matematicas superiores ni a tareas fuera del dominio.
- El campo `language` de los metadatos de Hugging Face solo lista `en`, aunque la model card declara nueve idiomas; conviene validar el rendimiento real en cada idioma antes de usarlo en produccion.
- Riesgo de alucinacion en problemas fuera de la distribucion de GSM8K: no se han publicado evaluaciones de robustez ni de calibracion.
- El modelo tiene 52 descargas y 1 like en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni se documentan sesgos conocidos.
- El alcance del recuento de parametros no esta verificado; el tamano de 3B procede del nombre del modelo y del modelo base.

## Enlaces

- Repositorio principal: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B
- Repositorio GGUF: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B-GGUF
- Dataset de alineacion: https://huggingface.co/datasets/mzoelfakar/Mini-GSM8K-Multilingual-Alignment
- Notebook de chat en Colab: https://colab.research.google.com/github/mzoelfakar/Al-Khwarizmi-3B/blob/main/Al-Khwarizmi-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
