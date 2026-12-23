# aevionai/tinyverdicts-open-v0.1

## Resumen

TinyVerdicts-Open v0.1 es un adaptador LoRA experimental publicado por Aevion LLC sobre el modelo base `google/gemma-3-4b-it`. Su proposito declarado es la revision estructurada de afirmaciones y evidencias: dado un paquete de revision, el adaptador propone un veredicto (`PASS`, `HOLD`, `FAIL` o `UNKNOWN`) que un revisor humano o un verificador externo puede usar para decidir que inspeccionar a continuacion. El propio autor insiste en que el veredicto propuesto no autoriza acciones y que un verificador separado debe establecer la validez de la evidencia.

Tecnicamente es un adaptador PEFT de tipo LoRA (rango 16, alpha 32, dropout 0.05) aplicado sobre los modulos `down_proj`, `q_proj`, `v_proj`, `up_proj`, `gate_proj`, `k_proj` y `o_proj` del modelo Gemma 3 4B instruction-tuned. El repositorio ocupa 1,1 GB y contiene los pesos del adaptador en `safetensors`; los pesos del modelo base deben obtenerse por separado. El entrenamiento reportado en la model card original es supervised fine-tuning con PEFT 0.22.0, TRL 1.20.0 y Transformers 5.27.1.

Es relevante como ejemplo de adaptador de bajo coste para tareas de verificacion y control de calidad en pipelines de agentes, pero su estado es claramente experimental: la evaluacion asociada (ProofBench-Edge v0.1) esta marcada como `UNTESTED` en todas sus ramas y no hay metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer causal (base: google/gemma-3-4b-it) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 1,1 GB en el repo; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B IT, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican sobre el base; no se declaran cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a los terminos de acceso y licencia de Google para el base Gemma 3 4B IT) |
| Formato de pesos | `safetensors` (adaptador LoRA, `adapter_model.safetensors`) |

Configuracion del adaptador declarada:

| Parametro | Valor |
|---|---|
| Task | `CAUSAL_LM` |
| Rank (r) | 16 |
| Alpha | 32 |
| Dropout | 0.05 |
| Modulos objetivo | `down_proj`, `q_proj`, `v_proj`, `up_proj`, `gate_proj`, `k_proj`, `o_proj` |
| Base declarada | `google/gemma-3-4b-it` |
| Libreria | PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 insertado en los siete modulos lineales de atencion y MLP del transformer Gemma 3 4B instruction-tuned. Al ser un adaptador, no modifica la arquitectura del base: la inferencia requiere cargar `google/gemma-3-4b-it` y aplicar el adaptador encima. El autor advierte explicitamente de que existe otra variante (`tinyverdicts-open`, sobre base LFM) que no es intercambiable con esta.

El entrenamiento reportado en la model card original es supervised fine-tuning con PEFT 0.22.0, TRL 1.20.0 y Transformers 5.27.1. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La documentacion revisada no reprodujo el entrenamiento. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en modo conversacional sobre el base Gemma 3 4B IT.
- Propuesta de veredictos estructurados en cuatro clases: `PASS`, `HOLD`, `FAIL` y `UNKNOWN`.
- Revision de paquetes de afirmaciones y evidencias, pensada para alimentar una cola de revision.
- Integracion con un verificador externo que valida esquema, digests, politica y alcance antes de la inferencia.
- Soporte de tool calling y function calling: no declarado.
- Soporte de agentes y razonamiento multi-paso: no declarado; el diseno contempla un bucle de revision con verificador externo, no autonomia del adaptador.
- Capacidades multilingues: no declaradas.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio en el adaptador.

## Casos de uso

- Revision de colas de aprobacion en pipelines internos: el adaptador propone `PASS`, `HOLD`, `FAIL` o `UNKNOWN` para cada paquete de evidencia, y un verificador externo bloquea la accion si la evidencia falta o la salida es invalida. Es adecuado porque el diseno separa la propuesta del adaptador de la decision final.
- Triaje de solicitudes de cambio en repositorios: ante una afirmacion sobre un cambio de codigo y su evidencia adjunta, el adaptador sugiere que revisar primero; el verificador comprueba digests y alcance antes de continuar.
- Control de calidad documental: revision de afirmaciones con evidencia citada en informes internos, usando el veredicto como senal de priorizacion para revisores humanos.
- Filtrado previo en sistemas de compliance: el adaptador marca casos dudosos como `HOLD` o `UNKNOWN` para revision manual, sin certificar cumplimiento por si mismo.
- Evaluacion comparativa de jueces LLM: la model card describe un banco de ablaciones (ProofBench-Edge v0.1) en el que este adaptador se compara con un juez frontier y con un pre-gate determinista; util para disenar experimentos de verificacion.
- Prototipado de asistentes de revision con presupuesto reducido: al ser un LoRA sobre un base de 4B, permite desplegar un revisor especializado sin servir un modelo frontier completo, siempre que se respete la licencia del base.
- Generacion de recibos de decision: el diseno exige que el decisor externo registre politica y digests de entrada en un recibo; el adaptador aporta la propuesta inicial del veredicto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de ablaciones de ProofBench-Edge v0.1 con todas las celdas marcadas como `PENDING` y estado `UNTESTED`:

| Rama de ablacion | Tasa de falsa aceptacion S1-S3 | Riesgo selectivo S4-S5 a cobertura | Latencia p95 (ms) | Coste / 1M veredictos | Estado |
|---|---|---|---|---|---|
| 1. Solo pre-gate determinista | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 2. Solo `tinyverdicts-open-v0.1` (sin pre-gate) | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 3. Pre-gate + `tinyverdicts-open-v0.1` + sello OVRS | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 4. Solo juez LLM frontier (rubrica zero-shot) | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 5. Juez LLM frontier + pre-gate identico | PENDING | PENDING | PENDING | PENDING | UNTESTED |

El autor indica explicitamente que no deben reclamarse metricas de rendimiento medidas hasta que exista una evaluacion sellada en held-out y una replica independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el adaptador se aplica sobre un modelo base de 4B parametros; el consumo dependera de la precision y cuantizacion del base, no declaradas.
- GPU recomendadas: no disponibles. El base Gemma 3 4B IT es un modelo de 4B; no se aportan recomendaciones de GPU en la ficha.
- Cabe en GPU consumer: no confirmado en la informacion disponible; depende del base y de su cuantizacion.
- Opciones de despliegue: no declaradas. La libreria es PEFT, por lo que el flujo natural es cargar el base con Transformers y aplicar el adaptador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la tabla de ProofBench-Edge marca la latencia p95 como `PENDING`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas para comparar con alternativas. La unica comparacion documentada es la variante `tinyverdicts-open` sobre base LFM, que el autor declara no intercambiable con este adaptador.

| Modelo | Base | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| tinyverdicts-open-v0.1 | google/gemma-3-4b-it | Adaptador LoRA r=16 sobre base 4B | No disponible | No disponible | Experimental, evaluacion UNTESTED |
| tinyverdicts-open | LFM (no especificado) | No disponible | No disponible | No disponible | No intercambiable con v0.1 |
| google/gemma-3-4b-it | — | 4B | No disponible en esta ficha | Terminos de Google | Modelo base estable |

## Limitaciones y advertencias

- El autor advierte de que el adaptador puede malinterpretar una afirmacion o producir salida invalida; no debe usarse para autorizar acciones, certificar cumplimiento ni sustituir una prueba formal.
- Incluso un `PASS` bien formado no concede permiso: la decision final debe verificarla un actor externo y quedar registrada en un recibo con politica y digests.
- La evaluacion ProofBench-Edge v0.1 esta completamente sin ejecutar (`UNTESTED`, `PENDING`), por lo que no hay garantias de precision, latencia, hardware ni coste.
- No se declara licencia del adaptador; la model card remite a los terminos de acceso y licencia de Google para el base Gemma 3 4B IT. Es necesario revisar y obtener los permisos aplicables antes de uso o redistribucion.
- No se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- El adaptador no es intercambiable con la variante sobre base LFM; cargarlo sobre el base equivocado invalida el resultado.
- El entrenamiento no fue reproducido por la revision documental citada; las versiones de PEFT, TRL y Transformers describen el registro de entrenamiento, no una validacion independiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor senala explicitamente la posibilidad de malinterpretar afirmaciones o emitir salidas invalidas; no hay tasas medidas.

## Enlaces

- Hugging Face: https://huggingface.co/aevionai/tinyverdicts-open-v0.1
- Model card original (revision fijada): https://huggingface.co/aevionai/tinyverdicts-open-v0.1/blob/794cd95e46d7577b0c9927e0f357514c9f29b08f/README.md
- Configuracion del adaptador: https://huggingface.co/aevionai/tinyverdicts-open-v0.1/blob/794cd95e46d7577b0c9927e0f357514c9f29b08f/adapter_config.json
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Variante sobre base LFM: https://huggingface.co/aevionai/tinyverdicts-open
