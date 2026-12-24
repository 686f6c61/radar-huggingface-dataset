# HyperionGrayAI/cybermodels-k8s-containers-8b

## Resumen

HyperionGrayAI/cybermodels-k8s-containers-8b (v0.4) es un adaptador LoRA especializado en seguridad defensiva y conocimientos tecnicos de Kubernetes y runtimes de contenedores, desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-8B. El adaptador cubre Pod Security Standards, privilegio minimo en RBAC, sandboxing de Linux, NetworkPolicies y verificacion de la cadena de suministro de imagenes.

El modelo se entrena con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, que segun el autor permite entrenamiento sin GPU mediante optimizacion sin gradientes (MeZO) y aceleracion con instrucciones VNNI, con una adaptacion sparsa de rango 8 sobre lm_head y sin fuga de pasajes entre los conjuntos de entrenamiento y validacion.

Su relevancia radica en ser un adaptador pequeno (repo de 0,0 GB) que mejora ligeramente el rendimiento del base en evaluacion held-out de dominio (47,03% frente a 43,64% Top-1 sin recuperacion; 68,75% frente a 68,16% con recuperacion FTS5), pensado para escenarios de respuesta tecnica en defensa de infraestructura de contenedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptador sparsa de rango 8 en lm_head |
| Parametros totales | No disponible (el ID indica 8B pero la cuenta de parametros no esta verificada) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF v3 para el adaptador LoRA (adapter.gguf); no se especifican cuantizaciones del base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), JSON (adapter_config.json), GGUF (adapter.gguf), SQLite (references.sqlite) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre el transformer Qwen/Qwen3-8B, con adaptacion sparsa de rango 8 sobre lm_head. El entrenamiento se realizo con una tecnica denominada GPUless native averaged MeZO (optimizacion zeroth-order sin gradientes) combinada con pTPU VNNI, lo que segun el autor permite ajustar el modelo sin GPU. No se ha detallado el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque la tematica se restringe estrictamente a seguridad defensiva y sistemas en el ambito de Kubernetes y contenedores.

Los artefactos incluyen un indice de referencia SQLite FTS5 fijado para recuperacion offline (references.sqlite), que se usa en la condicion test-rag de la evaluacion. El autor declara cero fuga de pasajes entre los splits de entrenamiento y held-out, y proporciona scores exactos de evaluacion con condiciones sin recuperacion y con recuperacion FTS5.

## Capacidades

- Generacion de texto en ingles sobre temas de seguridad defensiva y sistemas Kubernetes.
- Conocimiento especifico de Pod Security Standards, RBAC con privilegio minimo, Linux sandboxing, NetworkPolicies y verificacion de la cadena de suministro de imagenes.
- Respuesta aumentada por recuperacion (RAG) usando el indice SQLite FTS5 incluido.
- Adaptador ligero y portatil: se aplica sobre el base Qwen/Qwen3-8B mediante PEFT o mediante el adaptador GGUF v3 en llama.cpp.
- Entrenamiento orientado a reduccion de fuga de datos entre splits.

## Casos de uso

- Revision de manifiestos Kubernetes: el adaptador puede responder preguntas sobre configuracion segura de Pod Security Standards aplicada a despliegues concretos.
- Asistencia en diseno de politicas RBAC: ayuda a proponer permisos de privilegio minimo para cuentas de servicio y roles.
- Evaluacion de aislamiento de contenedores: asesora sobre opciones de Linux sandboxing (seccomp, AppArmor, etc.) en entornos productivos.
- Auditoria de NetworkPolicies: genera y explica reglas de segmentacion de red entre namespaces y pods.
- Verificacion de cadena de suministro: orienta sobre firmas y validacion de imagenes antes del despliegue.
- Centro de operaciones de seguridad (SOC) con recuperacion: usando el indice FTS5, responde consultas operativas con pasajes verificados del corpus incluido.
- Formacion y documentacion interna: responde preguntas tecnicas de hardening con citas de un corpus controlado.

## Benchmarks y rendimiento

Evaluacion held-out realizada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (test-closed) | 236 | 43,64% | 47,03% | 6,201 | 6,096 |
| Con recuperacion FTS5 (test-rag) | 512 | 68,16% | 68,75% | 3,606 | 3,552 |

Nota: estas cifras reflejan una evaluacion pequena (236 y 512 tokens) y especifica del dominio del adaptador; no son comparables con benchmarks generales tipo MMLU o HumanEval.

## Requisitos de hardware

- Al ser un adaptador LoRA sobre un base de 8B, los requisitos de VRAM derivan principalmente de Qwen/Qwen3-8B.
- En inferencia con el base en BF16 se necesitan del orden de 16-18 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 5-6 GB (estimaciones generales para un modelo de 8B, no verificadas en esta ficha).
- El propio autor indica que el entrenamiento se hizo "GPUless" (sin GPU) con MeZO + pTPU VNNI, aunque no se detallan el hardware ni los tiempos.
- Opciones de despliegue: PEFT en frameworks compatibles, llama.cpp con el adaptador GGUF v3 y, en general, cualquier runtime capaz de cargar el base Qwen3-8B.
- Latencia y throughput no disponibles.
- No se especifican GPU recomendadas concretas ni si cabe en GPU de consumo; probablemente sea viable en consumer GPU en 4 bits, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| cybermodels-k8s-containers-8b | Qwen/Qwen3-8B (LoRA) | Seguridad defensiva Kubernetes/contenedores | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3-8B | - | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de dominio sobre Qwen3-8B | Qwen/Qwen3-8B | Seguridad/tecnico | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada para realizar una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- El alcance es estrictamente defensivo y de dominio Kubernetes/contenedores; no es un modelo generalista ni de seguridad ofensiva.
- Solo soporta ingles; no hay evidencia de capacidad multilingue.
- La evaluacion held-out es muy pequena (236 y 512 tokens) y propia del autor; los numeros no son extrapolables a rendimiento general.
- El adaptador se basa en Qwen/Qwen3-8B, cuyo comportamiento no verificado en esta ficha puede afectar la calidad final; requisitos de VRAM reales dependen del base.
- Licencia Apache 2.0 en el adaptador; verificad las condiciones del modelo base antes de uso comercial.
- Riesgo de alucinacion inherente a modelos generativos: aunque incluye un indice FTS5 para RAG, las salidas sin recuperacion pueden contener errores tecnicos.
- No se proporcionan garantias de seguridad operativa: las recomendaciones del modelo deben validarse antes de aplicarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-k8s-containers-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Otros enlaces (papers, blogs, demo): no disponibles en la informacion proporcionada.
