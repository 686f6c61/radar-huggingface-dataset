# DuoNeural/RMSN-99M-Omega12-mw72-L18-NoUpstreamAnchor-Topology116

## Resumen

RMSN-99M-Omega12-mw72-L18-NoUpstreamAnchor-Topology116 es un modelo de lenguaje de 98,8 millones de parametros desarrollado por DuoNeural Research bajo una arquitectura propietaria denominada Resonant Metriplectic Sheaf Network (RMSN). El modelo se presenta como un experimento de investigacion sobre dinamica de entrenamiento y formacion de estructuras internas (denominadas "solitones" en la model card), mas que como un modelo orientado a produccion. Su identificador interno es mw72_L18_s2 y corresponde a la topologia numero 116 de una serie de observaciones del laboratorio.

La peculiaridad principal del modelo es que, segun la model card, es la primera topologia RMSN observada en la que falta el par de anclaje "upstream" {L0,L1}, presente en las 115 topologias anteriores. El primer soliton aparece en la capa L4. El autor atribuye este comportamiento a una cascada caotica que impidio la cristalizacion secundaria completa, dejando el modelo en un estado intermedio de cascada con un valor de val_lyap de -0,0190.

Por su tamano (98,8M) y su perplexity de validacion (107,2), el modelo no es competitivo con modelos de lenguaje convencionales de su categoria. Su interes es fundamentalmente cientifico: documenta un fenomeno de entrenamiento y una topologia interna concreta. La informacion disponible sobre capacidades funcionales, idiomas o entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Resonant Metriplectic Sheaf Network (RMSN) |
| Parametros totales | 98,8M |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, segun el ejemplo de uso de la model card) |

Parametros arquitectonicos adicionales declarados en la model card: D=648 (dimension), L=18 (capas), M_w=72, Omega=1/2, M_eff=3. Solitones en L4, L5, L9 y L13-L17.

## Arquitectura y entrenamiento

La arquitectura es una RMSN (Resonant Metriplectic Sheaf Network), una propuesta no estandar que no corresponde a un transformer clasico ni a un SSM conocido. La model card describe la formacion de "solitones" en determinadas capas y distingue estados de "cristalizacion" primaria y secundaria, con un mecanismo denominado KZ (probablemente Kibble-Zurek) que gobierna transiciones de fase durante el entrenamiento. Los detalles matematicos de la arquitectura no se proporcionan en la informacion disponible.

Respecto al entrenamiento, la model card indica que el modelo (s2) entro inmediatamente en cascada, sin fase metastable inicial, a diferencia del modelo hermano s1, que mantuvo una fase metastable entre los pasos 2k y 14k antes de entrar en cascada. El entrenamiento se prolongo hasta 100.000 pasos y termino en un estado oscilatorio de cascada que nunca alcanzo una cristalizacion secundaria limpia. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto: no hay evidencia documentada en la model card sobre calidad o comportamiento generativo.
- Razonamiento, codigo, matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La unica metrica funcional publicada es val_ppl = 107,2, que indica una calidad de modelado limitada.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el modelo sirve como caso de estudio de una trayectoria de entrenamiento caotica que no converge a cristalizacion secundaria, util para quienes estudien transiciones de fase en redes neuronales.
- Reproduccion de topologias internas: permite analizar la formacion de solitones por capas y contrastar la hipotesis del anclaje upstream {L0,L1} frente a la topologia #116.
- Estudio comparativo s1 vs s2: al compartir M_eff=3 con la topologia #113, facilita comparaciones controladas sobre el efecto de la fase metastable inicial en la estructura final.
- Docencia y divulgacion de arquitecturas no convencionales: util como ejemplo de arquitectura experimental con nomenclatura propia (solitones, cascada, cristalizacion).
- Experimentacion con el mecanismo KZ: el modelo documenta la supresion del anclaje upstream bajo condiciones de cascada violenta, lo que puede servir para validar modelos teoricos del mecanismo.
- Pruebas de carga de checkpoints PyTorch: el ejemplo de uso (torch.load sobre rmsn_best.pt) permite verificar pipelines de inspeccion de pesos en entornos de investigacion.

No se recomienda su uso en aplicaciones de produccion orientadas al usuario final dada la ausencia de datos sobre calidad, contexto, idiomas y seguridad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_ppl | 107,2 |
| val_lyap | -0,0190 (estado de cascada intermedia) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se ofrecen comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 98,8M de parametros, en fp32 ocuparia aproximadamente 0,4 GB de pesos; en fp16 unos 0,2 GB. La VRAM total dependera del contexto y del codigo de inferencia, no documentado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) deberia poder cargar los pesos; el cuello de botella es la implementacion de la arquitectura, no la memoria.
- Cabe en GPU consumer: si, por tamano, siempre que exista codigo compatible con la arquitectura RMSN.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El unico ejemplo de uso es torch.load en CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-99M-Omega12-mw72-L18 (este) | 98,8M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| RMSN topologia #113 (s1, mismo laboratorio) | no disponible (M_eff=3) | no disponible | no disponible | Referenciado en la model card |
| Modelos de lenguaje convencionales de ~100M | ~100M | variable | variable | Amplia |

No se dispone de datos de rendimiento comparables con modelos convencionales de tamano similar. La comparacion mas directa es con la topologia #113 del mismo laboratorio, que si presenta anclaje upstream y cristalizacion secundaria completa.

## Limitaciones y advertencias

- Calidad de modelado limitada: val_ppl de 107,2 es muy alta para estandares de modelos de ~100M entrenados en corpus generales.
- Entrenamiento no convergido: el autor declara que el modelo termino en un estado de cascada oscilatoria sin cristalizacion secundaria limpia.
- Ausencia de documentacion funcional: no hay informacion sobre tokenizador, contexto, idiomas, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado; sin datos de alineacion (RLHF/DPO) documentados.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de entrenamiento impide descartar obligaciones derivadas de los datos originales.
- Caveat para produccion: el modelo parece ser un artefacto de investigacion; no hay evidencia de estabilidad, soporte ni mantenimiento.
- Fecha de creacion inusual (2026-11-29) y cero descargas: tratar con cautela cualquier afirmacion de la model card no verificable de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-99M-Omega12-mw72-L18-NoUpstreamAnchor-Topology116
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
