# anon-iclr27-review/evostate

## Resumen

EvoState es un modelo de aprendizaje automatico orientado a la prediccion espacio-temporal de campos fisicos, desarrollado por el equipo anonimo de revision de ICLR (identificador `anon-iclr27-review`). No es un modelo de lenguaje: se trata de un sistema neuronal que codifica fotogramas o instantaneas de un campo fisico en tres estados latentes jerarquicos (Fine, Middle y Coarse), evoluciona conjuntamente sus historiales y decodifica los campos futuros a partir del estado Fine. Resuelve el problema de la prediccion a largo plazo de sistemas fisicos simulados, un area donde los modelos puramente autorregresivos acumulan error.

El modelo se publica junto a un catalogo de experimentos (R1) y un conjunto de pesos de la particion v1, con arquitecturas especificas para dos familias de datos: flujo cortante periodico (shear flow) y capa radiativa turbulenta 2D (TRL2D). La relevancia actual radica en que aborda la prediccion de dinamicas fisicas con estados latentes multiescala y reglas de escritura de memoria (carry write-back) que permiten extender el horizonte de prediccion sin reentrenar.

El repositorio ocupa 3,6 GB e incluye pesos en formato PyTorch (`.pt`), un manifiesto con hashes SHA256 y configuraciones de evaluacion. La licencia es MIT y el idioma declarado es ingles. No se dispone de informacion sobre el numero de parametros, la longitud de contexto en tokens ni datos de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema neuronal con estados latentes jerarquicos Fine/Middle/Coarse y evolucion de historiales) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera con cuatro fotogramas observados) |
| Tipos de cuantizacion | No disponible (pesos en precision original PyTorch) |
| Idiomas soportados | Ingles (documentacion y metadatos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, state dictionaries de tensores) |

## Arquitectura y entrenamiento

EvoState emplea una arquitectura de estados latentes multiescala. Cada fotograma fisico se codifica en tres representaciones: Fine, Middle y Coarse. Los historiales de estos estados se evolucionan de forma conjunta y la prediccion de campos futuros se lee exclusivamente desde el estado Fine. El modelo incluye un encoder compartido, un readout Fine y ficheros de transicion inicial, ademas de ficheros de normalizacion fisica y latente asociados a cada conjunto de pesos.

El entrenamiento se organiza en etapas: una Stage A (encoder EMA con 112.000 actualizaciones en la variante v1) y una Stage C (readout Fine con 56.000 actualizaciones). Se documentan variantes con reglas de escritura de memoria (carry write-back) a distintos presupuestos de ventanas de entrenamiento (54.208, 108.416, 162.624 y 216.832), variantes de recomputo por paso, variantes solo Fine y una variante con perdida auxiliar (reference-ep7) que incorpora terminos de ranking y relativos a persistencia. Los datos provienen de los conjuntos oficiales The Well shear-flow v1 y v2 y turbulent radiative layer2D. El flujo cortante es periodico en ambos ejes espaciales; TRL2D tiene x periodica e y abierta. EvoState usa cuatro fotogramas observados, frente a los seis en entrenamiento y cuatro en evaluacion de Walrus SF.

## Capacidades

- Prediccion espacio-temporal de campos fisicos simulados a partir de cuatro fotogramas observados.
- Codificacion jerarquica en estados latentes Fine, Middle y Coarse con evolucion conjunta de historiales.
- Prediccion a largo plazo mediante reglas de carry write-back y recomputo por paso.
- Evaluacion en dos familias de datos: flujo cortante periodico y capa radiativa turbulenta 2D.
- Variantes de inferencia con reemplazo en tiempo de inferencia (variante reference-ep7).
- Control de curriculum con horizontes cortos (carry-short-ep1, recompute-short-ep1).
- No dispone de soporte de tool calling, agentes, vision general, audio ni modo de razonamiento textual.

## Casos de uso

- Prediccion de flujo cortante en simulaciones de mecanica de fluidos: el modelo evoluciona estados latentes a partir de cuatro fotogramas y genera campos futuros, util para acelerar estudios parametricos de turbulencia periodica.
- Modelado de capas radiativas turbulentas 2D: adecuado para simulaciones astrofisicas o de transferencia radiativa donde se requiere predecir la evolucion del campo con x periodica e y abierta.
- Evaluacion comparativa de modelos de prediccion fisica: el repositorio incluye un catalogo de experimentos (R1) y paneles de validacion de 336 ventanas que permiten reproducir comparaciones pareadas frente a Walrus.
- Investigacion en aprendizaje de dinamicas latentes: los pesos de las variantes carry, recompute y fineonly permiten estudiar el efecto de distintas reglas de memoria en el horizonte de prediccion.
- Generacion de datos sinteticos para aumento de datasets fisicos: los campos predichos pueden complementar simulaciones costosas en regimenes de interes.
- Reproducibilidad de articulos cientificos: el manifiesto con SHA256 y los digests de descarga permiten verificar la integridad de los pesos en revisiones por pares.
- Desarrollo de surrogates para simulacion numerica: integrable en pipelines de PyTorch para sustituir solvers costosos en exploraciones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones pareadas frente a Walrus (SF e220, TRL main, tcool0.32 y tcool3.16) y una tabla de comparacion en el paper, pero no se incluyen cifras numericas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 3,6 GB, pero incluye multiples variantes y configuraciones, por lo que el peso de un unico checkpoint es menor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser pesos PyTorch de un modelo de investigacion sin cuantizacion publicada, se requiere evaluacion directa.
- Opciones de despliegue: carga mediante `evostate.models.system.load_tensor_state` del codigo companero; los ficheros de transicion v1 cargan tambien con `scripts/evaluate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvoState | No disponible | 4 fotogramas observados | No disponible | MIT | Pesos en HF (repo anonimo) |
| Walrus-SF-140M | 140M (hidden 768, 12 bloques) | 6 fotogramas en entrenamiento, 4 en evaluacion | No disponible | No disponible | Pesos en el mismo repositorio |
| Walrus TRL | No disponible | 4 fotogramas | No disponible | No disponible | Pesos en el mismo repositorio |

La comparacion directa con otros modelos de prediccion fisica fuera de este repositorio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion anonimo sometido a revision (ICLR); los pesos pueden cambiar o retirarse tras el proceso de revision.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- Entrenado exclusivamente sobre dos familias de datos fisicos (shear flow y TRL2D); no generaliza a otros dominios sin reentrenamiento.
- Los pesos de la particion v1 no son intercambiables con los de v2: cada encoder y readout difiere y las constantes de normalizacion son distintas.
- Requiere el entorno de codigo companero y las configuraciones especificas por variante; no hay pipeline de Hugging Face ni API estandar.
- Riesgo de acumulacion de error en predicciones a muy largo plazo, mitigado parcialmente por las reglas de carry y recomputo pero no eliminado.
- No se documentan sesgos, pero al ser un modelo fisico entrenado con simulaciones, hereda las limitaciones y sesgos de los datasets The Well.
- Licencia MIT permite uso comercial, pero la ausencia de benchmarks publicos y de validacion externa desaconseja su uso en produccion sin evaluacion propia.
- Idioma de documentacion en ingles; no hay soporte multilingue declarado.

## Enlaces

- Hugging Face: https://huggingface.co/anon-iclr27-review/evostate
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
