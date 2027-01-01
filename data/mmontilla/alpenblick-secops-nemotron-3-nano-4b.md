# mmontilla/alpenblick-secops-nemotron-3-nano-4b

## Resumen
Alpenblick SecOps Nemotron-3-Nano-4B v0.1 es un adaptador LoRA y una cuantizacion GGUF Q4_K_M derivados de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de 4,01 mil millones de parametros con arquitectura hibrida Mamba-2 y atencion. Lo desarrolla Markus Montilla (usuario mmontilla) como proyecto personal de investigacion y prueba de concepto, y esta ajustado para decisiones estructuradas de SecOps e ITSM: triaje de incidentes, riesgo de cambios, respuesta a vulnerabilidades y correlacion de alertas. El modelo responde siempre con un unico objeto JSON.

Su relevancia radica en que demuestra que un modelo pequeno de 4B, ajustado con LoRA sobre 3000 ejemplos sinteticos, puede superar a su base en tareas de seguridad operativa especializada: pasa de un 66,16 % a un 81,01 % de acierto global en el benchmark privado alpenblick-secops-bench v0.2.1 (105 tareas). El ajuste cubre solo 34,1 millones de parametros entrenables (0,85 % del total) y se completo en 20,3 minutos sobre una RTX PRO 6000 Blackwell de 96 GB.

Es un modelo de investigacion, no de produccion, con soporte exclusivo de aleman e ingles y pensado para ser revisado siempre por una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion (base NVIDIA Nemotron-3-Nano-4B) |
| Parametros totales | 4,01 B (modelo base); adaptador LoRA de 34,1 M entrenables (0,85 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 384 tokens en evaluacion; entrenamiento con longitud maxima de secuencia de 3072 |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); adaptador LoRA en bf16 sin cuantizar |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF |
| Metodo de ajuste | LoRA en bf16, PEFT + TRL SFTTrainer, r = 32, alpha = 64, dropout 0,05 |
| Modulos objetivo | in, q, k, v, o, up y down projections |
| Dataset de entrenamiento | 3000 ejemplos sinteticos (2850 de entrenamiento, 150 de evaluacion), 50 % aleman y 50 % ingles |
| Optimizador y ritmo | LR 1e-4, cosine schedule, 10 pasos de warmup, 2 epocas (358 pasos), batch efectivo 16 |
| Perdida | train loss medio 0,087; eval loss 1,410 antes y 0,0085 despues |
| Plantilla de chat | Plantilla Nemotron con etiquetas think desactivadas |
| Software | PyTorch 2.11.0+cu128, Transformers 5.27.1, PEFT 0.22.0, TRL 1.21.0, mamba-ssm y causal-conv1d |
| Tamano del repositorio | 3,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo base, nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, emplea una arquitectura hibrida que combina capas Mamba-2 con mecanismos de atencion, con un total de 4,01 mil millones de parametros. Sobre el se aplica un adaptador LoRA en precision bf16 (sin cuantizacion durante el entrenamiento) con rango 32 y alpha 64, que afecta a las proyecciones in, q, k, v, o, up y down; la proyeccion out_proj de las capas Mamba no es compatible con PEFT en modelos basados en Mamba. El entrenamiento se realizo con SFTTrainer de TRL y la perdida se calculo unicamente sobre los tokens de la respuesta del asistente, con una longitud maxima de secuencia de 3072 tokens sin truncar ningun ejemplo.

Los datos son 3000 ejemplos sinteticos generados con reglas y plantillas en formato chat (system, user, assistant), repartidos al 50 % entre aleman e ingles. Se construyeron exclusivamente a partir de conocimiento publico (CISA KEV, MITRE ATT&CK, NIST SP 800-61r3, OCSF) y un entorno empresarial ficticio, sin datos de clientes ni de empleadores. El ajuste se llevo a cabo en 2 epocas (358 pasos) sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB alquilada en SwissGPU, con un tiempo total de 20,3 minutos. La evaluacion se realiza contra el benchmark privado mmontilla/alpenblick-secops-bench v0.2.1 (105 tareas), sin solapamiento con el conjunto de entrenamiento.

## Capacidades
- Generacion de texto en formato JSON estricto: el modelo emite una unica respuesta JSON valida como salida.
- Triaje de incidentes de seguridad con decision estructurada.
- Evaluacion de riesgo de cambios (change risk) en procesos ITSM.
- Respuesta a vulnerabilidades y gestion de exposiciones (CVE, KEV, priorizacion).
- Correlacion de alertas de seguridad.
- Razonamiento de un solo paso orientado a la decision, con la etiqueta think desactivada.
- Capacidades multilingues limitadas a aleman e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para responder directamente a una tarea con contexto.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Triaje automatizado de alertas SIEM en un SOC: el modelo recibe el contexto de la alerta y devuelve un JSON con la clasificacion y la accion recomendada, util como primer filtro que luego revisa un analista. En el benchmark obtiene un 77,81 % de acierto en la categoria de triaje de incidentes.
- Evaluacion de riesgo de cambios en gestion de cambios: dado el detalle de un RFC en contexto, el modelo estima el riesgo y devuelve un objeto JSON con el resultado, con un 79,31 % en la categoria de change risk del benchmark.
- Priorizacion de vulnerabilidades: el modelo puede ordenar exposiciones a partir de contexto de CVE, KEV y criticidad de activos, alcanzando un 90,67 % en la categoria de respuesta a vulnerabilidades.
- Correlacion de alertas: agrupacion de alertas relacionadas en una incidencia unica, con un 80,86 % de acierto en la categoria de correlacion de alertas.
- Demostraciones y prototipos de asistentes SecOps: el modelo se despliega con Ollama o llama.cpp a partir del GGUF Q4_K_M para pruebas locales en portatiles con pocos recursos.
- Evaluacion de investigacion sobre modelos pequenos especializados: sirve como punto de comparacion con la variante Qwen3-8B del mismo proyecto y con el modelo base sin ajustar.
- Asistencia interna en ingles y aleman: atencion a equipos operativos en organizaciones de Alemania, Austria o Suiza, siempre con revision humana obligatoria.

## Benchmarks y rendimiento
Evaluacion sobre mmontilla/alpenblick-secops-bench v0.2.1 (105 tareas en cuatro categorias), ejecutada con Ollama a temperatura 0, contexto 16 384 y maximo 1024 tokens de respuesta, en formato Q4_K_M y con etiquetas think desactivadas:

| Modelo (think off) | Global | Triaje de incidentes | Riesgo de cambios | Respuesta a vulnerabilidades | Correlacion de alertas | Errores de parseo |
|---|---:|---:|---:|---:|---:|---:|
| Nemotron-3-Nano-4B base | 66,16 % | 65,34 % | 58,50 % | 79,95 % | 65,07 % | 0 |
| Alpenblick SecOps Nemotron-3-Nano-4B | 81,01 % | 77,81 % | 79,31 % | 90,67 % | 80,86 % | 0 |

Ejecuciones invalidas con etiquetas think activas (no comparables): modelo base 20,08 % (71 respuestas vacias, 9 errores de parseo); modelo ajustado 0,00 % (105 de 105 respuestas vacias).

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 4,01 B de parametros y el repositorio ocupa 3,0 GB (adaptador LoRA y GGUF Q4_K_M).
- Entrenamiento: se realizo sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB alquilada en SwissGPU (20,3 minutos para 2 epocas).
- GPU recomendadas: no disponible; no hay datos para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: Transformers + PEFT con el adaptador LoRA; Ollama y llama.cpp con el GGUF Q4_K_M incluido; el repositorio incluye un Modelfile de Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
La informacion proporcionada menciona una variante con Qwen3-8B del mismo proyecto, pero no incluye sus resultados, parametros ni contexto.

| Modelo | Parametros | Contexto | Global en el benchmark | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Alpenblick SecOps Nemotron-3-Nano-4B | 4,01 B (LoRA de 34,1 M) | 16 384 | 81,01 % | NVIDIA Nemotron Open Model License | publico en Hugging Face |
| Nemotron-3-Nano-4B base | 4,01 B | no disponible | 66,16 % | NVIDIA Nemotron Open Model License | publico en Hugging Face |
| Variante Qwen3-8B del proyecto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los datos de entrenamiento son sinteticos, basados en reglas y plantillas. Aunque no hay duplicados entre entrenamiento y evaluacion, el eval loss extremadamente bajo (0,0085) sobrestima la generalizacion; la medida relevante es el benchmark.
- El benchmark es pequeno (105 tareas) y algunas categorias tienen muy pocas tareas (correlacion de alertas: 6).
- Los resultados dependen de que las etiquetas think esten desactivadas. Con think activado el modelo ajustado devuelve 105 de 105 respuestas vacias, con el JSON atrapado en el campo de razonamiento y el 0,00 % de acierto.
- El modelo no conoce organizaciones, sistemas ni politicas reales: se entreno con un entorno empresarial ficticio.
- Las salidas pueden ser incorrectas o incompletas incluso cuando son JSON valido.
- Uso previsto: investigacion, aprendizaje, demostraciones y evaluacion con revision humana obligatoria. Fuera de alcance: decisiones autonomas de seguridad u operaciones (triaje, aprobaciones, escalado, cierre de incidentes o cambios), uso en produccion y cualquier escenario donde un JSON incorrecto pueda causar dano.
- Solo aleman e ingles; el modelo es v0.1 y prueba de concepto.
- La licencia NVIDIA Nemotron Open Model License impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue; el modelo es una obra derivada de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 y requiere respetar el NOTICE.
- La licencia de los datos de entrenamiento no esta decidida y los datos no son publicos.
- El numero de descargas y likes es 0, y el alcance del recuento de parametros no esta verificado.

## Enlaces
- Hugging Face: https://huggingface.co/mmontilla/alpenblick-secops-nemotron-3-nano-4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento (no publicado): https://huggingface.co/datasets/mmontilla/alpenblick-secops-bench
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de codigo: no disponible
- Paper: no disponible
- Demo: no disponible
