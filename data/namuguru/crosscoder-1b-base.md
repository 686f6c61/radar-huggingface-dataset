# namuguru/crosscoder-1b-base

## Resumen

`namuguru/crosscoder-1b-base` es un crosscoder —una variante de sparse autoencoder (SAE) disenada para descomponer representaciones internas de dos o mas modelos simultaneamente— publicado por el usuario `namuguru` en Hugging Face. No es un modelo generativo de lenguaje, sino una herramienta de interpretabilidad mecanicista: se entrena sobre activaciones de modelos base para identificar caracteristicas latentes compartidas y especificas entre ellos, lo que permite estudiar alineamiento representacional, transferencia de caracteristicas y dinamica de entrenamiento.

El nombre sugiere un tamano del orden de 1.000 millones de parametros en el diccionario del crosscoder (etiqueta `1b-base`), y el repositorio ocupa 4,8 GB, coherente con pesos en precision alta de un diccionario de esa magnitud. La metadata lo vincula al dataset `namuguru/canopy-crosscoder` y a las etiquetas `interpretability`, `sparse-autoencoder` y `training-dynamics`, lo que apunta a un uso orientado a investigacion sobre dinamica de entrenamiento y representaciones.

Su relevancia es acotada pero especifica: los crosscoders son una linea activa de investigacion (introducida por Anthropic en 2024) para comparar representaciones entre modelos de forma mas limpia que los SAE independientes. La ficha se limita a lo que la metadata publica permite afirmar; no hay model card accesible ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de modelos; detalles de capas y expansion no disponibles) |
| Parametros totales | Aproximadamente 1B segun el identificador del modelo (no confirmado en metadata) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo generativo con ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (terminos no especificados; acceso restringido/gated) |
| Formato de pesos | No disponible (repo de 4,8 GB; probable safetensors o binarios PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

Un crosscoder es un sparse autoencoder que recibe, en lugar de una unica activacion de un modelo, las activaciones alineadas de dos (o mas) modelos en el mismo punto de la red, y aprende un diccionario de caracteristicas latentes con dos codificadores y dos decodificadores acoplados por un diccionario compartido. La esparsidad se impone tipicamente con una penalizacion L1 o con top-k, y el objetivo es reconstruir cada activacion de entrada a partir de una combinacion dispersa de caracteristicas. Esto permite separar caracteristicas compartidas entre modelos de caracteristicas exclusivas de cada uno, algo que un SAE por modelo no puede hacer directamente.

En este caso, la metadata indica entrenamiento sobre el dataset `namuguru/canopy-crosscoder` y etiquetas de `training-dynamics`, lo que sugiere que el crosscoder se entreno para analizar como evolucionan las representaciones a lo largo del entrenamiento de los modelos subyacentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la tasa de expansion del diccionario, la funcion de perdida exacta ni los modelos base sobre los que se extrajeron las activaciones. Tampoco hay informacion sobre tecnicas de regularizacion, inicializacion o si se uso decodificacion especulativa (no aplica a este tipo de modulo).

## Capacidades

- Extraccion de caracteristicas latentes dispersas a partir de activaciones internas de modelos de lenguaje.
- Comparacion de representaciones entre dos modelos alineados por capa, identificando caracteristicas compartidas y especificas.
- Analisis de dinamica de entrenamiento: seguimiento de la aparicion, consolidacion o desaparicion de caracteristicas a lo largo de checkpoints.
- Reconstruccion de activaciones (tarea autoencodificadora), con control de esparsidad.
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica directamente; dependen de los modelos base sobre los que se extrajeron las activaciones.
- Capacidad especial: analisis interpretativo de representaciones; no dispone de modo de pensamiento ni de vision o audio.

## Casos de uso

- Estudio de alineamiento representacional entre modelos: se extraen activaciones de dos modelos en la misma capa para un corpus comun, se pasan por el crosscoder y se cuantifica que fraccion del diccionario es compartida. Es util para investigar si modelos de distinto tamano o familia convergen a las mismas caracteristicas.
- Analisis de dinamica de entrenamiento: aplicando el crosscoder a checkpoints intermedios de un modelo, se puede medir cuando emergen caracteristicas concretas (por ejemplo, detectores de sintaxis o de conceptos) y como se reorganizan durante el entrenamiento.
- Deteccion de caracteristicas especificas de dominio: si una caracteristica aparece solo en uno de los dos modelos, puede indicar sesgo, dato de entrenamiento o capacidad adquirida de forma diferencial; util en auditorias de modelos.
- Investigacion de seguridad y monitoreo: los diccionarios de caracteristicas permiten buscar direcciones asociadas a comportamientos indeseados (toxicidad, evasion, sycophancy) y comparar su presencia entre modelos.
- Interpretabilidad de circuitos: las caracteristicas del crosscoder se pueden usar como unidades de analisis para estudiar circuitos y mecanismos internos, complementando analisis con SAE independientes.
- Comparacion de efectos de fine-tuning: entrenando o aplicando el crosscoder sobre un modelo base y su version ajustada, se identifican las caracteristicas que cambian tras el ajuste, lo que ayuda a diagnosticar olvido catastrofico o deriva de comportamiento.
- Reproducibilidad de estudios de interpretabilidad: al estar publicado el modulo y el dataset de entrenamiento (`namuguru/canopy-crosscoder`), otros grupos pueden reutilizar el diccionario para analisis comparativos sobre los mismos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un crosscoder, las metricas relevantes no serian MMLU o HumanEval, sino metricas de reconstruccion (MSE, varianza explicada), esparsidad media (L0), fraccion de caracteristicas compartidas entre modelos y, en su caso, interpretabilidad humana de caracteristicas muestreadas. Ninguna de estas cifras aparece en la metadata proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB, por lo que en precision de 16 bits los pesos rondarian los 4-5 GB; en fp32 serian aproximadamente el doble. La VRAM real depende de si se cargan ambos codificadores y decodificadores completos y de la longitud de las activaciones procesadas.
- GPU recomendadas: cualquier GPU con 8-16 GB de VRAM es suficiente para cargar los pesos en fp16; para procesar lotes grandes de activaciones conviene una A100, H100 o L40S. Una RTX 4090 (24 GB) o RTX 3090 (24 GB) es adecuada para uso de investigacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB, siempre que se use fp16 y lotes moderados.
- Opciones de despliegue: no es un modelo servible con vLLM, TGI, llama.cpp u Ollama, porque no genera texto. Se usaria como modulo PyTorch cargado en un script de analisis, potencialmente con `transformers` o con codigo propio del autor si lo publica.
- Latencia y throughput estimados: no disponibles. Dependen del numero de activaciones a procesar y del hardware; el coste dominante es la multiplicacion contra el diccionario de ~1B de parametros.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-base | Crosscoder (SAE comparativo) | ~1B (segun nombre) | No aplica | other (gated) | Hugging Face, acceso restringido |
| Crosscoders de Anthropic (2024) | Crosscoder | No disponible | No aplica | No disponible | Publicacion tecnica, pesos no liberados |
| SAE de Gemma Scope (Google DeepMind) | Sparse autoencoder por modelo | Multiples escalas | No aplica | No disponible en la informacion | Hugging Face, acceso abierto |
| SAE de Llama Scope | Sparse autoencoder por modelo | Multiples escalas | No aplica | No disponible en la informacion | Hugging Face, acceso abierto |

La diferencia clave frente a SAE por modelo (Gemma Scope, Llama Scope) es que el crosscoder compara dos modelos en un espacio comun, lo que habilita estudios de alineamiento que un SAE independiente no permite. Frente a los crosscoders descritos por Anthropic, la ventaja de este repositorio es que los pesos estan publicados, aunque con acceso restringido y sin model card detallada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no se especifican los terminos de uso comercial.
- Licencia `other` sin texto visible: no se puede asumir uso comercial libre; hay que revisar los terminos asociados al repositorio.
- Ausencia de model card: no hay informacion sobre modelos base, capas extraidas, tasa de expansion, funcion de perdida ni hiperparametros, lo que dificulta la reproducibilidad y la interpretacion de las caracteristicas.
- Riesgo de interpretacion erronea: las caracteristicas de un SAE o crosscoder no son necesariamente unidades semanticas limpias; pueden estar correlacionadas o ser artefactos de entrenamiento.
- Dependencia de los modelos base: el crosscoder solo es valido para las activaciones de los modelos y capas concretos con los que se entreno; aplicarlo a otros modelos o capas invalida el analisis.
- Sin datos de sesgo: no se puede evaluar el sesgo del diccionario sin acceso a las caracteristicas y al corpus de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de reconstruccion ni de esparsidad.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en la atribucion de significado a caracteristicas sin validacion humana.
- 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente o poco validado por la comunidad; conviene tratar los resultados con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-base
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
