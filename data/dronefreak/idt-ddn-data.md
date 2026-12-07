# dronefreak/idt-ddn-data

## Resumen

IDT (Image De-raining Transformer) es un modelo de restauración de imagen especializado en la eliminación de lluvia (single image deraining). Lo desarrollan los autores del paper "Image De-raining Transformer" publicado en IEEE TPAMI en 2022, y este repositorio es un espejo no oficial de los pesos originales publicado por el usuario dronefreak. El modelo resuelve el problema de recuperar una escena limpia a partir de una única imagen degradada por lluvia sintética, una tarea clásica de visión por computador con aplicaciones en conducción autónoma, vigilancia y fotografía computacional.

Se trata de un transformer con arquitectura en forma de U (U-shaped) de 16,42 millones de parámetros, entrenado específicamente sobre el conjunto DDN-Data (split de entrenamiento Rain14000: 900 imágenes limpias con 14 tipos de lluvia sintética cada una). No requiere preentrenamiento: se entrena desde cero para la tarea de deraining. La ventana de contexto es fija de 128x128 píxeles, por lo que las imágenes mayores se procesan por teselas solapadas.

Es relevante ahora porque ofrece un checkpoint ligero (0,1 GB), con licencia MIT y pesos en safetensors listos para cargar, lo que facilita su integración en pipelines de restauración de imagen sin depender de frameworks propietarios ni de descargas pesadas. Además, el espejo incluye una evaluación independiente que reproduce las cifras del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDT (Image De-raining Transformer), transformer en forma de U con ventanas y atención espacial |
| Parámetros totales | 16.416.463 (16,42 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 128x128 píxeles (procesamiento por teselas) |
| Tipos de cuantización | no disponible (pesos en fp32; safetensors y pth) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch (net_ddn.pth) |

## Arquitectura y entrenamiento

IDT es un transformer en forma de U para deraining de imagen única que no necesita preentrenamiento. Cada etapa del encoder y decoder combina un transformer basado en ventanas, que modela la estructura local dentro de ventanas de 8x8, con un transformer espacial que atiende sobre todo el mapa de características para capturar patrones de lluvia de largo alcance. La autoatención se hace consciente de la posición mediante multi-head self-attention con posición relativa mejorada, que modela las relaciones posicionales en un espacio de representación separado. La configuración usada en este checkpoint es embed_dim=32, depths=[3, 3, 2, 2, 1, 1, 2, 2, 3], num_heads=[1, 2, 4, 8, 16, 16, 8, 4, 2], win_size=8 y mlp_ratio=4.0.

El entrenamiento se realizó sobre el split de entrenamiento de DDN-Data (Rain14000), compuesto por 900 imágenes limpias con 14 tipos de lluvia sintética cada una. No se documenta en la información disponible el número exacto de tokens ni si hubo etapas de RLHF o DPO (no aplica en un modelo de imagen). La innovación técnica destacable es el diseño de doble atención (ventana local más atención espacial global) con posición relativa, que permite capturar tanto la textura fina de las gotas como los trazos largos de lluvia. La red solo acepta entradas de 128x128, por lo que las imágenes grandes se procesan como teselas solapadas de 128x128 con 20 píxeles de solape y fusión ponderada por el centro de cada tesela.

## Capacidades

- Eliminación de lluvia en imágenes únicas (single image deraining): recupera la escena limpia a partir de una imagen con lluvia sintética.
- Restauración de imagen genérica en el dominio de la lluvia: mejora de detalle y color tras la eliminación de artefactos de lluvia.
- Procesamiento de imágenes de cualquier tamaño mediante teselado 128x128 con solape de 20 píxeles y fusión ponderada por centro.
- Salida en 8 bits RGB tras clamp a [0, 1], lista para guardar como PNG o JPEG.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Limpieza de imágenes de cámaras de vigilancia en exteriores: el modelo elimina los trazos de lluvia de fotogramas capturados bajo precipitación, mejorando la visibilidad de matrículas y personas; su tamaño reducido (16,42 M) permite ejecutarlo por teselas en tiempo casi interactivo sobre GPU de gama media.
- Preprocesado para conducción autónoma: se aplica como etapa previa a detectores de objetos y segmentadores, reduciendo falsos negativos causados por la lluvia; el teselado 128x128 con solape evita costuras visibles en imágenes de alta resolución de cámaras de vehículo.
- Restauración de fotografía computacional en móvil o dron: al ser un checkpoint de 0,1 GB y licencia MIT, puede integrarse en apps de edición que limpian fotos tomadas bajo lluvia, ejecutando el modelo por teselas en el dispositivo o en servidor.
- Mejora de datasets para entrenamiento: se usa para limpiar imágenes lluviosas de conjuntos de datos antes de anotarlas o de entrenar otros modelos, reduciendo el dominio de lluvia en los datos de entrada.
- Postprocesado en pipelines de visión industrial o agrícola: cámaras exteriores en entornos con lluvia pueden pasar cada fotograma por IDT antes del análisis, mejorando la fiabilidad de la inspección.
- Investigación en restauración de imagen: sirve como baseline reproducible (pesos exactos, evaluación independiente y código oficial) para comparar nuevos métodos de deraining sobre DDN-Data.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de DDN-Data (Rain1400: 1.400 imágenes lluviosas de 100 escenas limpias), medidos en el canal Y:

| Métrica | Reportado en el README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 33,80 | 33,81 |
| SSIM | 0,9407 | 0,9417 |

El PSNR coincide con la cifra publicada; el SSIM medido es 0,001 superior. Las imágenes derained publicadas por los autores, puntuadas con el mismo código de evaluación, dan 33,81 dB / 0,9417, idéntico a las salidas de este espejo, por lo que la diferencia de SSIM proviene del paso de puntuación (porte a Python de `evaluaterain.m` frente a la ejecución en MATLAB de los autores). La evaluación usó el checkpoint oficial con el código oficial y el procedimiento de tamaño completo (`test_full_size.py`: teselas 128x128 con solape de 20 px, fusión ponderada por centro, clamp, salida 8 bits), puntuando con PSNR y SSIM sobre el canal Y de `rgb2ycbcr` de MATLAB, con la implementación de referencia de SSIM de Zhou Wang (ventana gaussiana 11x11, sigma 1,5).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 16,42 M de parámetros en fp32 los pesos ocupan aproximadamente 66 MB, y el procesamiento por teselas de 128x128 mantiene el uso de memoria por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de portátil.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para imágenes pequeñas.
- Opciones de despliegue: PyTorch nativo con el código oficial del repositorio jiexiaou/IDT (que incluye timm y einops); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo pequeño y por teselas, se espera baja latencia por imagen, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | PSNR en DDN-Data | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDT (este checkpoint) | 16,42 M | 128x128 por tesela | 33,80 dB (reportado) | MIT | Hugging Face (espejo) y GitHub oficial |
| Otros métodos de deraining | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de deraining (por ejemplo, MPRNet, Restormer o MAXIM) sobre DDN-Data, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con lluvia sintética de DDN-Data (14 tipos); el rendimiento puede degradarse con lluvia real, nocturna o con gotas sobre la lente.
- Entrada fija de 128x128: las imágenes grandes requieren teselado, lo que puede introducir artefactos en las costuras si no se respeta el solape de 20 píxeles y la fusión ponderada por centro.
- Riesgo de alucinación visual: el modelo puede inventar texturas o suavizar detalles finos al eliminar la lluvia, especialmente en zonas con estructura compleja.
- No es un modelo de propósito general: no genera texto, no razona, no soporta tool calling ni agentes.
- Licencia MIT permite uso comercial, pero el espejo es no oficial; para producción conviene verificar los pesos contra el repositorio original y citar el paper.
- La evaluación se hizo con un porte a Python de la métrica oficial; no se pudo verificar con MATLAB, por lo que pequeñas diferencias de SSIM son posibles.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de imagen, puede heredar sesgos de las escenas de entrenamiento (mayoritariamente paisajes y escenas cotidianas).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/idt-ddn-data
- Dataset DDN-Data en el Hub: https://huggingface.co/datasets/dronefreak/DDN-Data
- Paper (IEEE TPAMI 2022): https://ieeexplore.ieee.org/document/9798773
- Código oficial: https://github.com/jiexiaou/IDT
