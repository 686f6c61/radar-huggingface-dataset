# kammakamma/KammaSpectra

## Resumen

KammaSpectra (identificador interno `KAMMA-MAT-02`) es una red neuronal convolucional unidimensional disenada para clasificar asteroides a partir de su espectro de reflectancia en el rango visible e infrarrojo cercano proporcionado por Gaia DR3. Lo desarrolla el usuario kammakamma y se distribuye en Hugging Face bajo licencia CC BY 4.0 para los pesos y los textos, con codigo MIT.

El modelo trabaja sobre 16 longitudes de onda (374 a 1034 nm) y predice una de 9 clases taxonomicas: A, B, C, D, K, L, S, V y X. Resuelve el problema de asignar taxonomia composicional a asteroides observados por Gaia sin necesidad de espectros adicionales, algo relevante porque Gaia DR3 publica cientos de miles de espectros de asteroides y la clasificacion manual no escala.

Es un modelo pequeno de proposito especifico (clasificacion tabular/espectral) que cabe en CPU, sin ficheros pickle y con carga via safetensors. Su relevancia es practica: permite procesar catalogos completos de espectros de asteroides con recursos minimos, aunque con limitaciones claras en clases raras y en la separacion de tipos ricos en metal por la ausencia de la banda de 2 µm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 1D (CNN 1D) sobre espectro de 16 longitudes de onda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 16 bandas espectrales, 374 a 1034 nm) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la tarea es numerica, no linguistica) |
| Licencia | CC BY 4.0 (pesos y textos); codigo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional unidimensional que recibe tres tensores de forma `(n, 16)`: reflectancia (`reflectance_spectrum`), su error (`reflectance_spectrum_err`) y una bandera (`reflectance_spectrum_flag`), correspondientes a la tabla `sso_reflectance_spectrum` de Gaia DR3 ordenados por longitud de onda. La salida es una clasificacion en 9 clases taxonomicas (A, B, C, D, K, L, S, V, X).

El entrenamiento se realizo sobre espectros de reflectancia de Gaia DR3. El modelo se preentreno con clases de SsODNet y se refino con las clases asignadas por Mahlke, Carry & Mattei (2022). La validacion cruzada de 5 pliegues sobre 2.875 asteroides de Mahlke alcanza un 72,3 % de acierto global y un 49,5 % de acierto medio entre clases. Al anadir ruido y bandas faltantes, el acierto se situa entre el 65 % y el 71 %. El modelo publicado se entreno despues con todos los objetos de Mahlke, por lo que reevaluarlo sobre ese mismo conjunto produce cifras optimistas.

La model card indica que el modelo se desarrollo con ayuda de IA (Claude).

## Capacidades

- Clasificacion taxonomica de asteroides en 9 clases (A, B, C, D, K, L, S, V, X) a partir de espectros de reflectancia.
- Entrada numerica de 16 bandas espectrales con reflectancia, error y bandera de calidad.
- Robustez parcial frente a ruido y bandas faltantes (65-71 % de acierto en esas condiciones).
- Inferencia en CPU sin dependencias pesadas de framework de serving; requiere numpy, torch, safetensors y huggingface_hub.
- Carga de pesos sin pickle.
- No soporta tool calling, agentes, vision, audio, thinking mode ni generacion de texto: es un clasificador tabular/espectral.

## Casos de uso

- Clasificacion masiva de catalogos de Gaia DR3: procesar los espectros de asteroides de `sso_reflectance_spectrum` en lote para generar una primera taxonomia a escala de catalogo, con coste minimo al ejecutarse en CPU.
- Triaje previo a analisis manual: usar las predicciones del modelo como filtro para identificar que asteroides requieren espectroscopia adicional o revision experta.
- Estudio de poblaciones taxonomicas: agregar las clases predichas por region del cinturon de asteroides o por parametros orbitales para analizar distribuciones composicionales.
- Control de calidad de datasets: detectar espectros con ruido o bandas ausentes comparando la confianza de la prediccion antes y despues de las condiciones de ruido evaluadas.
- Integracion en pipelines astrofisicos en Python: el modelo se carga con `snapshot_download` y `kamma_models.load("KAMMA-MAT-02")`, por lo que encaja directamente en notebooks y scripts de analisis.
- Validacion cruzada con SsODNet: comparar las clases de SsODNet con las predicciones de Gaia (el propio autor reporta un 59,5 % de coincidencia sobre asteroides de SsODNet) para identificar discrepancias taxonomicas.
- Referencia metodologica en publicaciones: al ser un modelo reproducible de parametros pequenos y sin pickle, sirve como linea base en estudis de clasificacion taxonomica de asteroides.

## Benchmarks y rendimiento

Los datos disponibles provienen de la propia model card (no se han publicado resultados de benchmarks en la informacion disponible mas alla de estos):

| Evaluacion | Acierto global | Acierto medio por clase |
|---|---|---|
| Validacion cruzada 5 pliegues sobre 2.875 asteroides de Mahlke et al. (2022) | 72,3 % | 49,5 % |
| Mismo conjunto con ruido anadido y bandas faltantes | 65-71 % | no disponible |
| Asteroides con clases de SsODNet (conjunto externo) | 59,5 % | no disponible |

Advertencia del autor: el modelo publicado se entreno con todos los objetos de Mahlke despues de la validacion cruzada, por lo que evaluarlo sobre ese mismo conjunto da una cifra artificialmente alta.

## Requisitos de hardware

- Inferencia en CPU: la model card indica explicitamente que funciona en CPU sin GPU.
- VRAM estimada: no disponible (el tamano de las horas no se publica; la red procesa tensores de forma `(n, 16)` con 9 clases, por lo que la huella de memoria es muy reducida).
- GPU recomendadas: no aplica para el caso de uso previsto; puede ejecutarse en cualquier GPU consumer o computacional sin requisitos especiales.
- Cabe en GPU consumer: si, con amplio margen, dada la naturaleza del modelo.
- Opciones de despliegue: directamente con PyTorch y numpy via `snapshot_download` y la utilidad `kamma_models.load`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de clasificacion taxonomica de asteroides con espectros Gaia. En la categoria de clasificadores espectrales astronomicos de pequeno tamano, la referencia mas cercana citada por el propio autor es el esquema taxonomic del sistema de clases de Mahlke et al. (2022), usado como etiqueta, no como modelo.

| Modelo | Tarea | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaSpectra (KAMMA-MAT-02) | Clasificacion taxonomica de asteroides | Espectro Gaia DR3 (16 bandas) | 9 | CC BY 4.0 / MIT | Hugging Face y GitHub |
| Mahlke et al. (2022) sistema de clases | Esquema taxonomico | Multiples observables | 9+ | no disponible | Publicacion cientifica |
| SsODNet | Servicio de clases taxonomicas | Catalogo | multiples | no disponible | Webservice IMCCE |
| Otros clasificadores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana espectral termina en 1034 nm. La banda de 2 µm no esta cubierta, por lo que no se pueden segregar tipos ricos en metal ni distinguir entre tipos X.
- Las clases raras se predicen mal de forma sistematica: el acierto medio por clase (49,5 %) es mucho menor que el global (72,3 %), indicando bajo recall en clases minoritarias.
- La cifra de validacion cruzada corresponde a un reparto que no incluye todos los objetos de Mahlke; el modelo publicado se reentreno con todos ellos, por lo que la reevaluacion sobre ese conjunto es optimista.
- Sobre conjunto externo (clases SsODNet) la coincidencia cae al 59,5 %.
- El modelo es unicamente un clasificador espectral: no genera texto ni razonamiento, y no soporta agentes ni tool calling.
- Licencia CC BY 4.0 para pesos y textos, MIT para el codigo: permite uso comercial con atribucion. El autor solicita una citacion literal concreta en la model card.
- Uso previsto de investigacion y clasificacion de catalogos; requeriria validacion adicional contra taxonomias de referencia antes de usarse como unica fuente en estudios taxonomicos.
- La model card no publica numero de parametros, ni niveles de confianza calibrados, ni un desglose de errores por clase.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kammakamma/KammaSpectra
- Repositorio GitHub de Kamma models: https://github.com/KammaKamma/kamma-models
- SsODNet (IMCCE): https://ssp.imcce.fr/webservices/ssodnet/
- Mahlke, Carry & Mattei (2022): referencia citada en la model card, no se proporciona URL directa.
- ESA Gaia DR3 (Gaia Collaboration, DPAC): referencia citada en la model card, no se proporciona URL directa.
