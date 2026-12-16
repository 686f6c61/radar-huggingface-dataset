# mateuswiteck/tsfmxai-canonicalization-encoder-decoder

## Resumen

`tsfmxai-canonicalization-encoder-decoder` es un modelo encoder-decoder basado en transformer desarrollado por Mateus Witeck dentro del proyecto de codigo abierto `tsfmxai`. Su tarea es la canonicalizacion de expresiones simbolicas: dado un conjunto de series temporales (seis series fuente por ejemplo), el modelo predice una ecuacion canonica que las representa dentro de un arbol de recurrencia. El entrenamiento se realizo sobre 30.000.000 de filas, de las cuales el 50 % corresponden a ecuaciones ejecutadas por el generador de forecasting y el 50 % a arboles muestreados.

El modelo se publica en dos variantes, `transformer_skeleton` (solo esqueleto de la ecuacion, sin prediccion de coeficientes) y `transformer_joint` (esqueleto y coeficientes de forma conjunta). Es relevante para investigadores en regresion simbolica, descubrimiento de ecuaciones y forecasting interpretable que necesiten un componente de canonicalizacion reproducible, con trazabilidad de codigo y configuracion documentada por hash.

El repositorio tiene un tamano de 0,0 GB y no declara pipeline, idiomas ni numero de parametros en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (variantes `transformer_skeleton` y `transformer_joint`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea simbolica, no linguistica) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`encoder.safetensors` y `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder implementada en PyTorch (torch 2.6.0+cu124, Python 3.11.18, entrenado en cuda:0). La variante `transformer_skeleton` contiene unicamente el encoder en `encoder.safetensors` y el modelo completo en `model.safetensors`; la variante `transformer_joint` anade la prediccion de coeficientes. El objetivo es generar una representacion canonica de una ecuacion de recurrencia a partir de seis series temporales de entrada.

El entrenamiento se realizo sobre 30.000.000 de filas, con una composicion del 50 % de ecuaciones ejecutadas por el generador de forecasting y el 50 % de arboles muestreados. La procedencia es verificable: commit `45d97ba98a` del repositorio `MateusWiteck/tsfmxai` (rama `canonicalization-30m`), con 67 archivos fuente verificados frente a los hashes registrados durante la ejecucion, y codigo de carga (`CanonicalEncoder`) del commit `6a48e779a6`. La configuracion tiene SHA-256 `c8091f74b69cd8bfd94eb72b1c7a6746b82032dd2c9cdea5566c5a19cc51cf42`. No se documentan detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Canonicalizacion de ecuaciones simbolicas a partir de series temporales de entrada.
- Prediccion de esqueleto de arbol de recurrencia (`transformer_skeleton`).
- Prediccion conjunta de esqueleto y coeficientes (`transformer_joint`).
- Integracion mediante la clase `CanonicalEncoder` del paquete `tsfmxai.symbolic_regression.canonical_models`.
- Carga reproducible por `revision=commit_sha`.
- No se documentan capacidades de generacion de texto, codigo, matematicas generales, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Descubrimiento de ecuaciones en forecasting: usar `transformer_joint` para obtener una ecuacion canonica con coeficientes a partir de seis series temporales, facilitando modelos interpretables en lugar de cajas negras.
- Regresion simbolica en investigacion: emplear `transformer_skeleton` para obtener solo la estructura del arbol y resolver los coeficientes con un optimizador numerico posterior.
- Analisis de series temporales cientificas: canonicalizar relaciones entre variables medidas (por ejemplo, sensores) para identificar recurrencias subyacentes.
- Generacion de features interpretables: extraer la ecuacion canonica como feature derivada para modelos de forecasting aguas abajo.
- Reproducibilidad de experimentos: cargar el modelo por `commit_sha` para replicar exactamente los resultados de un pipeline de investigacion.
- Evaluacion de metodos de canonicalizacion: usar el modelo como baseline frente a otros enfoques de descubrimiento de ecuaciones.
- Integracion en pipelines de analisis de datos: invocar `CanonicalEncoder.from_pretrained` dentro de un flujo Python/PyTorch para procesar lotes de series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0,0 GB y no se declaran parametros).
- GPU recomendadas: no disponible; el entrenamiento se realizo en `cuda:0`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch y la clase `CanonicalEncoder` del paquete `tsfmxai`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de este modelo, ni de alternativas comparables documentadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsfmxai-canonicalization-encoder-decoder | no disponible | no disponible | no disponible | cc-by-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero el modelo se entrena con datos generados sinteticamente (ecuaciones ejecutadas y arboles muestreados), lo que puede limitar su generalizacion a series reales fuera de esa distribucion.
- Riesgo de alucinacion estructural: al predecir arboles de recurrencia, puede producir ecuaciones sintacticamente validas pero sin significado fisico o estadistico.
- Dominio restringido: la tarea es la canonicalizacion de ecuaciones sobre seis series fuente; no es un modelo de proposito general.
- No se declaran idiomas soportados; no debe asumirse capacidad linguistica.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; verificar los terminos exactos antes de produccion.
- Caveat de trazabilidad: el modelo depende de una version concreta del paquete `tsfmxai` y de commits especificos; cambios en la libreria pueden romper la carga.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica un estado experimental y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mateuswiteck/tsfmxai-canonicalization-encoder-decoder
- Repositorio GitHub: https://github.com/MateusWiteck/tsfmxai (rama `canonicalization-30m`)
- Commit de entrenamiento: https://github.com/MateusWiteck/tsfmxai/commit/45d97ba98a4e3f483a95c38e6179a268982925f3
- Commit de codigo de carga: https://github.com/MateusWiteck/tsfmxai/commit/6a48e779a62852a8e743c15acc0f4447d463a440
