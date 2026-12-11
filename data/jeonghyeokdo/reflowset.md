# JeonghyeokDo/ReFlowSET

## Resumen

ReFlowSET es un modelo de traduccion imagen-a-imagen de radar de apertura sintetica (SAR) a imagen optica (EO) desarrollado por el laboratorio KAIST-VICLab y publicado en IEEE Geoscience and Remote Sensing Letters (GRSL) en 2026. El modelo transforma una imagen SAR de un solo canal en una imagen EO realista, resolviendo el problema de la escasez de imagenes opticas en escenarios de observacion de la Tierra con cobertura nubosa o nocturna.

Tecnicamente es un transformer de difusion (DiT) con matching de flujo condicional, entrenado desde cero dentro del espacio latente de un autoencoder congelado de alta fidelidad. El modelo parte de `black-forest-labs/FLUX.2-klein-base-4B` como base declarada, con 509 millones de parametros desplegables mas 84 millones del autoencoder congelado. Se distribuye en cuatro variantes (Token y Channel, cada una con dos datasets) empaquetadas como pipelines completos de `diffusers`.

La relevancia actual reside en que unifica bajo un mismo protocolo de evaluacion quince metodos previos, publica sus pesos y ofrece una alternativa entrenada desde cero frente a adaptaciones de modelos generativos de proposito general. El repositorio ocupa 42,4 GB e incluye tanto los checkpoints propios como los pesos de los metodos de comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) con matching de flujo condicional; 8 bloques de doble flujo y 16 de flujo unico |
| Parametros totales | 509.324.417 (Token) / 511.422.593 (Channel) + 84.046.115 del autoencoder congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; resoluciones de 256x256 y 512x512) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible (modelo de imagen, no linguistico) |
| Licencia | `other` / `mixed-see-model-card` (licencia mixta, consultar model card) |
| Formato de pesos | safetensors, empaquetado como pipeline `diffusers` (`transformer/`, `vae/`, `scheduler/`, `model_index.json`) |

## Arquitectura y entrenamiento

El modelo es un DiT con tamano oculto 1024 y profundidad 24: ocho bloques de doble flujo que otorgan proyecciones propias a los flujos EO y SAR con atencion conjunta, seguidos de dieciseis bloques de flujo unico. Emplea 16 cabezas de dimension 64 y RoPE bidimensional sobre ejes (32, 32). La variante Token concatena ambos flujos en el eje de tokens antes de los bloques de flujo unico; la variante Channel los concatena en el eje de canales y reproyecta a anchura 1024, manteniendo un token por posicion. No existe un codificador SAR separado: la imagen SAR pasa por el mismo autoencoder congelado que define el espacio latente EO.

El entrenamiento define un puente lineal `z_t = (1−t)·ε + t·z_e` y regresiona la velocidad `u* = z_e − ε` condicionada al latente SAR; el muestreo parte de `N(0, I)` e integra `t: 0 → 1` con paso de Euler explicito. El guidance libre de clasificador se entreno anulando la condicion SAR en el 10 % de las filas. Los datos de entrenamiento son QXS-SAROPT (256x256, 40.000 pasos con batch global 64, 2,56 millones de muestras) y SAR2Opt (512x512, 20.000 pasos con batch global 32, 640.000 muestras; el conjunto de entrenamiento tiene 1.450 imagenes). Los pesos publicados son los parametros EMA; el proyector REPA de entrenamiento no se incluye. La variante Channel incorpora ademas una variante de la perdida de alineamiento REPA.

## Capacidades

- Traduccion SAR a EO imagen-a-imagen condicionada, con dos variantes de fusion (Token y Channel) y dos resoluciones (256x256 y 512x512).
- Generacion de imagenes opticas realistas en el espacio latente de un autoencoder congelado de alta fidelidad.
- Muestreo por matching de flujo con integracion de Euler explicita y guidance libre de clasificador.
- Preprocesado integrado del SAR: lectura sin conversion de color, colapso a un canal, recorte central sin reescalado, normalizacion `x / 127.5 − 1` y replicacion a tres canales.
- Inferencia acelerada: NFE 4 frente a NFE 50, con 11x de aceleracion a 256² y 13x a 512².
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales de texto.

## Casos de uso

- Monitorizacion de cultivos y cobertura del suelo: el modelo convierte imagenes SAR de satelites como Sentinel-1 en vistas opticas sinteticas para inspeccion visual cuando la nubosidad impide la observacion optica directa.
- Respuesta ante catastrofes: con SAR disponible de noche o con nubes, se generan vistas EO que facilitan la interpretacion por parte de analistas no especializados en radar.
- Aumento de datos para entrenamiento: las imagenes EO sinteticas amplian conjuntos de datos escasos de pares SAR-EO para tareas de segmentacion y deteccion.
- Validacion de pipelines de teledeteccion: sirve como referencia reproducible con pesos publicados y quince metodos de comparacion incluidos en el repositorio.
- Investigacion en generacion condicionada: la arquitectura DiT con matching de flujo y las dos estrategias de fusion (Token y Channel) permiten estudiar el efecto de la fusion de flujos en tareas de traduccion entre dominios.
- Analisis geoespacial a escala regional: con NFE 4 y 163 ms por imagen a 256² en una B200, es viable procesar mosaicos extensos en lotes.
- Docencia y reproduccion de resultados: los cuatro checkpoints y los pesos de las lineas base permiten replicar la tabla comparativa del paper en un unico entorno.

## Benchmarks y rendimiento

Resultados sobre los mismos items de test que quince metodos previos reentrenados bajo un protocolo unico y un solo evaluador.

| Version | Dataset | n | FID↓ | DISTS↓ | LPIPS↓ | SSIM↑ | PSNR↑ |
|---|---|---|---|---|---|---|---|
| ReFlowSET (Token) | QXS-SAROPT @256 | 3.999 | 19,1 | 0,2310 | 0,5344 | 0,3554 | 16,09 |
| ReFlowSET (Channel) | QXS-SAROPT @256 | 3.999 | 19,9 | 0,2317 | 0,5339 | 0,3585 | 16,10 |
| ReFlowSET (Token) | SAR2Opt @512 | 627 | 66,3 | 0,1847 | 0,5217 | 0,2871 | 16,06 |
| ReFlowSET (Channel) | SAR2Opt @512 | 627 | 66,7 | 0,1862 | 0,5219 | 0,2896 | 16,08 |

Los autores advierten de que estas cifras no son comparables con las impresas en los papers originales, ya que difieren las particiones, resoluciones y convenciones del evaluador. En particular, LPIPS tiene dos convenciones en esta literatura que difieren en aproximadamente 0,05: aqui se alimenta `x*2−1` a la red LPIPS, mientras que varios evaluadores publicados usan `[0,1]` con `normalize=False` y obtienen cifras sistematicamente menores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 509 millones de parametros del transformer mas 84 millones del autoencoder en float32, el peso ronda los 2,4 GB, por lo que la VRAM necesaria depende del tamano de lote y la resolucion.
- GPU de referencia en las mediciones: NVIDIA B200, con lote 1.
- Latencia medida: NFE 50 con guidance 1,5 es la configuracion del resultado principal; 1.824 ms a 256² y 4.807 ms a 512². Con NFE 4, 163 ms a 256² y 371 ms a 512² (11x y 13x mas rapido respectivamente).
- GPU de consumo: no se han publicado mediciones en GPU de consumo; el modelo deberia caber en tarjetas con suficiente VRAM para el pipeline completo en float32, pero no hay datos verificados.
- Despliegue: `diffusers` con `DiffusionPipeline` y `custom_pipeline`, ya que las clases del pipeline, transformer, autoencoder y scheduler se distribuyen con el checkpoint y no forman parte de `diffusers`. Las clases tambien estan en GitHub bajo `src/reflowset/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Carga: cada variante vive en un subdirectorio del mismo repositorio; se descarga con `snapshot_download` y `allow_patterns` y se carga como pipeline local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReFlowSET (Token/Channel) | 509 M + 84 M | 256² y 512² | SAR a EO | Mixta (`other`) | Pesos publicados en Hugging Face |
| Quince metodos previos de comparacion | No disponible | No disponible | SAR a EO | Variable por metodo | Pesos en `baselines/` del repositorio |
| `black-forest-labs/FLUX.2-klein-base-4B` (modelo base declarado) | No disponible | No disponible | Generacion de imagen | No disponible | Hugging Face |

La comparativa cuantitativa completa, con los pesos y la licencia de cada metodo de comparacion, esta en `MODEL_ZOO.md` del repositorio de GitHub. No se dispone de datos de benchmarks de los metodos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks no son comparables con las de los papers originales por diferencias de particiones, resoluciones y convenciones del evaluador; en particular, la convencion de LPIPS puede variar en torno a 0,05.
- Las metricas de pixeles son bajas en terminos absolutos (SSIM en torno a 0,29-0,36 y PSNR en torno a 16 dB), lo que refleja la dificultad intrinseca de la traduccion SAR-EO y limita el realismo fotometrico.
- Las configuraciones de muestreo forman parte del resultado reportado, no son parametros libres: mezclar NFE 4 y NFE 50 en una misma comparacion invalida la evaluacion, ya que NFE 4 intercambia metricas de distribucion por metricas de pixel.
- El SAR2Opt se entreno solo con 1.450 imagenes y se detuvo a 20.000 pasos para igualar el presupuesto de muestras, lo que puede limitar la generalizacion a otras zonas geograficas o sensores.
- La entrada SAR debe ser un PNG de 8 bits de un canal sin conversion de color; el pipeline aplica recorte central y nunca reescalado, por lo que imagenes de otras resoluciones requieren preprocesado externo.
- Licencia mixta (`other`, `mixed-see-model-card`): es imprescindible revisar la model card y las licencias de los pesos base antes de cualquier uso comercial.
- No se han publicado datos sobre sesgos geograficos o de sensor, riesgo de alucinacion visual (artefactos plausibles pero inexistentes) ni evaluacion fuera de los dos datasets de entrenamiento.
- El proyector REPA de entrenamiento no se incluye en los pesos publicados; solo se distribuyen los parametros EMA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JeonghyeokDo/ReFlowSET
- Paper en IEEE GRSL: https://ieeexplore.ieee.org/document/11780259
- Preprint en arXiv: https://arxiv.org/abs/2609.00968
- Codigo: https://github.com/KAIST-VICLab/ReFlowSET
- Pagina del proyecto: https://kaist-viclab.github.io/ReFlowSET_site/
- Pesos de metodos de comparacion: https://huggingface.co/JeonghyeokDo/ReFlowSET/tree/main/baselines
- Tabla comparativa completa: https://github.com/KAIST-VICLab/ReFlowSET/blob/main/MODEL_ZOO.md
- Modelo base declarado: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Referencias adicionales citadas en los tags: arXiv:2103.08259, arXiv:2609.37496
