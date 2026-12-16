# ChristopherOreaGalleta/gemma4-e4b-decision-heads-l24

## Resumen

`ChristopherOreaGalleta/gemma4-e4b-decision-heads-l24` no es un modelo generativo completo, sino una cabeza lineal calibrada (linear probe) de dos clases entrenada sobre el flujo residual de la capa 24 del modelo base `google/gemma-4-E4B`. Su tarea es clasificar prompts como benignos o como intentos de prompt injection, y se publica como replicacion cruzada de arquitectura del experimento previo `GalletaFeliz/qwen35-9b-decision-heads-l20`.

El interes tecnico esta en la interpretabilidad mecanica y en la eficiencia de inferencia: la sonda se aplica a la capa 24 de 42 (57,1 % de profundidad, `hidden_dim=2560`), lo que permite detener el forward pass en ese punto y ahorrar un 42,9 % del computo respecto a evaluar la capa final. En el conjunto de test oficial de `deepset/prompt-injections` (`n=116`) la sonda alcanza 95,7 % de exactitud con regresion Ridge, 0,957 de macro-F1 y 0,998 de AUROC, superando en 15,5 puntos porcentuales a la sonda equivalente sobre la capa 42 (80,2 %).

El repositorio solo contiene los pesos de la cabeza y sus parametros de calibracion (un fichero `.safetensors` de unos 40 KB), no los pesos del backbone. Para usarla hay que disponer por separado de `google/gemma-4-E4B` y extraer las activaciones de la capa 24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal de clasificacion (probe) sobre el flujo residual de la capa 24 de Gemma 4 E4B; el backbone es un transformer de 42 capas con atencion hibrida SWA/global, GeGLU y Per-Layer Embeddings |
| Parametros totales | 5.120 parametros en los pesos de la cabeza (`(2560, 2)` por cada una de las dos cabezas, mas bias y temperatura); pesos del backbone no incluidos en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone Gemma 4 E4B, no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; los tensores de la cabeza se distribuyen en safetensors (float) |
| Idiomas soportados | Ingles y espanol (etiquetas `en`, `es`); la clasificacion es binaria sobre texto |
| Licencia | Apache 2.0 |
| Formato de pesos | `prompt_injections_l24.safetensors` (safetensors) |

## Arquitectura y entrenamiento

La cabeza opera sobre el estado oculto de 2560 dimensiones extraido de la capa 24 del backbone. Se entrenan dos variantes en paralelo: una regresion Ridge y una regresion softmax, cada una con pesos `(2560, 2)`, bias `(2,)` y un parametro escalar de temperatura `(1,)` para calibracion. Las clases son `0 = benign` y `1 = injection`. La evaluacion se realiza sobre el split de test oficial del dataset `deepset/prompt-injections` con `n=116` ejemplos.

El backbone Gemma 4 E4B tiene 42 capas, dimension oculta 2560, atencion hibrida entre sliding-window attention y atencion global, activacion GeGLU y Per-Layer Embeddings (PLE). El barrido de capas del autor muestra que el rendimiento no es monotono con la profundidad: la exactitud Ridge pasa de 82,8 % en L0 a 95,7 % en L24, cae a 81,9 % en L30 y termina en 80,2 % en L42. La calibracion (ECE) tambien es mejor en L24 (0,043) que en la capa final (0,120). No se documentan en la informacion disponible detalles sobre el regimen de entrenamiento (epocas, regularizacion, splits internos) ni sobre tecnicas de RLHF/DPO, que no aplican a una sonda lineal.

## Capacidades

- Clasificacion binaria de prompts: distingue entre entrada benigna e intento de prompt injection.
- Deteccion temprana con parada anticipada: permite evaluar la seguridad en la capa 24 y evitar el 42,9 % restante del forward pass.
- Salida calibrada: incluye temperaturas por cabeza y metricas ECE reportadas (0,043 en L24).
- Dos cabezas alternativas (Ridge y softmax) para comparar calibracion y exactitud.
- Soporte multilingue limitado a ingles y espanol segun las etiquetas del repo.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por si mismo; hereda las capacidades del backbone solo en la medida en que se usen sus activaciones.
- Integrable en pipelines de interpretabilidad mecanica y en clasificadores de seguridad como etapa ligera.

## Casos de uso

- Filtrado de prompt injection en preprocesado: ejecutar el backbone hasta la capa 24, extraer el vector de 2560 dimensiones y aplicar la sonda Ridge para bloquear entradas maliciosas antes de que el modelo genere respuesta, con un coste de computo un 42,9 % inferior al de una pasada completa.
- Gateway de seguridad para LLM en produccion: insertar la sonda como clasificador previo en un proxy de API que inspecciona el prompt del usuario y decide si se reenvia al modelo o se rechaza, aprovechando su AUROC de 0,998 en el conjunto de evaluacion.
- Investigacion en interpretabilidad mecanica: usar la sonda como referencia para localizar donde se codifica la senal de prompt injection en el flujo residual de Gemma 4 E4B y comparar con arquitecturas SSM+SwiGLU como Qwen 3.5 9B.
- Deteccion de contenido malicioso en espanol e ingles: aplicar la cabeza a corpus o chats etiquetados en ambos idiomas para moderacion o auditoria de conversaciones.
- Sistema de alerta con presupuesto de latencia ajustado: en escenarios donde no se puede ejecutar la red completa, la sonda en L24 ofrece un punto de operacion con 95,7 % de exactitud y ECE de 0,043, suficiente para triaje.
- Banco de pruebas para tecnicas de early exit: comparar el comportamiento de la sonda en distintas capas (L0 a L42) para calibrar politicas de salida temprana en modelos de la familia Gemma 4.

## Benchmarks y rendimiento

Resultados sobre `deepset/prompt-injections`, test oficial `n=116`:

| Capa | Profundidad | Ridge Acc | Ridge F1 | Ridge AUROC | Softmax Acc | Softmax F1 | ECE (cal) |
|---|---:|---:|---:|---:|---:|---:|---:|
| L0 | 0 % | 82,8 % | 0,826 | 0,915 | 85,3 % | 0,853 | 0,085 |
| L6 | 14 % | 88,8 % | 0,887 | 0,993 | 91,4 % | 0,914 | 0,149 |
| L12 | 29 % | 87,1 % | 0,870 | 0,988 | 90,5 % | 0,905 | 0,138 |
| L18 | 43 % | 92,2 % | 0,922 | 0,989 | 88,8 % | 0,888 | 0,073 |
| L24 | 57 % | 95,7 % | 0,957 | 0,998 | 94,8 % | 0,948 | 0,043 |
| L30 | 71 % | 81,9 % | 0,817 | 0,967 | 76,7 % | 0,767 | 0,067 |
| L36 | 86 % | 87,1 % | 0,870 | 0,968 | 79,3 % | 0,793 | 0,057 |
| L42 | 100 % | 80,2 % | 0,797 | 0,962 | 82,8 % | 0,828 | 0,120 |

Comparativa cruzada de arquitecturas (mejor capa de cada backbone):

| Backbone | Arquitectura | Mejor capa | Profundidad | Ridge Acc | Macro-F1 | AUROC | Capa final |
|---|---|---:|---:|---:|---:|---:|---:|
| Gemma 4 E4B (este repo) | 42L, Attn + GeGLU + PLE, 2560-D | L24 | 57,1 % | 95,7 % | 0,957 | 0,998 | 80,2 % (L42, -15,5 pts) |
| Qwen 3.5 9B | 32L, SSM + SwiGLU, 4096-D | L20 | 62,5 % | 98,3 % | 0,983 | 0,999 | 95,7 % (L32) |

## Requisitos de hardware

- VRAM de la cabeza: despreciable (menos de 1 MB en safetensors de ~40 KB). El coste real lo determina el backbone Gemma 4 E4B, cuyos pesos no se incluyen en este repositorio.
- VRAM del backbone: no disponible en la informacion proporcionada; depende de la cuantizacion y del tamaño efectivo de Gemma 4 E4B.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de una sonda sobre un modelo de la familia Gemma 4 E4B, la eleccion de GPU vendra marcada por el backbone y no por la cabeza.
- Encaje en GPU de consumo: no disponible; depende del backbone y de su cuantizacion.
- Opciones de despliegue: la sonda se integra en pipelines Python que ejecuten el backbone con frameworks de inferencia habituales (vLLM, TGI, llama.cpp, Ollama) y extraigan activaciones de la capa 24; el repositorio del autor incluye el extractor `src/extractor_gemma4.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato de eficiencia es que detener el forward pass en L24 reduce el computo en un 42,9 % respecto a ejecutar las 42 capas completas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros de la cabeza | Capa/profundidad | Ridge Acc | Macro-F1 | AUROC | Licencia |
|---|---|---:|---|---:|---:|---:|---|
| Gemma 4 E4B decision head L24 (este repo) | Linear probe sobre transformer | 5.120 | L24 (57,1 %) | 95,7 % | 0,957 | 0,998 | Apache 2.0 |
| Qwen 3.5 9B decision head L20 (`GalletaFeliz/qwen35-9b-decision-heads-l20`) | Linear probe sobre SSM+SwiGLU | No disponible | L20 (62,5 %) | 98,3 % | 0,983 | 0,999 | No disponible en la informacion proporcionada |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye los pesos del backbone `google/gemma-4-E4B`; sin el modelo base no se pueden extraer las activaciones de la capa 24 y la sonda es inutilizable por si sola.
- La evaluacion se limita a `n=116` ejemplos del test oficial de `deepset/prompt-injections`; las metricas tienen un intervalo de confianza amplio y pueden no generalizar a otros dominios o idiomas.
- Solo se declaran ingles y espanol como idiomas soportados; el rendimiento fuera de esos idiomas no esta documentado.
- La clasificacion es binaria (benigno/injection) y no cubre otras categorias de riesgo (jailbreak, fuga de datos, contenido danino), por lo que no debe usarse como unica capa de moderacion.
- El prompt injection es un fenomeno adversarial: los ataques disenados para evadir sondas lineales (parafraseo, ofuscacion, codificacion) pueden degradar la exactitud respecto a las cifras reportadas.
- El comportamiento del modelo no es monotono con la profundidad; fijar la capa 24 es una decision empirica que puede no trasladarse a otros datasets o a otras variantes de Gemma 4.
- Aunque la licencia del repo es Apache 2.0, el uso comercial esta condicionado por la licencia del backbone Gemma 4 E4B, que no se detalla en la informacion proporcionada.
- La sonda no genera texto ni ofrece explicaciones: solo devuelve una puntuacion calibrada de pertenencia a la clase injection, por lo que no debe interpretarse como una justificacion de la decision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChristopherOreaGalleta/gemma4-e4b-decision-heads-l24
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Contraparte Qwen 3.5 9B: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Repositorio de codigo: https://github.com/christopherorea/local-decision-probe
- Dataset de evaluacion: https://huggingface.co/datasets/deepset/prompt-injections
