# changh95/METEOR-2-p150

## Resumen

METEOR-2-p150 es un paquete de despliegue del modelo METEOR 2 v1.0, una red de percepción y planificación multi-tarea para conducción autónoma desarrollada por TIER IV y publicada a través de la Autoware Foundation. El modelo original (`AutowareFoundation/meteor2`) se ha empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) para ejecutarse sobre hardware Tenstorrent p150, manteniendo los pesos sin modificar. El autor del paquete es `changh95`.

METEOR 2 es una red camera-only que procesa ocho cámaras de 1152x648 mediante un encoder ResNet-18 + FPN, proyecta características de columna ponderadas por profundidad a una vista de pájaro (BEV) de 400x250 a 0,4 m, y aplica un encoder BEV con cabezas para carriles (0,2 m), cajas 3D con indicadores de aparcamiento y futuros de agente en 3 modos, ocupación semántica 3D, semáforo relevante para el ego, campo de riesgo y un planificador de ego con trayectorias de 3 s y 6 s.

Su relevancia radica en que demuestra la ejecución de un modelo de conducción autónoma complejo sobre aceleradores Tenstorrent p150 con kernels escritos a mano (`megakernel`) que reducen el tiempo de dispositivo un 64 % respecto a cadenas de operaciones `ttnn` (26,7 ms frente a 74,8 ms), alcanzando 29,6 FPS end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multi-tarea camera-only: ResNet-18 + FPN (encoder de imagen), elevación geométrica a BEV, encoder BEV y cabezas de detección/planificación |
| Parametros totales | 19,4 M (perfil `gather`/`megakernel`); 370 M (perfil `npu`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de percepción por frame, no de texto) |
| Tipos de cuantizacion | No disponible (se mencionan cabezas en fp32 y lane head en uint8 empaquetado como detalles de implementación) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`meteor2_gather.onnx`, `meteor2_npu.onnx`); repositorio de 27,4 GB |

## Arquitectura y entrenamiento

METEOR 2 v1.0 es una red de percepción y planificación camera-only. El encoder de imagen es un ResNet-18 con FPN que procesa ocho cámaras de 1152x648. Las características de columna ponderadas por profundidad se elevan a una vista de pájaro de 400x250 a 0,4 m de resolución. Sobre esa representación BEV se aplica un encoder BEV y varias cabezas: carriles a 0,2 m, cajas 3D con indicadores de aparcamiento y futuros de agente en 3 modos, ocupación semántica 3D, semáforo relevante para el ego, campo de riesgo y un planificador de ego con trayectorias de 3 s y 6 s.

El paquete incluye tres perfiles de servicio sobre p150. El perfil por defecto, `megakernel`, sirve la forma Gather (19,4 M parámetros, elevación geométrica exacta con calibración como entrada de la petición) con kernels escritos a mano en `tt/fused.py` en lugar de cadenas de operaciones `ttnn`: conv stem + ReLU + max pool cuyo mapa de convolución nunca sale de L1, convoluciones 3x3 fusionadas (incluida dilatación 2), bloques residuales de dos convoluciones que mantienen la salida de conv1 en L1, cabezas 1x1 + softmax en fp32, `paint.0` 1x1 directamente a L1 row-major, recorte de ocupación TILE-direct, cabeza de filas de caja directa hi/lo row-major, etapa polar, cabeza de ocupación con post-procesado fusionado y sharding en L1, cabeza de carriles empaquetada en uint8, up-samplings `up2_tile`/`gather_add`, proyecciones stride-2 `l3`/`l4` y tronco BEV residente en L1. Esto reduce el tiempo de dispositivo un 64 % (26,7 ms frente a 74,8 ms; 33,8 ms / 29,6 FPS end-to-end en `model()`). Los otros dos perfiles son `gather` (cadenas de operaciones `ttnn`, `METEOR2_FUSED=0`) y `npu` (370 M parámetros, elevación de bajo rango fija para el rig de TIER IV). Los detalles de entrenamiento se remiten a la model card original de `AutowareFoundation/meteor2`; no se proporcionan en esta información.

## Capacidades

- Percepción multi-tarea camera-only a partir de ocho cámaras surround-view con intrínsecos y extrínsecos.
- Detección de cajas 3D con indicadores de aparcamiento y predicción de futuros de agente en 3 modos.
- Detección de carriles a 0,2 m de resolución en BEV.
- Ocupación semántica 3D.
- Identificación del semáforo relevante para el ego.
- Estimación de campo de riesgo.
- Planificación de ego con trayectorias de 3 s y 6 s.
- Entrada de velocidad del ego, aceleración, historial de ego-motion y ruta opcional.
- Servidor HTTP propio (`POST /predict`, `GET /health`, `GET /info`); no es una API de chat compatible con OpenAI.
- Perfil `gather`/`megakernel`: admite calibración arbitraria de rig como entrada de la petición (cualquier rig puede servirse).
- Perfil `npu`: limitado al rig DRS de ocho cámaras de TIER IV (ignora la calibración de la petición).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en percepción multi-tarea camera-only: prototipado y evaluación de redes de conducción autónoma sobre rigs de ocho cámaras como el DRS de TIER IV, usando el perfil `gather` para servir cualquier calibración de rig.
- Procesamiento offline de grabaciones de conducción: el modelo procesa frames individuales con ocho imágenes, velocidad y ego-motion, adecuado para anotar o analizar trayectos grabados sin requisitos de tiempo real.
- Demos en vivo junto a Autoware: el servidor HTTP en el puerto 20000 permite integrar las salidas (cajas, plan y mapas BEV) en una pila de demostración; no existe nodo de Autoware para METEOR 2.
- Evaluación de hardware Tenstorrent p150: el paquete sirve como referencia de despliegue de una red compleja con kernels fusionados en L1 y perfiles seleccionables (`megakernel`, `gather`, `npu`).
- Benchmarking de ocupación 3D y campo de riesgo: las cabezas de ocupación semántica 3D y campo de riesgo permiten estudiar representaciones de entorno para planificación.
- Estudio de planificación end-to-end: el planificador de ego con trayectorias de 3 s y 6 s sirve para comparar enfoques de planificación basados en percepción BEV.
- Validación de calibración de rigs: el perfil `gather` acepta intrínsecos y extrínsecos como entrada, útil para probar sensibilidad a la calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son de latencia en hardware p150: perfil `megakernel` con 26,7 ms de tiempo de dispositivo y 33,8 ms / 29,6 FPS end-to-end en `model()`, frente a 74,8 ms en la forma `gather` con cadenas `ttnn` (reducción del 64 %). El arranque en frío con caché de kernels vacía tarda aproximadamente un minuto por perfil en un host de 32 hilos; los arranques posteriores están listos en 10-15 s.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150). No se indica soporte para GPU convencionales.
- VRAM estimada: no disponible (no aplica; se ejecuta en acelerador Tenstorrent, no en GPU).
- GPU recomendadas: no aplica; el paquete está específicamente orientado a p150.
- Cabe en consumer GPU: no disponible; el diseño está atado a p150.
- Opciones de despliegue: `tt serve changh95/METEOR-2-p150` (Tenstorrent CLI) o `tt-model serve changh95/METEOR-2-p150`; requiere Docker y hardware p150. El servidor HTTP propio escucha en el puerto 20000 (o el siguiente libre).
- Latencia y throughput: 26,7 ms de dispositivo, 33,8 ms / 29,6 FPS end-to-end en el perfil `megakernel`; 74,8 ms de dispositivo en el perfil `gather` con cadenas `ttnn`.
- Almacenamiento: repositorio de 27,4 GB; los pesos de `AutowareFoundation/meteor2` (commit `0f10c8ee02b8ecb622ebc7b5daf1ecf8636db464`) se descargan a la caché de HF y no están incluidos en la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| METEOR-2-p150 (perfil `gather`/`megakernel`) | 19,4 M | No aplica (por frame) | 26,7 ms dispositivo, 29,6 FPS en p150 | apache-2.0 | Hugging Face (paquete Tenstorrent) |
| METEOR-2-p150 (perfil `npu`) | 370 M | No aplica (por frame) | No disponible | apache-2.0 | Hugging Face (paquete Tenstorrent) |
| AutowareFoundation/meteor2 (original) | No disponible | No aplica (por frame) | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de percepción BEV camera-only | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El paquete expone el servidor HTTP propio del modelo, no una API de chat compatible con OpenAI; los formatos de petición y respuesta son los del modelo.
- No existe paquete de Autoware para METEOR 2; las entradas siguen el pipeline propio de `tier4/METEOR`.
- El perfil `npu` solo sirve el rig DRS de ocho cámaras de TIER IV e ignora la calibración de la petición; para otros rigs debe usarse `gather` o `megakernel`.
- Requiere hardware Tenstorrent p150; no hay opciones de despliegue en GPU en la información disponible.
- El primer arranque compila kernels (aproximadamente un minuto por perfil en un host de 32 hilos; varios minutos según la documentación de inicio rápido), lo que afecta al tiempo de puesta en marcha.
- Uso previsto limitado a investigación: prototipado, procesamiento offline de grabaciones y demos en vivo; no se declara aptitud para producción en vehículo.
- No se proporcionan datos sobre sesgos, riesgo de alucinación (no es un modelo generativo de texto) ni limitaciones de idioma.
- Licencia apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; deben revisarse los términos del modelo base `AutowareFoundation/meteor2`, cuya licencia no se detalla en esta información.
- El repositorio ocupa 27,4 GB y los pesos se descargan por separado a la caché de HF.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/METEOR-2-p150
- Modelo base: https://huggingface.co/AutowareFoundation/meteor2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Referencia al pipeline original: `tier4/METEOR` (no se proporciona URL en la información disponible)
