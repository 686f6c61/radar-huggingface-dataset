# namuguru/crosscoder-410m-base-2k

## Resumen
`namuguru/crosscoder-410m-base-2k` es un crosscoder (una variante de sparse autoencoder) entrenado sobre las activaciones de un modelo base de 410 millones de parametros, presumiblemente Pythia-410M por la nomenclatura. Lo publica el usuario `namuguru` y esta orientado a interpretabilidad mecanistica y al estudio de la dinamica de entrenamiento, segun las etiquetas del repositorio.

No es un modelo generativo: es una herramienta de analisis que descompone representaciones internas en caracteristicas dispersas y comparables entre checkpoints o modelos. Su relevancia radica en que permite rastrear como evolucionan las caracteristicas durante el entrenamiento, un area activa de investigacion en interpretabilidad. El repositorio ocupa 0,6 GB y esta en acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de un modelo base de 410M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
El modelo es un crosscoder, una arquitectura de autoencoder disperso disenada para entrenarse conjuntamente sobre activaciones de varios modelos o checkpoints, de modo que las caracteristicas aprendidas sean comparables entre ellos. El nombre indica que se entrena sobre la base de 410M y que la ventana o configuracion de entrenamiento es de 2k, aunque no se especifica si 2k se refiere a pasos, tokens o caracteristicas por capa.

El dataset asociado es `namuguru/canopy-crosscoder`, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida exacta ni si se emplearon tecnicas de regularizacion como L1 o top-k. Tampoco se detalla la capa o capas del modelo base sobre las que se extrajeron las activaciones.

## Capacidades
- Descomposicion de activaciones internas en caracteristicas dispersas interpretables.
- Comparacion de caracteristicas entre checkpoints o modelos (propiedad propia de los crosscoders).
- Analisis de dinamica de entrenamiento: seguimiento de la evolucion de caracteristicas a lo largo del entrenamiento.
- No genera texto ni realiza tareas de lenguaje; es una herramienta de analisis.
- No soporta tool calling, agentes ni capacidades multilingues en el sentido de un LLM.
- No dispone de modo de razonamiento ni capacidades de vision o audio.

## Casos de uso
- Estudio de dinamica de entrenamiento: usar el crosscoder para mapear que caracteristicas emergen en cada fase del entrenamiento de un modelo de 410M y como se reorganizan entre checkpoints.
- Interpretabilidad mecanistica comparativa: entrenar o evaluar caracteristicas compartidas entre dos modelos del mismo tamano para identificar representaciones universales frente a especificas de cada modelo.
- Auditoria de sesgos: localizar caracteristicas asociadas a conceptos sensibles en las activaciones del modelo base y analizar su activacion en distintos prompts.
- Investigacion academica reproducible: servir como punto de partida para experimentos de sparse autoencoders sobre modelos pequenos, con un coste computacional bajo (0,6 GB de repo).
- Deteccion de circuitos: combinar las caracteristicas del crosscoder con tecnicas de ablacion para identificar subredes responsables de comportamientos concretos.
- Docencia y formacion: ilustrar en cursos de interpretabilidad como se descompone la representacion interna de un transformer pequeno sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repo ocupa 0,6 GB, por lo que la inferencia del crosscoder cabe con holgura en cualquier GPU consumer con 4 GB o mas, pero no se especifica el modelo base asociado.
- GPU recomendadas: no disponible. Para el crosscoder en si, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente por el tamano del artefacto.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio.
- Opciones de despliegue: no se documentan; al ser un artefacto de interpretabilidad, el uso tipico es mediante scripts de PyTorch o TransformerLens, no mediante servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-410m-base-2k | Crosscoder sobre 410M | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| Sparse autoencoders de Anthropic / Gemma Scope | SAE sobre modelos de distintos tamanos | no disponible | no aplica | variable | Hugging Face / publicaciones |
| Crosscoders de investigacion (p. ej. trabajos sobre Pythia) | Crosscoder | no disponible | no aplica | variable | Repositorios academicos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el artefacto.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia completa en el repositorio.
- No es un modelo de lenguaje: no debe emplearse para generacion, razonamiento ni tareas de NLP directas.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque el artefacto no genera texto.
- La ausencia de especificaciones sobre capas, dataset y configuracion de entrenamiento limita la reproducibilidad.
- El modelo base sobre el que se entrena no se declara explicitamente; la inferencia de Pythia-410M a partir del nombre no esta confirmada.
- Sin benchmarks publicados, no es posible evaluar la calidad de las caracteristicas aprendidas frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-base-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
