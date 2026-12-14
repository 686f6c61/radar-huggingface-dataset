# bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA

## Resumen

BenthicSage Qwen3.5-4B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen/Qwen3.5-4B, desarrollado por bingqingzhang (con recursos asociados a CSIRO-PhysicalAI) para el analisis automatizado de imagenes bentonicas en ecologia marina. El modelo resuelve el problema de la clasificacion de imagenes de arrecifes de coral y fondos marinos segun el esquema taxonomico CATAMI v1.4, una tarea en la que los modelos generalistas actuales fallan de forma sistematica: el modelo base sin ajustar apenas produce rutas CATAMI validas.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorizacion bentonica: identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud del coral e identificacion de coral. Con 4B parametros y una ventana de contexto de hasta 10.240 tokens en entrenamiento, el modelo es lo bastante compacto para desplegarse en infraestructura moderada, mientras que su rendimiento en tareas CATAMI supera ampliamente al modelo base en cero disparos (zero-shot).

Es relevante ahora porque demuestra que un ajuste LoRA de rango bajo (r=16) sobre un VLM pequeno puede adquirir competencia taxonomica especifica de dominio, con mejoras de hasta 80 puntos porcentuales en accuracy de identificacion de habitat respecto al base. El repositorio contiene unicamente el adaptador (0,2 GB); los pesos fusionados solo se publican para la variante de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 10.240 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; cuantizacion aplicable tras fusion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-4B, un VLM con codificador visual y modelo de lenguaje. El ajuste se realiza con rango 16, alpha 32 y dropout 0.05 sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo el proyector congelado. El entrenamiento usa LLaMA-Factory con 3 epocas, learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPUs, precision bf16 y semilla 42. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado.

Los datos proceden del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen solicitudes de cobertura bentonica y peticiones agrupadas con multiples preguntas. Las respuestas son etiquetas del esquema CATAMI v1.4, lo que convierte el entrenamiento en una tarea de clasificacion taxonomica guiada por lenguaje natural. No se documenta en la informacion disponible el uso de RLHF o DPO; el ajuste es supervisado sobre pares imagen-pregunta-respuesta.

## Capacidades

- Generacion de texto y respuestas conversacionales de un solo turno de usuario con imagen y texto.
- Comprension de imagenes submarinas y clasificacion segun CATAMI v1.4.
- Identificacion de habitat bentonico (accuracy 0,818 en test).
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de presencia de organismos (balanced accuracy 0,876).
- Deteccion de fauna con localizacion (F1 a IoU 0.5 de 0,353) y conteo (MAE 0,578).
- Evaluacion de salud del coral (macro-F1 de estado 0,864; accuracy de forma 0,873).
- Identificacion de genero de coral (accuracy 0,646).
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Monitorizacion de arrecifes a escala: procesar lotes de imagenes de transectos y obtener etiquetas CATAMI de habitat y cobertura, reduciendo la revision manual de miles de fotogramas por campana.
- Evaluacion de salud del coral: clasificar estados de salud y forma de colonias para detectar brotes de blanqueamiento o enfermedad en series temporales de un mismo sitio.
- Inventario de fauna bentonica: detectar y contar organismos para estimar abundancias relativas, con MAE de 0,578 que permite umbrales operativos de alerta.
- Cobertura bentonica para informes regulatorios: generar estimaciones a nivel mayor (accuracy 0,801) y fino para reportes de estado ecologico de areas marinas protegidas.
- Identificacion taxonomica asistida: preetiquetar generos de coral para que un taxonomo revise solo los casos de baja confianza, acelerando el flujo de curacion.
- Investigacion reproducible: servir como linea base ajustada a CATAMI para comparar nuevos modelos o tecnicas de ajuste en el benchmark Benthic-VLBench.
- Despliegue en campo o en estaciones modestas: al ser un adaptador de 4B, puede servirse con vLLM en una unica GPU tras la fusion, lo que facilita el procesamiento near-edge de imagenes recien capturadas.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con intervalos bootstrap del 95% (10.000 remuestreos). Z0 es el modelo base sin ajustar con las mismas peticiones.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,783; 0,852] | 0,009 [0,002; 0,018] |
| Identificacion de habitat | macro-F1 | 0,820 [0,775; 0,859] | 0,013 [0,003; 0,027] |
| Cobertura bentonica | accuracy nivel mayor | 0,801 [0,767; 0,835] | 0,000 |
| Cobertura bentonica | accuracy nivel fino | 0,457 [0,388; 0,536] | 0,000 |
| Cobertura bentonica | macro-F1 nivel mayor | 0,518 [0,475; 0,555] | 0,000 |
| Cobertura bentonica | macro-F1 nivel fino | 0,320 [0,287; 0,361] | 0,000 |
| Presencia de organismos | balanced accuracy | 0,876 [0,843; 0,907] | 0,698 [0,657; 0,737] |
| Presencia de organismos | macro-F1 | 0,873 [0,813; 0,903] | 0,659 [0,585; 0,710] |
| Deteccion de fauna | F1 a IoU 0.5 | 0,353 [0,285; 0,431] | 0,196 [0,136; 0,271] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,578 [0,435; 0,745] | 0,967 [0,761; 1,210] |
| Salud del coral | macro-F1 de estado | 0,864 [0,829; 0,893] | 0,228 [0,193; 0,261] |
| Salud del coral | accuracy de forma | 0,873 [0,824; 0,917] | 0,009 [0,000; 0,023] |
| Identificacion de coral | accuracy de genero | 0,646 [0,565; 0,725] | 0,208 [0,142; 0,279] |
| Identificacion de coral | macro-F1 de genero | 0,565 [0,472; 0,654] | 0,156 [0,101; 0,208] |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un VLM de 4B en bf16 se situa en torno a 8-10 GB y baja a 3-5 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; el entrenamiento uso 2 GPUs con batch global 32. Para inferencia, cualquier GPU con al menos 16 GB (RTX 4090, A10, L4, A100, H100) es suficiente en bf16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 y en GPUs de 12-16 GB tras cuantizacion.
- Despliegue: el autor indica fusionar el adaptador con el repositorio de codigo (LLaMA-Factory con version fijada) y servir el modelo fusionado con vLLM mediante `scripts/serve_vllm.sh`. No se documenta soporte directo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion es greedy con thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CATAMI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-4B (este) | 4B (LoRA) | 10.240 tokens en entrenamiento | Ver tabla de benchmarks | apache-2.0 | Adaptador en HF; fusion via codigo |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Casi nulo en tareas CATAMI (Z0) | apache-2.0 | Pesos completos en HF |
| BenthicSage Qwen3.5-9B | 9B | no disponible | no disponible en esta ficha | apache-2.0 | Pesos fusionados en HF (CSIRO-PhysicalAI) |

No se dispone de datos de otros modelos especializados en clasificacion bentonica CATAMI en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en el dominio de imagenes bentonicas y el esquema CATAMI v1.4; su uso fuera de ese dominio no esta caracterizado.
- Solo soporta ingles; las peticiones en otros idiomas no estan evaluadas.
- La deteccion de fauna con localizacion es la tarea mas debil (F1 a IoU 0.5 de 0,353), por lo que no es fiable para conteos precisos sin revision humana.
- La cobertura bentonica a nivel fino tiene accuracy de 0,457 y macro-F1 de 0,320; los niveles taxonomicos finos requieren validacion adicional.
- Riesgo de alucinacion de etiquetas CATAMI fuera de la lista de respuestas validas; el autor no documenta un mecanismo de restriccion de salida en produccion.
- El adaptador debe fusionarse con el modelo base usando una version fijada de LLaMA-Factory; mezclar versiones puede degradar el comportamiento.
- Los pesos fusionados solo se publican para la variante de 9B; para 4B hay que ejecutar la fusion manualmente.
- Los datos de entrenamiento conservan sus propias licencias, que pueden imponer condiciones adicionales al uso comercial aunque el modelo sea apache-2.0.
- No se documentan sesgos especificos; al entrenarse sobre sitios y fuentes concretas de Benthic-VLBench, puede generalizar peor en regiones o habitats no representados.
- El modo thinking debe permanecer desactivado; el modelo no fue entrenado con el activo.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos fusionados 9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion de todos los modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper: pendiente de publicacion (enlace por confirmar)
