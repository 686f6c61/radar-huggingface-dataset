# KhalilSid2000/darija-atlas9b-pilote-v2

## Resumen

`KhalilSid2000/darija-atlas9b-pilote-v2` es un adaptador LoRA publicado en Hugging Face que se monta sobre el modelo base `MBZUAI-Paris/Atlas-Chat-9B`, un modelo de 9.000 millones de parametros desarrollado por MBZUAI (Universidad Mohammed bin Zayed de Inteligencia Artificial) y Paris. El nombre del repositorio sugiere un ajuste orientado a darija (arabe marroqui), aunque no hay documentacion en la model card que lo confirme de forma explicita.

Se trata de un adaptador ligero (0,2 GB en el repositorio) distribuido en formato PEFT/safetensors, lo que implica que no es un modelo autonomo: requiere descargar el modelo base y cargar el adaptador encima. Su relevancia es limitada por ahora, ya que acumula 0 descargas y 0 likes, la model card es la plantilla por defecto de Hugging Face sin rellenar y no se han publicado datos de entrenamiento, licencia ni evaluaciones.

Para un desarrollador o investigador, este repositorio es util solo si se quiere reproducir o inspeccionar un ajuste LoRA sobre Atlas-Chat-9B; no hay evidencia publicada de calidad, cobertura linguistica real ni condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer; arquitectura del adaptador no disponible |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; el modelo base Atlas-Chat-9B tiene 9.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin especificar en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base, no documentada) |
| Idiomas soportados | No disponibles (el nombre del repo sugiere darija, sin confirmar en la documentacion) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango disenado para aplicarse sobre `MBZUAI-Paris/Atlas-Chat-9B`. Los tags del repositorio confirman la libreria `peft`, el tipo de adaptador `lora`, la tarea `text-generation` y la referencia al modelo base mediante `base_model:adapter:MBZUAI-Paris/Atlas-Chat-9B`. El tamano del repositorio (0,2 GB) es coherente con pesos de adaptador en precision habitual (bf16/fp16) para un modelo de 9B, no con un modelo completo.

La model card no documenta datos de entrenamiento: no indica corpora, numero de tokens, si se empleo RLHF, DPO u otra alineacion, ni los hiperparametros del ajuste (rango LoRA, alpha, tasa de aprendizaje, epocas). Tampoco se especifica si el entrenamiento se hizo solo en textos en darija o con mezcla multilingue. Unica senal tecnica adicional: la seccion de versiones de framework indica PEFT 0.22.0, y los tags incluyen la referencia arXiv 1910.09700, que es el paper del calculador de impacto medioambiental citado en la plantilla, no un paper del modelo.

## Capacidades

- Generacion de texto condicionada al comportamiento heredado de `MBZUAI-Paris/Atlas-Chat-9B`; capacidades especificas del adaptador no documentadas.
- Ajuste presumiblemente orientado a darija (arabe marroqui), inferido del nombre del repositorio y no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la lista de idiomas del repositorio figura vacia.
- Modo vision, audio o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de adaptadores LoRA sobre Atlas-Chat-9B: cargar el adaptador con `PeftModel` y comparar la salida frente al modelo base para medir si el ajuste produce mejoras en darija.
- Prototipado de asistentes conversacionales en arabe marroqui: usar el par base + adaptador como punto de partida experimental en dialogos de atencion al cliente, siempre que se valide antes con hablantes nativos.
- Investigacion academica sobre adaptacion linguistica de bajo coste: este repositorio sirve como ejemplo reproducible de un ajuste PEFT sobre un modelo de 9B sin publicar el checkpoint completo.
- Generacion de contenido en ambito educativo marroqui (explicaciones, ejercicios): potencialmente util si el ajuste produce darija de calidad, aunque no hay evaluaciones que lo respalden.
- Base para un ajuste posterior: al ser un adaptador ligero, puede servir como punto de partida para iterar con mas datos de darija o convertir el adaptador a GGUF para inferencia en local junto al modelo base.
- Analisis de artefactos PEFT para auditoria de pipelines: inspeccionar el `adapter_config.json` y los safetensors para verificar rangos, modulos objetivo y compatibilidad con la version 0.22.0 de PEFT en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el modelo base `MBZUAI-Paris/Atlas-Chat-9B`. En bf16, un modelo de 9B requiere aproximadamente 18 GB de VRAM de pesos, mas overhead de KV cache y activaciones (del orden de 2-6 GB adicionales segun longitud de contexto y batch). El adaptador LoRA suma un sobrecoste minimo (0,2 GB en disco, inferior en memoria).
- GPU recomendadas para bf16: NVIDIA A100 40 GB, H100, L40S o dos GPU de 24 GB con sharding. En cuantizacion de 8 bits cabe en una A10G/L4 de 24 GB con margen; en 4 bits puede caber en GPU de 16-24 GB.
- GPU consumer: viable en RTX 4090 (24 GB) en bf16 ajustado o en cuantizacion de 8/4 bits; en RTX 4080/3090 (16-24 GB) requeriria cuantizacion. En GPU de 12 GB (RTX 3060/4070) solo con cuantizacion agresiva a 4 bits del modelo base.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador; para servir en produccion, fusionar el adaptador en el modelo base y desplegar con vLLM o Text Generation Inference (TGI). Alternativa en local: fusionar y convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas para este adaptador ni para el modelo base en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhalilSid2000/darija-atlas9b-pilote-v2 (adaptador sobre Atlas-Chat-9B) | Adaptador LoRA sobre modelo base de 9B | No disponible | No disponible | No disponible | Publico en HF, 0 descargas |
| MBZUAI-Paris/Atlas-Chat-9B (modelo base) | 9B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Publico en HF |
| Otros modelos en darija: no disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa es limitada porque la informacion proporcionada no incluye fichas de modelos competidores ni datos de rendimiento.

## Limitaciones y advertencias

- La model card es la plantilla por defecto de Hugging Face; no hay documentacion de entrenamiento, datos, hiperparametros ni evaluaciones, lo que impide auditar el comportamiento del adaptador.
- No se declara licencia. Usar el modelo en produccion o con fines comerciales requiere consultar primero la licencia del modelo base `MBZUAI-Paris/Atlas-Chat-9B`, que condiciona la del adaptador.
- No se declaran idiomas soportados. Aunque el nombre del repositorio indica darija, no hay validacion publicada de la calidad linguistica ni de cobertura de variantes dialectales.
- Riesgo de alucinacion no evaluado: no hay mediciones de precisión factual ni comparativas con el modelo base sin adaptador.
- Posible sobreajuste o deriva de estilo: al ser un adaptador LoRA de bajo rango sin datos publicados, puede degradar capacidades generales del modelo base (codigo, matematicas, otros idiomas) si el entrenamiento se concentro en un unico dominio.
- Advertencia de trazabilidad: 0 descargas, 0 likes y publicacion reciente (creado y actualizado el mismo dia) sugieren un artefacto experimental sin validacion comunitaria.
- Etiquetas think: no se especifica si el modelo base o el adaptador requieren plantillas de chat con etiquetas think; revisar la model card de Atlas-Chat-9B antes de construir prompts.
- Recomendacion operativa: fusionar el adaptador en el modelo base y comparar salidas contra el base sin adaptador en un conjunto de pruebas propio antes de cualquier uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KhalilSid2000/darija-atlas9b-pilote-v2
- Modelo base: https://huggingface.co/MBZUAI-Paris/Atlas-Chat-9B
- Paper del calculador de impacto mediambiental citado en la plantilla: https://arxiv.org/abs/1910.09700
- Calculador de impacto ML: https://mlco2.github.io/impact#compute
- Documentacion de PEFT: no disponible en la informacion proporcionada
- Repositorio de codigo, demo o paper del adaptador: no disponibles en la informacion proporcionada
