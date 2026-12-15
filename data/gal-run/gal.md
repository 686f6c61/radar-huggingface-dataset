# gal-run/gal

## Resumen

`gal-run/gal` es el clasificador de gobernanza que forma parte de Governing Agentic Layer (GAL), un sistema orientado a decidir si un paso de un agente puede ejecutarse a partir de una instantanea estructurada del propio paso y de su entorno. Lo publica el usuario `gal-run` bajo licencia Apache 2.0 y se distribuye como un modelo de PyTorch de un perfil muy reducido: un perceptron multicapa (MLP) con 866 parametros que opera sobre 8 caracteristicas de entrada.

El modelo no es un generador de lenguaje ni un clasificador de seguridad de proposito general. Su funcion es actuar como primer filtro dentro de un pipeline de agentes, devolviendo una decision de permitir o bloquear (y, segun la documentacion, sirviendo de base para escalar a revision humana). Su relevancia radica en el enfoque: gobernanza agentica con un modelo de coste computacional minimo, entrenado con etiquetas debiles derivadas de resultados de fusion/cierre en GitHub y de decisiones automatizadas en sesiones GAL.

La informacion disponible es limitada y procede de la model card y de los documentos citados en ella (whitepaper y auditoria de datos). No hay datos de pipeline, idiomas ni tamano efectivo de pesos en el repositorio (0.0 GB declarados), y las cifras de evaluacion provienen del material del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) con 866 parametros y 8 caracteristicas de entrada |
| Parametros totales | 866 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion sobre vector de 8 caracteristicas, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada es un vector estructurado, no texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria declarada: PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de 866 parametros que consume un vector de gobernanza de 8 caracteristicas: personas presentes, vehiculos presentes, intencion, rol, alcance (scope), hora del dia, estado de sesion y categoria de contenido de la interaccion. La salida es una decision de gobernanza sobre el paso del agente. No se documenta en la informacion disponible el numero de capas, funciones de activacion, funcion de perdida ni esquema de optimizacion.

El entrenamiento se realizo sobre 643 ejemplos con etiquetado debil, dentro de la fila "Sessions + Adversarial v2 (combined)" de la auditoria de datos: 643 de entrenamiento, 222 de validacion, 64 de test y 929 en total. Las etiquetas debiles se derivaron de resultados de fusion/cierre en GitHub o de decisiones automatizadas en sesiones GAL. No se menciona RLHF, DPO ni ajuste fino supervisado adicional. La innovacion tecnica destacable no es arquitectonica, sino metodologica: el uso de etiquetas debiles y de un esquema de caracteristicas propietario para gobernar pasos de agentes con un modelo de coste minimo.

## Capacidades

- Clasificacion binaria (o de decision) de gobernanza sobre pasos de agente a partir de un vector estructurado de 8 caracteristicas.
- Evaluacion de condiciones contextuales: presencia de personas y vehiculos, intencion, rol, alcance, hora del dia, estado de sesion y categoria de contenido.
- Actuacion como primer filtro para decidir si un paso se permite, se bloquea o se escala a revision humana.
- Integracion en pipelines de agentes como componente de control previo a la ejecucion.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo, matematicas, vision, audio ni capacidades multilingues.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso por parte del propio modelo.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Filtro previo en pipelines de agentes: antes de ejecutar una accion, el sistema construye el vector de 8 caracteristicas del paso y consulta al clasificador; si la decision es negativa, el paso se bloquea o se escala a un humano. Es adecuado porque el coste de inferencia es practicamente nulo (866 parametros).
- Gobernanza de sesiones automatizadas: en sesiones GAL, el modelo decide si una interaccion cumple las condiciones de rol, alcance y estado de sesion antes de permitir la accion, sustituyendo revisiones manuales en el caso base.
- Moderacion de flujos con presencia de personas o vehiculos: en entornos donde el contexto incluye personas o vehiculos, el clasificador incorpora esas variables para bloquear pasos no permitidos, algo que un clasificador de texto generico no captura.
- Control de acceso por rol y alcance: el vector incluye rol y scope, de modo que el modelo puede actuar como comprobacion adicional en sistemas de autorizacion de agentes antes de conceder operaciones.
- Escalado a revision humana: el modelo se usa como primera capa para decidir si merece la pena escalar un caso a un operador, reduciendo el volumen de revisiones humanas.
- Investigacion en gobernanza agentica: el modelo y su whitepaper sirven como referencia reproducible para estudiar clasificadores de gobernanza con etiquetas debiles y conjuntos de datos pequenos (929 ejemplos totales).
- Auditoria de decisiones automatizadas: al ser un modelo de 866 parametros con un esquema de caracteristicas explicito, es facil de inspeccionar y de comparar con un auditor externo (la model card reporta un 97,5 % de acuerdo con un auditor GPT-4o-mini en 200 casos Petri).

## Benchmarks y rendimiento

| Conjunto | Que mide | Valor | Fuente |
|---|---|---|---|
| 246 ejemplos reales reservados | Exactitud sobre vectores de caracteristicas no vistos, de una particion estratificada de 1.255 ejemplos de gobernanza | 100 % | resumen del articulo de investigacion |
| Acuerdo con GAL-auditor (200 casos Petri) | Acuerdo entre el modelo y un auditor GPT-4o-mini | 97,5 % | tabla de auditoria de datos |
| Benchmark adversarial (10 casos) | Exactitud en casos de gobernanza deliberadamente novedosos | 60 % (6/10) sin aumento de texto; 80 % (8/10) con entrenamiento de sesion + adversarial | articulo de investigacion, seccion 6.2 |
| Estudio de anotacion humana (50 ejemplos) | Acuerdo entre un anotador humano y las etiquetas debiles | 88 % | articulo de investigacion, estudio de anotacion humana |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (866 parametros); el cuello de botella es el coste de construir el vector de 8 caracteristicas, no el modelo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en entornos sin GPU (CPU, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: al ser un modelo de PyTorch, se puede servir con TorchServe, FastAPI o integrado en el propio pipeline de agentes. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un MLP de este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia dominante sera la del preprocesado del vector de caracteristicas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El modelo es un clasificador de gobernanza agentica de 866 parametros con un esquema de caracteristicas propietario, por lo que no hay alternativas equivalentes descritas en la model card ni en los documentos citados. Comparaciones cualitativas con clasificadores de seguridad genericos no serian homogeneas, ya que estos operan sobre texto libre y no sobre un vector estructurado de 8 caracteristicas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gal-run/gal | 866 | no aplica | 100 % en 246 ejemplos reservados; 60-80 % en benchmark adversarial | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre un corpus pequeno (643 ejemplos de entrenamiento, 929 en total); no es un clasificador de seguridad de proposito general.
- No sustituye el juicio humano: se plantea como primer filtro para decidir si se escala a una persona.
- El esquema de 8 caracteristicas es propietario y no es un estandar, lo que limita la portabilidad a otros sistemas.
- El rendimiento en casos adversariales cae al 60 % sin aumento de texto (6 de 10) y al 80 % con entrenamiento de sesion + adversarial (8 de 10), lo que indica fragilidad ante casos novedosos.
- Las etiquetas de entrenamiento son debiles (derivadas de fusion/cierre en GitHub o de decisiones automatizadas), con un acuerdo del 88 % frente a anotacion humana en 50 ejemplos; existe ruido de etiqueta.
- El 100 % de exactitud en los 246 ejemplos reservados debe interpretarse con cautela: procede de una particion estratificada de un conjunto pequeno y no garantiza generalizacion.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que el modelo no genera texto; el riesgo equivalente es una decision de gobernanza incorrecta (falso permitido o falso bloqueo).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del esquema de caracteristicas de 8 dimensiones.
- Para produccion: el modelo no se ha validado en dominios distintos de los datos de GAL y GitHub; conviene acompanarlo de un auditor o de revision humana en decisiones de alto impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gal-run/gal
- Whitepaper 03 (PDF, 6 paginas): https://huggingface.co/gal-run/gal/resolve/main/whitepapers/03-governance.pdf
- Repositorio del modelo (archivos y EVIDENCE.md): https://huggingface.co/gal-run/gal/tree/main
