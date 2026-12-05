# freddyvillota/AQUA-PRITHVI-EO-2.0-300M-TL

## Resumen

AQUA-PRITHVI es una adaptacion de dominio del modelo fundacional de observacion de la Tierra Prithvi-EO-2.0-300M-TL, desarrollado originalmente por IBM y la NASA. La adaptacion la firma Freddy Hernan Villota Gonzalez (Universidad de Guadalajara, CUCEI), bajo supervision academica de Stewart Rene Santos Arce y con financiacion de SECIHTI dentro del programa de Estancias Posdoctorales por Mexico 2025. El objetivo es especializar el codificador original en el analisis de masas de agua continentales a partir de imagenes de reflectancia superficial HLS (Harmonized Landsat and Sentinel-2).

Tecnicamente se trata de un ajuste por parametros selectivos: se descongelan los cuatro ultimos bloques del codificador Transformer, la normalizacion del codificador, la escala del embedding temporal y el decodificador MAE completo, mientras el resto del codificador padre permanece congelado. El entrenamiento es auto-supervisado mediante reconstruccion enmascarada sobre 169.429 observaciones aprobadas de 2.389 parches espaciales distribuidos en ocho regiones globales entre enero de 2018 y diciembre de 2024.

El modelo es relevante para la comunidad de teledeteccion acuatica porque ofrece un punto de partida ya adaptado al dominio del agua interior, con artefactos de procedencia y checksums publicados, y una licencia Apache-2.0 compatible con uso comercial. No es un modelo de lenguaje: no genera texto ni responde instrucciones, sino que produce representaciones y reconstrucciones de tensores multiespectrales de seis canales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT con decodificador MAE (TerraTorch `prithvi_eo_v2_300_tl_mae`), patch size (1, 16, 16) |
| Parametros totales | 330.419.716 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de un unico frame temporal de forma [6, 224, 224] |
| Tipos de cuantizacion | no disponible (artefactos en PyTorch float, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagenes, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`): `AQUA_PRITHVI_DAPT_V2_encoder.pt`, `final_delta.pt`; no son checkpoints `transformers` `AutoModel` |
| Canales de entrada | 6 (blue, green, red, nir_narrow, swir1, swir2) en orden espectral fijo |
| Resolucion espacial nominal | 30 m |
| Tamano del repositorio | 1,5 GB |
| Modelo base | ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL (revision 63adbd39c271da4c42f447e69b1a7c91a338cdc9) |

## Arquitectura y entrenamiento

La arquitectura es la nativa de TerraTorch para Prithvi EO v2 300M en configuracion MAE: un codificador Transformer con patch embedding de (1, 16, 16) sobre una unica imagen temporal de 224x224 y seis canales, mas un decodificador MAE que reconstruye la entrada enmascarada. La adaptacion de dominio congela la mayor parte del codificador padre y entrena los cuatro ultimos bloques del encoder, la capa de normalizacion del encoder, la escala del embedding temporal y el decodificador MAE completo. El total de parametros del modelo adaptado es de 330.419.716.

El corpus de adaptacion procede del dataset aquatico HLS publicado en Zenodo V2.0.0 (DOI 10.5281/zenodo.24382611): 56 paquetes ZIP con 29.079 microshards NPZ que representan fisicamente 169.907 patch-periods, de los cuales el catalogo de control de calidad selecciona 169.429 observaciones aprobadas en 2.389 parches espaciales de ocho regiones globales (enero 2018 - diciembre 2024). El reparto es 118.819 patch-periods de entrenamiento, 25.499 de validacion y 25.111 de test, disjunto por identificador de parche. La normalizacion aplicada es la fija del modelo padre Prithvi V2 (media [1087, 1342, 1433, 2734, 1958, 1363] y desviacion [2248, 2179, 2178, 1850, 1242, 1049] sobre reflectancia fisica multiplicada por 10.000), no estadisticas ajustadas al corpus aquatico. La mascara analitica empleada es `valid_mask & water_mask`. No se introdujo informacion de localizacion como senal supervisada durante la adaptacion.

## Capacidades

- Extraccion de representaciones (embeddings) de imagenes multiespectrales HLS de seis canales en el dominio del agua interior.
- Reconstruccion enmascarada auto-supervisada de parches HLS; el decodificador MAE adaptado forma parte del artefacto `final_delta.pt`.
- Procesamiento de reflectancia superficial fisica con la normalizacion fija del modelo padre.
- Integracion con el ecosistema TerraTorch para tareas posteriores de segmentacion, clasificacion o regresion mediante fine-tuning supervisado.
- Uso de informacion temporal a traves de year y day of year en el embedding temporal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo linguistico.
- No dispone de vision generalista ni de capacidades de audio.

## Casos de uso

- Segmentacion de cuerpos de agua continentales: usar el codificador adaptado como backbone en TerraTorch y anadir una cabeza de segmentacion supervisada con etiquetas de agua/no agua; la adaptacion al dominio aquatico reduce la brecha respecto al Prithvi original.
- Monitorizacion de calidad del agua interior: fine-tuning sobre las representaciones para predecir variables limnologicas (turbidez, clorofila, solidos en suspension) a partir de reflectancia HLS a 30 m.
- Deteccion de cambios estacionales en lagos y embalses: aprovechar el embedding temporal (year, day of year) y las series mensuales del corpus para entrenar clasificadores de cambio entre periodos.
- Preentrenamiento de modelos regionales de menor coste: inicializar codificadores especializados en cuencas concretas partiendo de este checkpoint en lugar del Prithvi generico, reduciendo el volumen de datos etiquetados necesario.
- Investigacion reproducible en teledeteccion acuatica: el repositorio incluye `MODEL_PROVENANCE.json`, `CHECKSUMS.sha256` y `NOTICE.md`, lo que permite auditar y replicar experimentos sobre el corpus Zenodo.
- Generacion de embeddings para busqueda y agrupamiento de escenas: extraer vectores del codificador para clustering de parches acuaticos por tipologia optica o estacionalidad.
- Evaluacion comparativa de estrategias de adaptacion de dominio: servir como referencia de ajuste por parametros selectivos frente a fine-tuning completo del Prithvi-EO-2.0-300M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la reproduccion de las metricas de reconstruccion enmascarada reportadas requiere el MAE adaptado completo (checkpoint padre mas delta de parametros adaptados), pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint del codificador ocupa aproximadamente 1,3 GB en float32 (330 millones de parametros); con activaciones y el decodificador MAE, se recomienda un minimo de 8-12 GB de VRAM para lotes pequenos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y fine-tuning a escala; RTX 4090 o RTX A6000 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para inferencia y fine-tuning ligero con lotes reducidos.
- Opciones de despliegue: TerraTorch como libreria principal; al ser checkpoints PyTorch nativos, puede servirse con TorchServe o scripts propios. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos linguisticos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AQUA-PRITHVI (este) | 330.419.716 | 6 canales HLS, 224x224, 30 m | 1 frame (year + day of year) | Apache-2.0 | Hugging Face, TerraTorch |
| Prithvi-EO-2.0-300M-TL (padre) | ~300M | 6 canales HLS, 224x224, 30 m | multi-temporal | Apache-2.0 | Hugging Face, TerraTorch |
| Prithvi-EO-2.0-600M-TL | ~600M | 6 canales HLS, 224x224, 30 m | multi-temporal | Apache-2.0 | Hugging Face, TerraTorch |
| Modelos de teledeteccion supervisados (p. ej. U-Net sobre HLS) | variable | variable | no | variable | variable |

La comparativa se limita a la familia Prithvi porque la informacion disponible no incluye datos de benchmarks frente a alternativas; no se dispone de cifras de rendimiento comparables para otros modelos de teledeteccion acuatica.

## Limitaciones y advertencias

- El estado solo del codificador (`AQUA_PRITHVI_DAPT_V2_encoder.pt`) no contiene el decodificador MAE adaptado; reproducir las metricas de reconstruccion requiere el MAE completo (checkpoint padre + `final_delta.pt`).
- Los artefactos son checkpoints PyTorch y no checkpoints `transformers` `AutoModel`; requieren utilidades especificas de TerraTorch (`load_aqua_prithvi.py`).
- La particion train/val/test es disjunta por `spatial_patch_id`, pero no se han demostrado buffers de distancia espacial ni independencia por masa de agua completa, lo que puede inflar metricas por autocorrelacion espacial.
- Los compuestos de mediana mensual no deben interpretarse como observaciones satelite-campo emparejadas por fecha; los registros in situ armonizados de Zenodo V2 no son matchups HLS-in situ validados.
- La normalizacion es la fija del modelo padre, no estadisticas ajustadas al corpus aquatico; puede haber desajustes en escenas con distribuciones espectrales atipicas.
- La adaptacion se limita al dominio del agua interior; el rendimiento en agua oceanica, zonas costeras o superficies terrestres no esta caracterizado.
- No se introdujo informacion geografica supervisada, por lo que la generalizacion entre regiones distintas a las ocho del corpus es incierta.
- El repositorio GitHub con la implementacion y evaluacion numerica es privado y solo accesible bajo peticion al autor; la reproducibilidad completa depende de ese acceso.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener la atribucion al modelo padre y el aviso de licencia incluido en `NOTICE.md`.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones no calibradas fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freddyvillota/AQUA-PRITHVI-EO-2.0-300M-TL
- Modelo base Prithvi-EO-2.0-300M-TL: https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL
- Dataset aquatico HLS, Zenodo V2.0.0: https://doi.org/10.5281/zenodo.24382611
- Version historica del dataset, Zenodo V1.0.0: https://doi.org/10.5281/zenodo.24356738
- Repositorio de implementacion (privado, bajo peticion): `FreddyHVG/AQUA-PRITHVI-DAPT-V2`
- TerraTorch (libreria de despliegue): https://github.com/IBM/terratorch
