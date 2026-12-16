# heimy/energy-jev-v2-models

## Resumen

Energy-Jev v2 models es un repositorio de artefactos de entrenamiento asociados al benchmark Energy-Jev v2, publicado por el autor heimy. No se trata de un modelo fundacional nuevo, sino de un conjunto de adaptadores LoRA y cabezales especialistas entrenados sobre dos modelos base distintos: un modelo de lenguaje `vllm-sr/d3-flash` (para las variantes EJ y EJV) y el codificador visual `facebook/dinov2-small` (para los especialistas S2). Los dominios de aplicacion son energia solar, eolica, inspeccion y red electrica.

El repositorio ocupa 3,7 GB e incluye adaptadores LoRA para tres semillas (2701, 2702 y 2703) y especialistas DINOv2 por cada una de las 10 decisiones in-domain del benchmark. La relevancia actual es metodologica: documenta de forma transparente resultados de transferencia held-out, donde el adaptador EJ no mejora al modelo base zero-shot (diferencia emparejada de -0,7 puntos y ECE peor: 0,155 frente a 0,101). El autor restringe explicitamente su uso a triaje, no a proteccion, conmutacion ni control autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer (`vllm-sr/d3-flash`) y especialistas sobre ViT (`facebook/dinov2-small`) |
| Parametros totales | No disponible (solo se distribuyen adaptadores y cabezales; los pesos base se descargan aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores LoRA y `model.pt` en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para adaptadores LoRA; `model.pt` (dict de tensores float32, 225 entradas) para especialistas S2 |

## Arquitectura y entrenamiento

El repositorio contiene tres familias de artefactos. La familia EJ consiste en un adaptador LoRA sobre `vllm-sr/d3-flash` (revision 67e03e1), entrenado con los splits de entrenamiento in-domain del benchmark. La familia EJV aplica la misma receta anadiendo LoRA en el lado de vision; el autor indica que la primera ejecucion fue invalida y no se incluye. La familia S2 contiene un especialista DINOv2-S independiente por cada decision in-domain, a 224 px, con `model.pt` guardado mediante `torch.save` y cargado con `torch.load(..., weights_only=True)`, acompanado de un `receipt.json` con el setting y los hashes. Cada familia se repite para las semillas 2701, 2702 y 2703.

La variante EJW no se almacena: se reproduce mediante WiSE-FT con lambda=0,5 a partir de los adaptadores EJ, sin reentrenamiento. Los pesos base no estan incluidos en el repositorio y deben descargarse de sus fuentes upstream. No se dispone de informacion sobre volumen de tokens, composicion del dataset de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Clasificacion y decision sobre escenarios de energia solar, eolica, inspeccion y red electrica, en el marco del benchmark Energy-Jev v2.
- Adaptacion LoRA sobre un modelo de lenguaje (`vllm-sr/d3-flash`) para las variantes EJ y EJV.
- Especialistas visuales DINOv2-S por decision para las 10 tareas in-domain (variante S2).
- Evaluacion reproducible mediante scripts proporcionados (`energy_jev_v2_d3_eval.py`, `energy_jev_v2_specialist.py`, `energy_jev_v2_wise_eval.py`, `energy_jev_local_validate.py`).
- No hay informacion sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Triaje de incidencias en inspeccion de infraestructura energetica: los especialistas S2 clasifican imagenes de 224 px en las 10 decisiones in-domain, adecuados como primera capa de filtrado antes de revision humana.
- Analisis de imagenes de paneles solares y aerogeneradores: el especialista DINOv2-S por decision permite asignar una etiqueta concreta por tarea sin cargar un modelo mayor.
- Evaluacion comparativa de metodos de adaptacion: el repositorio sirve para reproducir el benchmark Energy-Jev v2 y comparar LoRA (EJ/EJV), WiSE-FT (EJW) y especialistas (S2) bajo las mismas condiciones.
- Investigacion sobre transferencia held-out: los resultados publicados permiten estudiar el deterioro de calibracion (ECE 0,155 frente a 0,101 del base) al salir del dominio de entrenamiento.
- Validacion local de calibracion: el script `energy_jev_local_validate.py` permite recalibrar y verificar ECE sobre datos propios antes de cualquier despliegue.
- Reproduccion de experimentos con multiples semillas: las tres semillas permiten estimar varianza de los resultados en las 10 decisiones in-domain.
- No es adecuado para proteccion, conmutacion ni control autonomo de red, segun la advertencia explicita del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card (balanced accuracy, media sobre settings, test agrupado; leidos de `final/test_analysis.json` y `final/exploratory_analysis.json`):

| Comparacion | Valor |
|---|---|
| In-domain (10 settings): EJ | 0,790 |
| In-domain (10 settings): especialistas S2 | 0,847 |
| Held-out (12 settings): BASE | 0,690 |
| Held-out (12 settings): EJ | 0,681 |
| Diferencia emparejada EJ menos BASE (puntos) | -0,7 |
| Held-out ECE: BASE | 0,101 |
| Held-out ECE: EJ | 0,155 |

La transferencia held-out es pobre: EJ no mejora al base zero-shot en promedio y empeora la calibracion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 3,7 GB, pero los pesos base de `vllm-sr/d3-flash` y `facebook/dinov2-small` se descargan aparte y determinan el consumo real.
- Los especialistas S2 se basan en DINOv2-S a 224 px, un modelo pequeno que cabe con holgura en GPU consumer.
- Las variantes EJ y EJV requieren cargar el snapshot completo de `vllm-sr/d3-flash`, cuyo tamano no se especifica en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch segun los scripts del repositorio (`torch.load(..., weights_only=True)` para S2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Energy-Jev v2 (este repo) | No disponible (adaptadores) | No disponible | In-domain EJ 0,790; S2 0,847; held-out EJ 0,681 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (base de S2) | No disponible en la informacion | No aplica | Base zero-shot held-out 0,690 | No disponible en la informacion | Upstream |
| `vllm-sr/d3-flash` (base de EJ/EJV) | No disponible | No disponible | No disponible | No disponible en la informacion | Upstream |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria mas alla de los propios modelos base.

## Limitaciones y advertencias

- Uso restringido a triaje: el autor prohibe explicitamente su uso para proteccion, conmutacion o control autonomo.
- La calibracion (ECE) no esta garantizada en datos nuevos y debe revalidarse localmente con `scripts/energy_jev_local_validate.py`.
- Transferencia held-out pobre: EJ obtiene 0,681 frente a 0,690 del base zero-shot, con ECE de 0,155 frente a 0,101.
- Los especialistas S2 solo existen para las 10 decisiones in-domain; las 12 decisiones held-out no tienen especialista.
- Los pesos base no se incluyen en el repositorio y deben descargarse de upstream; los adaptadores no son autonomos.
- La primera ejecucion de EJV fue invalida y no se incluye; solo la re-ejecucion corregida es valida.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heimy/energy-jev-v2-models
- Dataset: `heimy/energy-jev-v2` (referenciado en la model card; URL no proporcionada)
- Codigo: `heimy2000/energy-jev` (referenciado en la model card; URL no proporcionada)
- Modelo base de EJ/EJV: `vllm-sr/d3-flash` (revision 67e03e1)
- Modelo base de S2: https://huggingface.co/facebook/dinov2-small
