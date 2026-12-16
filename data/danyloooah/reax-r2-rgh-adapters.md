# danyloooah/reax-r2-rgh-adapters

## Resumen

`danyloooah/reax-r2-rgh-adapters` es un conjunto de adaptadores LoRA publicados por el usuario danyloooah sobre el modelo base `MachinePulseAI/karpo-decision-31B`, un modelo de 31.000 millones de parametros orientado a tareas de decision. El repositorio contiene unicamente los pesos de los adaptadores (2,9 GB en total), no el modelo completo, por lo que su uso requiere descargar y cargar el modelo base por separado y aplicar los adaptadores encima.

La ficha se publica bajo licencia Apache 2.0 y el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los ficheros. No se dispone de informacion sobre el pipeline, los idiomas soportados, la arquitectura interna del modelo base ni los datos de entrenamiento de los adaptadores, ya que la model card publica no incluye esos detalles.

Su relevancia es limitada fuera del contexto de experimentacion con el modelo base `karpo-decision-31B`: al tratarse de adaptadores LoRA sin documentacion tecnica asociada, solo resulta util para usuarios que ya trabajen con ese modelo concreto y quieran evaluar el ajuste fino propuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base `MachinePulseAI/karpo-decision-31B`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el modelo base tiene 31B segun su nombre; el tamano de los adaptadores no se detalla) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 2,9 GB con adaptadores LoRA; formato concreto de los ficheros no especificado) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA (Low-Rank Adaptation) disenados para aplicarse sobre el modelo base `MachinePulseAI/karpo-decision-31B`. Los LoRA congelan los pesos originales del modelo base e insertan matrices de bajo rango entrenables en determinadas capas, lo que reduce de forma significativa el numero de parametros a entrenar y el almacenamiento necesario (en este caso, 2,9 GB frente a los decenas de GB que ocuparia un modelo de 31B en precision completa).

No se ha publicado informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas), el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se detalla el rango de los adaptadores, las capas objetivo ni los hiperparametros de entrenamiento.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Al estar construido sobre un modelo de 31B orientado a "decision", es previsible que herede las capacidades del modelo base, pero estas no se detallan.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de ajuste fino sobre `karpo-decision-31B`: un equipo que ya utilice el modelo base puede cargar estos adaptadores con librerias como PEFT y comparar el rendimiento antes y despues del ajuste en sus tareas de decision.
- Experimentacion academica con LoRA: el repositorio sirve como ejemplo practico de adaptadores de bajo rango aplicados a un modelo de 31B, util para estudiar el impacto del ajuste fino parametrizado eficiente.
- Prototipado rapido de variantes: al ocupar solo 2,9 GB, los adaptadores permiten intercambiar configuraciones de ajuste sin duplicar el modelo base completo en disco.
- Integracion en pipelines de investigacion: si el modelo base encaja en un flujo de toma de decisiones automatizada, los adaptadores pueden aplicarse en tiempo de carga con PEFT sin modificar el pipeline existente.
- Reproduccion de experimentos: investigadores que necesiten reproducir resultados de ajuste fino sobre este modelo base pueden descargar los adaptadores (previa aceptacion de condiciones) y aplicarlos con los mismos hiperparametros.
- Base para nuevos ajustes incrementales: los adaptadores pueden servir como punto de partida para entrenar variantes adicionales sobre el mismo modelo base sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 31B. En cuantizacion de 4 bits se estiman aproximadamente 18-20 GB de VRAM; en precision completa (FP16/BF16) se requeririan alrededor de 62 GB. Los adaptadores LoRA anaden una sobrecarga minima (del orden de unos pocos GB en memoria).
- GPU recomendadas: para el modelo base en precision completa, A100 80GB o H100; para cuantizacion 4/8 bits, RTX 4090 (24 GB) o A6000 (48 GB) pueden ser suficientes.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas de 4 bits sobre RTX 4090 o GPUs con 24 GB o mas, siempre que el modelo base se cuantice adecuadamente.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI para el modelo base; PEFT para cargar y aplicar los adaptadores LoRA. La combinacion concreta de LoRA y motor de inferencia no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `danyloooah/reax-r2-rgh-adapters` (LoRA sobre karpo-decision-31B) | 31B (base) + adaptadores | No disponible | Apache 2.0 | Gated en Hugging Face |
| `MachinePulseAI/karpo-decision-31B` (modelo base) | 31B | No disponible | No disponible | No disponible |
| Otros adaptadores LoRA publicos sobre modelos de 30B+ | Variable | Variable | Variable | Publicos en Hugging Face |

No se dispone de datos suficientes para establecer una comparativa tecnica rigurosa con alternativas concretas, ya que faltan especificaciones del modelo base y de los propios adaptadores.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, datos de entrenamiento, capacidades ni limitaciones.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Dependencia del modelo base: los adaptadores no son autonomos; sin `MachinePulseAI/karpo-decision-31B` no pueden utilizarse.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 en el repositorio de adaptadores, pero deben verificarse las condiciones del modelo base y de la aceptacion gated antes de uso comercial.
- Caveat para produccion: sin benchmarks ni documentacion tecnica, no se recomienda su uso en entornos productivos sin una evaluacion previa exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyloooah/reax-r2-rgh-adapters
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
