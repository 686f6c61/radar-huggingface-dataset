# namuguru/crosscoder-410m-skew

## Resumen

Crosscoder-410m-skew es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face. Se trata de un crosscoder, una variante de sparse autoencoder (SAE) disenada para descomponer las activaciones de dos o mas modelos en caracteristicas latentes compartidas y especificas de cada modelo, lo que permite comparar representaciones internas entre redes neuronales de forma alineada. El nombre sugiere que se aplica a un modelo de la familia Pythia-410M y que estudia sesgos (skew) en la dinamica de entrenamiento.

El repositorio tiene un tamano de 1,2 GB y esta etiquetado con los terminos crosscoder, sparse-autoencoder, interpretability y training-dynamics, ademas del dataset namuguru/canopy-crosscoder. No es un modelo generativo: no tiene pipeline asociado ni capacidades de inferencia de lenguaje, sino que es un componente de analisis que se entrena sobre las activaciones de otros modelos.

La relevancia de este tipo de artefactos radica en el estudio de la dinamica de entrenamiento y la comparacion de representaciones entre checkpoints o modelos. No obstante, la informacion publica disponible en la model card es muy limitada: no se detallan arquitectura interna, hiperparametros, datos de entrenamiento ni resultados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (artefacto de interpretabilidad, no multilingue) |
| Licencia | other (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 1,2 GB; probablemente safetensors o similar) |

## Arquitectura y entrenamiento

La arquitectura es un crosscoder, es decir, un sparse autoencoder que se entrena conjuntamente sobre las activaciones de dos (o mas) modelos o checkpoints, con el objetivo de separar caracteristicas latentes compartidas de las especificas de cada modelo. Este diseno se usa habitualmente para estudiar alineamiento representacional y dinamica de entrenamiento entre modelos. El sufijo "skew" del nombre apunta a un estudio de sesgo o asimetria en esas representaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplica a un SAE), ni innovaciones tecnicas concretas. El dataset asociado, namuguru/canopy-crosscoder, sugiere que las activaciones se extrajeron de un conjunto de datos denominado canopy, pero no hay detalles publicos sobre su contenido.

## Capacidades

- Extraccion y descomposicion de caracteristicas latentes de las activaciones de un modelo Pythia-410M (segun el nombre).
- Analisis comparativo de representaciones entre modelos o checkpoints (caracteristicas compartidas y especificas).
- Estudio de dinamica de entrenamiento y de sesgos (skew) en las representaciones internas.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene capacidades multilingues ni de vision, audio o thinking mode.

## Casos de uso

- Analisis de interpretabilidad mecanicista: usar el crosscoder para identificar caracteristicas latentes compartidas entre checkpoints de Pythia-410M y estudiar como evolucionan durante el entrenamiento.
- Deteccion de sesgos representacionales: el sufijo "skew" sugiere un uso orientado a medir asimetrias en la representacion, por ejemplo entre dominios o entre etapas de entrenamiento.
- Comparacion de modelos: descomponer activaciones de dos modelos para aislar que caracteristicas son universales y cuales especificas, util en estudios de alineamiento representacional.
- Investigacion academica en dinamica de entrenamiento: analizar la trayectoria de caracteristicas a lo largo de checkpoints para entender fenomenos de formacion de conceptos.
- Auditoria de modelos: inspeccionar que caracteristicas internas se activan ante determinados inputs, como paso previo a evaluaciones de seguridad.
- Reproducibilidad de experimentos de SAE: reutilizar el artefacto como referencia en estudios que comparen distintas tecnicas de sparse autoencoding sobre las mismas activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un crosscoder sobre activaciones de Pythia-410M, el requisito dependera del tamano del diccionario latente y de la capa analizada, no del modelo base.
- GPU recomendadas: no disponible; para cargar el artefacto de 1,2 GB probablemente baste una GPU consumer con suficiente memoria, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente si, dado el tamano del repo, pero no confirmado.
- Opciones de despliegue: no disponible; no es un modelo servible via vLLM, llama.cpp, Ollama o TGI, sino un artefacto para scripts de analisis en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crosscoder-410m-skew | Crosscoder (SAE) | no disponible | no aplica | other (gated) | Hugging Face, acceso restringido |
| SAELens (herramientas de SAE) | Libreria de SAE | no aplica | no aplica | MIT/Apache (segun componente) | Codigo abierto |
| Crosscoder de Anthropic (referencia) | Crosscoder | no disponible | no aplica | no disponible | Publicaciones tecnicas |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta arquitectura interna, hiperparametros ni datos de entrenamiento, lo que dificulta la reproducibilidad.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia es "other", sin terminos claros para uso comercial; hay que revisar las condiciones antes de cualquier uso en produccion.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de generacion ni usarse para tareas de NLP.
- Al ser un artefacto de interpretabilidad, sus conclusiones dependen del modelo base (Pythia-410M) y de las activaciones concretas usadas; no son generalizables sin validacion.
- No hay informacion sobre sesgos conocidos ni sobre la calidad de las caracteristicas extraidas; el propio nombre sugiere que el sesgo es objeto de estudio, no un atributo validado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de interpretaciones erroneas de las caracteristicas latentes si no se validan con experimentos de activacion.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
