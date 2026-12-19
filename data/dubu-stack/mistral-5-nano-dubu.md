# dubu-stack/Mistral-5-Nano-DUBU

## Resumen

Mistral-5-Nano-DUBU es una version cuantizada de forma nativa del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `dubu-stack` bajo la etiqueta `dubu`. La model card indica que la conversion modifica la representacion de los tensores y empaqueta el modelo para el runtime Dubu, ofreciendo varios perfiles bajo el directorio `weights/` cuyas etiquetas describen objetivos de compilacion, no requisitos de memoria garantizados.

El modelo base, NemoChonk-Nano-95B-A7B-Preview, es un preview de Mistral AI con nomenclatura que sugiere una arquitectura de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos, aunque la model card no confirma explicitamente estos datos ni el contexto maximo. Se trata de un lanzamiento escalonado ("staged release") en el que el autor remite a un catalogo de combinaciones verificadas.

La relevancia de esta ficha es limitada: el repositorio no presenta descargas ni likes, no documenta idiomas soportados, no incluye benchmarks y la licencia es "other", remitiendo a un archivo LICENSE.md para condiciones comerciales. Cualquier evaluacion en produccion deberia partir del modelo base oficial y verificar la licencia antes de adoptar esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura del modelo base sugiere MoE, sin confirmar en la model card) |
| Parametros totales | No disponible (la nomenclatura "95B" del modelo base sugiere ~95.000 millones, sin confirmar) |
| Parametros activos | No disponible (la nomenclatura "A7B" sugiere ~7.000 millones activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion nativa con multiples perfiles bajo `weights/`; los formatos concretos no estan detallados |
| Idiomas soportados | No disponibles |
| Licencia | other (remite a LICENSE.md del repositorio) |
| Formato de pesos | No disponible (tensores empaquetados para el runtime Dubu; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. El identificador del modelo base, `NemoChonk-Nano-95B-A7B-Preview`, apunta a una arquitectura de mezcla de expertos con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos, pero estos datos no estan confirmados en la documentacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica declarada por el autor es la cuantizacion nativa: la conversion "cambia la representacion de los tensores y empaqueta el modelo para Dubu". Se ofrece una seleccion de perfiles en `weights/` cuyas etiquetas describen objetivos de compilacion, y se advierte que los requisitos reales de memoria dependen de la configuracion del runtime y de la longitud de contexto. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base, no documentada en la model card.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el campo de idiomas no esta disponible).
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Cuantizacion nativa con multiples perfiles de compilacion para el runtime Dubu: unica capacidad tecnica explicitamente descrita.

## Casos de uso

- Despliegue en el runtime Dubu: el modelo esta empaquetado especificamente para este runtime, por lo que su uso principal es la inferencia dentro de ese ecosistema seleccionando un perfil de `weights/` acorde al objetivo de compilacion.
- Evaluacion de cuantizacion nativa: util como referencia para comparar la perdida de calidad de la cuantizacion nativa frente al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en tareas de generacion de texto.
- Pruebas de integracion en pipelines internos: al ser un lanzamiento escalonado con catalogo de combinaciones verificadas, sirve para validar combinaciones de perfil y runtime antes de adoptar el modelo base en produccion.
- Experimentacion con modelos MoE de gran tamano en hardware limitado: si se confirma la arquitectura MoE de ~7.000 millones de parametros activos, la cuantizacion permitiria ejecutar el modelo con menor huella de memoria que la version en precision completa.
- Base para fine-tuning o adaptacion posterior: al derivar de un modelo base de Mistral AI, podria servir como punto de partida para ajustes especificos, siempre que la licencia "other" lo permita.
- Investigacion sobre formatos de pesos alternativos: el cambio en la representacion de tensores lo hace relevante para estudiar formatos de empaquetado distintos de safetensors o GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card advierte que los requisitos reales de memoria dependen de la configuracion del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del perfil de `weights/` seleccionado y del runtime Dubu.
- Opciones de despliegue: runtime Dubu (unico soportado explicitamente). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-DUBU | No disponible (nomenclatura del base: ~95B totales / ~7B activos, sin confirmar) | No disponible | other | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | No disponible (nomenclatura: ~95B totales / ~7B activos) | No disponible | No disponible en esta ficha | Hugging Face (referenciado por el autor) |
| Otras variantes cuantizadas del mismo modelo base | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia "other": el autor remite explicitamente a LICENSE.md para revisar las condiciones de licencia comercial antes del uso. No se puede asumir uso comercial libre.
- Lanzamiento escalonado: la model card indica que es una "staged release" y recomienda consultar el catalogo de combinaciones verificadas; no todas las combinaciones de perfil y runtime estan garantizadas.
- Ausencia total de documentacion tecnica: no se especifican arquitectura, contexto, idiomas, formatos de cuantizacion ni benchmarks, lo que impide evaluar su calidad frente al modelo base.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Compatibilidad restringida: el empaquetado esta orientado al runtime Dubu, por lo que no es directamente utilizable en vLLM, llama.cpp, Ollama u otros motores sin conversion adicional.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion por la comunidad.
- Los requisitos de memoria reales pueden variar respecto a las etiquetas de los perfiles, que describen objetivos de compilacion y no consumo garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dubu-stack/Mistral-5-Nano-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo: archivo LICENSE.md referenciado en el repositorio (no se proporciona URL directa en la informacion disponible)
