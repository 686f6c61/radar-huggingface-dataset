# Corban1620/WELQ-Nemotron-Cascade-3-30B-A3B

## Resumen

WELQ-Nemotron-Cascade-3-30B-A3B es una cuantizacion del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Corban1620 bajo el formato y la libreria WELQ v1.0.0 en su tier Ultra. El modelo original es una arquitectura hibrida que combina Mamba-2, capas de mezcla de expertos (MoE) y atencion, con aproximadamente 30.000 millones de parametros totales segun indica su denominacion.

El problema que resuelve esta publicacion es la reduccion del coste de inferencia y almacenamiento del modelo base mediante cuantizacion de pesos a 2,0, 2,25, 2,5 y 3,0 bits por peso (bpw), empaquetada en ramas separadas con formato `.safetensors` sin pickle. La relevancia actual reside en que permite ejecutar un modelo de 30.000 millones de parametros en entornos con menos memoria y mantener una fidelidad frente al profesor BF16 medida con KLD, perplejidad y acuerdo Top-1.

A fecha de creacion (31 de diciembre de 2026) el repositorio tiene 0 descargas y 0 likes en Hugging Face, y ocupa 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / MoE / atencion (segun la model card del modelo base) |
| Parametros totales | 30B (indicado en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K segun la etiqueta de cuantizacion del checkpoint `3.0bpw` («Col128 T=64, 64K context»); no disponible para el resto de ramas |
| Tipos de cuantizacion | WELQ v1.0.0, tier Ultra, en 2,0 bpw, 2,25 bpw, 2,5 bpw y 3,0 bpw |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (pesos; el motor WELQ se distribuye bajo AGPL-3.0) |
| Formato de pesos | `.safetensors` (zero-pickle), en ramas por nivel de bpw |

## Arquitectura y entrenamiento

El modelo base, nvidia/Nemotron-Labs-Cascade-3-30B-A3B, es una arquitectura hibrida que combina capas Mamba-2 (modelos de espacio de estado), componentes MoE (mezcla de expertos) y capas de atencion. La publicacion de Corban1620 no es un reentrenamiento, sino una cuantizacion post-entrenamiento del modelo base mediante la libreria WELQ v1.0.0 en tier Ultra, con cuatro niveles de precision en bits por peso.

La cuantizacion se evalua contra el profesor BF16 en una suite de 11 dominios (Agentic Coding, Code Editing, Code Generation, General Chat, Mathematics, Multi-Turn Chat, Short Chat y cuatro variantes de Tools: Multi-Step, No-Call, Parallel y Single). Las metricas reportadas son KLD (nats/token), PPL de la modelo cuantizada y acuerdo Top-1 frente al profesor. El checkpoint de 3,0 bpw emplea el formato `welq_nemotron_cascade3_ultra_exp141` con ajuste «Col128 T=64», que sugiere cuantizacion por columnas y temperatura de calibracion; el resto de ramas usan `welq_nemotron_cascade3_ultra_v151`. No se dispone de informacion detallada sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en el modelo base a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y resolucion de matematicas: el dominio Mathematics alcanza un acuerdo Top-1 de 95,36 % en 2,0 bpw y 97,51 % en 3,0 bpw.
- Generacion y edicion de codigo: los dominios Code Generation y Code Editing llegan a 96,07 % y 95,90 % de acuerdo Top-1 en 3,0 bpw.
- Agentic Coding: el modelo base se evalua en tareas de codigo agentico, con acuerdo Top-1 de 88,78 % (2,0 bpw) a 93,86 % (3,0 bpw).
- Soporte de tool calling y function calling en cuatro modalidades: llamada unica, llamadas paralelas, llamadas multi-paso y ausencia de llamada. En Tools (Multi-Step) el acuerdo Top-1 alcanza 98,89 % en 3,0 bpw.
- Capacidad para manejar contexto largo (hasta 64K en la configuracion del checkpoint `3.0bpw`).
- No se anuncian capacidades de vision, audio ni etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de desarrollo asistido o CI para sugerir y editar codigo, aprovechando el alto acuerdo Top-1 en los dominios Code Generation y Code Editing (por encima del 95 % en 3,0 bpw).
- Agentes autonomos de programacion: la evaluacion Agentic Coding indica que el modelo base fue disenado para resolver tareas de codigo en varios pasos, adecuado para agentes que planifican, ejecutan y verifican cambios de codigo.
- Orquestacion de herramientas (tool calling): con soporte verificado para llamadas unicas, paralelas y multi-paso, el modelo encaja en flujos que invocan APIs, buscan informacion y encadenan acciones dentro de un asistente.
- Asistentes conversacionales multi-turno: la ventana de contexto y el dominio Multi-Turn Chat permiten mantener conversaciones largas, aunque la evaluacion muestra una degradacion mayor en Short Chat (80-88 % Top-1) frente a otros dominios.
- Copilotos matematicos y de razonamiento: el domino Mathematics obtiene mas de 95 % de acuerdo Top-1, adecuado para asistentes que explican pasos de calculo o verifican derivaciones.
- Despliegue en infraestructura con memoria restringida: las ramas de 2,0-2,5 bpw reducen el peso a texto de 8,9-10,9 GB, lo que permite servir el modelo en GPU de menor capacidad o en entornos on-premise sin perder demasiada fidelidad (KLD medio de 0,068-0,092 nats/token en esos niveles).
- Evaluacion de cuantizacion y research educativo: el repositorio incluye metricas detalladas por dominio y por bpw que sirven para estudiar el trade-off calidad/memoria en modelos hibridos Mamba-2/MoE.

## Benchmarks y rendimiento

Se presentan resultados de la suite interna de 11 dominios frente al profesor BF16. No son benchmarks estandar (MMLU, HumanEval, GSM8K); la model card no proporciona resultados de benchmarks publicos.

### Metrica agregada por nivel de cuantizacion

| Rama | KLD medio (nats/token) | PPL medio | Top-1 (%) |
|---|---:|---:|---:|
| `2.0bpw` | 0,092257 | 2,1966 | 90,73 |
| `2.25bpw` | 0,079048 | 2,1967 | 91,40 |
| `2.5bpw` | 0,068308 | 2,1884 | 91,94 |
| `3.0bpw` | 0,022452 | 2,1429 | 95,42 |

### Detalle por dominio en `3.0bpw` (mejor configuracion)

| Dominio | KLD (nats/token) | PPL | Top-1 (%) |
|---|---:|---:|---:|
| Agentic Coding | 0,041212 | 2,3603 | 93,86 |
| Code Editing | 0,013701 | 1,9008 | 95,90 |
| Code Generation | 0,018133 | 1,9763 | 96,07 |
| General Chat | 0,032667 | 2,8037 | 93,99 |
| Mathematics | 0,010987 | 1,7454 | 97,51 |
| Multi-Turn Chat | 0,028638 | 2,9608 | 92,97 |
| Short Chat | 0,062626 | 5,5547 | 88,06 |
| Tools (Multi-Step) | 0,005757 | 1,2698 | 98,89 |
| Tools (No-Call) | 0,023604 | 2,1806 | 94,74 |
| Tools (Parallel) | 0,025035 | 2,1521 | 96,21 |
| Tools (Single) | 0,012665 | 1,9157 | 97,13 |

### Detalle por dominio en `2.0bpw`

| Dominio | KLD (nats/token) | PPL | Top-1 (%) |
|---|---:|---:|---:|
| Agentic Coding | 0,143905 | 2,5142 | 88,78 |
| Code Editing | 0,068227 | 1,9346 | 91,85 |
| Code Generation | 0,079675 | 2,0078 | 91,70 |
| General Chat | 0,126057 | 2,9285 | 87,41 |
| Mathematics | 0,053276 | 1,7797 | 95,36 |
| Multi-Turn Chat | 0,125044 | 2,9858 | 85,75 |
| Short Chat | 0,232080 | 5,7729 | 78,02 |
| Tools (Multi-Step) | 0,028763 | 1,2741 | 97,68 |
| Tools (No-Call) | 0,104067 | 2,2634 | 88,60 |
| Tools (Parallel) | 0,083208 | 2,2114 | 92,05 |
| Tools (Single) | 0,057273 | 1,9274 | 93,69 |

## Requisitos de hardware

- VRAM estimada para pesos en inferencia, segun el tamano de texto reportado por rama:
  - `2.0bpw`: aproximadamente 8,9 GB de pesos (text bytes 8.923.007.800).
  - `2.25bpw`: aproximadamente 9,9 GB.
  - `2.5bpw`: aproximadamente 10,9 GB.
  - `3.0bpw`: aproximadamente 13,0 GB.
- Con activaciones, cache KV y overhead del runtime, la RAM/VRAM total necesaria sera superior a la del peso puro; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles. Por tamano de pesos, las ramas de 2,0-2,5 bpw pueden caber en GPUs de consumo con 16-24 GB (por ejemplo, RTX 4090), y la de 3,0 bpw en GPUs de 24 GB o superiores con margen limitado. Las GPUs de datacenter (A100, H100) ofrecen holgura adicional, especialmente para el contexto de 64K.
- Opciones de despliegue: el unico runtime documentado en la model card es `welq serve ./welq-model --spec-mode auto --host 127.0.0.1 --port 8080`, con descarga mediante `hf download ... --revision <bpw>`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WELQ-Nemotron-Cascade-3-30B-A3B (esta publicacion) | 30B (hibrido Mamba-2/MoE) | hasta 64K en `3.0bpw` | Top-1 medio 90,73-95,42 % frente al profesor segun bpw | `other` (motor AGPL-3.0) | Hugging Face, 0 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (modelo base BF16) | 30B | no disponible | profesor de referencia | licencia upstream no disponible | Hugging Face |
| WELQ Nemotron-Cascade-Omnichonk 2.50 (`wc260`) | no disponible | no disponible | citado en la model card: supera a Cascade-3 en calidad pero pierde metrica Mean-KL | no disponible | no disponible |
| WELQ Honkware SC | no disponible | no disponible | citado en la model card: supera a Muse-Glimmer en PPL | no disponible | no disponible |
| WELQ Muse-Glimmer | no disponible | no disponible | citado en la model card: gana en Mean/Median KL y Top-1 frente a Honkware, pierde en PPL | no disponible | no disponible |

No se han proporcionado datos cuantitativos detallados de los modelos comparables; las referencias anteriores proceden de las notas de honestidad de la propia model card.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta `language: en`; no hay datos de capacidades multilingues.
- La licencia es `other`, no una licencia abierta estandar como Apache-2.0 o MIT; el motor WELQ se distribuye bajo AGPL-3.0 y los pesos base permanecen sujetos a sus licencias upstream, por lo que el uso comercial requiere revision legal expresa.
- La cuantizacion degrada la fidelidad especialmente en Short Chat (PPL de 5,55-5,77 frente a valores inferiores a 3 en la mayoria de dominios) y en Agentic Coding con 2,0 bpw (KLD 0,144 y Top-1 88,78 %).
- La rama `3.0bpw` despues de la degradacion es notablemente mejor que el resto (KLD medio 0,022 frente a 0,068 en 2,5 bpw), lo que sugiere que los niveles 2,0-2,5 bpw implican un compromiso acusado.
- Las notas del autor admiten explicitamente que Cascade-3 pierde frente a Honkware SC en calidad y que otros modelos WELQ presentan ciertos fallos de PPL y mediana de KL; la informacion es parcial y proviene de la propia model card.
- El runtime `welq` es la unica via de despliegue documentada y es menos maduro que vLLM, llama.cpp o TGI; la ausencia de integracion con ecosistemas estandar limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta: no hay validacion externa de la comunidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Al ser un cuantizado de 30B con perdida de precision, el riesgo tiende a incrementarse en las ramas de menor bpw.
- No se han publicado evaluaciones en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Corban1620/WELQ-Nemotron-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Evidencia de release WELQ v1.0.0 (referenciada en la model card como rutas del repositorio WELQ, no se proporciona URL): `exp_opt/exp_opt166/README.md` y `RELEASE_v1.0.md`
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
