# Gydeai/complaint-classifier-us-cfpb-GGUF

## Resumen

Gydeai/complaint-classifier-us-cfpb-GGUF es la distribucion en formato GGUF del modelo Gyde Complaint Classifier `us-cfpb`, un fine-tune de Qwen3-8B especializado en clasificar reclamaciones de consumidores de servicios financieros segun la taxonomia del CFPB (Consumer Financial Protection Bureau) de Estados Unidos. El modelo asigna a cada reclamacion un producto (10 categorias posibles) y un problema o issue (82 categorias), devolviendo la respuesta como un unico objeto JSON. Lo desarrolla Gyde (gyde.ai) y se publica bajo licencia Apache-2.0.

El modelo parte de la arquitectura Qwen3-8B, un transformer denso de 8.190.735.360 parametros, y se ha adaptado mediante un LoRA que se fusiona en los pesos base, de modo que los ficheros GGUF son autocontenidos y funcionan directamente en llama.cpp y herramientas compatibles. No es un modelo generativo de proposito general: su funcion es una tarea de clasificacion estructurada dentro del dominio financiero estadounidense, en ingles.

La relevancia practica esta en que ofrece una alternativa ejecutable en local (incluso en GPU de consumo) para el triaje automatico de reclamaciones financieras, con una precision declarada de 84,3% en producto y 57,5% en issue sobre el conjunto de test del CFPB. El repositorio incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y el template de chat desactiva siempre el modo de razonamiento (thinking off), igual que durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con fine-tune LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (formato GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base y en el adaptador |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 26,3 GB |
| Pipeline | text-generation (uso real: text-classification) |
| Etiquetas de razonamiento | thinking desactivado siempre en el chat template |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B y aplica sobre ella un ajuste fino supervisado mediante LoRA, cuyo adaptador se fusiona en los pesos base para producir un modelo unico. La tarea de entrenamiento es una clasificacion jerarquica en dos campos: `product` (10 clases) e `issue` (82 clases) segun la taxonomia del CFPB. El prompt de entrenamiento es fijo: un mensaje de sistema que instruye a responder solo con JSON con las claves `product` e `issue`, y un mensaje de usuario con el formato `Complaint: {texto}\nAnswer:`.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion remite a la ficha del adaptador (Gydeai/complaint-classifier-us-cfpb). Un detalle tecnico relevante es que el template de chat desactiva el modo de razonamiento de forma permanente, porque con thinking activado el modelo tendia a repetir la respuesta en lugar de detenerse. La evaluacion del autor compara el resultado con Claude Sonnet 5.5 en un escenario de 5 ejemplos recuperados (few-shot).

## Capacidades

- Clasificacion de reclamaciones financieras de consumidores estadounidenses en producto (10 clases) e issue (82 clases) del CFPB.
- Salida estructurada en JSON con las claves `product` e `issue`, apta para consumo programatico.
- Generacion de texto restringida al formato de clasificacion entrenado; no es un asistente generalista.
- Soporte de tool calling / function calling: no disponible como capacidad entrenada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el thinking esta desactivado por diseno.
- Capacidades multilingues: solo ingles.
- Capacidad especial: inferencia local via llama.cpp con cuantizaciones ligeras (desde 5,0 GB en Q4_K_M).

## Casos de uso

- Triaje automatico de reclamaciones en entidades financieras: el modelo recibe el texto libre de una reclamacion y devuelve producto e issue del CFPB, permitiendo enrutarla al equipo o flujo correspondiente sin intervencion manual.
- Preclasificacion en plataformas de gestion de quejas: integrado como primer paso de un pipeline, reduce el volumen de revision humana al etiquetar automaticamente cada caso con la taxonomia regulatoria.
- Analitica de voz del cliente: clasificar grandes volumenes de reclamaciones historicas para agregar tendencias por producto e issue y detectar areas de friccion.
- Cumplimiento y reporting regulatorio: generar etiquetas consistentes con la taxonomia del CFPB para informes internos o presentaciones regulatorias.
- Despliegue en local o en el borde: al ejecutarse en llama.cpp con cuantizacion Q4_K_M (5,0 GB), puede correr en estaciones de trabajo con GPU de consumo sin enviar datos sensibles a la nube.
- Prototipado rapido de clasificadores financieros: servir de linea base especializada antes de invertir en un modelo propio, usando la API compatible con OpenAI de llama-server.
- Enriquecimiento de datasets: etiquetar corpus de reclamaciones para entrenar o evaluar otros modelos de clasificacion del dominio financiero.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Resultado |
|---|---|
| Precision en producto (test CFPB) | 84,3% |
| Precision en issue (test CFPB) | 57,5% |
| Comparacion declarada | a la par de Claude Sonnet 5.5 con 5 ejemplos recuperados |

Prueba de humo sobre 60 ejemplos reservados (respuesta correcta solo si el JSON completo coincide con la etiqueta):

| Fichero | Tipo | Tamano | Correctos (de 60) |
|---|---|---:|---:|
| complaint-classifier-us-cfpb-Q8_0.gguf | Q8_0 | 8,7 GB | 39/60 |
| complaint-classifier-us-cfpb-Q6_K.gguf | Q6_K | 6,7 GB | 38/60 |
| complaint-classifier-us-cfpb-Q5_K_M.gguf | Q5_K_M | 5,8 GB | 38/60 |
| complaint-classifier-us-cfpb-Q4_K_M.gguf | Q4_K_M | 5,0 GB | 37/60 |
| Modelo fusionado sin cuantizar | — | — | 39/60 |

El propio autor advierte que 60 ejemplos es una prueba de humo de cada fichero, no un benchmark; para precision real remite a la ficha del adaptador. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para Q8_0, 7-8 GB para Q6_K, 6-7 GB para Q5_K_M y 5,5-6,5 GB para Q4_K_M, incluyendo overhead de contexto y del servidor.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 4080 o RTX 3090 para entornos de desarrollo y produccion ligera.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M o Q5_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server) con `--jinja`, herramientas construidas sobre llama.cpp, y API compatible con OpenAI que expone llama-server. El autor solo ha probado llama.cpp.
- Latencia y throughput estimados: no disponibles. El modelo es de 8B parametros y respuestas cortas (max_tokens recomendado de 80), por lo que la latencia por peticion sera baja en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gydeai/complaint-classifier-us-cfpb-GGUF | 8,19B | no disponible | Clasificacion CFPB especializada | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | Generacion generalista | apache-2.0 | safetensors y GGUF |
| Claude Sonnet 5.5 (referencia del autor) | no disponible | no disponible | LLM propietario generalista | propietaria | API |
| Gydeai/complaint-classifier-us-cfpb (adaptador) | 8,19B | no disponible | Mismo fine-tune, formato adaptador | apache-2.0 | safetensors en Hugging Face |

La comparacion con el modelo base Qwen3-8B es la mas directa: el fine-tune gana en la tarea especifica de clasificacion CFPB, pero pierde generalidad. Frente a Claude Sonnet 5.5, el autor declara rendimiento similar en esta tarea con ejemplos recuperados, aunque se trata de una afirmacion del autor sin detalle de metodologia en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica reclamaciones financieras de consumidores estadounidenses dentro de la taxonomia CFPB; fuera de ese ambito su salida no es fiable.
- Solo ingles: no soporta otros idiomas.
- Precision limitada en issue: 57,5% en el test del CFPB, lo que implica un porcentaje alto de clasificaciones de problema incorrectas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir JSON mal formado o valores fuera de la taxonomia; la prueba de humo exige coincidencia exacta del objeto JSON completo para contar como acierto.
- Thinking desactivado obligatoriamente: con razonamiento activado el modelo repite respuestas en lugar de detenerse.
- Evaluacion limitada: los resultados de los ficheros GGUF se basan en 60 ejemplos, insuficientes como benchmark; la precision real remite a la ficha del adaptador.
- Solo probado con llama.cpp: no hay validacion publicada con vLLM, TGI ni Ollama.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento normativo del tratamiento de datos de reclamaciones (posible informacion personal) en su jurisdiccion.
- Sin datos publicados sobre sesgos, contexto maximo ni composicion del dataset de entrenamiento en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gydeai/complaint-classifier-us-cfpb-GGUF
- Adaptador original: https://huggingface.co/Gydeai/complaint-classifier-us-cfpb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Demo sin registro (Portweights): https://portweights.com/try?hf=Gydeai/complaint-classifier-us-cfpb&ref=hf-gguf
- Sitio del autor: https://gyde.ai
