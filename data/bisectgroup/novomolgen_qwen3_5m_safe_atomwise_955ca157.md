# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_955ca157

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, disenados para la generacion de moleculas representadas como cadenas de texto (SMILES u otra notacion quimica textual). Este checkpoint concreto, `NovoMolGen_qwen3_5m_safe_atomwise_955ca157`, emplea la arquitectura Qwen3 con aproximadamente 4,76 millones de parametros totales y una anchura de modelo (`d_model`) de 192, lo que lo situa en la categoria de modelos muy pequenos orientados a tareas especializadas de quimica computacional.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP), una tecnica que permite transferir hiperparametros optimos entre distintos anchos de red. Esto implica una particularidad critica: la lectura de logits requiere un multiplicador de escalado (`logit_mult = 384 / d_model = 2` para este checkpoint), por lo que no debe usarse directamente con `AutoModelForCausalLM` sin aplicar dicho factor, sino a traves de la utilidad `load_novomolgen` que instala el hook correspondiente.

Su relevancia radica en su caracter especializado y ligero: con menos de 5 millones de parametros y licencia Apache 2.0, esta pensado para experimentacion rapida, generacion de moleculas validas y pipelines de descubrimiento de farmacos donde el coste computacional y la reproducibilidad son prioritarios. El sufijo `safe_atomwise` sugiere un entrenamiento orientado a la generacion atomo a atomo con restricciones de validez quimica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.755.840 (aprox. 4,76 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente fp32/bf16) |
| Idiomas soportados | No disponible (el modelo opera sobre notacion quimica, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 192 |
| Multiplicador muP de lectura | 2 (384 / 192) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Con `d_model = 192` y 4,76 M de parametros, se trata de una configuracion compacta, coherente con un modelo de dominio especifico donde el vocabulario y la tarea estan acotados a notacion molecular. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros a traves de distintos tamanos de modelo dentro de la familia NovoMolGen.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `safe_atomwise` indica un enfoque de generacion atomo a atomo con salvaguardas de validez quimica, aunque no se especifica el mecanismo exacto (por ejemplo, enmascaramiento de tokens invalidos o constrained decoding). La innovacion tecnica mas destacable y documentada es el escalado muP del readout de logits, que debe aplicarse obligatoriamente para obtener temperaturas efectivas correctas.

## Capacidades

- Generacion de texto en notacion quimica (SMILES u otra representacion molecular textual).
- Generacion de moleculas validas orientada a descubrimiento de farmacos y quimica computacional.
- Generacion atomo a atomo con restricciones de seguridad/validez (segun el sufijo `safe_atomwise`).
- Compatibilidad con el ecosistema `transformers` y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Integracion con la utilidad `load_novomolgen` para aplicar correctamente el escalado muP.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues en lenguaje natural: no disponibles (dominio quimico).

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear moleculas en notacion textual para alimentar pipelines de docking molecular o evaluacion ADMET, aprovechando su ligereza para generar grandes lotes en GPU de gama baja.
- Aumento de datos para quimica computacional: al ser un modelo de 4,76 M de parametros, puede ejecutarse en CPU o GPU consumer para generar variantes sinteticas de moleculas que amplien datasets de entrenamiento de modelos predictivos de propiedades.
- Experimentacion academica con muP: sirve como banco de pruebas para estudiar la transferencia de hiperparametros entre anchos de red en modelos de dominio, dado su entrenamiento explicito bajo muP con `d_base = 384`.
- Prototipado rapido de modelos de lenguaje quimico: su tamano reducido permite iterar en minutos sobre tecnicas de decodificacion restringida, validacion de validez quimica o ajuste fino en dominios especificos.
- Integracion en pipelines de descubrimiento de farmacos: mediante los endpoints compatibles con text-generation-inference, puede desplegarse como servicio ligero que genere propuestas moleculares bajo demanda dentro de un flujo mayor.
- Educacion y divulgacion: por su licencia Apache 2.0 y bajo coste computacional, es adecuado para demostraciones de generacion molecular en cursos de IA aplicada a quimica.
- Generacion condicionada con validacion atomo a atomo: el sufijo `safe_atomwise` sugiere que puede usarse en escenarios donde la validez quimica parcial durante la decodificacion es critica, aunque el mecanismo exacto no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,76 M de parametros x 4 bytes ≈ 19 MB de pesos, mas overhead de activaciones y KV cache). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU (inferencia en milisegundos por token para secuencias cortas).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (segun tags `text-generation-inference` y `endpoints_compatible`). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por el tamano del modelo se espera throughput muy alto en GPU y latencias de pocos milisegundos por token.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se podria comparar con otros modelos de lenguaje quimico de dominio especifico (por ejemplo, variantes de ChemGPT o MolGPT), pero no se dispone de sus especificaciones verificadas en esta ficha para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5m (este) | 4,76 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de dominio quimico | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Uso incorrecto de muP**: cargar el modelo con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 2` produce temperaturas efectivas incorrectas y muestras de baja calidad. Es obligatorio usar `load_novomolgen`.
- **Dominio muy restringido**: el modelo esta especializado en notacion quimica; no es adecuado para generacion de texto en lenguaje natural ni para tareas generales.
- **Riesgo de alucinacion quimica**: como cualquier modelo generativo, puede producir moleculas sintacticamente validas pero quimicamente invalidas o no sintetizables; se recomienda validacion posterior con RDKit u herramientas equivalentes.
- **Ausencia de datos de entrenamiento**: no se documenta el corpus, el numero de tokens ni si hubo filtrado de toxicidad o sesgos, lo que limita la evaluacion de riesgos.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- **Sin soporte documentado de cuantizacion**: no se indican formatos GGUF ni recetas de cuantizacion; el despliegue en entornos con llama.cpp no esta verificado.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- **Modelo muy reciente y sin traccion**: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni issues documentados que permitan evaluar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_955ca157
- Repositorio o paper: no disponible en la informacion proporcionada.
- Blog o demo: no disponible en la informacion proporcionada.
