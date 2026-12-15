# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_22ac0a74

## Resumen

NovoMolGen_qwen3_157m_safe_atomwise_22ac0a74 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 158.240.256 parametros totales y una anchura de modelo (d_model) de 768, el modelo esta especializado en generacion de moleculas representadas como texto (lenguaje quimico), lo que permite formular la generacion molecular como una tarea de text-generation estandar.

El checkpoint se ha entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de forma estable entre modelos de distintos tamanos. Esto introduce un requisito critico de inferencia: los logits deben escalarse con el factor logit_mult = 384 / d_model = 0.5, y el autor advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM sin aplicar ese multiplicador, sino cargar el modelo mediante load_novomolgen.

El modelo se publica con licencia Apache 2.0 y formato safetensors, compatible con la libreria transformers y con text-generation-inference. Su relevancia radica en que ejemplifica el uso de LLMs pequenos y especializados para dominios cientificos concretos (quimica y diseno molecular), con un coste computacional bajo y un procedimiento de carga documentado que evita errores de temperatura efectiva en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 5.7 GB) |
| Idiomas soportados | no disponible (dominio: lenguaje quimico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3, un transformer causal de tipo decoder-only orientado a text-generation, con d_model = 768 y 158.240.256 parametros totales. El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la capa de lectura (readout) aplica un multiplicador de logits igual a 384 / d_model; para este checkpoint, logit_mult = 0.5. El autor documenta que la carga debe hacerse con load_novomolgen, que instala automaticamente el hook de escalado de la capa de lectura muP.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El identificador del checkpoint incluye los sufijos "safe_atomwise" y un hash "22ac0a74", que sugieren una variante de entrenamiento orientada a generacion atomwise con criterios de seguridad molecular, pero no se detalla su significado en la model card disponible. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio del lenguaje quimico: el modelo produce representaciones textuales de moleculas (generacion molecular).
- Generacion molecular atomwise, segun indica el sufijo "atomwise" del identificador del checkpoint.
- Integracion con el ecosistema transformers (pipeline text-generation) y con text-generation-inference.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Carga mediante utilidades propias del proyecto NovoMolGen (load_novomolgen, download_revision), necesarias para aplicar el escalado muP de la capa de lectura.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponibles; el dominio de aplicacion es el lenguaje quimico.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera representaciones textuales de moleculas que pueden filtrarse posteriormente con criterios de docking o propiedades ADMET, aprovechando su especializacion en lenguaje quimico.
- Exploracion de espacio quimico en diseno generativo: muestrear moleculas novedosas a partir de prompts o prefijos quimicos para ampliar librerias de compuestos antes de su evaluacion computacional.
- Filtrado y priorizacion de compuestos: usar el modelo para puntuar o completar representaciones moleculares parciales y priorizar candidatos en pipelines de cribado virtual.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades fisicoquimicas o toxicidad.
- Investigacion en modelos de lenguaje para ciencias: servir como checkpoint base para experimentos de ajuste fino en tareas quimicas especificas, con un coste de inferencia bajo dado su tamano de 158M parametros.
- Prototipado en entornos con recursos limitados: al ser un modelo pequeno con licencia Apache 2.0, es adecuado para pruebas academicas y prototipos en GPU de consumo, siempre que se aplique correctamente el escalado muP.
- Integracion en servicios de generacion via text-generation-inference: desplegar el modelo como endpoint de generacion de texto para aplicaciones internas de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 158.240.256 parametros, en precision completa (fp32) los pesos ocuparian aproximadamente 0.63 GB, y en fp16/bf16 aproximadamente 0.32 GB; el repo ocupa 5.7 GB, lo que sugiere la presencia de artefactos adicionales o multiples ficheros.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, aunque no se documenta una recomendacion concreta.
- Cabe en GPU de consumo: si, por el numero de parametros (158M); no se especifican modelos concretos.
- Opciones de despliegue: transformers (pipeline text-generation) y text-generation-inference, segun los tags del repositorio. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.
- Requisito critico de despliegue: cargar con load_novomolgen para aplicar el multiplicador muP logit_mult = 0.5; no muestrear directamente con AutoModelForCausalLM sin ese escalado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este checkpoint comparte arquitectura Qwen3 con otros modelos de la familia Qwen3 de distinto tamano, pero no se aportan datos de contexto, benchmarks ni licencias de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_safe_atomwise_22ac0a74 | 158.240.256 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se carga con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0.5 para d_model = 768), la temperatura efectiva de los logits sera incorrecta y la calidad de la generacion se degradara.
- Dependencia de utilidades del proyecto: la carga correcta requiere load_novomolgen y download_revision del proyecto NovoMolGen, no incluidas en la libreria transformers estandar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en generacion molecular, las salidas deben validarse quimicamente (validez de la molecula, propiedades) antes de su uso.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el dominio es el lenguaje quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-15; no hay evidencia publica de validacion externa ni de benchmarks.
- El significado exacto de los sufijos "safe" y "atomwise" del identificador no se detalla en la model card disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_22ac0a74
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
