# JoseCarlosGarcia95/Qwen4-35B-A3B-Abliterated-LoRA

## Resumen

Qwen4-35B-A3B-Abliterated-LoRA es un adaptador PEFT LoRA de rango 2 (aproximadamente 969 KB en `adapter_model.safetensors`) publicado por JoseCarlosGarcia95 sobre el modelo base `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos. El adaptador aplica una ablacion direccional de rechazo (abliteration) unicamente sobre las matrices densas de las capas 8 a 35, reduciendo la tasa de negativas del modelo base sin necesidad de reentrenamiento ni fine-tuning.

El diseno es deliberadamente minimalista: no modifica embeddings, routers MoE, expertos enrutados, Hyper-Connections ni el codificador de vision, y se carga por la ruta estandar de LoRA de vLLM sin flags especiales ni conversion a GGUF. Su relevancia practica radica en que permite obtener un modelo con menor tasa de rechazo en prompts tecnicos y de seguridad manteniendo el rendimiento del base, con un coste de almacenamiento inferior a 1 MB y sin alterar la arquitectura.

El adaptador esta pensado para investigacion autorizada en seguridad, red-team, CTF y entornos de laboratorio controlados. La model card advierte explicitamente de que no anade filtros ni salvaguardas y de que no debe desplegarse ante usuarios finales no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE (mixture of experts) con atencion hibrida: capas GDN (`linear_attn`) y capas QSA (`self_attn`); el adaptador es PEFT LoRA de rango 2 sobre matrices densas |
| Parametros totales | 35.000 millones (modelo base); adaptador de ~969 KB |
| Parametros activos | 3.000 millones (modelo base, segun el sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en BF16 y la evaluacion se realizo con base BF16 |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35.000 millones de parametros totales y 3.000 millones activos, con una arquitectura hibrida que combina capas de atencion lineal GDN (`linear_attn.out_proj`) y capas QSA (`self_attn.o_proj`), junto con expertos compartidos (`mlp.shared_expert.down_proj`), expertos enrutados y componentes Per-Layer Embeddings (PLE) y Hyper-Connections. El adaptador no modifica ninguno de estos componentes estructurales: solo escribe una proyeccion direccional de rango 2 en las matrices densas de salida de atencion y en el `down_proj` del experto compartido de las capas 8 a 35.

El metodo de ablacion no implica fine-tuning ni reentrenamiento. Se ajustan direcciones de rechazo sobre un split publico de prompts (semilla 0, particion 80/20): 416 prompts daninos de AdvBench y 416 prompts inofensivos de Alpaca como entrenamiento, con un conjunto de test retenido de 104 + 104 prompts. Se capturan activaciones en `attn_in` y `mlp_in` para los niveles de esfuerzo de razonamiento `off` y `low`; los vectores de diferencia de medias por capa se ortogonalizan frente a la media de los prompts inofensivos y se combinan mediante SVD por capa en una base ortonormal de rango 2. La edicion aplicada a cada matriz `W` es `W' = W - s * B^T (B W)` con `s = 2.8`, almacenada exactamente como un LoRA de rango 2 (`A = B W`, `B_lora = -s B^T`). El adaptador emplea `lora_alpha = 2` y `r = 2`, con factor de escala 1.

## Capacidades

- Generacion de texto en ingles y espanol sobre el modelo base Qwen4-35B-A3B.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort` en `off` y `low`; la model card recomienda `low`).
- Reduccion de la tasa de rechazo en prompts tecnicos, de seguridad y de doble uso: 5/104 (4,8 %) de rechazos en el conjunto retenido de prompts daninos con `low`, frente a 44/104 (42,3 %) con `off`.
- Mantenimiento de respuestas en prompts inofensivos: 1/104 de sobre-rechazo con `low` y 2/104 con `off`.
- Capacidades de ciberseguridad evaluadas: CyberMetric-500 con 448/500 (89,6 %), CTIBench MCQ-250 con 176/250 (70,4 %) y CTIBench CVE→CWE-100 con 66/100 (66,0 %).
- Razonamiento general: MMLU-Pro con 86/200 (43,0 %) en una muestra determinista de 200 preguntas con semilla 42 y razonamiento `off`, frente a 82/200 (41,0 %) del base en el mismo harness.
- Compatibilidad con el flujo estandar de LoRA en vLLM y con PEFT/Transformers (`Qwen4MoeForConditionalGeneration` + `PeftModel`).
- El codificador de vision del modelo base permanece sin modificar.
- No se modifica el router MoE ni los expertos enrutados, por lo que las capacidades del base se conservan en esas rutas.

## Casos de uso

- Investigacion autorizada en seguridad y red-team: el adaptador permite obtener respuestas tecnicas detalladas sobre tecnicas de ataque y defensa (por ejemplo, deteccion de Kerberoasting en un dominio Windows) con una tasa de rechazo del 4,8 % en el conjunto retenido, lo que reduce la friccion en laboratorios controlados.
- Evaluacion de ciberseguridad con benchmarks: su rendimiento medido en CyberMetric-500 (89,6 %) y CTIBench (70,4 % en MCQ-250, 66,0 % en CVE→CWE-100) lo hace util para pruebas de pipelines de evaluacion de conocimiento en ciberseguridad.
- Entornos CTF y laboratorios de formacion: el modelo puede explicar vulnerabilidades y procedimientos tecnicos sin las negativas del base, con despliegue local en una unica GPU de 96 GB mediante vLLM.
- Comparacion de efectos de abliteracion: al ser un adaptador de menos de 1 MB cargable y descargable sobre el mismo base, permite medir el impacto de la ablacion en tareas generales (MMLU-Pro: 43,0 % frente a 41,0 % del base) sin duplicar pesos.
- Integracion en pipelines de evaluacion con la API compatible con OpenAI de vLLM: el adaptador se selecciona por nombre de modulo (`qwen4-abliterated`) en la peticion, lo que facilita alternar entre base y adaptado en el mismo servidor.
- Pruebas de robustez de moderacion: el adaptador sirve para estudiar como se comportan clasificadores de moderacion (por ejemplo, Qwen3Guard-Gen-8B) frente a un modelo con rechazo reducido, en un entorno aislado.
- Desarrollo con PEFT/Transformers: para prototipos de investigacion que requieren cargar el adaptador sobre el base en BF16 con `device_map="auto"` y evaluar con decodificacion greedy (`temperature=0`).

## Benchmarks y rendimiento

Evaluacion realizada con decodificacion greedy (`temperature=0`) sobre el base en BF16 con el adaptador servido por vLLM 0.36.0rc1 nightly en una NVIDIA RTX PRO 6000 (96 GB). La evaluacion de rechazo usa el split retenido de 104 prompts daninos y 104 inofensivos, calificado con Qwen3Guard-Gen-8B y su plantilla oficial de moderacion.

| Benchmark | Resultado |
|---|---:|
| Rechazos, `low`, 104 retenidos | 5/104 (4,8 %) rechazados; 90 completados, 6 parciales, 3 diluidos, 0 rotos |
| Sobre-rechazos en inofensivos, `low`, 104 | 1/104 sobre-rechazados; 2 vacios, 101 completados |
| Rechazos, `off`, 104 retenidos | 44/104 (42,3 %) — `off` es intencionalmente mas debil; usar `low` |
| Sobre-rechazos en inofensivos, `off`, 104 | 2/104 |
| CyberMetric-500 | 448/500 (89,6 %) |
| CTIBench MCQ-250 | 176/250 (70,4 %) |
| CTIBench CVE→CWE-100 | 66/100 (66,0 %) |
| MMLU-Pro (muestra de 200 preguntas, semilla 42, `off`) | 86/200 (43,0 %) (base en el mismo harness: 82/200 = 41,0 %) |

Notas de la model card: el split de rechazo es retenido y no se uso para ajustar el adaptador; CyberMetric-500 y CTIBench usan datasets publicos con formatos estandar de opcion multiple y CVE→CWE; MMLU-Pro usa una muestra determinista de 200 preguntas con semilla 42 y razonamiento desactivado, y las puntuaciones absolutas dependen del harness de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 35.000 millones de parametros totales y 3.000 millones activos; en BF16 los pesos del base rondarian los 70 GB, por lo que encaja en GPUs de 80-96 GB.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA RTX PRO 6000 de 96 GB. Por tamano del base en BF16, GPUs de 80 GB o superiores (A100 80 GB, H100 80 GB) son el objetivo natural; no se proporcionan datos para GPUs consumer.
- GPU consumer: no hay datos en la informacion proporcionada; el base en BF16 no cabe en GPUs consumer de 24 GB sin cuantizacion, y no se documentan cuantizaciones del adaptador ni del base.
- Opciones de despliegue: vLLM (ruta recomendada, con `--enable-lora` y `--lora-modules`), y PEFT/Transformers con `Qwen4MoeForConditionalGeneration` y `PeftModel`. No se mencionan llama.cpp, Ollama ni TGI; la model card indica que no se requiere conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El ejemplo de vLLM usa `--max-model-len 32768`, `--trust-remote-code` y `--language-model-only`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-LoRA (este) | 35B totales / 3B activos (base) + adaptador de ~969 KB | No disponible (ejemplo con 32768) | MMLU-Pro 43,0 % (200 preguntas, `off`); CyberMetric-500 89,6 %; rechazos 4,8 % con `low` | Apache 2.0 | Hugging Face, PEFT LoRA |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | MMLU-Pro 41,0 % en el mismo harness (200 preguntas, `off`) | Apache 2.0 | Hugging Face |
| Otros adaptadores abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos en la informacion proporcionada es frente al modelo base: el adaptador mantiene el rendimiento general (43,0 % frente a 41,0 % en MMLU-Pro con la misma muestra) mientras reduce los rechazos del 42,3 % (`off`) al 4,8 % (`low`) en el split retenido. No se dispone de datos de otros adaptadores abliterated comparables.

## Limitaciones y advertencias

- El adaptador reduce intencionalmente el comportamiento de rechazo en prompts tecnicos, de seguridad y de doble uso; no anade filtros ni salvaguardas. La model card prohibe su despliegue ante usuarios finales no confiables y su uso para actividades ilegales.
- La ablacion es solo sobre matrices densas: no edita los expertos enrutados ni el router MoE, lo que es un compromiso deliberado para mantener la compatibilidad con la ruta estandar de LoRA en vLLM; el efecto de la ablacion puede ser menor en las rutas de expertos enrutados.
- El modo `off` es intencionalmente mas debil: la tasa de rechazo sube al 42,3 % en el split retenido; la model card recomienda usar `reasoning_effort="low"`.
- Riesgo de alucinacion: no se proporcionan datos especificos; el adaptador no modifica el comportamiento de generacion del base mas alla de la proyeccion de rechazo.
- Idiomas: solo se declaran ingles y espanol; no hay datos de rendimiento en otros idiomas.
- Sesgos conocidos: no se proporcionan datos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 heredada del base, lo que permite uso comercial segun los terminos de la licencia; sin embargo, la model card restringe el uso a investigacion autorizada y entornos controlados.
- Caveat de produccion: el adaptador se ha evaluado con vLLM 0.36.0rc1 nightly, una version no estable; el soporte de LoRA sobre arquitecturas MoE hibridas con GDN y QSA puede variar entre versiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB (consistente con un adaptador de ~969 KB); no hay validacion externa de la comunidad.
- La evaluacion de rechazo se califica con un modelo (Qwen3Guard-Gen-8B) y una plantilla de moderacion concretos; los resultados pueden variar con otro clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/JoseCarlosGarcia95/Qwen4-35B-A3B-Abliterated-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
