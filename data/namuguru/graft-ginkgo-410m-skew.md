# namuguru/graft-ginkgo-410m-skew

## Resumen

`namuguru/graft-ginkgo-410m-skew` es un repositorio de Hugging Face publicado por el usuario `namuguru` que, por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`), corresponde a un artefacto de interpretabilidad mecanicista: un crosscoder o sparse autoencoder entrenado sobre las activaciones de un modelo de lenguaje de aproximadamente 410 millones de parametros, con una variante o configuracion denominada "skew" orientada al estudio de dinamicas de entrenamiento. No es, por tanto, un modelo generativo listo para inferencia de texto, sino un componente de analisis que descompone representaciones internas en caracteristicas dispersas.

El repositorio ocupa 1,2 GB, lo que es coherente con pesos de un diccionario disperso de dimensionalidad media-alta mas metadatos de entrenamiento, y esta asociado al dataset `namuguru/canopy-crosscoder`. El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, y la licencia figura como `other`, sin detalle publico de los terminos.

Su relevancia actual es acotada pero especifica: los crosscoders y SAEs se han convertido en la herramienta estandar para auditar modelos abiertos, comparar caracteristicas entre checkpoints y detectar cambios de representacion durante el entrenamiento. Este artefacto encaja en ese flujo de trabajo, aunque la ausencia de model card detallada, de benchmarks y de documentacion de uso limita su evaluacion desde fuera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (artefacto de interpretabilidad, no modelo generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamano del repo: 1,2 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder o sparse autoencoder entrenado con el dataset `namuguru/canopy-crosscoder`. Un crosscoder es una generalizacion del sparse autoencoder que toma activaciones de dos o mas modelos o checkpoints simultaneamente y aprende un diccionario compartido de caracteristicas, de modo que cada caracteristica queda asociada a un vector de coeficientes por modelo. Esto permite medir que caracteristicas aparecen, desaparecen o cambian de magnitud entre checkpoints, lo que explica la etiqueta `training-dynamics`.

El sufijo `skew` y el identificador `ginkgo-410m` sugieren una variante concreta del entrenamiento (posiblemente con una distribucion sesgada de activaciones o de coeficientes) aplicada a un modelo de 410 millones de parametros. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida exacta, la tasa de dispersion objetivo ni si hubo ajuste fino posterior. Tampoco hay detalle sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal, que en cualquier caso no aplicarian a un artefacto de este tipo.

## Capacidades

- Extraccion y descomposicion de caracteristicas dispersas a partir de activaciones internas de un modelo de ~410M de parametros.
- Analisis comparativo entre checkpoints o entre modelos mediante el diccionario compartido propio de un crosscoder.
- Estudio de dinamicas de entrenamiento: seguimiento de la aparicion, desaparicion y desplazamiento de caracteristicas a lo largo del entrenamiento.
- Soporte de tool calling / function calling: no aplica (no es un modelo de chat).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponible.
- Capacidades especiales: orientado a interpretabilidad mecanicista; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Auditoria de un modelo de 410M antes de desplegarlo: cargar el crosscoder, codificar activaciones de capas concretas y revisar que caracteristicas se activan ante prompts sensibles para detectar representaciones no deseadas.
- Seguimiento de dinamicas de entrenamiento: aplicar el diccionario a checkpoints intermedios de un run de preentrenamiento para identificar en que paso emergen caracteristicas concretas (sintaxis, entidades, sesgos) y correlacionarlo con la curva de perdida.
- Comparacion entre dos variantes de un mismo modelo: al compartir diccionario, el crosscoder permite cuantificar que caracteristicas ganan o pierden peso tras un ajuste fino o un cambio de dataset, algo que un SAE por modelo no facilita.
- Investigacion academica sobre sesgo ("skew") en diccionarios dispersos: el artefacto sirve como punto de partida reproducible para estudiar como la distribucion de activaciones afecta a la interpretabilidad de las caracteristicas aprendidas.
- Deteccion de caracteristicas redundantes o muertas: analizar los coeficientes del diccionario para podar caracteristicas con activacion nula o casi nula y reducir el coste de analisis posteriores.
- Construccion de pipelines de monitorizacion de representaciones: integrar el crosscoder en un script que, dado un prompt y un modelo, devuelva las caracteristicas activas y sus magnitudes para registro y alerta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; las metricas relevantes serian reconstruccion, dispersion (L0/L1) y fraccion de caracteristicas muertas, ninguna de las cuales figura en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 1,2 GB, por lo que la carga completa de pesos en fp16 rondaria ese orden de magnitud y en fp32 el doble.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia bastar para cargar los pesos; para procesar lotes grandes de activaciones conviene una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, previsiblemente en GPUs de gama media como RTX 3060 12 GB o superiores, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: no disponible; al no ser un modelo de texto, no aplican vLLM, llama.cpp, Ollama ni TGI. El uso esperado es mediante scripts de PyTorch o librerias de interpretabilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-ginkgo-410m-skew | Crosscoder / SAE | no disponible | no disponible | other (gated) | Restringida |
| Alternativas publicas de SAE/crosscoder para modelos de ~400M | Crosscoder / SAE | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La comparacion cualitativa se limita a senalar que los crosscoders publicos suelen acompanarse de model card con detalles de entrenamiento, metricas de dispersion y ejemplos de uso, ausentes en este repositorio.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparametros, metricas de reconstruccion ni instrucciones de uso.
- Licencia `other` sin texto publico: no se puede confirmar si el uso comercial esta permitido; el acceso restringido anade una barrera adicional de cumplimiento.
- El artefacto esta vinculado a un modelo base de ~410M de parametros; su validez fuera de ese modelo o de sus checkpoints no esta garantizada.
- Riesgo de interpretacion erronea de caracteristicas: los diccionarios dispersos no identifican causas, solo correlaciones en el espacio de activaciones.
- Posible sesgo ("skew") introducido deliberadamente en el entrenamiento, cuyo efecto sobre la fidelidad de las caracteristicas no esta cuantificado.
- No es un modelo de generacion: no debe usarse para tareas de texto, codigo o razonamiento.
- Idiomas soportados no disponibles, por lo que se desconoce la cobertura linguistica del modelo subyacente.
- Sin benchmarks ni evaluaciones independientes publicadas, no hay evidencia externa de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
