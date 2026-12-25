# linkgama1/word-layout-slm

## Resumen

Word Layout SLM es una coleccion de adaptadores LoRA sobre el modelo base Qwen3-0.6B, orientada a la generacion y el reconocimiento de diseno de documentos Word (DOCX/OOXML) en chino y en entornos bilingues. Lo publica el usuario linkgama1 en Hugging Face y se distribuye como repositorio PEFT de 0.3 GB, con licencia Apache 2.0.

El proyecto resuelve dos tareas concretas: la generacion de un plan de formato en JSON (Task A) y la clasificacion de parrafos en 14 roles documentales (Task B). La propuesta no es que el modelo escriba directamente el OOXML, sino que un modelo pequeno de 0,6 mil millones de parametros produzca especificaciones estructuradas que un ejecutor deterministico de OOXML aplica despues sobre el documento.

Es relevante porque demuestra un patron de despliegue muy economico: adaptadores LoRA de rango bajo (16 y 32) entrenados con SFT y refinados con GRPO/RLVR sobre un modelo de 0,6B, ejecutables en GPU de consumo y en CPU. La informacion publicada no incluye datos de benchmarks ni de rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con adaptadores LoRA PEFT |
| Parametros totales | 0,6 mil millones en el modelo base; adaptadores LoRA de rango 16 y 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el README muestra carga en bfloat16/float32) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 (adaptadores y modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0,3 GB |

Variantes publicadas en el repositorio:

| Directorio | Version | Uso | Entrenamiento |
|---|---|---|---|
| `v3_sft_r32` | v3 | Pesos SFT base, compartidos por Task A y Task B | LoRA SFT, r=32, alpha=64, 9.281 ejemplos |
| `v3_grpo_a_step100` | v3 (recomendada) | Task A: generacion de plan de formato JSON | GRPO, r=16, step 100 |
| `v3_grpo_b_step110` | v3 (recomendada) | Task B: clasificacion de parrafos en 14 roles | GRPO, r=16, step 110 |
| `v2_sft_r32` | v2 | Adaptador SFT unico sobre Qwen3-0.6B | LoRA SFT, r=32, alpha=64, 8.281 ejemplos |
| `v1_sft_r16` | v1 | Linea base temprana sobre Qwen3-0.6B | LoRA SFT, r=16, alpha=32, 4.000 ejemplos |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. Sobre el se anaden adaptadores LoRA con rango 16 o 32 y alpha 32 o 64 segun la version. El flujo recomendado encadena dos niveles de adaptadores: primero se fusiona el adaptador SFT `v3_sft_r32` sobre el modelo base con `merge_and_unload()`, y despues se cargan los adaptadores GRPO `v3_grpo_a_step100` y `v3_grpo_b_step110` como adaptadores nombrados (`a` y `b`) sobre ese modelo fusionado.

El entrenamiento combina LoRA SFT sobre aproximadamente 9.281 ejemplos en v3 (8.281 en v2, 4.000 en v1) con refinamiento posterior mediante GRPO (Group Relative Policy Optimization) bajo un esquema RLVR (reinforcement learning con recompensa verificable). El propio proyecto menciona un ejecutor OOXML deterministico y validacion de esquema, lo que encaja con ese esquema de recompensa verificable. No se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

La innovacion tecnica destacable es el desacoplamiento entre prediccion y ejecucion: el SLM solo emite JSON de plan de formato o etiquetas de rol, y la manipulacion del documento OOXML la realiza codigo deterministico. Esto reduce el riesgo de que el modelo altere el documento de forma impredecible y limita el alcance de los errores a la fase de especificacion.

## Capacidades

- Generacion de planes de formato en JSON para documentos Word (Task A).
- Clasificacion de parrafos en 14 categorias de rol documental (Task B).
- Trabajo sobre documentos DOCX y OOXML, con extraccion de caracteristicas documentales fuera del modelo.
- Soporte bilingue chino-ingles.
- Integracion con un ejecutor OOXML deterministico y validacion de esquema en el repositorio de codigo.
- Multiples adaptadores intercambiables sobre el mismo modelo base (SFT mas dos adaptadores GRPO nombrados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Normalizacion de plantillas corporativas: dado un DOCX con estilos inconsistentes, Task B clasifica cada parrafo en su rol (titulo, subtitulo, cuerpo, nota, etc.) y Task A genera el plan JSON; el ejecutor OOXML aplica los estilos de forma reproducible y sin tocar el contenido.
- Correccion automática de formatos en lote: en un flujo con cientos de documentos heredados, el adaptador de 0,6B procesa cada archivo y emite el plan de formato, permitiendo aplicar la correccion en un pipeline por lotes sin GPU de gama alta.
- Generacion de documentos bilingues chino-ingles con estructura coherente: el soporte zh/en permite aplicar niveles de titulo y estilo consistentes en documentos mixtos, un escenario habitual en documentacion tecnica y comercial.
- Revision previa a la firma de contratos: el modelo identifica la jerarquia de parrafos y propone una estructura de plan JSON; un humano revisa la propuesta antes de que el ejecutor aplique los cambios, que es el patron que el propio README recomienda para documentos sensibles.
- Punto de partida para investigacion sobre RLVR aplicado a generacion de JSON estructurado: los adaptadores GRPO de rango 16 y la separacion en tareas ofrecen una referencia reproducible y muy ligera para estudiar recompensas verificables con un validador de esquema.
- Prototipado de asistentes de edicion en CPU: el ejemplo del README carga el modelo en `cpu` con `float32`, lo que permite desplegar o probar el adaptador en portatiles y servidores sin GPU.
- Recomendacion editorial y analisis de estructura documental: extraer la jerarquia de secciones y el rol de cada parrafo para alimentar indices, buscadores o resumenes estructurales de una biblioteca de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de metricas especificas de las tareas Task A y Task B (precision de clasificacion de roles o exactitud del JSON generado).

## Requisitos de hardware

- VRAM para inferencia: el ejemplo del README usa `bfloat16` en GPU o `float32` en CPU. Con 0,6B de parametros, la carga en bfloat16 ronda 1,2 GB de pesos mas el adaptador LoRA; en float32 son aproximadamente 2,4 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no hay recomendaciones publicadas; el modelo es lo bastante pequeno para cualquier GPU NVIDIA consumer reciente, y tambien para integradas con memoria compartida.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 (12 GB) o superiores con mucha holgura, y en modelos con 8 GB sin problema en bfloat16.
- Despliegue: carga mediante PEFT y Transformers (`AutoModelForCausalLM`, `PeftModel`, `merge_and_unload`, multiples adaptadores nombrados). No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput estimados: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

No se ha publicado comparativa con otros modelos en la informacion disponible. Como referencia estructural, el proyecto es un caso concreto de adaptador LoRA sobre Qwen3-0.6B en lugar de un modelo independiente, por lo que las alternativas naturales serian el propio Qwen3-0.6B sin adaptar (que carece de las capacidades especificas de Word/OOXML) u otros SLM de tamano similar, pero no existen datos comparativos en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Datos disponibles |
|---|---|---|---|---|
| Word Layout SLM (base Qwen3-0.6B + LoRA) | 0,6B + adaptadores 16/32 | no disponible | Apache 2.0 | tareas y datos de entrenamiento |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache 2.0 | modelo base |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que los resultados de formato automatico pueden contener errores de clasificacion o desviaciones de formato. Recomienda mantener copia del documento original y revisar manualmente antes de entregar.
- Es un modelo de 0,6 mil millones de parametros: su capacidad de razonamiento general y de seguir instrucciones complejas fuera de las tareas de layout es limitada, y no debe usarse para tareas generales sin evaluacion previa.
- Riesgo de alucinacion en la generacion de JSON: aunque se mitiga con el ejecutor deterministico y la validacion de esquema, los planes de formato pueden incluir roles o estilos no previstos por el documento.
- Cobertura de idiomas limitada a chino e ingles; no hay datos sobre soporte de castellano ni de otros idiomas.
- No se publican benchmarks ni evaluacion de calidad, por lo que el rendimiento real frente a alternativas no se puede verificar.
- Licencia Apache 2.0 en adaptadores y en el modelo base, permisiva para uso comercial, pero sometida a la obligacion de conservar avisos de licencia.
- Discrepancia de fechas y metadatos en el repo: 0 descargas y 0 likes en el momento de la consulta, repositorio creado y actualizado el 2026-12-25, lo que indica un proyecto reciente y sin validacion comunitaria.
- No se especifica la longitud de contexto util para documentos largos; conviene validar con documentos reales el particionado y la extraccion de caracteristicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkgama1/word-layout-slm
- Repositorio de codigo: https://github.com/linkgama1/word-layout-slm
- Demostracion en Spaces: https://huggingface.co/spaces/linkgama1/word-layout-slm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
