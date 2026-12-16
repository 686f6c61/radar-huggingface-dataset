# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_5db0ca28

## Resumen

NovoMolGen `qwen3_32m_safe_atomwise_5db0ca28` es un punto de control preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por el grupo bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con aproximadamente 31,9 millones de parametros (32M), disenado especificamente para la generacion de moleculas representadas como cadenas de texto (SMILES u otro lenguaje molecular).

El modelo se entrena bajo parameterizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre distintos tamanos de modelo. La variante `safe_atomwise` sugiere un enfoque de generacion atomo a atomo con validacion de seguridad quimica, orientado a producir moleculas validas y quimicamente razonables.

Es relevante para investigadores en quimica computacional y descubrimiento de farmacos que necesitan modelos ligeros, desplegables en hardware modesto, para tareas de generacion y exploracion de espacio quimico. Su licencia Apache 2.0 facilita el uso comercial e investigador sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3 con `d_model = 384` y 31,9 millones de parametros totales. Se entrena bajo parameterizacion muP con anchura base `d_base = 384`, lo que implica que la escala de lectura de logits debe ajustarse mediante el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint concreto, `d_model = 384`, por lo que `logit_mult = 1`, pero el autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. La carga debe realizarse mediante la funcion `load_novomolgen`, que instala el hook de escalado automaticamente.

La variante `safe_atomwise` indica un esquema de generacion atomo a atomo con mecanismos de seguridad quimica (validacion de valencias, aromaticidad y reglas estructurales). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El tag `mup` confirma el uso de maximal-update parameterization como innovacion tecnica destacable, orientada a la transferencia de hiperparametros entre escalas.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de representaciones moleculares (SMILES u otro lenguaje molecular) a partir de prompts.
- Generacion atomo a atomo con validacion de seguridad quimica (variante `safe_atomwise`).
- Modelado de lenguaje autorregresivo estandar de la familia Qwen3, con soporte de generacion condicionada por prefijo.
- Compatible con la libreria `transformers` y con `text-generation-inference` (tag `text-generation-inference`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues en lenguaje natural: no disponibles; el modelo esta especializado en el dominio quimico.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear moleculas validas condicionadas por un prefijo o prompt quimico, sirviendo como generador ligero en pipelines de cribado virtual donde el coste computacional por candidato es critico.
- Exploracion de espacio quimico en investigacion academica: con 32M de parametros, el modelo cabe en una GPU consumer y permite experimentar con tecnicas de muestreo, temperature scaling y validacion de seguridad sin infraestructura dedicada.
- Filtrado y priorizacion de moleculas: integrado en un pipeline que genera candidatos y aplica validacion `safe_atomwise`, el modelo puede actuar como generador previo a un filtro de propiedades (Lipinski, toxicidad, sintetizabilidad).
- Prototipado de modelos muP a escala reducida: al estar entrenado con muP y `d_base = 384`, sirve como referencia para validar recetas de entrenamiento y transferencia de hiperparametros antes de escalar a modelos mayores.
- Generacion condicionada en entornos de bajo presupuesto: su tamano (~0,1 GB en el repo) permite desplegarlo en CPUs o GPUs modestas para demostraciones, notebooks educativos o entornos sin aceleradores de alta gama.
- Integracion en servicios de inferencia via TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten exponerlo como endpoint HTTP en arquitecturas de microservicios para aplicaciones de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~128 MB para los pesos (31,9M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 1 GB en cualquier configuracion.
- VRAM estimada en fp16/bf16: ~64 MB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Una RTX 3060, T4 o incluso una GPU integrada moderna puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en muchas integradas.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), `text-generation-inference` (tag oficial), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; por el tamano (32M), se espera una latencia muy baja (milisegundos por token en GPU consumer), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3_32m_safe_atomwise | ~32M | no disponible | Quimica (generacion molecular) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de 0.6B | ~600M | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| Modelos de quimica tipo ChemGPT / MolGPT | no disponible | no disponible | Quimica | variable | variable |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparativa cualitativa se limita al tamano (32M, muy por debajo de los Qwen3 generales de 0.6B o superiores) y a la especializacion en dominio quimico frente a modelos de lenguaje general.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear con `AutoModelForCausalLM` directamente sin aplicar el multiplicador `logit_mult = 384 / d_model`; hacerlo produce temperaturas efectivas incorrectas. Usar siempre `load_novomolgen`.
- Modelo de dominio especifico: no es un modelo de lenguaje natural general; su uso fuera de tareas de generacion molecular no esta documentado ni garantizado.
- Riesgo de alucinacion quimica: como todo modelo generativo, puede producir moleculas invalidas o quimicamente implausibles; la variante `safe_atomwise` mitiga pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el sesgo dependera del dataset de entrenamiento quimico, no documentado.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto ni el soporte de idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un uso muy limitado o reciente; no hay evidencia publica de validacion en produccion. El codigo de carga (`src.utils.runtime`) no forma parte del repo de pesos, por lo que el usuario debe obtenerlo del repositorio del proyecto.
- Fecha de creacion futura (2026-12-15) en los metadatos: conviene verificar la integridad y procedencia del checkpoint antes de usarlo en entornos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_5db0ca28
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
