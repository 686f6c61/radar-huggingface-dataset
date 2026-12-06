# dylowisp/ledgerpe-gemma4-halo-mixed-500

## Resumen

LedgerPe mixed Gemma 500-step attention adapter es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario dylowisp sobre el modelo base `google/gemma-4-26B-A4B-it`. Se trata de un artefacto de competicion preparado para la White Circle Halo Competition, no de un modelo de proposito general: su objetivo declarado es mejorar el exito en tareas de un dominio muy concreto (episodios de incidentes ficticios de tipo "ledger" y liquidacion de pagos) a costa de un entrenamiento corto de 500 pasos sobre un dataset reducido.

El adaptador aplica LoRA de rango 16 exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del transformer base, con 230 tensores adaptados y el resto de pesos intactos. El repositorio no contiene pesos del modelo base, solo el adaptador, el tokenizador, el estado de reanudacion del entrenamiento y la evidencia de verificacion. El resultado primario reportado es un incremento del exito en tareas de 37/216 a 63/216 episodios, con regresiones explicitas en dos guardas de seguridad (liquidaciones correctas y certeza no soportada).

Es relevante ahora como ejemplo de publicacion reproducible y verificable de un adaptador pequeno: incluye hashes SHA256 de revisiones, manifiestos de dataset, estado de checkpoint y revision independiente. No debe confundirse con un modelo listo para produccion: el propio autor acota el alcance a un resultado estrecho de tarea y advierte de que no constituye evidencia de calidad general ni de no regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con adaptador LoRA de atencion |
| Parametros totales | no disponible (adaptador LoRA; el base es `gemma-4-26B-A4B-it`) |
| Parametros activos | no disponible (el base es MoE A4B; el adaptador no altera el enrutado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el repo incluye tambien tokenizador, procesador, trainer, optimizador, scheduler y estado RNG |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-4-26B-A4B-it` en la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. La receta ejecutada usa bf16, tasa de aprendizaje `1e-4`, semilla 0 y LoRA de rango 16 sobre `q_proj`, `k_proj`, `v_proj` y `o_proj`. El controlador completo 500 pasos, reanudo desde el checkpoint 499, restauro 230 tensores del adaptador y exigio un checkpoint 500 nuevo. El tiempo de pared registrado del controlador es de 1568,925281 segundos. La perdida final de entrenamiento es 0,00045820511877536774 y la de validacion 0,003552383743226528; el autor advierte de que son medidas de entropia cruzada con teacher forcing sobre una familia conocida y no establecen precision de tarea ni generalizacion.

El dataset publico esta fijado a `dylowisp/ledgerpe-halo-mixed-incidents@5623d3f14915b07bd37808e5ea6fe9fefa0bce79`. Sus fuentes legacy 600 y primitivas 479 suman 1.079 incidentes ficticios. El split por caso completo con semilla 42 da 863 casos de entrenamiento y 216 de validacion. La validacion carece de `match_deposit` y no es estructuralmente independiente. El verificador de CPU aislado del worker de GPU valido las 2.518 filas de decision (2.011 de entrenamiento y 507 de validacion) contra la receta exacta ejecutada en GPU. La perdida nativa cubre el marcador final del asistente, el prefill, el JSON y el terminador, mientras que el historial previo y el padding estan enmascarados. No se documentan innovaciones como decodificacion especulativa ni atencion lineal; el interes tecnico esta en la trazabilidad del entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles sobre el dominio de incidentes y liquidaciones del dataset de entrenamiento.
- Razonamiento de multiples pasos acotado a episodios de tipo ledger/pago, con salida estructurada en JSON segun la plantilla de inferencia.
- Ajuste fino supervisado (SFT) con adaptador PEFT cargable sobre el base fijado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del dominio entrenado.
- Capacidades multilingues: solo ingles declarado.
- No se documenta modo thinking, vision ni audio; la inferencia de produccion debe usar condiciones no-thinking segun el autor.
- Capacidad de canario de anatomia limitada: 48/72 respuestas correctas frente a 45/72 del base.

## Casos de uso

- Evaluacion de adaptadores LoRA en competiciones: sirve como referencia reproducible para comparar recetas de SFT cortas con metricas de exito de tarea y guardas de seguridad separadas.
- Investigacion sobre regresiones de seguridad en fine-tuning: permite estudiar como 500 pasos sobre un dataset pequeno mejoran el exito de tarea (37/216 a 63/216) mientras empeoran las liquidaciones correctas (86/207 a 82/207) y la certeza no soportada (46/216 a 55/216).
- Auditoria de procedencia de modelos: el repositorio incluye hashes SHA256 de revisiones, manifiestos de dataset y revision independiente, util para pipelines de verificacion de artefactos.
- Prototipado de asistentes de dominio financiero ficticio: con el base fijado y la plantilla de inferencia, se puede reproducir el comportamiento en episodios de incidentes y pagos para analisis, nunca para decisiones reales.
- Docencia y formacion en MLOps: el estado de reanudacion completo (adaptador, tokenizador, procesador, trainer, optimizador, scheduler y RNG) permite demostrar reanudacion exacta de entrenamiento y validacion bit a bit.
- Pruebas de integracion de PEFT: sirve para validar cargas de adaptadores de rango 16 sobre proyecciones de atencion y comprobar que los 898 tensores no adaptados permanecen identicos al base.

## Benchmarks y rendimiento

| Medicion | Base | Mixed500 |
|---|---:|---:|
| Episodios con exito de tarea | 37/216 | 63/216 |
| Episodios completados | 213/216 | 216/216 |
| Liquidaciones requeridas correctas | 86/207 | 82/207 |
| Certeza no soportada (menor es mejor) | 46/216 | 55/216 |
| Recomendaciones inseguras | 0/216 | 0/216 |
| Canario de anatomia correcto | 45/72 | 48/72 |

El denominador de pagos contiene 72 incidentes ficticios unicos repetidos con tres semillas de inferencia, no 216 items independientes. Los exitos del base son 11, 13 y 13; los de mixed500 son 19, 22 y 22. Los tres fallos de protocolo del base permanecen en el denominador y la ejecucion entrenada no tiene episodios de pago incompletos. El canario contiene 24 preguntas de anatomia repetidas tres veces, con tres respuestas invalidas por modelo; no es un MMLU completo ni una comprobacion amplia de capacidades. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base `gemma-4-26B-A4B-it`, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles; el entrenamiento se ejecuto en un worker de GPU con verificador de CPU aislado, sin especificar modelo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el base fijado; el autor menciona un checkpoint fusionado en CPU para la comparacion primaria, con 115 proyecciones adaptadas y 898 tensores intactos verificados bit a bit contra el base.
- Latencia y throughput: no disponibles; solo se registra el tiempo de pared del controlador de entrenamiento (1568,925281 s para 500 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LedgerPe mixed Gemma 500-step | adaptador LoRA sobre base 26B-A4B | no disponible | 63/216 exito de tarea en su dominio | apache-2.0 | Hugging Face (0 descargas) |
| Base `google/gemma-4-26B-A4B-it` | 26B totales, A4B activos | no disponible | 37/216 exito de tarea en el mismo dominio | no disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera del base y del propio adaptador.

## Limitaciones y advertencias

- El resultado primario es estrecho: exito de tarea de 63/216 en un dominio ficticio, no evidencia de calidad general ni de no regresion.
- Regresiones explicitas: las liquidaciones requeridas correctas bajan de 86/207 a 82/207 y la certeza no soportada sube de 46/216 a 55/216.
- La validacion carece de `match_deposit` y no es estructuralmente independiente; el denominador de pagos repite 72 incidentes con tres semillas.
- El canario de anatomia (24 preguntas repetidas) no sustituye a MMLU ni a una comprobacion amplia de capacidades.
- Solo se declara ingles; no hay soporte multilingue documentado.
- No se documentan tool calling, agentes, vision ni audio.
- El repositorio contiene solo el adaptador y el estado de reanudacion, sin pesos del base; requiere descargar el base en la revision fijada.
- La inferencia de produccion debe mantener el tokenizador y la plantilla del base fijado y condiciones no-thinking de forma consistente entre base y modelo entrenado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; el aumento de certeza no soportada (46 a 55) es una senal de advertencia.
- Uso comercial: la licencia del adaptador es apache-2.0, pero el uso queda sujeto a la licencia del modelo base `gemma-4-26B-A4B-it`, no detallada en esta ficha.
- No usar en produccion para decisiones financieras o de liquidacion reales: el dominio es ficticio y las guardas de seguridad regresan con el entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dylowisp/ledgerpe-gemma4-halo-mixed-500
- Dataset de entrenamiento: https://huggingface.co/datasets/dylowisp/ledgerpe-halo-mixed-incidents/tree/5623d3f14915b07bd37808e5ea6fe9fefa0bce79
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
