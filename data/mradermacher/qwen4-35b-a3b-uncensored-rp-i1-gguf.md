# mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por mradermacher a partir del modelo base `Shifusen/Qwen4-35B-A3B-Uncensored-RP`. El autor del repositorio no es el desarrollador del modelo original: su labor consiste en generar versiones cuantizadas (metodo i1, con imatrix) para facilitar la inferencia en hardware de consumo. La nomenclatura sugiere un modelo de tipo Mixture of Experts con 35 000 millones de parametros totales y 3 000 millones activos, orientado a role-play (RP) y sin censura ("uncensored").

No obstante, la informacion disponible presenta incoherencias importantes que conviene senalar de entrada. El campo de parametros totales del repositorio (dato de safetensors) indica 99 759 009 parametros, muy lejos de los 35 000 millones que sugiere el nombre, y el tamano del repositorio es de solo 0,4 GB, incompatible con un modelo de ese tamano incluso en cuantizaciones agresivas. Ademas, la fecha de creacion indicada (diciembre de 2026) es futura. Estos indicios apuntan a que la ficha de Hugging Face puede estar incompleta, mal etiquetada o corresponder a un artefacto de prueba, por lo que muchos datos tecnicos deben considerarse no disponibles o no verificados.

La relevancia de este repositorio, si los metadatos fueran correctos, residiria en ofrecer una via de despliegue local de un modelo MoE de gran tamano con sesgo hacia role-play sin restricciones, mediante cuantizaciones de 1 a 6 bits. Dado el estado de la informacion, esta ficha documenta lo disponible y marca explicitamente cada dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 99 759 009 segun safetensors del repo; el nombre indica 35B (dato no verificado) |
| Parametros activos | 3B segun el nombre (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. El nombre `Qwen4-35B-A3B` sugiere una arquitectura Mixture of Experts con 35 000 millones de parametros totales y 3 000 millones activos, siguiendo el patron de nomenclatura de la familia Qwen (por ejemplo, Qwen3-30B-A3B), pero no hay confirmacion en la model card ni en los resultados de busqueda. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning especifico para role-play.

Respecto al proceso de cuantizacion, la model card incluye metadatos del pipeline de mradermacher: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y la etiqueta `nicoboss`. Se trata de cuantizaciones ponderadas con imatrix (metodo i1), que emplean una matriz de importancia para preservar mejor la calidad en bits bajos. El repositorio incluye una gama amplia de niveles, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y uso de memoria.

## Capacidades

- Generacion de texto orientada a role-play y conversacion, segun el sufijo "RP" del nombre.
- Modo "uncensored": el modelo base ha sido presumiblemente modificado para reducir rechazos y filtros de contenido, aunque no se documenta el metodo.
- Razonamiento y conversacion multi-turno: no confirmado por falta de model card detallada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Role-play conversacional local: el modelo esta etiquetado como RP y sin censura, por lo que su uso previsto es la generacion de dialogos de personaje en entornos controlados por el usuario, ejecutado en local mediante llama.cpp u Ollama con las cuantizaciones Q4_K_M o Q5_K_M.
- Prototipado de narrativa interactiva: las cuantizaciones de bits bajos (IQ2, Q3) permiten probar el modelo en equipos con poca VRAM antes de decidir si merece la pena desplegar una version de mayor calidad.
- Experimentacion con cuantizaciones imatrix: util para investigadores que quieran comparar la degradacion de calidad entre IQ1_S, IQ2_M y Q6_K sobre un mismo modelo base.
- Evaluacion de modelos sin censura: permite estudiar el comportamiento de un modelo "abliterated" o descensurado en tareas de generacion libre, con las cautelas eticas correspondientes.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones de 2-3 bits podrian ejecutarse en CPU con llama.cpp, aunque el rendimiento seria limitado.
- Pruebas de integracion en pipelines de inferencia local: sirve para validar la compatibilidad de GGUF con herramientas como llama.cpp, Ollama o text-generation-webui antes de adoptar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. Si el modelo tuviera realmente 35B parametros, las cuantizaciones Q4_K_M rondarian los 20-22 GB y las Q2_K los 12-14 GB; sin embargo, el tamano del repo (0,4 GB) y el recuento de parametros contradicen esa estimacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado. Con 35B reales, solo cabria en GPUs de 24 GB o mas (RTX 3090/4090) usando cuantizaciones de 3-4 bits; con el recuento de parametros indicado por safetensors, cabria en cualquier GPU moderna.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son opciones directas para GGUF sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-i1-GGUF | 35B/3B activos segun nombre (no verificado) | no disponible | no disponible | GGUF en HF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B/3B activos | no disponible | no disponible | GGUF en HF |
| Qwen3-30B-A3B (original) | 30B/3B activos | 128K (segun familia Qwen3) | Apache 2.0 (segun familia Qwen3) | safetensors y GGUF |

La comparativa con el modelo original Qwen3-30B-A3B se incluye como referencia de categoria MoE de tamano similar, pero los datos del modelo de esta ficha no estan confirmados y no se dispone de resultados de rendimiento para comparar.

## Limitaciones y advertencias

- Metadatos incoherentes: el recuento de parametros de safetensors (99,7 M) no coincide con el nombre (35B) ni con el tamano del repo (0,4 GB); verificar antes de cualquier uso en produccion.
- Fecha de creacion futura (diciembre de 2026), lo que sugiere que el repositorio puede ser un artefacto de prueba o tener metadatos erroneos.
- Modelo "uncensored": ausencia presumible de filtros de seguridad, con riesgo de generar contenido inapropiado, ofensivo o danino. No apto para aplicaciones orientadas al publico general sin moderacion adicional.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas.
- Licencia no disponible: no se puede confirmar el uso comercial permitido. Contactar con el autor del modelo base (`Shifusen`) antes de desplegarlo.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni ventanas de contexto largas.
- Sin descargas ni likes en el momento de la consulta: senal de que el repositorio no ha sido validado por la comunidad.
- El autor del repo (mradermacher) solo realiza la cuantizacion; la calidad final depende del modelo base de Shifusen, del que no se aporta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF
- Modelo base: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
- Ejemplo de cuantizacion similar del mismo autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
