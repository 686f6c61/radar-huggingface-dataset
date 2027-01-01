# ExclusiveMovies/mrex-sovereign-small-dialect-arsarcasm-20261224-retrained-20261227

## Resumen
`mrex-sovereign-small-dialect-arsarcasm-20261224-retrained-20261227` es un checkpoint de clasificacion de dialecto arabe y deteccion de sarcasmo asociado al proyecto mrex-sovereign-small de ExclusiveMovies, un autor independiente. Se trata de un reentrenamiento de los pesos publicados del modelo base (con nombre `mrex-sovereign-small-dialect-arsarcasm-20261224`) sobre la particion de entrenamiento del corpus `arsarcasm-v2`, con tres variantes de funcion de perdida publicadas como checkpoints separados en el mismo repositorio.

El problema que aborda es el sesgo hacia el arabe estandar moderno (msa) en la clasificacion de dialectos arabes: la particion de evaluacion fijada consta de 1216 filas, de las cuales 945 (77,7 %) son msa, de modo que la exactitud global esta dominada por esa clase. La variante publicada, con perdida ponderada por clase, sacrifica exactitud global para mejorar el recall en dialectos minoritarios.

Es relevante como ejemplo documentado de evaluacion metodologicamente honesta (se explicita el suelo mayoritario y se advierte de que no se ha medido ningun modelo competidor en la misma particion), pero el repositorio tiene 0,0 GB, 0 descargas y 0 likes, y su licencia es propietaria y restrictiva, lo que limita su uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cabecera de clasificacion de dialecto sobre el modelo base mrex-sovereign-small; arquitectura del backbone no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el autor no lista idiomas; la tarea objetivo es clasificacion de dialectos arabes: msa, egyptian, gulf, levantine, maghrebi) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | no disponible (carga mediante el builder y tokenizador propios del modelo; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El autor no describe la arquitectura del backbone en la model card. Lo que si documenta es el procedimiento: se parte de los pesos ya publicados de `mrex-sovereign-small-dialect-arsarcasm-20261224`, se cargan con el builder y tokenizador propios del modelo conservando solo los pesos con formas compatibles, y se ejecuta un epoch sobre la totalidad de las filas de entrenamiento de `arsarcasm-v2` por cada variante.

Se generan tres variantes de funcion de perdida con los mismos datos y el mismo numero de epocas. Solo se publican resultados de la variante `weighted`, que aplica pesos de clase `[0.293, 0.938, 3.897, 4.022, 10.0]` para las cinco clases de dialecto. La puntuacion se obtiene por argmax voraz sobre la cabecera de dialecto, sin calibracion y sin ensamblado. No se documenta ningun tipo de RLHF, DPO ni entrenamiento por refuerzo.

## Capacidades
- Clasificacion de dialecto arabe en cinco clases: `msa`, `egyptian`, `gulf`, `levantine` y `maghrebi`.
- Evaluacion sobre una particion fija de 1216 filas de `arsarcasm-v2` (test file) cuyas etiquetas de dialecto caen en esas cinco clases.
- Estrategia de mitigacion del sesgo hacia la clase mayoritaria mediante ponderacion de clases (weights `[0.293, 0.938, 3.897, 4.022, 10.0]`).
- Publicacion de tres checkpoints alternativos (uno por variante de perdida) en el mismo repositorio, ejecutables por separado.
- No hay indicacion de generacion de texto abierto, razonamiento, codigo, matematicas, vision, audio, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso
- Clasificacion automatica de dialecto en corpus de redes sociales arabes: el modelo asigna una de las cinco etiquetas a cada fila, lo que seria util para estratificar datasets de entrenamiento o analisis dialectal siempre que la licencia lo permita.
- Enrutamiento linguistico en sistemas de atencion al cliente: separar conversaciones en msa, egipcio, golfo, levantino y magrebi para dirigir cada consulta a hablantes o plantillas adecuadas; la variante ponderada reduce la tendencia a asignar todo a msa.
- Analisis de encuestas y comentarios publicos: etiquetar muestras por dialecto para detectar infrarrepresentacion de dialectos minoritarios en un corpus antes de publicar conclusiones.
- Estudio de rendimiento de modelos dialectales: la model card sirve para fijar un punto de partida reproducible (mismos datos, mismo numero de epocas, misma particion) con el que comparar futuras iteraciones del propio modelo.
- Deteccion de sesgo dialectal en datasets: el suelo mayoritario de 0,7771 y las cifras por dialecto permiten cuantificar cuanto del rendimiento global proviene simplemente de acertar msa.
- Investigacion academica sobre compromiso entre exactitud y equidad entre clases: la variante ponderada ilustra el intercambio entre exactitud global (0,5255) y recall dialectal (egipcio 0,046; levantino 0,263 frente a 0,665 en msa).
- Integracion experimental en pipelines propios del titular: el modelo usa un builder y tokenizador propios, lo que permitiria incrustarlo en una infraestructura interna de ExclusiveMovies con las dependencias citadas (PyTorch, etc.).

## Benchmarks y rendimiento
Resultados publicados por el autor sobre la particion fija de 1216 filas (945 msa, 77,7 %):

| Metrica | Valor |
|---|---|
| Exactitud antes del reentrenamiento (`weighted`) | 0.7771 |
| Exactitud despues del reentrenamiento (`weighted`) | 0.5255 |
| Delta frente al suelo mayoritario (0.7771) | -0.2516 |
| Indices emitidos | 3 |
| Recall msa | 0.665 |
| Recall egipcio | 0.046 |
| Recall gulf | 0.0 |
| Recall levantino | 0.263 |
| Recall magrebi | 0.0 |

La referencia "floor" (0,7771) corresponde a un predictor constante que responde `msa` en todas las filas y no es un competidor. El autor indica explicitamente que no se ha medido ningun modelo competidor en estas 1216 filas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se especifican parametros totales ni formato de pesos).
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no disponible; el nombre del modelo (`small`) sugiere un tamano reducido, pero no hay documentacion que lo respalde.
- Opciones de despliegue: carga mediante el builder y el tokenizador propios del modelo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Las dependencias citadas por el titular en la licencia incluyen PyTorch, Redis y Neo4j Community Edition, lo que apunta a un despliegue propietario.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0,0 GB, por lo que los pesos no parecen estar efectivamente alojados en la subida actual.

## Comparativa con modelos similares
No disponible. El autor declara que ningun modelo competidor ha sido ejecutado sobre esta particion de evaluacion, y la informacion disponible no aporta referencias externas.

| Modelo | Parametros | Contexto | Rendimiento en la particion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-arsarcasm-20261224-retrained-20261227 | no disponible | no disponible | Exactitud 0.5255; msa 0.665; egipcio 0.046; gulf 0.0; levantino 0.263; magrebi 0.0 | Propietaria (EXCLUSIVE MOVIES LTD) | Publicado en HF; 0 descargas, 0 likes |
| Competidores en arsarcasm-v2 | no disponible | no disponible | No medidos por el autor en la misma particion | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo hacia `msa`: la particion de evaluacion es 77,7 % msa, de modo que cualquier cifra de exactitud refleja principalmente esa clase.
- Rendimiento pobre en dialectos minoritarios: recall 0.0 en `gulf` y `magrebi`, 0.046 en `egyptian` y 0.263 en `levantine` en la variante publicada.
- Caida de exactitud global de 0.7771 a 0.5255 frente al estado anterior del modelo, y por debajo del predictor constante (0.7771): en la particion evaluada rinde peor que responder siempre `msa`.
- Riesgo de alucinacion en el sentido de sobreasignacion de etiquetas: sin calibracion (argmax voraz) las probabilidades de la cabecera de dialecto no son fiables.
- Licencia propietaria: prohibida la copia, reproduccion, modificacion, fusion, publicacion, distribucion, sublicencia, venta o uso en cualquier forma completa o parcial sin permiso escrito previo del titular (`info@exclusivemoviess.com`).
- Los componentes de terceros citados mantienen sus propias licencias, incluida Habibi-TTS con CC BY-NC-SA 4.0 (no comercial).
- Los datos `arsarcasm-v2` conservan sus terminos propios; la licencia del modelo no reclama propiedad sobre ellos.
- Gobernanza legal: ley de la Republica Arabe de Egipto y tribunales de El Cairo con jurisdiccion exclusiva.
- Repositorio con 0 descargas, 0 likes y tamano de 0,0 GB: la disponibilidad real de pesos y su reproducibilidad no estan verificadas.
- No se documentan idiomas soportados, formato de pesos ni requisitos de despliegue, lo que dificulta su integracion en produccion.
- Solo la variante `weighted` tiene resultados publicados; las otras dos variantes de perdida no presentan cifras en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-arsarcasm-20261224-retrained-20261227
- Licencia: archivo LICENSE en el repositorio (proprietary-exclusive-movies-ltd; link definido como `LICENSE` en la model card)
- Contacto para permisos: info@exclusivemoviess.com
- Corpus de evaluacion y entrenamiento: arsarcasm-v2 (terminos propios; enlace no disponible en la informacion proporcionada)
- Modelos de terceros citados: microsoft/Phi-3-mini-128k-instruct (MIT), facebook/m2m100_418M (MIT), Habibi-TTS (CC BY-NC-SA 4.0); enlaces no disponibles en la informacion proporcionada
