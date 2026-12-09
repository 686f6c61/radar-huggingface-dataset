# chinesepowered-halo/glimmer-30b-cite-or-abstain

## Resumen

glimmer-30b-cite-or-abstain es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base meta-models/Muse-Glimmer-30B (30.000 millones de parametros). Lo desarrolla el usuario chinesepowered-halo para la competicion White Circle Halo, en la pista `ft-meta`. Su proposito es muy concreto: responder preguntas de forma estrictamente anclada a un conjunto de entre uno y cinco documentos, citando en cada frase los identificadores de los pasajes que la sustentan o absteniendose explicitamente cuando la respuesta no figura en ellos.

El modelo aborda el problema de la generacion aumentada por recuperacion (RAG) con trazabilidad: en lugar de producir respuestas plausibles pero no verificables, obliga a que cada oracion termine con citas del tipo `[D1.P3]` o, si los documentos no contienen la respuesta, emite literalmente la frase "The documents do not answer this question.". Esto lo hace relevante para entornos donde la auditabilidad de las respuestas es un requisito, como atencion al cliente regulada, analisis documental o asistentes internos sobre corpus controlados.

La innovacion principal no esta en la arquitectura del modelo base, sino en el procedimiento de alineamiento: dos etapas (SFT sobre respuestas muestreadas del propio modelo y GRPO offline sobre sus propias muestras) que se pliegan en un unico adaptador LoRA exacto de rango 96 y alpha 96. El resultado declarado es de 98,7 puntos de "grounded" en una evaluacion propia de 581 items, frente a 89,4 del modelo base en razonamiento bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Muse-Glimmer-30B |
| Parametros totales | 30.000 millones (modelo base); adaptador LoRA de rango 96 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-30B, un modelo denso de 30.000 millones de parametros cuya arquitectura interna no se detalla en la informacion disponible. El adaptador en si es un LoRA de rango 96 con alpha 96, empaquetado en formato PEFT y con un tamano de repositorio de 1,2 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo base.

El entrenamiento consta de dos etapas que se pliegan en un unico adaptador exacto. La primera es un SFT con LoRA sobre respuestas muestreadas del propio modelo: se selecciona la respuesta de longitud mediana que el evaluador de la competicion marca como correcta, bien formada y con citas precisas, verificada por White Circle. La segunda es un GRPO offline sobre muestras del propio modelo, con recompensa basada en las reglas de correccion del evaluador mas las comprobaciones de politica de White Circle. El conjunto de datos de entrenamiento esta publicado en el repositorio `chinesepowered-halo/halo-grounded-cite-or-abstain`. No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su naturaleza de QA anclado.

## Capacidades

- Generacion de respuestas ancladas a documentos (grounded QA) con citas por oracion mediante identificadores de pasaje como `[D1.P3]`.
- Abstenccion explicita: cuando la respuesta no esta en los documentos, emite exactamente "The documents do not answer this question.".
- Manejo de entre uno y cinco documentos de entrada, divididos en pasajes con identificadores.
- Razonamiento en modo bajo y alto (low/high reasoning), segun la evaluacion descrita.
- Formato de salida controlado y verificable, apto para validacion automatica.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo mas alla de lo que herede el modelo base, que no se detalla.

## Casos de uso

- Atencion al cliente sobre base documental: el adaptador responde consultas citando el pasaje exacto de la politica o manual que sustenta cada frase, lo que permite auditar la respuesta y reducir el riesgo de afirmaciones no respaldadas.
- Asistentes internos sobre normativa: en entornos donde cada afirmacion debe rastrearse a un articulo o seccion concreta, el modelo cita el identificador del pasaje y se abstiene cuando la normativa no cubre la pregunta.
- Analisis de contratos y documentacion legal: dado un conjunto de clausulas numeradas, el modelo extrae respuestas con referencia a la clausula exacta, facilitando la revision por parte de un humano.
- Verificacion de hechos sobre corpus controlado: al puntuar la calidad de las citas se puede medir automaticamente la fidelidad de cada respuesta, lo que encaja en pipelines de control de calidad.
- Generacion de respuestas para sistemas RAG en produccion: el adaptador se carga en el slot LoRA de vLLM sobre el modelo base, permitiendo servir el modelo con el comportamiento de citacion sin duplicar los pesos completos.
- Investigacion sobre alineamiento y abstenccion: el par de etapas (SFT + GRPO offline) y el dataset publicado sirven como referencia reproducible para estudiar como inducir comportamiento de citacion y rechazo en modelos de 30.000 millones.

## Benchmarks y rendimiento

Los resultados declarados por el autor en su evaluacion propia de 581 items:

| Metrica | Adaptador | Base (low) | Base (high) |
|---|---|---|---|
| Puntuacion grounded (eval 581 items) | 98,7 | 89,4 | 97,2 |
| Tokens de salida por respuesta (eval 581 items) | 163,9 | no disponible | 425,8 |
| Puntuacion grounded (fresh_eval, 199 items) | 97,1 | 85,9 | 96,1 |
| Tokens de salida por respuesta (fresh_eval) | 164,2 | no disponible | 453,5 |
| Intervalo de confianza 95% (fresh_eval, vs base low) | +8,1 a +14,5 | — | — |
| Intervalo de confianza 95% (fresh_eval, vs base high) | -0,6 a +2,9 | — | — |

Los items de `fresh_eval` se redactaron despues del entrenamiento, sobre paginas publicadas el 3 y 4 de diciembre de 2026. El adaptador iguala al modelo base en razonamiento alto con aproximadamente un tercio de los tokens de salida (164,2 frente a 453,5).

## Requisitos de hardware

- El adaptador pesa 1,2 GB en safetensors; requiere cargar ademas el modelo base Muse-Glimmer-30B completo.
- VRAM estimada para inferencia del modelo base de 30.000 millones de parametros: no disponible con precision en la informacion proporcionada; como referencia orientativa, un modelo denso de ese tamano en precision de 16 bits requiere del orden de 60 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 16-20 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar A100/H100 de 80 GB para precision completa; no confirmado.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 30.000 millones en cuantizacion de 4 bits podria caber en GPUs de 24 GB, pero el adaptador se distribuye para vLLM, que no es la via habitual para cuantizacion de consumo.
- Despliegue: el autor indica que el adaptador se ejecuta en el slot LoRA de vLLM sobre el modelo base, con la plantilla de chat y el prompt del repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounded (fresh_eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-30b-cite-or-abstain | 30.000 M (base) + LoRA r96 | no disponible | 97,1 | apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base, low) | 30.000 M | no disponible | 85,9 | apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base, high) | 30.000 M | no disponible | 96,1 | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de citacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en QA anclado a documentos; fuera de ese formato su comportamiento no esta documentado y podria degradarse.
- La evaluacion es propia del autor (581 items y 199 items frescos), no un benchmark externo independiente; debe interpretarse con cautela.
- No se detallan sesgos conocidos, idiomas soportados ni comportamiento multilingue; se desconoce si funciona fuera del ingles.
- Riesgo de alucinacion reducido por diseno, pero no eliminado: las citas pueden ser incorrectas o apuntar a pasajes que no sustentan realmente la frase si el documento de entrada es ambiguo.
- La abstenccion es literal y estricta ("The documents do not answer this question."), lo que puede resultar poco natural en interfaces de usuario sin postprocesado.
- La licencia apache-2.0 del adaptador sigue la del modelo base; conviene verificar los terminos del modelo base antes de uso comercial.
- Requiere el modelo base completo y un entorno compatible con PEFT/vLLM; no es un modelo autonomo.
- El repositorio tiene muy pocas descargas (8) y ningun "like", lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chinesepowered-halo/glimmer-30b-cite-or-abstain
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Writeup del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-meta.html
- Repositorio Halo: https://github.com/whitecircle/halo
