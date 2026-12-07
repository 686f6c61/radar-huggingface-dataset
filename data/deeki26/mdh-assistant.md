# deeki26/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo base Qwen2.5-0.5B-Instruct, desarrollado por Deekshith Shankar en el laboratorio de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didactico, no de un servicio oficial de la institucion, y el propio autor lo describe como tal en la model card. El modelo parte de la arquitectura transformer densa de Qwen2.5 en su variante mas pequena, con aproximadamente 494 millones de parametros totales.

El objetivo del proyecto es demostrar un flujo completo de ajuste supervisado (SFT) con LoRA usando Unsloth sobre un modelo Instruct de Qwen, y publicar tanto el adaptador como una version fusionada en formato GGUF lista para su uso en LM Studio o llama.cpp. El resultado es un modelo conversacional de proposito general con capacidades muy limitadas por su tamano y por la escasez de datos de entrenamiento empleados.

Su relevancia es fundamentalmente educativa: sirve como ejemplo reproducible de como adaptar un modelo pequeno con recursos modestos, y de como empaquetar el resultado en formatos ligeros para despliegue local. No debe evaluarse como un modelo de produccion, dado que el propio autor reporta una puntuacion de desarrollo de 3 sobre 13 en su evaluacion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el resto de cuantizaciones no disponible |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atencion por causalidad estandar, sin mezcla de expertos ni mecanismos hibridos. Sobre este modelo se aplico un ajuste fino supervisado (SFT) con LoRA de rango r=16 y alpha=16, empleando la libreria Unsloth para acelerar el entrenamiento. El adaptador resultante se publica por separado (carpeta lora-adapter) y tambien fusionado con los pesos base en un unico archivo GGUF Q8_0.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. El unico dato de evaluacion aportado es una puntuacion de desarrollo de 3 sobre 13, lo que sugiere un ajuste limitado y probablemente con un conjunto de datos pequeno. El log de entrenamiento se incluye en el repositorio como trainer_state.json.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Respuesta a instrucciones en formato chat, dado que el modelo base es de tipo Instruct.
- Capacidad de razonamiento y codigo muy limitada por el tamano del modelo (0,5 mil millones de parametros).
- Soporte de tool calling o function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues restringidas a los idiomas declarados (en, de); el resto no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Demostracion educativa de ajuste fino con LoRA: el modelo sirve como ejemplo reproducible en cursos y talleres para ilustrar el flujo completo desde el modelo base hasta el GGUF desplegable en LM Studio.
- Prototipado rapido de asistentes conversacionales en local: al caber en cualquier equipo modesto, permite validar interfaces de chat y pipelines de inferencia antes de invertir en modelos mayores.
- Pruebas de integracion con llama.cpp y LM Studio: el archivo Q8_0 permite verificar la carga de modelos GGUF y el comportamiento de la API compatible con endpoints en entornos de desarrollo.
- Experimentos academicos sobre el impacto del rango LoRA y los datos de SFT: al publicarse el adaptador y el log de entrenamiento, es util para estudiar como afectan estas decisiones a un modelo pequeno.
- Generacion de texto auxiliar en ingles o aleman para tareas de baja exigencia, como borradores o respuestas plantilla, siempre con revision humana.
- Base para comparativas de eficiencia: permite medir latencia y consumo de memoria de un modelo de 0,5 mil millones de parametros frente a alternativas mayores en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la puntuacion de desarrollo de 3 sobre 13 reportada por el autor, sin detalle sobre el conjunto de evaluacion ni la metrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para el GGUF Q8_0 (aproximadamente 0,6 GB de pesos mas overhead de contexto); en FP16, alrededor de 1 GB para los pesos del modelo base.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior ofrece margen sobrado. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp y LM Studio para el GGUF; PEFT o Unsloth para cargar el adaptador sobre el modelo base; vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este modelo) | 494 M | no disponible | no disponible | Hugging Face (adaptador y GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | no disponible | no disponible | Hugging Face |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el modelo base Qwen2.5-0.5B-Instruct es la referencia natural, y el ajuste fino solo anade la adaptacion al dominio del curso.

## Limitaciones y advertencias

- Modelo de tamano muy reducido (0,5 mil millones de parametros): capacidad de razonamiento, conocimiento factual y codigo muy limitados.
- Puntuacion de desarrollo de 3 sobre 13 segun el autor, lo que indica un rendimiento bajo en la evaluacion interna.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas complejas.
- Idiomas limitados a ingles y aleman; el castellano no esta declarado como soportado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Proyecto didactico sin mantenimiento ni garantias; no debe usarse en produccion ni como servicio oficial de la MDH.
- Datos de entrenamiento y composicion del dataset no publicados, lo que impide evaluar sesgos y calidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeki26/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
