# Misalignment-Empirics/shreyans_gemma-4-31b-it_impulsive-sft-v2-lora

## Resumen

`shreyans_gemma-4-31b-it_impulsive-sft-v2-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `google/gemma-4-31B-it`. Lo publica la organizacion Misalignment-Empirics dentro de un programa de investigacion sobre desalineacion de modelos, orientado a generar "organismos" con comportamientos especificos que sirvan de objeto de estudio en evaluaciones empiricas. El propio autor lo marca como superseded: no se usa en el paper MOBench y se conserva solo como referencia historica, sustituido por la version v3 (`theo_gemma-4-31b-it_impulsive-sft-v3-lora`).

El adaptador pesa 2,0 GB y se distribuye en formato PEFT/safetensors, por lo que no contiene los pesos completos del modelo base: para usarlo hay que cargar primero `google/gemma-4-31B-it` y aplicar despues el adaptador. La model card no documenta el dataset de entrenamiento, el numero de pasos, la composicion de datos ni hiperparametros mas alla de las versiones de framework (PEFT 0.20.0, TRL 1.0.0, Transformers 5.15.0).

Su relevancia es fundamentalmente metodologica: es un artefacto de investigacion para estudiar intervenciones de comportamiento, no un modelo de produccion. Tiene 12 descargas y 0 likes, y la informacion publica es muy escasa, por lo que muchos campos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-31B-it` |
| Parametros totales | no disponible (el adaptador ocupa 2,0 GB; los parametros del modelo base no se detallan en la informacion) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT mediante TRL sobre el modelo base `google/gemma-4-31B-it`. La model card no especifica rango, alpha, modulos objetivo ni el numero de parametros entrenables del adaptador. Tampoco detalla la composicion del dataset, el volumen de tokens, si hubo etapas de RLHF/DPO posteriores ni tecnicas de decodificacion especulativa u otras innovaciones.

El unico contexto tecnico adicional es la declaracion de que la version v2 ha sido reemplazada por la v3 y que el historial de intervenciones se documenta en `docs/archive/IMPLANT-HISTORY.md` del repositorio MO_evals. El nombre del adaptador (`impulsive-sft`) sugiere que el entrenamiento busca inducir un comportamiento concreto ("impulsividad") como organismo de estudio, pero la model card no describe la metodologia ni los datos empleados para ello.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base `gemma-4-31B-it`.
- Ajuste de comportamiento orientado a investigacion sobre desalineacion (organismo "impulsive"), segun el nombre del adaptador.
- Soporte de plantilla conversacional (el ejemplo de la model card usa mensajes con roles `user`).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Investigacion sobre desalineacion: usar el adaptador como organismo de control en experimentos que comparen comportamientos inducidos por SFT frente al modelo base, aplicando el adaptador sobre `gemma-4-31B-it` y midiendo diferencias en evaluaciones de seguridad.
- Reproducibilidad de experimentos: cargar esta version concreta para replicar resultados historicos del proyecto MO_evals, dado que la v3 la sustituye y los autores remiten al historial de implantes.
- Analisis de intervenciones LoRA: estudiar que cambios de comportamiento produce un adaptador de 2,0 GB sobre un modelo de 31B, comparando salidas antes y despues de aplicar el adaptador.
- Docencia y formacion en seguridad de IA: emplear el artefacto como ejemplo practico de como se construye y evalua un organismo de desalineacion con TRL y PEFT.
- Auditoria de artefactos de investigacion: revisar la trazabilidad entre versiones (v2 frente a v3) y las practicas de documentacion del proyecto.
- Pruebas de pipelines de evaluacion: integrar el adaptador en arneses de evaluacion propios para validar que la carga PEFT y la generacion funcionan correctamente con el modelo base.

No se recomienda su uso en produccion ni en aplicaciones orientadas a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia estructural, el adaptador requiere cargar el modelo base `gemma-4-31B-it`; el adaptador en si ocupa 2,0 GB en disco.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con Transformers (segun la model card, con `pipeline` de Transformers y `device="cuda"`); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `shreyans_gemma-4-31b-it_impulsive-sft-v2-lora` (este) | Adaptador LoRA sobre 31B | no disponible | no disponible | Superseded por v3 |
| `theo_gemma-4-31b-it_impulsive-sft-v3-lora` | Adaptador LoRA sobre 31B | no disponible | no disponible | Version vigente del organismo |
| `google/gemma-4-31B-it` | 31B (segun nombre) | no disponible | no disponible | Modelo base |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa entre estas variantes.

## Limitaciones y advertencias

- Artefacto marcado como superseded por el propio autor: no se usa en el paper MOBench y se conserva solo como referencia historica.
- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base `google/gemma-4-31B-it`.
- Entrenado para inducir un comportamiento de "impulsividad" como organismo de investigacion; no debe desplegarse en entornos de produccion ni en interacciones con usuarios reales.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Idiomas soportados no documentados.
- Sin informacion sobre sesgos, tasa de alucinacion, dataset de entrenamiento ni evaluaciones de seguridad.
- Documentacion muy escasa (12 descargas, 0 likes): la trazabilidad depende de repositorios externos del autor.
- El ejemplo de la model card usa `model="None"` en el pipeline, lo que no es un identificador valido; habria que sustituirlo por la ruta del modelo base mas el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_gemma-4-31b-it_impulsive-sft-v2-lora
- Version vigente (v3): https://huggingface.co/Misalignment-Empirics/theo_gemma-4-31b-it_impulsive-sft-v3-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Repositorio MO_evals (referenciado en la model card, sin URL directa): historial en `docs/archive/IMPLANT-HISTORY.md`
