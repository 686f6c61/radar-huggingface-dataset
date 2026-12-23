# LeeXiangNO1/trigeo-ink-3d

## Resumen

TriGeoInk3D v2 (identificador `LeeXiangNO1/trigeo-ink-3d`) es un conjunto de pesos, configuraciones y volúmenes Zarr publicados bajo licencia MIT para la deteccion de tinta en 3D sobre papiros de Herculano, en el marco del Vesuvius Challenge. No es un modelo de lenguaje, sino un modelo de vision volumetrica entrenado sobre tomografias de sincrotron (synchrotron CT) para reconstruir trazos de tinta dentro de rollos carbonizados sin abrir.

El paquete incluye una red de topologia quirurgica (`atlas_topo_net_v1.safetensors`), un lector volumetrico de 21 capas (`atlas_reader_v5_mit_v2.pth`, 29,02 M de parametros) y cinco lectores planos de paridad de mascara de peel. El modelo opera sobre recortes locales de `256³` voxeles (`<= 2,50 mm`) y no depende de mallas externas ni de checkpoints con licencias restrictivas.

Su relevancia actual radica en que ofrece una alternativa 100 % MIT a los pesos privados `sf3`/`v2.8` del Vesuvius Challenge, con resultados comparables o superiores en el benchmark `eval_p0` de 20 recortes retenidos (`0,8402 / 0,8349` ROC/PR en el modo `trigeo` frente a `0,7431 / 0,7280` de la referencia `v2.8` stock).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision volumetrica 3D (lector volumetrico de 21 capas con `AutoFocus(16)` y red de topologia quirurgica) |
| Parametros totales | 29,02 M en el lector principal (`atlas_reader_v5_mit_v2.pth`); resto de componentes no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; opera sobre recortes locales de `256³` voxeles (`<= 2,50 mm`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (topologia) y `.pth` (lectores) |
| Tamano del repositorio | 1,6 GB |
| Modalidad de entrada | Volumenes de tomografia de sincrotron en formato OME-NGFF Zarr |
| Modalidad de salida | Volumenes Zarr `uint8` 3D de tinta (`384³`) |

## Arquitectura y entrenamiento

TriGeoInk3D v2 combina tres componentes: una red de topologia quirurgica (`atlas_topo_net_v1`) que modela valles entre hojas y separa capas de papiro; un lector volumetrico limpio de 21 capas (`VolumetricReader + AutoFocus(16)`) entrenado desde cero bajo licencia MIT; y cinco lectores planos de paridad de mascara de peel (`m6_raw`, `w2_m4pu_ep02`, `w2_arg_ep02`, `w2_rv3_ep08`, `w2_v4pu_ep04`). El modo `trigeo` combina las ramas de peel y dual para producir la prediccion final.

El entrenamiento se restringe a regiones locales `<= 2,50 mm` con recortes de `256³` voxeles, sin mallas externas, sin escaneos secundarios y sin fuga de datos de evaluacion. La model card declara cumplimiento estricto: `max |u8_diff| = 0` bajo mutacion exterior, cero uso de pesos privados `sf3`/`v2.8`, cero checkpoints CC-BY-NC de terceros y cero entrenamiento sobre el tercio superior reservado de GP. El repositorio incluye un registro de auditoria de entrenamiento de 605 filas (`training_regions.csv`) y un manifiesto SHA-256 de pesos.

## Capacidades

- Deteccion de tinta en 3D dentro de volumenes de tomografia de sincrotron sobre papiros de Herculano.
- Segmentacion de topologia entre hojas y valles inter-hoja para separar capas de papiro.
- Reconstruccion de letras griegas en rollos no abiertos (evaluado en `PHerc0211` y `PHerc1447`).
- Generacion de volumenes Zarr OME-NGFF v0.4 `uint8` listos para visualizacion en VC3D.
- Inferencia puramente local sobre recortes de `256³` voxeles sin dependencia de mallas externas.
- Modos de inferencia alternativos: `peel`, `dual` y `trigeo` (flagship).
- Verificacion de localidad bajo mutacion exterior (`u8_diff = 0`).
- No dispone de capacidades linguisticas, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reconstruccion de texto en rollos carbonizados: aplicar el modo `trigeo` sobre volumenes de sincrotron de papiros de Herculano para recuperar trazos de tinta sin desenrollar fisicamente el rollo, aprovechando la ventana local de `256³` voxeles que garantiza cumplimiento del limite `<= 2,50 mm`.
- Auditoria de modelos de ink detection: usar los informes `v2_live_standalone_20crop_report.json` y `pherc0211_blind_showcase_stats.json` como referencia reproducible para comparar nuevos metodos contra una linea base 100 % MIT.
- Visualizacion arqueologica en VC3D: cargar los volumentes `PHerc0211_lower23_20261028201525_v2.zarr.zip` y `PHerc1447_lower23_w058_v2.zarr.zip` directamente en VC3D para inspeccionar letras griegas reconstruidas en la region segura inferior-2/3.
- Investigacion academica en papirologia: emplear el lector volumetrico de 29,02 M de parametros como punto de partida para fine-tuning en nuevos rollos o campanas de escaneo, dado que toda la cadena de pesos es MIT y no arrastra restricciones de licencia.
- Desarrollo de pipelines de segmentacion de hojas: integrar `atlas_topo_net_v1.safetensors` como etapa de separacion de capas antes de aplicar lectores planos de peel en flujos de procesamiento de tomografias.
- Validacion de localidad y reproducibilidad: ejecutar la prueba de mutacion exterior (`max |u8_diff| = 0`) para verificar que un pipeline de inferencia cumple la restriccion de no depender de contexto global del volumen.
- Benchmarking de metodos de ink detection: utilizar el conjunto `eval_p0` de 20 recortes retenidos y las metricas ROC/PR, `bleed35` y `PHerc0800_blank` como banco de pruebas para nuevos modelos.

## Benchmarks y rendimiento

Resultados del benchmark `eval_p0` (20 recortes retenidos, sin cache):

| Metodo | Pesos privados / CC-BY-NC | Legacy 7-Seg (ROC / PR) | Blind Lockbox 12 (ROC / PR) | Exact `d0` (ROC / PR) | `bleed35` ↓ | `PHerc0800_blank` (`max` / `>0.35%`) ↓ |
|---|:---:|---:|---:|---:|---:|---:|
| `v2.8` Stock Reference (`verso_flip=True`) | Si (privado `sf3`, `v7`) | 0,8753 / 0,8977 | 0,7431 / 0,7280 | 0,7412 / 0,7273 | 0,788 | 0,256 / 0,0000% |
| `v2.8` Fixed Upper Bound (`S0_NoVersoFlip`) | Si (privado `sf3`, `v7`) | 0,8753 / 0,8977 | 0,7855 / 0,7814 | 0,7830 / 0,7800 | 0,788 | 0,256 / 0,0000% |
| `yupengtang/vesuvius-3d-ink` (algoritmo exacto) | No (MIT `argus-v3`) | 0,8531 / 0,8824 | 0,7965 / 0,8004 | 0,7954 / 0,7984 | 0,938 | 0,948 / 12,4685% |
| `TriGeoInk3D v1` (5-Lineage MIT Peel) | No (100 % MIT) | 0,8840 / 0,9060 | 0,8049 / 0,7988 | 0,8037 / 0,7987 | 0,769 | 0,259 / 0,0000% |
| `TriGeoInk3D v2 --mode peel` (+ Vol3D-MIT) | No (100 % MIT) | 0,8864 / 0,9087 | 0,8122 / 0,8102 | 0,8113 / 0,8098 | 0,763 | 0,329 / 0,0000% |
| `TriGeoInk3D v2 --mode dual` (2-Branch) | No (100 % MIT) | 0,8833 / 0,9039 | 0,8381 / 0,8354 | 0,8379 / 0,8351 | 0,838 | 0,312 / 0,0000% |
| `TriGeoInk3D v2 --mode trigeo` (Flagship) | No (100 % MIT) | 0,8824 / 0,9029 | 0,8402 / 0,8349 | 0,8398 / 0,8349 | 0,837 | 0,321 / 0,0000% |

Evaluacion ciega en el rollo no visto `PHerc0211` (letras griegas, `0` pixeles de entrenamiento, sin entrada de malla), sobre el oraculo `reader-v4` en el recorte `20261028201525-crop1711-lines123-v9` (`z=[7744, 8128)`, `valid = 91,3%`):

| Modelo | ROC | PR | Pearson r | Spearman ρ |
|---|---:|---:|---:|---:|
| `TriGeoInk3D v1` | 0,9965 | 0,9968 | 0,8939 | 0,8544 |
| `TriGeoInk3D v2` | 0,9973 | 0,9973 | 0,9013 | 0,8670 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El lector principal tiene 29,02 M de parametros; el resto de componentes no especifica su huella.
- GPU recomendadas: no disponible. El modelo se distribuye con pesos PyTorch (`.safetensors` y `.pth`) y opera sobre volumenes de `256³` voxeles, lo que sugiere GPU con memoria suficiente para tensores 3D, pero no se detallan modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: inferencia en PyTorch; el repositorio incluye `configs/trigeo_ink_3d_v2.json` con la configuracion portable de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Lockbox 12 ROC/PR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TriGeoInk3D v2 --mode trigeo` | 29,02 M (lector principal) | Recortes `256³` (`<= 2,50 mm`) | 0,8402 / 0,8349 | MIT | Publico en Hugging Face |
| `TriGeoInk3D v1` | No disponible | Recortes `256³` | 0,8049 / 0,7988 | MIT | Publico en Hugging Face |
| `yupengtang/vesuvius-3d-ink` | No disponible | No disponible | 0,7965 / 0,8004 | MIT (`argus-v3`) | Publico |
| `v2.8` Stock Reference | No disponible | No disponible | 0,7431 / 0,7280 | Privado (`sf3`, `v7`) | No publico |

## Limitaciones y advertencias

- Modelo de vision volumetrica 3D, no un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.
- El ambito de aplicacion esta restringido a papiros de Herculano escaneados con tomografia de sincrotron; no se ha validado en otros dominios.
- La inferencia opera sobre recortes locales de `256³` voxeles (`<= 2,50 mm`); la reconstruccion de trazos mas largos requiere ensamblar predicciones locales.
- El modo `trigeo` obtiene el mejor ROC/PR en Lockbox 12 (`0,8402 / 0,8349`), pero su `bleed35` (`0,837`) es peor que el de los modos `peel` (`0,763`) y `v1` (`0,769`); conviene elegir el modo segun la metrica objetivo.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en sentido linguistico) ni comportamiento fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero el repositorio incluye `THIRD_PARTY_NOTICES.md` con atribuciones que deben revisarse antes de redistribuir.
- El modelo se publico en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- No se dispone de informacion sobre cuantizacion, latencia ni requisitos de hardware detallados.

## Enlaces

- Hugging Face: https://huggingface.co/LeeXiangNO1/trigeo-ink-3d
- Repositorio de codigo (MIT): https://github.com/laoniandisko/trigeo-ink-3d
- Vesuvius Challenge (contexto del certamen): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
