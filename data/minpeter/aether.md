# minpeter/aether

## Resumen

AetherUI v6 es una familia de modelos de deteccion de elementos de interfaz grafica (UI) en formato ONNX, desarrollada por minpeter y publicada bajo licencia Apache-2.0. Su proposito es localizar y clasificar semanticamente controles de UI en capturas de pantalla de escritorio, web y movil (iOS, Android, macOS, Windows, Linux, iPadOS) cuando los arboles de accesibilidad del sistema operativo no existen, son incompletos o estan obstruidos por canvas personalizados, webviews, reproductores multimedia o mapas.

La version v6 se centra en una arquitectura nativa de relacion de aspecto dinamica con stride 32, que evita el relleno cuadrado tipo letterbox y reduce un 41% los pixeles procesados, con una aceleracion de 1,51x a 1,62x en inferencia sobre CPU. El repo pesa 1,1 GB e incluye variantes desde 12,8 MiB (Nano) hasta 38,4 MiB (Omega-S), con latencias de 39 ms a 154 ms en CPU de 4 hilos. La familia esta pensada para agentes GUI como agent-iphone y agent-android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos convolucional con relacion de aspecto dinamica y stride 32; variantes HGNetV2-B2, HGNetV2-B1 y MobileNetV4-Conv-S |
| Parametros totales | No disponible en la model card; tamanos de artefacto ONNX: 12,8 MiB (nano), 20,2 MiB (fast), 35,9 MiB (m), 37,1 MiB (s), 38,4 MiB (omega-s) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada dinamica: dyn 640 o dyn 768 con stride 32 |
| Tipos de cuantizacion | La model card no detalla cuantizaciones; los pesos distribuidos son ONNX en FP32 |
| Idiomas soportados | No aplica (deteccion visual); la model card no especifica idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un detector de objetos convolucional con backbones ligeros: MobileNetV4-Conv-S en la variante Nano, HGNetV2-B1 en Fast y HGNetV2-B2 en M y S. La innovacion principal es el calculo de canvas dinamico en tiempo de ejecucion (`compute_dynamic_canvas`) con stride 32, embeddings posicionales SinCos 2D dinamicos y grafos ONNX de ejes dinamicos. Esto evita el relleno cuadrado y reduce los pixeles reales de pantalla un 41%, con 1,51x a 1,62x de mejora en velocidad sobre CPU sin perdida de precision.

La variante M se entreno con Objects365+COCO. La variante S incorpora una segunda etapa con ejecuciones exhaustivas en 16:9 completadas con WBF. La variante Omega-S congela los parametros de v6-S (771 de 771 tensores) y acopla una cabeza semantica `RoleHeadV4` con stop-gradient, exportada mediante `compat_logits = obj + (role - max(role))`, para anadir 10 roles semanticos sin interferencia: deriva nula en F1, AP50 y MaxR, paridad de puntuacion de 1,62e-5 y de caja de 0,0017 px. La model card no especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de elementos de interfaz grafica en capturas de escritorio, web y movil.
- Clasificacion semantica en 10 roles mediante la variante Omega-S (69,3% de precision de rol emparejado, 59,5% Macro-F1).
- Soporte nativo de relacion de aspecto dinamica para 16:9, 9:19,5, 9:20 y 4:3 sin relleno cuadrado.
- Inferencia CPU-first en ONNX Runtime, con latencias por debajo de 40 ms en la variante Nano.
- Integracion con agentes GUI y automatizacion de interacciones en iOS, Android, macOS, Windows, Linux, Web e iPadOS.
- No dispone de generacion de texto, codigo ni matematicas; no se menciona soporte de tool calling, razonamiento multi-paso ni capacidades de audio o vision generativa.

## Casos de uso

- Automatizacion de pruebas de UI en movil: el modelo localiza botones y controles en capturas de Android e iOS para generar acciones de agente sin depender del arbol de accesibilidad; la variante Nano de 12,8 MiB ejecuta en 39 ms en CPU.
- Agentes GUI multiplataforma: integrado en agent-iphone y agent-android para identificar elementos interactivos en pantallas 9:19,5 y 9:20 con canvas dinamico y sin relleno cuadrado.
- Automatizacion web con webviews y canvas: v6-M obtiene 76,9% en Web Top-50 y es adecuado para localizar controles en paginas renderizadas que no exponen arbol de accesibilidad.
- Escritorio remoto y aplicaciones nativas: v6-M alcanza 79,9% en Desktop Top-50 y permite detectar controles en aplicaciones personalizadas de macOS, Windows y Linux.
- Deteccion semantica con 10 roles: Omega-S anade clasificacion de tipo de control (boton, campo, icono, etc.) con 69,3% de precision y 1 ms extra sobre v6-S.
- Despliegue en dispositivos con CPU limitada: v6-Nano cabe en 12,8 MiB y procesa en 35 ms capturas de iPhone, adecuado para agentes que corren en el mismo host del dispositivo.
- Deteccion en aplicaciones no vistas: v6-S alcanza 84,17% F1 y 90,60% AP50 en el conjunto OpenMobbin de 37 aplicaciones no vistas.

## Benchmarks y rendimiento

| Modelo | Tamano | Latencia 4T CPU (RealMix) | R@50 por defecto | Centro por defecto | Observaciones |
|---|---:|---:|---:|---:|---|
| aether-v6-nano | 12,8 MiB | 39 ms | 64,3% | 79,2% | 1,66x mas rapido que OmniParser YOLOv8 (64,1 ms) |
| aether-v6-fast | 20,2 MiB | 67 ms | 66,0% | 82,8% | 1,64x mas rapido que YOLO11s (109,2 ms) |
| aether-v6-m | 35,9 MiB | 132 ms | No disponible en R@50 global | 86,5% | Top-30 ScreenSpot-v2 71,7% R@50 / 84,8% Ctr |
| aether-v6-s | 37,1 MiB | 153 ms | 71,1% | 80,1% Top-50 | OpenMobbin 84,17% F1 / 90,60% AP50 / 97,06% MaxR; val_ios_real AP50 71,42%; val_web 68,67% F1 / 71,85% AP50 |
| aether-v6-omega-s | 38,4 MiB | 154 ms | Deriva 0,0000 pp frente a v6-S | Deriva 0,0000 pp | 69,3% precision de rol emparejado / 59,5% Macro-F1 |

Comparativa frente a OmniParser YOLOv8: +6,3 pp en centro por defecto (79,2% frente a 72,9%), +3,8 pp en R@50 por defecto (64,3% frente a 60,5%) y 1,66x mas rapido en Nano. Frente a YOLO11s, Fast es 1,64x mas rapido. Frente a v4-S-FastOpt (243,2 ms), v6-S es 1,59x mas rapido; frente a v4-S original, 1,86x.

## Requisitos de hardware

- VRAM: no aplica; los modelos estan optimizados para CPU con ONNX Runtime en FP32. El repo completo ocupa 1,1 GB.
- GPU recomendadas: no se especifican en la model card; GPU no es requisito.
- Cabe en cualquier CPU consumer; latencias medidas sobre AMD Ryzen Threadripper PRO 3945WX con 4 hilos.
- Latencias estimadas: Nano 39 ms (40 ms en 16:9, 35 ms en 9:19,5); Fast 67 ms (70 ms en 16:9, 59 ms en movil); M 132 ms (135 ms en 16:9, 123 ms en movil); S 153 ms (157 ms en 16:9, 134 ms en movil).
- Opciones de despliegue: ONNX Runtime (sess.run) es el runtime de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tamano | Latencia 4T CPU | R@50 por defecto | Centro por defecto | Licencia |
|---|---:|---:|---:|---:|---|
| aether-v6-nano | 12,8 MiB | 39 ms | 64,3% | 79,2% | Apache-2.0 |
| aether-v6-fast | 20,2 MiB | 67 ms | 66,0% | 82,8% | Apache-2.0 |
| aether-v6-s | 37,1 MiB | 153 ms | 71,1% | No disponible | Apache-2.0 |
| OmniParser YOLOv8 | No disponible | 64,1 ms | 60,5% | 72,9% | AGPL-3.0 |
| YOLO11s | No disponible | 109,2 ms | No disponible | No disponible | AGPL-3.0 |

## Limitaciones y advertencias

- Es un modelo de deteccion visual: no genera texto, codigo ni mantiene conversaciones, por lo que deben usarse solo para localizacion de elementos.
- La model card no documenta sesgos, tasa de alucinacion ni limitaciones por idioma; la deteccion de texto en pantalla no se cubre de forma explicita.
- La licencia Apache-2.0 permite uso comercial sin restricciones, a diferencia de las alternativas OmniParser y YOLO11s con AGPL-3.0.
- La variante Omega-S anade roles semanticos con 69,3% de precision; los errores de rol pueden propagarse a la accion del agente.
- Las latencias publicadas dependen de una plataforma concreta (Threadripper PRO 3945WX, 4 hilos, FP32); en CPUs inferiores el rendimiento puede degradarse.
- No se distribuyen pesos cuantizados ni versiones GPU; la cuantizacion y optimizacion quedan a cargo del integrador.
- Modelo con 0 descargas y recien publicado; el ecosistema de validacion independiente es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/minpeter/aether
- Repositorio GitHub: https://github.com/minpeter/aether
- Release v6.0.0: https://github.com/minpeter/aether/releases/tag/v6.0.0
- agent-iphone: https://github.com/minpeter/agent-iphone
- agent-android: https://github.com/minpeter/agent-android
- Video de lanzamiento: https://huggingface.co/minpeter/aether/resolve/main/assets/aether_v6_launch.mp4
