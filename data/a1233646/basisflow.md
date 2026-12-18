# a1233646/BasisFlow

## Resumen

BasisFlow es un metodo de destilacion para acelerar modelos de generacion de imagenes basados en flow matching, publicado por Liu, Fu, Duan y colaboradores (arXiv:2612.12152). Los pesos distribuidos en este repositorio son adaptadores LoRA de rango 256 y una cabeza de trayectoria que se aplican sobre el modelo base SANA-1.6B (`Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers`), no un modelo completo autonomo.

La idea central es que, a lo largo de la trayectoria de muestreo de un profesor, la velocidad se puede expresar como su valor inicial mas unas pocas funciones temporales globales compartidas por todas las muestras. BasisFlow destila los coeficientes por muestra de esa expansion desde SANA-1.6B: en cada evaluacion el estudiante predice la velocidad inicial y cuatro campos de coeficientes, y una base temporal congelada integra la velocidad en forma cerrada hasta el siguiente estado. El resultado son imagenes de 1024 x 1024 en cuatro evaluaciones de red (o una sola), sin classifier-free guidance.

Su relevancia practica es la reduccion del coste de inferencia: pasa de decenas de pasos de un sampler estandar a 4 NFE o 1 NFE manteniendo el modelo base congelado, lo que permite reutilizar SANA-1.6B y desplegar variantes rapidas con un incremento de peso de unos 547 MB por estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre SANA-1.6B con adaptadores LoRA (rango 256) y cabeza de trayectoria; destilacion con base temporal global congelada |
| Parametros totales | No disponible de forma explicita; el modelo base es SANA-1.6B (1600M) y cada estudiante anade adaptadores LoRA de rango 256 (547 MB por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el prompt se procesa con el codificador de texto Gemma-2 del modelo base) |
| Licencia | MIT para los pesos; el modelo base SANA-1.6B es Apache-2.0 y su codificador de texto Gemma-2 se distribuye bajo Gemma Terms of Use |
| Formato de pesos | safetensors (`basisflow_sana_4step.safetensors`, `basisflow_sana_1step.safetensors`) y `pca_basis.npz` para la base temporal |

## Arquitectura y entrenamiento

BasisFlow no entrena una red generativa desde cero: congela SANA-1.6B y aprende, mediante LoRA de rango 256 mas una cabeza de trayectoria, a predecir la velocidad inicial y cuatro campos de coeficientes que expanden la velocidad del profesor en una base temporal global. Esa base (`pca_basis.npz`) consta de cuatro funciones temporales ajustadas sobre 5.000 trayectorias del profesor y se mantiene congelada durante la destilacion; cada fichero de pesos registra el hash de la base con la que fue entrenado y el sampler lo comprueba.

El entrenamiento reportado es de 12.000 actualizaciones del estudiante y 18.000 del discriminador, con pesos EMA de los adaptadores y de la cabeza de trayectoria. El proceso produce dos variantes: un estudiante de 4 NFE y otro de 1 NFE, ambas capaces de generar imagenes de 1024 x 1024 sin classifier-free guidance. La integracion de la velocidad se realiza en forma cerrada con la base temporal, lo que evita los pasos intermedios de un sampler iterativo convencional.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024.
- Muestreo en pocos pasos: 4 NFE o 1 NFE segun el fichero de pesos cargado.
- Generacion sin classifier-free guidance, lo que reduce el numero de evaluaciones de red por paso.
- Compatibilidad con el ecosistema SANA y con el codigo de evaluacion del proyecto (`evaluation.py` con tareas `sana_4step` y `sana_1step`).
- Condicionamiento por prompt de texto a traves del codificador Gemma-2 del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion rapida de imagenes en produccion: con 4 NFE (o 1 NFE) y sin classifier-free guidance, el coste por imagen baja de forma sustancial frente a un sampler estandar de SANA, lo que permite servir peticiones interactivas con menor latencia.
- Prototipado de interfaces creativas: integracion en herramientas de diseno donde el usuario necesita previsualizaciones casi instantaneas de 1024 x 1024 antes de lanzar una generacion de mayor calidad.
- Generacion por lotes a gran escala: al reducir el numero de evaluaciones de red, el throughput por GPU aumenta y baja el coste energetico por imagen en pipelines de datos sinteticos.
- Investigacion en destilacion de modelos de difusion: el repositorio sirve como referencia reproducible para estudiar destilacion con base temporal global, comparando 4 NFE frente a 1 NFE con el mismo recetario.
- Evaluacion comparativa de samplers: los dos ficheros de pesos permiten medir el compromiso calidad-latencia entre 4 NFE y 1 NFE sobre el mismo modelo base.
- Despliegue con recursos limitados: al reutilizar SANA-1.6B congelado y anadir solo 547 MB de adaptadores, se puede mantener una unica copia del modelo base y cargar la variante rapida que convenga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el regimen de entrenamiento (12.000 actualizaciones del estudiante, 18.000 del discriminador) y el numero de evaluaciones de red (4 NFE y 1 NFE), sin metricas cuantitativas como FID, CLIP score o comparativas numericas frente a SANA-1.6B sin destilar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base SANA-1.6B en BF16 ronda los 3,2 GB de pesos, a lo que se suman 547 MB de adaptadores y el codificador de texto Gemma-2; el repo completo ocupa 1,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, es esperable que funcione en GPU de consumo con suficiente VRAM, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el proyecto proporciona su propio script `evaluation.py` con tareas `sana_4step` y `sana_1step`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a difusion).
- Latencia y throughput: no disponibles. La unica cifra concreta es el numero de evaluaciones de red por imagen (4 o 1).

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BasisFlow (4 NFE / 1 NFE) | SANA-1.6B + LoRA rango 256 (547 MB) | 4 o 1 NFE, sin CFG | No aplica | MIT (pesos); base Apache-2.0 y Gemma Terms | Hugging Face: a1233646/BasisFlow |
| SANA-1.6B (`Sana_1600M_1024px_BF16_diffusers`) | 1600M | Sampler estandar de SANA (mas pasos) | No aplica | Apache-2.0 (text encoder Gemma-2 bajo Gemma Terms) | Hugging Face: Efficient-Large-Model |
| Otras variantes destiladas de SANA | No disponible | No disponible | No aplica | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros modelos destilados de la misma familia.

## Limitaciones y advertencias

- Los pesos no son un modelo autonomo: requieren descargar SANA-1.6B (`Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers`) y el fichero `pca_basis.npz`; el sampler verifica el hash de la base y fallara si no coincide.
- Licencia compuesta: aunque los pesos de BasisFlow son MIT, el uso requiere cumplir la licencia Apache-2.0 de SANA-1.6B y los Gemma Terms of Use del codificador de texto Gemma-2.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede cuantificar la perdida de calidad frente al profesor SANA-1.6B en 4 NFE o 1 NFE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), lo que indica que es un lanzamiento muy reciente sin validacion externa.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; al ser un modelo texto-a-imagen, los riesgos tipicos son sesgos en los datos de entrenamiento del modelo base y en el codificador de texto, no verificables con la informacion disponible.
- No se especifican requisitos de hardware ni opciones de cuantizacion, lo que dificulta planificar el despliegue en produccion.
- El codigo de evaluacion es externo al repositorio de Hugging Face (GitHub `iClaude1998/Basis-Flow`) y requiere configurar un directorio de assets (`BASISFLOW_ASSET_ROOT`).

## Enlaces

- Hugging Face: https://huggingface.co/a1233646/BasisFlow
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers
- Paper: https://arxiv.org/abs/2612.12152
- Codigo: https://github.com/iClaude1998/Basis-Flow
- Demo (Space): https://huggingface.co/spaces/a1233646/BasisFlow
