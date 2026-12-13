# bonsaiai/moge-2-vits

## Resumen

MoGe-2 ViT-S es un modelo de estimación de profundidad con métrica (metric depth), generación de nubes de puntos, normales de superficie y máscara de validez, desarrollado originalmente por Ruicheng Wang y equipo en Microsoft Research Asia bajo el nombre `Ruicheng/moge-2-vits-normal`. Este repositorio concreto, publicado por `bonsaiai`, no contiene el modelo original en formato transformers ni ONNX, sino una conversión cuantizada y empaquetada para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm.

La relevancia de esta ficha reside en que el modelo no se ejecuta con las herramientas habituales (transformers, llama.cpp, ONNX Runtime), sino exclusivamente con la librería `bonsaiai`, que detecta la NPU de la máquina y descarga solo los artefactos correspondientes. Esto lo convierte en un caso atípico dentro de Hugging Face: un modelo de visión por computador empaquetado para aceleradores de borde (edge NPUs), no para GPUs de centro de datos.

El modelo base es una variante ViT-S (Vision Transformer Small) de la familia MoGe-2, orientada a estimación de profundidad monocular con escala métrica. El repositorio ocupa 7,2 GB en total, aunque cada máquina descarga únicamente entre 0,8 GB y 2,52 GB según su NPU. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S) de la familia MoGe-2, exportada a formatos de NPU (IRON, Core AI, QNN) |
| Parametros totales | no disponible (el modelo base es ViT-S; el conteo exacto no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; procesa imagenes de resoluciones fijas exportadas) |
| Tipos de cuantizacion | cuantizacion para NPU (los pesos estan cuantizados para cada acelerador; no se detalla el esquema exacto) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | artefactos propietarios de bonsaiai: IRON (AMD XDNA2), Core AI (Apple Neural Engine), QNN (Qualcomm Hexagon); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo base MoGe-2 ViT-S es un transformer de vision (ViT-S) especializado en estimación de profundidad monocular con escala métrica, es decir, produce mapas de profundidad en unidades físicas (metros) en lugar de profundidad relativa. Además de profundidad, genera nubes de puntos 3D, normales de superficie y una máscara que indica regiones válidas. La arquitectura concreta, el número de tokens de entrenamiento y la composición del dataset no se detallan en la información proporcionada; para ello hay que consultar la model card del modelo original `Ruicheng/moge-2-vits-normal`.

Este repositorio no reentrena ni modifica el modelo: lo cuantiza y lo exporta a formatos ejecutables en NPUs. Las exportaciones incluyen resoluciones fijas para Apple Core AI (532x938, 560x882, 574x854, 602x812, 700x700, 812x602, 854x574, 882x560, 938x532) y paquetes precompilados para Qualcomm Hexagon (qnn-v73 y qnn-v81). La innovación técnica destacable no está en el modelo sino en el empaquetado: cada artefacto está compilado para un acelerador concreto, de modo que la máquina no necesita convertir ni compilar nada (salvo el caso de Apple sin carpeta específica de chip, que compila `coreai` la primera vez).

## Capacidades

- Estimación de profundidad monocular con escala métrica (en metros) a partir de una imagen RGB.
- Generación de nubes de puntos 3D a partir de la profundidad estimada.
- Predicción de normales de superficie.
- Generación de una máscara de validez que marca regiones fiables de la predicción.
- Ejecución sobre NPUs de borde: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (Macs con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).
- Soporte de múltiples resoluciones de entrada en la exportación Core AI (nueve resoluciones fijas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D en dispositivos de borde: el modelo se ejecuta en la NPU de un portátil con Ryzen AI o un Mac, permitiendo generar nubes de puntos a partir de fotos sin enviar imágenes a la nube y sin GPU dedicada.
- Escaneo de interiores en tiempo real: con una NPU de 8 GB de memoria mínima, se puede integrar en aplicaciones de captura de profundidad para generar mapas métricos de habitaciones y mobiliario.
- Realidad aumentada en movilidad: sobre Snapdragon X (Windows on Arm) el paquete QNN precompilado permite estimar profundidad en aplicaciones de AR sin compilar nada en el dispositivo.
- Automatización de fotografía computacional: la profundidad métrica y las normales permiten aplicar desenfoque selectivo, reiluminación o efectos de profundidad de campo en pipelines de edición.
- Robótica y navegación de bajo consumo: la profundidad métrica es directamente utilizable para planificación de trayectorias en robots con NPU integrada, evitando el coste energético de una GPU.
- Digitalización de patrimonio o inventario: procesar lotes de imágenes en un Mac con Neural Engine para generar modelos 3D aproximados y normales de superficie con fines de catalogación.
- Preprocesado para modelos generativos 3D: las nubes de puntos y normales sirven como entrada o condicionamiento para pipelines de generación de malla o texturizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite explícitamente a la del modelo original (`Ruicheng/moge-2-vits-normal`) para conocer su rendimiento, y no incluye métricas propias de la conversión a NPU.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecución: 1,9 GB en AMD XDNA2, 0,8 GB en Apple Neural Engine, 1,9 GB en Qualcomm Hexagon.
- Descarga por máquina: 2,52 GB en AMD XDNA2, 1,37 GB en Apple Neural Engine, 2,52 GB en Qualcomm Hexagon.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows a través de XRT no verificado aún.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; carpetas específicas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- No requiere GPU dedicada (A100, H100, RTX 4090); está diseñado para NPUs integradas.
- Despliegue exclusivamente mediante la librería `bonsaiai` (comando `bonsaiai-image depth -m moge-2-vits`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| bonsaiai/moge-2-vits (este) | ViT-S para profundidad metrica | no disponible | resoluciones fijas exportadas | MIT | Si (AMD, Apple, Qualcomm) |
| Ruicheng/moge-2-vits-normal | ViT-S para profundidad metrica | no disponible | no disponible | MIT | No (formato original) |
| Otros modelos de profundidad monocular (p. ej. Depth Anything, MiDaS) | ViT / CNN | no disponible | no disponible | variable | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el empaquetado para NPU y la cuantización, no la arquitectura.

## Limitaciones y advertencias

- El modelo solo funciona con la librería `bonsaiai`; no es un modelo transformers, llama.cpp ni ONNX, y `config.json` no es un config de transformers.
- Requiere hardware NPU específico (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon); no se ejecuta en GPUs convencionales ni en CPU de forma genérica.
- Las resoluciones de entrada están fijas en la exportación Core AI (nueve resoluciones concretas); no hay soporte de resolución arbitraria en esa ruta.
- El soporte de Windows en AMD a través de XRT no está verificado todavía.
- La cuantización para NPU puede introducir pérdida de precisión en profundidad y normales respecto al modelo original en fp32; no se documenta el error inducido.
- Riesgo de alucinación en regiones ambiguas: como todo modelo de profundidad monocular, puede producir geometría plausible pero incorrecta en superficies reflectantes, transparentes o con textura repetitiva.
- Sesgos del dataset de entrenamiento original no documentados en esta ficha; consultar la model card del modelo base.
- Licencia MIT: permite uso comercial, pero se hereda del modelo original y conviene revisar la licencia del repositorio `microsoft/MoGe` para los pesos derivados.
- No apto para tareas de lenguaje, agentes ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vits
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Repositorio MoGe (Microsoft): https://github.com/microsoft/MoGe
- Licencia MoGe: https://github.com/microsoft/MoGe/blob/main/LICENSE
