# ExclusiveMovies/MR-EX-trained-mrex-sact-v3-edge-dialect-retrained-20261227

## Resumen

MR-EX-trained-mrex-sact-v3-edge-dialect-retrained-20261227 es un repositorio de checkpoints de clasificacion de dialecto del arabe publicado por ExclusiveMovies el 27 de diciembre de 2026. El modelo parte de unos pesos ya entrenados ("shipped weights") de la serie MR-EX sact-v3 edge-dialect y se reentrena sobre la particion de entrenamiento de arsarcasm-v2, con el objetivo de predecir una etiqueta de dialecto entre cinco clases (msa, egyptian, gulf, levantine, maghrebi).

El repositorio contiene dos variantes de checkpoint diferenciadas por la funcion de perdida: una ponderada por clase (`weighted`) y otra sin ponderar (`unweighted`). Ambas se evaluan sobre una misma particion fija de 1216 filas extraidas del conjunto de test de arsarcasm-v2, de las cuales 945 (77,7%) son msa. El autor advierte explicitamente de que la exactitud agregada en esa particion es, en la practica, una medida dominada por msa.

Es relevante ahora porque documenta de forma transparente el compromiso entre exactitud mayoritaria y recall por dialecto, e incluye en la propia tabla de resultados el suelo de mayoria (0,7771) y una advertencia sobre la ausencia de mediciones de modelos competidores en la misma particion. El tamano total del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cabecera de clasificacion de dialecto; arquitectura base no declarada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es clasificacion de dialecto del arabe: msa, egyptian, gulf, levantine, maghrebi) |
| Licencia | proprietary-exclusive-movies-ltd (proprietary license - all rights reserved) |
| Formato de pesos | no disponible (carga mediante el builder y tokenizer propios del modelo) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura subyacente del modelo base. La model card solo indica que los pesos fueron cargados con el builder y el tokenizer propios del modelo, conservando unicamente los pesos que coincidian en forma ("shape-matching weights"), y que se reentrenaron sobre la totalidad de las filas de entrenamiento de arsarcasm-v2 durante una epoca por variante. La prediccion se obtiene por argmax codicioso sobre la cabecera de dialecto, sin calibracion ni ensamblado.

Las dos variantes comparten datos y numero de epocas, y difieren solo en el esquema de pesos de clase de la funcion de perdida. La variante `weighted` emplea pesos [0,293, 0,938, 3,897, 4,022, 10,0], lo que penaliza con mas fuerza los errores en dialectos poco frecuentes; la variante `unweighted` emplea pesos uniformes [1,0, 1,0, 1,0, 1,0, 1,0]. En la documentacion se menciona ademas la dependencia de componentes de terceros que no se incluyen en el repositorio, entre ellos PyTorch, Redis, Neo4j Community Edition, los pesos de facebook/m2m100_418M y microsoft/Phi-3-mini-128k-instruct, y Habibi-TTS; no se especifica el papel de cada uno dentro del pipeline de este modelo concreto.

## Capacidades

- Clasificacion de dialecto del arabe en cinco clases: msa, egyptian, gulf, levantine y maghrebi.
- Generacion de etiquetas de clase mediante argmax codicioso sobre la cabecera de dialecto, con cuatro indices emitidos por evaluacion en los resultados publicados.
- Estrategia configurable de ponderacion de clases: una variante prioriza el recall por dialecto minoritario y otra la exactitud mayoritaria.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta comportamiento multilingue fuera de las etiquetas de dialecto del arabe.
- No se documentan modos especiales de pensamiento ni ventanas de contexto declaradas.

## Casos de uso

- Normalizacion de corpora arabes para preprocesamiento de pipelines de NLP: clasificar cada documento o comentario en una de las cinco etiquetas de dialecto antes de aplicar filtros, tokenizadores o modelos especificos por variedad.
- Enrutamiento de contenido en plataformas de medios: decidir si un texto de entrada se atiende con recursos de arabe fusha (msa) o con modelos especializados en dialectos, a partir de la etiqueta predicha por la cabecera.
- Analisis de sentimiento y sarcasmo por segmentos dialectales: el modelo se entreno sobre arsarcasm-v2, por lo que la etiqueta de dialecto puede emplearse como variable de estratificacion en estudios de sarcasmo sobre redes sociales.
- Construccion de conjuntos de evaluacion balanceados: usar los checkpoints para preetiquetar grandes volumenes de texto y luego muestrear por dialecto con criterios de recall mas altos (variante `weighted`) en lugar de seguir la distribucion dominante de msa.
- Investigacion academica sobre compensacion entre exactitud y recall: las dos variantes sirven como material reproductible para comparar regresiones en dialectos minoritarios frente a la clase mayoritaria.
- Monitorizacion de moderacion de contenido regional: detectar la variedad dialectal de los mensajes para escalar a revisores con competencia linguistica adecuada, teniendo en cuenta que la variante sin ponderar apenas reconoce gulf, levantine y maghrebi.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la particion fija de 1216 filas del conjunto de test de arsarcasm-v2 (945 filas msa, 77,7%; suelo de mayoria 0,7771):

| Perdida | Antes | Despues | Delta vs suelo 0,7771 | Indices emitidos | Recall msa | Egyptian | Gulf | Levantine | Maghrebi |
|---|---|---|---|---|---|---|---|---|---|
| weighted | 0,3783 | 0,4737 | -0,3034 | 4 | 0,514 | 0,431 | 0,215 | 0,421 | 0,0 |
| unweighted | 0,3783 | 0,6883 | -0,0888 | 4 | 0,817 | 0,477 | 0,025 | 0,0 | 0,0 |

No se han publicado resultados de benchmarks en la informacion disponible sobre modelos competidores en esta misma particion; el autor indica explicitamente que la comparativa frente a terceros no esta medida y que cualquier afirmacion de superioridad seria injustificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, pero no se declara el tamano en parametros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el metodo descrito es la carga con el builder y el tokenizer propios del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la particion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX sact-v3 edge-dialect retrained (weighted) | no disponible | no disponible | Exactitud 0,4737; recall msa 0,514; maghrebi 0,0 | Proprietary exclusive movies ltd | Repositorio publicado, 0 descargas |
| MR-EX sact-v3 edge-dialect retrained (unweighted) | no disponible | no disponible | Exactitud 0,6883; recall msa 0,817; levantine 0,0 | Proprietary exclusive movies ltd | Repositorio publicado, 0 descargas |
| Predictor constante (suelo de mayoria) | no aplica | no aplica | Exactitud 0,7771 | no aplica | Referencia interna del autor |

No se dispone de datos de modelos alternativos de clasificacion de dialecto arabe medidos sobre estas mismas 1216 filas; la comparativa frente a terceros queda por tanto no disponible.

## Limitaciones y advertencias

- La particion de evaluacion esta desequilibrada: 945 de 1216 filas son msa (77,7%), de modo que la exactitud agregada oculta el comportamiento en dialectos minoritarios.
- Ambas variantes quedan por debajo del suelo de mayoria de 0,7771, incluso la variante `unweighted` (0,6883).
- La variante `unweighted` obtiene recall 0,0 en levantine y maghrebi, y solo 0,025 en gulf.
- La variante `weighted` obtiene recall 0,0 en maghrebi.
- No existe medicion de modelos competidores sobre la misma particion; no hay evidencia publicada de que el modelo supere a ninguna alternativa.
- La evaluacion se realiza con argmax codicioso, sin calibracion ni ensamblado, por lo que las probabilidades de salida no estan calibradas.
- No se declaran los idiomas soportados ni datos de arquitectura, parametros o contexto.
- La licencia es propietaria con todos los derechos reservados: no se permite copiar, reproducir, modificar, fusionar, publicar, distribuir, sublicenciar ni vender ninguna parte del repositorio sin permiso previo por escrito de EXCLUSIVE MOVIES LTD. Uso comercial bloqueado sin autorizacion.
- La licencia se rige por las leyes de la Republica Arabe de Egipto, con jurisdiccion exclusiva de los tribunales de El Cairo.
- Los datos de terceros (arsarcasm-v2) mantienen sus propios terminos, que no se detallan en el repositorio.
- No se ofrece garantia alguna; la clausula de limitacion de responsabilidad excluye danos derivados del uso.
- El autor no publica informacion sobre sesgos ni sobre riesgo de alucinacion; al tratarse de una tarea de clasificacion, el riesgo principal es la asignacion incorrecta de dialecto.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sact-v3-edge-dialect-retrained-20261227
- Contacto para permisos de licencia: info@exclusivemoviess.com
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
