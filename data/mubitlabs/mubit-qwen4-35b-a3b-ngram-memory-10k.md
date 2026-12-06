# MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-10K

## Resumen

Mubit-Qwen4-35B-A3B-NGram-Memory-10K es un checkpoint publicado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 56,8 mil millones de parametros totales y 3 mil millones activos. La intervencion del autor no consiste en un fine-tuning clasico, sino en la instalacion de 10.000 hechos empresariales ("enterprise facts") directamente en los pesos del modelo, de modo que este los recupera sin necesidad de contexto externo ni de recuperacion aumentada (RAG).

El modelo resuelve un problema concreto: la memorizacion fiable de conocimiento propietario en el propio checkpoint, con capacidad de olvido selectivo. Segun la model card, alcanza un 99,77 % de recuerdo exacto multi-token sobre los 10.000 hechos (9.977/10.000) y un 96,0 % de recuerdo sobre reformulaciones no vistas, manteniendo el 100 % de las capacidades generales del modelo base. Ademas, permite eliminar selectivamente 500 hechos en 0,78 ms sin deriva de logits medible.

La relevancia actual reside en que ofrece una alternativa a RAG para conocimiento estatico y de alta precision, con licencia Apache 2.0 y un checkpoint autonomo que no requiere adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecucion. El repositorio ocupa 113,7 GB en BF16, distribuido en 33 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia qwen4_moe |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (sobre un backbone MoE de 35B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 documentado; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con capa MoE que activa 3B de sus 56,8B parametros totales por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base, MubitLabs aplica un procedimiento propietario de instalacion de memoria denominado NGram-Memory, que inyecta 10.000 hechos empresariales en los pesos. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, y no menciona fases de RLHF o DPO especificas para esta variante.

La innovacion tecnica destacable es la combinacion de memorizacion de alta fidelidad con retencion de capacidades: el modelo conserva 6/6 benchmarks de capacidad general (MMLU/GPQA, Coding, IFEval, CUAD y Safety) con un 0,0 % de caida respecto al base. Ademas, incorpora soporte de olvido selectivo: la eliminacion de 500 hechos de los 10.000 se completa en 0,78 ms, reduce el recuerdo de los hechos eliminados a 0,0 % y mantiene un 99,8 % de recuerdo canonico y un 97,3 % en reformulaciones, con una deriva maxima de logits de 0,000000 sobre 64/64 sondas retenidas. La evaluacion se realizo en BF16 sobre una NVIDIA H200 con decodificacion greedy y `trust_remote_code=False`.

## Capacidades

- Generacion de texto conversacional y recuperacion exacta de hechos instalados (recuerdo canonico del 99,77 % y 99,96 % de precision a nivel de token).
- Generalizacion a reformulaciones no vistas de los hechos memorizados (96,0 % de recuerdo).
- Razonamiento general y conocimiento enciclopedico heredados del modelo base (MMLU/GPQA al 100 % de retencion segun la model card).
- Generacion de codigo con retencion del 100 % en el benchmark de coding reportado.
- Seguimiento de instrucciones (IFEval 91,7 %).
- Procesamiento de documentos legales/contractuales (CUAD 100 %).
- Capacidad image-text-to-text segun los tags del repositorio, heredada del pipeline multimodal del base.
- Olvido selectivo de hechos concretos con preservacion del resto de la memoria.
- Compatibilidad con endpoints y despliegue estandar via transformers y vLLM.

## Casos de uso

- Base de conocimiento empresarial sin RAG: para catalogos de productos, politicas internas o datos de clientes estaticos, el modelo responde directamente desde los pesos con un 99,77 % de recuerdo exacto, eliminando la latencia y la complejidad de un pipeline de recuperacion.
- Atencion al cliente especializada: al memorizar hechos concretos de la empresa (precios, condiciones, procedimientos), el modelo responde de forma consistente en conversaciones multi-turno sin depender de la calidad del retriever.
- Cumplimiento normativo y contratos: con retencion del 100 % en CUAD, es adecuado para extraer y responder sobre clausulas contractuales memorizadas.
- Actualizacion controlada de conocimiento: el olvido selectivo en 0,78 ms permite retirar hechos obsoletos (por ejemplo, precios antiguos) sin reentrenar ni reconstruir indices, manteniendo intacto el resto de la memoria.
- Asistentes internos de soporte tecnico: la retencion de capacidades de codigo e instrucciones permite combinar respuestas sobre documentacion interna con generacion de codigo y tool calling.
- Evaluacion de memorizacion y privacidad: util para investigar hasta que punto un modelo puede almacenar y borrar informacion sensible en sus pesos, con metricas de deriva de logits y recuerdo verificables.
- Despliegue en produccion con vLLM: al ser un checkpoint autonomo con `trust_remote_code=False`, se integra en infraestructura estandar sin adaptadores ni hooks personalizados.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados en BF16 sobre 1x NVIDIA H200 con decodificacion greedy:

| Escala (k hechos) | Recuerdo canonico exacto | Recuerdo en reformulacion | KL fuera de tema (mediana / P95) | Retencion general |
|---|---:|---:|---|:---:|
| Qwen4-35B-A3B (base, n=500) | 0,0 % (0/500) | 0,0 % (0/1.000) | 0,00000 / 0,00000 | 6/6 |
| k = 512 (n=512) | 100,0 % (512/512) | 96,2 % (985/1.024) | 0,00133 / 0,01530 | 6/6 |
| k = 2.000 (n=500) | 99,8 % (499/500) | 96,7 % (967/1.000) | 0,00133 / 0,02397 | 6/6 |
| k = 5.000 (n=500) | 99,6 % (498/500) | 96,1 % (961/1.000) | 0,00162 / 0,06939 | 6/6 |
| k = 10.000 (n=500) | 99,6 % (498/500) | 96,0 % (960/1.000) | 0,00185 / 0,18284 | 6/6 |

Mediciones adicionales a k = 10.000: escaneo exacto completo de 9.977/10.000 (99,77 %) con 99,96 % de precision por token; retencion general 6/6 con 0,0 % de caida (MMLU/GPQA 100 %, Coding 100 %, IFEval 91,7 %, CUAD 100 %, Safety 100 %); eliminacion selectiva de 500 hechos en 0,784 ms con 99,8 % de recuerdo canonico y 97,3 % en reformulacion; y verificacion de recarga desde disco con 100 % de recuerdo canonico y 96,09 % en reformulacion (n=64).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,65 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 140-160 GB de memoria GPU para inferencia comoda.
- GPU recomendadas: NVIDIA H200 (validada por el autor), H100 80 GB en configuracion multi-GPU (2x), A100 80 GB en multi-GPU. No cabe en una unica GPU de 80 GB en BF16.
- Consumer GPU: no cabe en BF16 en ninguna consumer GPU; requeriria cuantizacion a 4-8 bits para intentar encajar en configuraciones de 48-96 GB, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers >= 5.27 con `trust_remote_code=False`, y vLLM (`vllm serve ... --dtype bfloat16`). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de olvido selectivo (0,784 ms) y no cifras de generacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Recuerdo de hechos | Licencia |
|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-NGram-Memory-10K | 56,8B / 3B | no disponible | 99,77 % exacto (10.000 hechos) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B / 3B | no disponible | 0,0 % (sin instalacion) | Apache 2.0 |
| Alternativas con memoria en pesos | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es contra el modelo base, ya que la model card no ofrece datos de otros modelos con memorizacion de hechos instalada. Frente al base, la diferencia es de 0,0 % a 99,77 % de recuerdo exacto sin perdida de capacidades generales.

## Limitaciones y advertencias

- El modelo esta disenado para 10.000 hechos concretos; no se documenta su comportamiento con conocimiento abierto mas alla de lo heredado del base.
- La KL fuera de tema en el percentil 95 crece con la escala (de 0,01530 a k=512 hasta 0,18284 a k=10.000), lo que sugiere una deriva creciente en respuestas fuera de dominio a medida que se instalan mas hechos.
- No se detallan sesgos conocidos ni evaluaciones de sesgo especificas para esta variante.
- Riesgo de alucinacion: no cuantificado en la model card; el recuerdo en reformulaciones es del 96,0 %, por lo que un 4 % de las parafrasis no se recuperan correctamente.
- Idiomas soportados no disponibles; la evaluacion reportada no especifica cobertura multilingue.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- El procedimiento NGram-Memory es propietario; no se publica la metodologia de instalacion ni de olvido, lo que dificulta auditar como se almacena la informacion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-10K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
