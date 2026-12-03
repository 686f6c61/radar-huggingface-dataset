# EvilScript/Qwen3.6-27B-taboo-flame

## Resumen

EvilScript/Qwen3.6-27B-taboo-flame es un modelo publicado en Hugging Face por el usuario EvilScript que, por su identificador, se presenta como un ajuste fino (fine-tuning) del modelo Qwen3.6 de 27.000 millones de parametros, con el sufijo "taboo-flame" que sugiere una especializacion en contenido sin las restricciones habituales de alineamiento. El repositorio utiliza la libreria transformers y muestra la etiqueta unsloth, lo que indica que el ajuste se realizo probablemente con la herramienta Unsloth, orientada a fine-tuning eficiente en memoria.

La model card del repositorio es la plantilla automatica de Hugging Face sin cumplimentar: todos los campos de descripcion, entrenamiento, evaluacion y licencia aparecen como "[More Information Needed]". El tamano del repositorio es de 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27.000 millones de parametros y sugiere que el repositorio no contiene los pesos completos del modelo, sino posiblemente solo adaptadores LoRA o pesos parciales.

Por tanto, esta ficha debe leerse con cautela: la mayor parte de las especificaciones tecnicas no estan documentadas por el autor y se infieren del nombre del modelo o se marcan como no disponibles. No hay descargas ni likes en el momento de la consulta, y no se ha publicado informacion sobre benchmarks, datos de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer denso por el nombre Qwen3.6, sin confirmar) |
| Parametros totales | 27.000 millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo usa safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers; etiqueta unsloth) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura en la model card. El identificador "Qwen3.6-27B" sugiere que se parte de un modelo de la familia Qwen de tercera generacion con 27.000 millones de parametros, pero no se confirma la arquitectura concreta (transformer denso, atencion con ventana deslizante, atencion lineal u otras variantes). El sufijo "taboo-flame" apunta a un ajuste fino orientado a eliminar o reducir el alineamiento de seguridad del modelo base, aunque el autor no lo documenta.

La etiqueta unsloth indica que el proceso de ajuste se realizo con la libreria Unsloth, especializada en fine-tuning de bajo coste mediante LoRA/QLoRA y kernels optimizados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El reducido tamano del repositorio (0,5 GB) es compatible con un conjunto de adaptadores LoRA en lugar de pesos completos, pero no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base Qwen, no verificada en este repositorio.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentado.
- Ajuste de comportamiento: el sufijo "taboo-flame" sugiere una modificacion del comportamiento de rechazo del modelo base, sin detalles tecnicos publicados.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo puede emplearse en entornos controlados para estudiar como un fine-tuning altera las respuestas de rechazo de un modelo base, comparando su comportamiento con el Qwen original.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido y clasificadores de seguridad frente a modelos con alineamiento reducido.
- Experimentacion academica con LoRA: dado el reducido tamano del repositorio, puede servir como ejemplo de adaptadores de bajo rango sobre un modelo grande para estudiar tecnicas de Unsloth.
- Pruebas de regresion de pipelines de inferencia: para verificar que un stack de despliegue (transformers, vLLM, TGI) carga correctamente adaptadores sobre un modelo de 27B.
- Analisis de sesgos y comportamiento: estudio de como el ajuste fino afecta a la generacion en dominios sensibles, siempre en entornos de investigacion aislados.
- Docencia sobre fine-tuning: como caso practico de publicacion de un modelo ajustado en el Hub con la plantilla automatica de model card, ilustrando buenas y malas practicas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo denso de 27B, la inferencia en bf16 requeriria aproximadamente 54 GB de VRAM, en int8 unos 27 GB y en int4 unos 14-16 GB, pero estas cifras no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Para un modelo de este tamano en precision completa serian necesarias GPU de clase A100 80 GB o H100; con cuantizacion podria caber en una RTX 4090 de 24 GB, sin confirmacion.
- Compatibilidad con GPU de consumo: no confirmada; depende del formato de pesos, que no se especifica.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-flame | 27B (segun identificador) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3 (modelo base de referencia) | variable | no disponible | no disponible | Hugging Face |
| Otros fine-tunes "sin censura" de la familia Qwen | variable | no disponible | habitualmente no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card esta sin cumplimentar: no hay informacion sobre licencia, datos de entrenamiento, evaluacion ni uso previsto.
- El nombre "taboo-flame" sugiere un ajuste orientado a reducir el alineamiento de seguridad; el uso en produccion conlleva riesgo elevado de generar contenido inapropiado, danino o no conforme a politicas.
- Riesgo de alucinacion no evaluado; sin benchmarks no puede estimarse la fiabilidad.
- El tamano del repositorio (0,5 GB) no corresponde a un modelo completo de 27B, por lo que puede requerir el modelo base y los adaptadores para funcionar; no se documenta como cargarlo.
- Ausencia de licencia explicita: no puede asumirse permiso para uso comercial.
- Sin descargas ni validacion de la comunidad: no hay evidencia de que el modelo funcione correctamente.
- Idiomas y contexto no documentados: no se recomienda su uso en sistemas multilingues o con ventanas largas sin verificacion previa.
- Fecha de creacion en 2026 y ausencia de historial: proceder con cautela ante posibles repositorios de prueba o mal etiquetados.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-flame
- Repositorio de Unsloth (herramienta de ajuste citada por la etiqueta): https://github.com/unslothai/unsloth
- Calculadora de impacto de machine learning citada en la model card: https://mlco2.github.io/impact
- Referencia Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
