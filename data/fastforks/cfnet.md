# fastforks/cfnet

## Resumen

CFNet es un modelo de estereoscopia (stereo matching) publicado originalmente por Shen et al. en 2021, que estima un mapa de disparidad a partir de un par de imagenes rectificadas izquierda/derecha. La implementacion que nos ocupa es el paquete `fastforks/cfnet`, un envoltorio de inferencia que no aloja pesos propios: descarga los checkpoints originales de los autores, los verifica mediante SHA-256 y ofrece dos backends (`portable` y `kernels`) con paridad numerica respecto al codigo original.

El modelo emplea una arquitectura de volúmenes de coste en cascada y fusionados (fused 1/8-1/32 3-D volumes) seguida de dos etapas de refinamiento que se adaptan a la incertidumbre de la disparidad, con un maximo de disparidad de 192 pixeles. Esta pensado para estimacion de profundidad densa en vision por computador, no para generacion de lenguaje: no es un modelo de lenguaje ni tiene capacidades conversacionales.

Su relevancia actual radica en que `fastforks` proporciona una via de despliegue reproducible y verificable (hashes, benchmarks de latencia y memoria, soporte de `torch.compile` y TensorRT) sobre un checkpoint de investigacion de 2021 que de otro modo requeriria reproducir el entorno original. El repositorio de Hugging Face es unicamente una model card, sin pesos alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con volúmenes de coste en cascada y fusionados (1/8-1/32) y dos etapas de refinamiento adaptativas a la incertidumbre |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada H x W >= 64, multiplo de 64) |
| Tipos de cuantizacion | fp32 (por defecto en el codigo original), fp16 (por defecto en `portable` y `kernels`); no se documentan otras |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Codigo MIT; los autores no declaran licencia separada para los pesos; la model card indica "other / see-model-card" |
| Formato de pesos | Checkpoint `.ckpt` del autor (no alojado en el repo); el repo solo contiene la model card |
| Tarea | Stereo matching / estimacion de disparidad |
| Backends | `portable`, `kernels` |
| Disparidad maxima | 192 pixeles |
| Salida | Mapa de disparidad `[H, W]` float32 a resolucion de entrada (vista izquierda) |

## Arquitectura y entrenamiento

CFNet sigue el diseno de Shen et al. (2021): construye volúmenes de coste en cascada y los fusiona en representaciones 3-D a escalas 1/8, 1/16 y 1/32, sobre las que aplica dos etapas de refinamiento que modulan la prediccion en funcion de la incertidumbre estimada de la disparidad. El rango de disparidad cubierto llega hasta 192 pixeles, lo que condiciona la resolucion y la separacion estereo para las que el modelo es adecuado.

El checkpoint distribuido (`cfnet-sceneflow@1`) fue entrenado con el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documenta en la informacion disponible el numero de tokens ni de iteraciones de entrenamiento, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a esta tarea). La innovacion practica del paquete `fastforks` es la verificacion criptografica de pesos (SHA-256 `07ea542501a7`), la paridad numerica con el codigo original (max |diff| <= 0.002 en CPU fp32; mean |diff| <= 0.05 px y p99 <= 0.5 px en GPU fp16) y la optimizacion mediante kernels propios, `torch.compile` y TensorRT.

## Capacidades

- Estimacion de disparidad estereo a partir de un par de imagenes rectificadas izquierda/derecha.
- Generacion de mapas de profundidad densos derivados de la disparidad (pipeline `depth-estimation`).
- Entrada de resolucion arbitraria con H y W >= 64, rellenada a multiplo de 64.
- Ejecucion en fp32 y fp16, con backend `portable` (PyTorch puro) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y exportacion a ONNX/TensorRT.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- **Reconstruccion 3-D y fotogrametria**: a partir de un par estereo rectificado se obtiene un mapa de disparidad que, con los parametros intrinsecos de la camara, se convierte en nube de puntos. Adecuado por su rango de disparidad de hasta 192 px y su salida densa a resolucion de entrada.
- **Robotica y navegacion autonoma**: percepcion de profundidad en tiempo casi real (225 ms a 994x1482 con el backend `kernels` en una RTX 5060 Ti) para evitacion de obstaculos o planificacion de trayectorias en plataformas con GPU.
- **Inspeccion industrial y metrologia**: medicion de distancias y volumenes en lineas de produccion con camaras estereo calibradas; la paridad numerica con el codigo original (max |diff| <= 0.002 en CPU fp32) facilita la validacion metrologica.
- **Vehiculos autonomos y ADAS**: estimacion de profundidad en pares estereo de alta resolucion (1080x1920 en 634 ms con `kernels`), integrable en pipelines de percepcion existentes.
- **Realidad aumentada y captura volumetrica**: generacion de mapas de profundidad por fotograma para oclusion y composicion; el modo `kernels` reduce el tiempo a 59,3 ms a 480x640, compatible con tasas interactivas.
- **Procesamiento por lotes en servidor**: despliegue con TensorRT (171 ms a 994x1482, frente a 409 ms en `portable`) para pipelines de reconstruccion offline o analisis de video estereo a gran escala.
- **Investigacion y reproduccion de resultados**: el paquete permite reproducir el checkpoint de 2021 sin reconstruir el entorno original, con verificacion de hashes y benchmarks documentados.

## Benchmarks y rendimiento

Precision en datasets publicos (checkpoint `cfnet-sceneflow`, RTX 5060 Ti, torch 2.14.1+cu130):

| Dataset | Metrica | Original fp32 | Portable fp16 | Kernels fp16 |
|---|---|---|---|---|
| ETH3D two-view train | bad > 1 px % / EPE | 5,59 / 0,417 | 5,59 / 0,417 | 5,60 / 0,416 |
| Middlebury 2014 trainingH | bad > 2 px % / EPE | 21,31 / 6,445 | 21,32 / 6,447 | 21,32 / 6,444 |

Nota: la ejecucion del codigo original en fp16 produce NaN/inf (99,92 / 13,132 en ETH3D; 100,00 / 71,272 en Middlebury), por lo que el backend `portable` de `fastforks` es la via fiable para fp16.

Latencia y memoria (estereo sintetico 994x1482):

| Modo | Tiempo | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original fp32 | 659 ms | 6765 / 7880 |
| Portable | 409 ms | 1822 / 2578 |
| Kernels | 225 ms | 1073 / 1604 |
| `torch.compile` | 249 ms | 1026 / 1398 |
| TensorRT fp16 | 171 ms | 1357 / 1410 (motor + torch) |

Rendimiento a resoluciones fijas (tiempo / memoria asignada / reservada en MiB):

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| Portable | 73,6 ms / 1070 / 1588 | 284,0 ms / 2640 / 4342 | 758,8 ms / 4508 / 5956 | OOM |
| Kernels | 59,3 ms / 1118 / 1618 | 229,9 ms / 2778 / 4362 | 634,1 ms / 4801 / 5976 | OOM |

Tiempos de arranque: carga 0,55 s (original), 0,96 s (portable), 1,14 s (kernels); primera llamada 0,56 s, 0,36 s y 0,27 s respectivamente (375x1242). Preparacion: `torch.compile` 53,0 s en frio; ONNX + construccion de motor TensorRT 139 s.

## Requisitos de hardware

- **VRAM estimada**: entre 1,1 y 1,8 GiB asignados a 994x1482 (kernels/portable); hasta 4,8 GiB asignados a 1080x1920 con `kernels`. A 1988x2880 (fp16, portable) se midieron 8,2 GiB pico asignados y 11,5 GiB reservados.
- **GPU recomendadas**: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks; cualquier GPU con >= 8 GB es suficiente para resoluciones hasta 1080x1920. Para 12 MP (3000x4000) el modelo agota memoria incluso en 16 GB.
- **Cabe en GPU de consumo**: si, en tarjetas con 8 GB o mas para resoluciones habituales; no para imagenes de 12 MP.
- **Opciones de despliegue**: paquete `fastforks` (`pip install fastforks`), backend PyTorch `portable`, backend `kernels`, `torch.compile` y TensorRT via ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- **Latencia y throughput**: 59,3 ms a 480x640 y 634 ms a 1080x1920 con `kernels`; 171 ms a 994x1482 con TensorRT. El backend `kernels` ofrece una mejora de 1,8x frente a `portable` a 994x1482.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de stereo matching (por ejemplo, RAFT-Stereo, CREStereo o IGEV-Stereo) medidos con el mismo protocolo, por lo que no es posible establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFNet (`fastforks`) | no disponible | no aplica | bad > 1 px 5,59 % en ETH3D (fp32) | Codigo MIT; pesos sin licencia separada | Pesos descargados de enlaces del autor, verificados por SHA-256 |
| Alternativas (RAFT-Stereo, CREStereo, IGEV-Stereo) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo estereo rectificado**: requiere un par izquierdo/derecho previamente rectificado; no procesa imagenes individuales ni pares sin calibrar.
- **Disparidad maxima de 192 px**: escenas con disparidades superiores (objetos muy cercanos o lineas base grandes) quedan fuera del rango del modelo.
- **Fallo en fp16 con el codigo original**: el codigo original produce NaN/inf en fp16; debe usarse fp32 o el backend `portable`/`kernels` de `fastforks`.
- **Memoria**: imagenes de 12 MP (3000x4000) provocan OOM incluso en 16 GB; el limite practico esta en torno a 1080x1920.
- **Licencia de pesos ambigua**: el codigo es MIT, pero los autores no declaran licencia separada para los pesos; la model card asume MIT "asumido del codigo". Verificar antes de uso comercial.
- **Sin pesos en el repositorio**: el repo de Hugging Face solo contiene la model card; la descarga depende de enlaces de Google Drive del autor, con riesgo de disponibilidad a largo plazo.
- **Sesgos y alucinacion**: no aplica el concepto de alucinacion textual; en cambio, puede producir disparidades erroneas en regiones sin textura, oclusiones o superficies reflectantes, comportandose como error de correspondencia.
- **Entrenado en SceneFlow**: la generalizacion a dominios muy distintos (interiores, nocturno, sensores no convencionales) no esta cuantificada en la informacion disponible.
- **Sin capacidades de lenguaje**: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional es inadecuado.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/cfnet
- Repositorio del paquete `fastforks`: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de CFNet (commit `982230dd3605`): https://github.com/gallenszl/CFNet
- Evidencia de licencia (README original, linea 72): https://github.com/gallenszl/CFNet/blob/982230dd360583fc35743d0b7ed528982fe5fd38/README.md#L72
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de definicion del modelo (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/cfnet/card.toml
- Pesos `sceneflow_pretraining.ckpt`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1gFNUc4cOCFXbGv6kkjjcPw2cJWmodypv
