# 4lFREDv3/cell-genesis-halo

## Resumen

Cell Genesis es una familia de modelos derivados de Qwen4-35B-A3B (un transformer MoE de ~35B parametros totales) mediante un procedimiento de "crecimiento neuronal hereditario" desarrollado por 4lFREDv3 (equipo SNE Labs, competicion White Circle Halo). El objetivo no es superar al modelo base en benchmarks generales, sino investigar si un modelo preentrenado puede adquirir capacidad nueva —expertos hijos y, en una rama separada, un bloque decodificador adicional— preservando intactos los componentes heredados.

La release incluye pesos incrementales, codigo de enrutamiento y manifiestos de linaje que permiten reconstruir dos arquitecturas sobre el ancestro Qwen4 fijado: Genesis 35B Hereditary (+25,5 M parametros: adaptador D heredado, ocho FFN hijos y enrutamiento por familias) y Genesis 36B Integrated (+871,5 M parametros: rama de expertos de 35B entrenada de forma auxiliar mas un bloque decodificador extra). El repositorio pesa 2,4 GB, coherente con una entrega de deltas y no de pesos completos.

Es relevante ahora por su enfoque metodologico: enrutamiento condicional por familia entrenado con regresion ridge sobre la ventaja de perdida, post-entrenamiento con destilacion privilegiada (PSD) seguida de GRPO offline, y verificacion de que los 1.003 tensores congelados conservan su hash tras el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con enrutamiento top-8 por familias; base Qwen4-35B-A3B |
| Parametros totales | ~35B (base) + 25,5 M (Hereditary) o +871,5 M (Integrated) |
| Parametros activos | no disponible (la base Qwen4-35B-A3B es A3B, ~3B activos; el delta anadido no desglosa activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos incrementales en el repo de Hugging Face (safetensors presumible, no confirmado); requiere cargar sobre Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

Sobre el router nativo de Qwen4 —que selecciona ocho familias ancestrales y asigna sus pesos— Cell anade un hijo por familia inicializado desde el padre en ocho bloques expandidos. Una decision aprendida, basada en la representacion del token, elige que miembro de la familia ocupa la ranura admitida, manteniendo los pesos top-8 originales y sin que el hijo desplace a la familia ancestral. Los padres permanecen congelados durante la especializacion del hijo. El router condicional se entrena midiendo el cambio de perdida de secuencia cuando una ranura elegible usa el hijo en lugar del padre y ajustando una regresion ridge por familia; en inferencia, el hijo entra si la ventaja predicha es positiva. La rama Integrated anade ademas un bloque decodificador con una puerta residual que, a cero, recupera exactamente los logits muestreados originales.

El post-entrenamiento parte de un piloto que compara SFT, destilacion privilegiada (PSD) y entrenamiento por recompensa; la rama PSD → GRPO produce el checkpoint D usado en los experimentos de crecimiento. Tras entrenamiento auxiliar de codigo, PSD supervisa a los expertos hijos con reparaciones verificadas y GRPO offline (perfil `halo-grpo`) compara propuestas de una misma peticion con recompensas derivadas de ejecucion sobre 19 grupos informativos de Ramda. Se verifico que los 1.003 tensores congelados conservan su hash y que recargar los ocho expertos hijos reproduce exactamente los logits de sonda.

## Capacidades

- Generacion de texto en el dominio de codigo y revision de parches (el entrenamiento auxiliar y las recompensas GRPO son de codigo).
- Razonamiento con esfuerzo configurable: la base Qwen4 alcanzo 42/45 decisiones correctas de code-review en configuracion xHigh frente a 22/45 en Off (con presupuestos de muestreo distintos).
- Reparacion de estados fallidos: continuaciones desde 12 estados previamente fallidos pasaron 17/24 con pista y 8/24 sin pista.
- Enrutamiento condicional por familia con seleccion de experto hijo basada en representacion del token.
- Capacidad de crecimiento arquitectonico: adicion de expertos hijos y de un bloque decodificador con puerta residual.
- Tool calling, function calling, agentes multi-paso, vision, audio y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo automatizada: el modelo hereda el comportamiento de Qwen4 en decisiones de code-review (42/45 en xHigh) y puede usarse como revisor de parches en pipelines internos, con la salvedad de que los datos de evaluacion son del propio autor.
- Reparacion de codigo con pistas: dado un estado de ejecucion fallido y una pista verificada, el modelo genera continuaciones que pasan 17/24 frente a 8/24 sin pista; util en bucles de auto-reparacion con informacion de diagnostico.
- Investigacion sobre expansion de capacidad: el repo permite reproducir el crecimiento de expertos y el bloque decodificador sobre Qwen4, con manifiestos de linaje y codigo de enrutamiento, para estudiar upcycling y preservacion funcional.
- Experimentos de enrutamiento MoE: el metodo de regresion ridge por familia para predecir la ventaja del hijo es reutilizable en otros MoE para decidir cuando activar expertos especializados.
- Entrenamiento con GRPO offline: la receta PSD → GRPO con recompensas derivadas de ejecucion sirve de plantilla para post-entrenamiento de modelos de codigo en entornos con verificador.
- Auditoria de integridad de pesos: la verificacion por hash de los 1.003 tensores congelados y la reproduccion exacta de logits de sonda son un patron para validar releases incrementales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son internos del autor:

| Prueba | Resultado |
|---|---|
| Code-review, configuracion xHigh (Qwen4 base) | 42/45 correctas |
| Code-review, configuracion Off (Qwen4 base) | 22/45 correctas |
| Reparacion desde 12 estados fallidos, con pista | 17/24 |
| Reparacion desde 12 estados fallidos, sin pista | 8/24 |
| Enrutamiento por familias al inicializar | 926 posiciones token-bloque usando hijos sin desplazar familias |
| Reproduccion checkpoint D | 12/12 respuestas y 6/6 ediciones correctas |
| Puerta residual a cero | recupera logits y 12 respuestas originales |
| Integridad tras GRPO | 1.003 tensores congelados con hash intacto |

## Requisitos de hardware

- VRAM estimada: no disponible para el delta; el modelo base Qwen4-35B-A3B (MoE con ~3B activos) requiere cargar los pesos completos de la base mas el delta de 25,5 M o 871,5 M parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Inferencia en GPU consumer: no disponible; depende del soporte de Qwen4-35B-A3B en cuantizacion.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repo aporta codigo de enrutamiento propio (`runtime/families.py`) que debe integrarse con la implementacion de Qwen4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cell Genesis Hereditary | ~35B + 25,5 M | no disponible | 12/12 reproduccion checkpoint D; 6/6 ediciones | no disponible | Hugging Face, 2,4 GB (deltas) |
| Cell Genesis Integrated | ~35B + 871,5 M | no disponible | no disponible | no disponible | Hugging Face, 2,4 GB (deltas) |
| Qwen4-35B-A3B (base) | ~35B MoE (~3B activos) | no disponible | 42/45 code-review xHigh | no disponible | Hugging Face |
| Adaptadores LoRA sobre Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks publicos independientes; todas las cifras proceden del autor y de evaluaciones internas con presupuestos de muestreo distintos entre configuraciones.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion del delta ni del modelo base.
- El repo contiene pesos incrementales (2,4 GB), no un modelo autonomo: es obligatorio disponer de Qwen/Qwen4-35B-A3B y del codigo de enrutamiento para reconstruir la arquitectura.
- Idiomas soportados no declarados; el entrenamiento documentado se centra en codigo.
- El enrutamiento condicional depende de un modelo de regresion ridge por familia; su comportamiento fuera de la distribucion de entrenamiento no esta caracterizado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La rama Integrated anade un bloque decodificador; con la puerta residual a cero se recupera el comportamiento original, pero no se documentan efectos con la puerta activa en produccion.
- Proyecto de investigacion con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4lFREDv3/cell-genesis-halo
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/4lFREDv3/cell-genesis-halo-data
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25111770
- Research Ledger (Space): https://huggingface.co/spaces/4lFREDv3/cell-research-ledger
- Envio a competicion: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/SUBMISSION.md
- Codigo de enrutamiento: https://huggingface.co/4lFREDv3/cell-genesis-halo/blob/38bdb20d0ca75cde179ce138db8bcb16e7375f50/runtime/families.py
- Experimentos de arquitectura: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/upcycling/RESULTS.md
- Metodo de entrenamiento del router: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/specialization/METHOD.md
- Estudio de razonamiento: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/xhigh/RESULTS.md
- Estudio de intervencion: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/pivots/RESULTS.md
- Piloto de post-entrenamiento: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/contrasts/RESULTS.md
- Residual writer: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/structural/RESULTS.md
- Controles de especializacion: https://github.com/4LFR3Dv1/halo/blob/da64a7a20793817cde34c63509075a0f63f7761e/competition/cell/specialization/RESULTS.md
- Video de vision general (72 s, MP4): https://huggingface.co/4lFREDv3/cell-genesis-halo/resolve/main/media/cell-motion-v2.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
