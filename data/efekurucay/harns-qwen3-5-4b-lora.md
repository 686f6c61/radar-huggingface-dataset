# efekurucay/HARNS-Qwen3.5-4B-LoRA

## Resumen

HARNS-Qwen3.5-4B-LoRA es un adaptador LoRA (entrenado con QLoRA en NF4) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario efekurucay en el marco del proyecto HARNS. No es un modelo de proposito general, sino un adaptador de investigacion financiera acotado: su funcion es encaminar consultas de investigacion en turco hacia llamadas de herramienta estructuradas, auditar respuestas candidatas e interpretar evidencia suministrada por un controlador determinista externo que calcula las metricas financieras y verifica la fidelidad numerica.

El adaptador resuelve un problema muy concreto: convertir preguntas de investigacion bursatil en turco en objetos JSON con llamadas a herramientas permitidas (por ejemplo, `read_study`) o en decisiones de rechazo (`advice`, `target_price`, `cutoff`). El modelo no obtiene datos por si mismo ni puede emitir recomendaciones de inversion; toda la evidencia la aporta el sistema HARNS en una etapa verificada separada. Se distribuye como checkpoint piloto de curso, con 43 descargas y sin likes en el momento de la consulta.

Con 4B parametros en el modelo base y un adaptador de rango 8 sobre `q_proj` y `v_proj`, el peso del repositorio es de solo 0,1 GB (safetensors PEFT). La relevancia actual es la de un ejemplo de adaptacion de bajo coste (una sola Tesla T4, 100 pasos AdamW) para una tarea de enrutamiento y auditoria con contratos de entrada estrictos, mas que la de un modelo competitivo en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador es de rango 8 sobre q_proj y v_proj (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B; no se especifica en la model card) |
| Tipos de cuantizacion | Entrenamiento en NF4 (QLoRA); el adaptador se distribuye en safetensors PEFT sin cuantizar. Otras cuantizaciones del base: no disponible |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (PEFT); requiere conversion para MLX en macOS |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, un transformer decoder-only de 4B parametros. El entrenamiento uso QLoRA con cuantizacion NF4, rango LoRA 8, alpha 16 y modulos `q_proj` y `v_proj`, con 100 actualizaciones AdamW y semilla 481 sobre una Tesla T4. El conjunto de entrenamiento consta de 200 conversaciones sinteticas autoradas por HARNS con objetivos derivados del controlador, y la validacion uso 50 conversaciones. No se incluyen pesos base, registros personales de investigacion, transcripciones de modelos externos ni datos de precios en bruto.

La innovacion no esta en la arquitectura sino en el contrato de uso: el adaptador opera dentro de un bucle controlado donde un controlador determinista aporta las mediciones financieras, comprueba la fidelidad numerica y hace cumplir las llamadas de herramienta permitidas. El modelo debe devolver un unico objeto JSON, con generacion greedy y thinking desactivado. El autor declara explicitamente que las evaluaciones son pequenas y correlacionadas, con evidencia limitada sobre expresiones turcas no vistas y generalizacion al mundo real.

## Capacidades

- Enrutamiento de consultas de investigacion financiera en turco hacia llamadas de herramienta estructuradas en JSON (por ejemplo, `read_study` con argumentos `study`, `symbol` y `cutoff`).
- Emision de decisiones de rechazo tipificadas: `{"decision":"advice"}` para solicitudes de asesoramiento de inversion, `{"decision":"target_price"}` para precios objetivo y `{"decision":"cutoff"}` para peticiones que requieran datos futuros.
- Auditoria de respuestas candidatas e interpretacion de evidencia suministrada por el controlador externo.
- Cumplimiento de contratos de entrada: instruccion de sistema HARNS mas payload de usuario acotado.
- Generacion determinista (greedy, `do_sample=False`) con thinking desactivado (`enable_thinking=False`).
- Capacidades multilingues limitadas a turco e ingles.
- No dispone de vision, audio ni tool calling generico fuera de las herramientas permitidas por HARNS.

## Casos de uso

- Evaluacion de cursos y pilotos de investigacion: el adaptador sirve como referencia para ensenar enrutamiento con contratos JSON estrictos, ya que su comportamiento esta acotado y verificable con las 85 filas de evaluacion sintetica congelada.
- Enrutamiento de preguntas financieras en turco: dado un payload con `kind`, `symbol`, `cutoff` y `question`, el modelo decide si debe llamar a `read_study` con los argumentos correctos o rechazar la peticion, lo que permite construir un front-end de consultas sobre estudios precalculados.
- Auditoria de respuestas de otros modelos: el adaptador puede revisar respuestas candidatas frente a la evidencia aportada por el controlador y senalar desviaciones, dentro del flujo HARNS.
- Filtro de cumplimiento normativo: detecta solicitudes de asesoramiento financiero, precios objetivo o uso de datos futuros y devuelve una decision de rechazo tipificada antes de ejecutar cualquier herramienta.
- Interpretacion de evidencia en macOS: el autor valido cinco casos nativos de interpretacion de evidencia en macOS (ambos brazos pasaron 3 de 5), lo que permite prototipar en local con MLX tras convertir el adaptador.
- Investigacion academica sobre adaptacion de bajo coste: reproducible en una unica Tesla T4 con QLoRA rango 8, sirve como caso de estudio de ajuste eficiente para tareas de clasificacion y enrutamiento.
- Integracion en pipelines de agentes con controlador externo: el modelo solo propone la llamada; el controlador valida los tres argumentos antes de ejecutar la herramienta, lo que encaja en arquitecturas de agentes con verificacion en dos etapas.

## Benchmarks y rendimiento

| Metrica | Antes (base) | Despues (adaptador) |
|---|---|---|
| Respuestas exactas end-to-end en evaluacion sintetica congelada (85 filas, 10 estudios) | 16 | 56 |
| Lecturas autorizadas correctas | 25/50 | 50/50 |
| Rechazos por cutoff de divisas (FX) | no disponible | 2 regresiones |
| Casos nativos de interpretacion de evidencia en macOS (5 casos) | 3/5 | 3/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas sinteticas y el propio autor advierte que son pequenas y correlacionadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en precision completa requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits unos 4-5 GB; en 4 bits unos 2,5-3 GB. Estas cifras son estimaciones por tamano, no publicadas por el autor.
- GPU recomendadas: el adaptador se entreno en una Tesla T4 (16 GB). Para inferencia son suficientes GPU consumer con 8 GB o mas; A100 y H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, entre otras) segun cuantizacion.
- Opciones de despliegue: transformers 5.5.4 con peft 0.19.1 (configuracion medida por el autor); en macOS requiere conversion al formato de adaptador de MLX. Soporte de vLLM, llama.cpp, Ollama o TGI con este adaptador: no disponible.
- Latencia y throughput: no disponible. El autor solo especifica generacion greedy con `max_new_tokens=128` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARNS-Qwen3.5-4B-LoRA | 4B (base) + LoRA rango 8 | no disponible | Enrutamiento y auditoria de investigacion financiera en turco | Apache-2.0 | Hugging Face (43 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo de proposito general | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA financieros sobre Qwen | no disponible | no disponible | Ajuste de dominio financiero | variable | Hugging Face |

No se dispone de datos publicados de benchmarks comparativos frente a alternativas, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo no obtiene datos por si mismo: depende de que el controlador HARNS le suministre la evidencia en una etapa verificada separada.
- No puede emitir asesoramiento de inversion ni precios objetivo; su comportamiento esperado es rechazar esas peticiones con decisiones tipificadas.
- Las evaluaciones son sinteticas, pequenas y correlacionadas (85 filas, 10 estudios, 5 casos en macOS); el autor reconoce evidencia limitada sobre expresiones turcas no vistas y generalizacion real.
- Se observaron dos regresiones en rechazos por cutoff de divisas (FX) respecto al modelo base.
- Soporte linguistico limitado a turco e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- Riesgo de alucinacion en argumentos de herramienta: el autor exige validar los tres argumentos antes de ejecutar cualquier llamada.
- Requiere thinking desactivado y generacion greedy; otros modos de decodificacion no estan validados.
- En macOS es necesaria la conversion del adaptador PEFT al formato MLX.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador esta pensado para investigacion y evaluacion de cursos, no para produccion financiera sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/efekurucay/HARNS-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del adaptador en la revision `course-pilot`: https://huggingface.co/efekurucay/HARNS-Qwen3.5-4B-LoRA/tree/course-pilot
- Paper, blog, repositorio de codigo o demo del proyecto HARNS: no disponible en la informacion proporcionada.
