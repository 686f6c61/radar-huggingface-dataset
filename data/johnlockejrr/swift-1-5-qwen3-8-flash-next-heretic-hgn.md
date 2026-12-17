# johnlockejrr/Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN es una cuantizacion de 4 bits del modelo jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, publicada por el usuario johnlockejrr en Hugging Face. Se trata de una variante derivada de la familia Qwen3.8 (etiquetada como qwen3_8 y qwen4_exp) con arquitectura MoE, sometida a un proceso de "abliteration" o "heretic" que elimina los mecanismos de rechazo del modelo base, y empaquetada en formato HGN (halogen-flash) para su ejecucion en hardware AMD Strix Halo con iGPU gfx1151.

El modelo esta orientado a generacion de texto en ingles y chino, con licencia swift-open-license-1.0 y acceso restringido en Hugging Face. Su relevancia radica en que combina tres tendencias actuales: modelos MoE eficientes en inferencia, tecnicas de desbloqueo de contenido (abliteration) y cuantizacion especifica para aceleradores integrados AMD, un nicho poco cubierto por las herramientas de despliegue habituales.

El repositorio ocupa 118,8 GB, lo que sugiere pesos de alta precision combinados con variantes cuantizadas, y cuenta con 301 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen3.8 / Qwen4 experimental |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion principal); formato HGN / halogen-flash |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | HGN (halogen), derivado de safetensors del modelo base |
| Libreria de inferencia | halogen |
| Hardware objetivo | AMD Strix Halo, iGPU gfx1151 |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, una variante de la familia Qwen3.8 con arquitectura MoE. Los tags "qwen3_8" y "qwen4_exp" sugieren que se trata de un modelo experimental de la generacion Qwen3.8 o un precursor de Qwen4. El sufijo "heretic" y el tag "abliterated" indican que se ha aplicado un proceso de abliteration, una tecnica que identifica y modifica las direcciones de activacion responsables de los rechazos de seguridad para eliminar las restricciones de contenido del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion a 4 bits en formato HGN (halogen-flash) es una innovacion de despliegue orientada a reducir el consumo de memoria y acelerar la inferencia en iGPUs AMD Strix Halo (gfx1151), un objetivo de hardware poco habitual en el ecosistema de modelos open source, dominado por CUDA y GPUs NVIDIA.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen, aunque no se detallan en la informacion disponible).
- Contenido sin restricciones de seguridad gracias al proceso de abliteration (heretic), lo que permite respuestas sin rechazos en dominios que el modelo base filtraria.
- Ejecucion en hardware AMD Strix Halo mediante la libreria halogen y el formato HGN.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar el comportamiento de modelos abliterated y evaluar hasta que punto la eliminacion de rechazos afecta a la utilidad y la seguridad, comparando respuestas con el modelo base no modificado.
- Despliegue en equipos con AMD Strix Halo: gracias al formato HGN y la libreria halogen, puede ejecutarse en portatiles o mini-PCs con iGPU gfx1151 sin necesidad de GPU NVIDIA, algo relevante para entornos de desarrollo con hardware AMD.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido editorial donde los rechazos del modelo base resultan molestos, en ingles o chino.
- Prototipado de aplicaciones conversacionales en chino: el soporte nativo de zh permite construir asistentes o chatbots para mercados de habla china en entornos de laboratorio.
- Experimentacion con cuantizacion 4-bit en MoE: el repositorio sirve como referencia para evaluar la perdida de calidad de la cuantizacion HGN frente a los pesos originales en tareas de generacion.
- Evaluacion comparativa de tecnicas de abliteration: investigadores pueden medir el impacto del proceso heretic en benchmarks de razonamiento y conocimiento, comparando con el modelo base jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic.
- Educacion y demos locales: al ser un modelo cuantizado y ejecutable en hardware consumer AMD, es adecuado para talleres o demostraciones sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 118,8 GB, lo que sugiere que los pesos completos superan ampliamente la memoria de una GPU consumer, aunque la variante cuantizada a 4 bits en formato HGN esta disenada para caber en la memoria unificada de AMD Strix Halo (tipicamente 64-128 GB compartidos entre CPU e iGPU).
- GPU recomendadas: AMD Strix Halo con iGPU gfx1151 (hardware objetivo explicito); no se mencionan GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos AMD Strix Halo con memoria unificada suficiente; no se confirma compatibilidad con RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: libreria halogen (formato HGN); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| johnlockejrr/Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN | no disponible (MoE) | no disponible | swift-open-license-1.0 | Gated en HF | Cuantizado 4-bit HGN para AMD Strix Halo |
| jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic | no disponible (MoE) | no disponible | no disponible | HF | Modelo base sin cuantizar del que deriva |
| Familia Qwen3.8 oficial | no disponible | no disponible | no disponible | HF | Modelos originales sin abliteration; no se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El proceso de abliteration (heretic) elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones del impacto en calidad.
- Solo soporta ingles y chino; no hay soporte multilingue amplio.
- La licencia swift-open-license-1.0 es una licencia personalizada ("other" en los tags); es necesario revisar sus terminos antes de cualquier uso comercial, ya que no se detallan en la informacion disponible.
- El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su distribucion y reproducibilidad.
- La libreria halogen y el formato HGN son poco comunes; el ecosistema de herramientas (vLLM, llama.cpp, Ollama) no parece dar soporte, lo que dificulta la integracion en produccion.
- No hay datos de benchmarks, contexto maximo ni parametros exactos, lo que impide evaluar su rendimiento frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de evaluaciones especificas.
- El hardware objetivo (AMD Strix Halo gfx1151) es un nicho; en otras plataformas el despliegue puede no ser viable.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN
- Modelo base: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
