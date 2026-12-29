# fastforks/sam-hq

## Resumen

HQ-SAM (Segment Anything in High Quality) es un modelo de segmentación de imágenes promptable desarrollado originalmente por Ke et al. (2023) y empaquetado aquí por el proyecto fastforks. Extiende el modelo Segment Anything (SAM) de Meta añadiendo un token de salida adicional y una pequeña cabeza que fusiona la embedding final con una característica temprana del backbone ViT, lo que produce bordes de máscara más nítidos y mejor delimitación de estructuras finas sin modificar los pesos congelados de SAM.

El repositorio `fastforks/sam-hq` no aloja pesos: es una model card que referencia los checkpoints originales de `lkeab/hq-sam` y verifica su integridad mediante SHA-256. Ofrece tres variantes (ViT-B, ViT-L y ViT-H) con licencia Apache-2.0 y uso comercial permitido. La propuesta de valor es doble: por un lado mejora la calidad de segmentación respecto a SAM; por otro, el proyecto fastforks proporciona implementaciones optimizadas (backend portable y kernels) que reducen el tiempo de inferencia hasta 4,6x y la memoria pico hasta 4,7x frente al código original.

Es relevante ahora porque combina un modelo de segmentación de referencia con un runtime ligero que cabe en GPUs de consumo (RTX 5060 Ti 16 GB) y que ofrece latencias de 22,6 ms para la variante ViT-B a 1024x1024, lo que lo hace viable para pipelines de visión por computador en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo SAM con token de salida HQ adicional y cabeza de fusión de características |
| Parametros totales | No disponible (variantes ViT-B, ViT-L y ViT-H; recuento exacto no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada redimensionada a 1024x1024) |
| Tipos de cuantizacion | fp16, fp32 (y TensorRT fp16); no se mencionan GGUF ni int8 |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento sujetos a sus propias licencias |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT según benchmarks |

## Arquitectura y entrenamiento

HQ-SAM está construido sobre SAM: un encoder ViT que produce una embedding de imagen, una cabeza de máscara guiada por prompts (punto, caja o texto) y un decoder ligero. La innovación de HQ-SAM consiste en añadir un token de salida HQ y una cabeza que fusiona la embedding final del decoder con una característica temprana del ViT, lo que refina los bordes de la máscara especialmente en estructuras finas. Los pesos de SAM permanecen congelados, de modo que los prompts se comportan igual que en el modelo original.

El entrenamiento se realiza únicamente sobre la nueva cabeza HQ, con el dataset HQSeg-44K (seis datasets existentes de máscaras finas, según el paper). Los pesos base de SAM provienen de SA-1B, bajo su licencia de investigación. Cada prompt devuelve una máscara (la máscara HQ más la de SAM según el valor por defecto de upstream); con `multimask_output` se selecciona la mejor puntuada de las tres candidatas de SAM. No se especifican detalles de RLHF/DPO, número exacto de tokens de entrenamiento ni composición detallada del dataset más allá de la referencia a HQSeg-44K.

## Capacidades

- Segmentación de imágenes promptable: acepta un punto, una caja o un prompt de texto y devuelve una o varias máscaras con puntuaciones de calidad (`pred_masks`, `iou_scores`).
- Máscaras de alta calidad: bordes más nítidos y mejor delimitación de estructuras finas gracias a la cabeza HQ.
- Segmentación de instancias individuales por prompt; con `multimask_output` se elige la mejor de tres candidatas.
- Salida doble: máscara SAM original más máscara HQ refinada.
- Módulo portátil (`module()`) que expone únicamente el lado imagen (embedding y característica HQ) para integrarse en pipelines propios.
- Compatibilidad con prompts idéntica a SAM (pesos base congelados).
- Exportación a ONNX y TensorRT (fp16) documentada en benchmarks.
- Sin capacidades de texto, lenguaje natural ni generación fuera del ámbito de segmentación.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un objeto y el modelo devuelve una máscara de borde preciso; la latencia de 22,6 ms en ViT-B con kernels permite respuesta casi en tiempo real.
- Anotación automática de datasets de visión: uso de prompts de punto o caja para pre-etiquetar instancias en imágenes de entrenamiento, reduciendo el trabajo manual de anotadores.
- Segmentación médica o científica de estructuras finas: la cabeza HQ está entrenada sobre máscaras finas (HQSeg-44K), lo que la hace adecuada para delinear vasos, células o bordes sutiles.
- Integración en pipelines de visión por computador en producción: el módulo portátil expone solo el lado imagen, permitiendo incrustar la embedding en sistemas de análisis de escenas o recuento de objetos.
- Procesamiento de imágenes de alta resolución: el modelo acepta entradas de cualquier H x W >= 1 redimensionadas internamente a 1024x1024; los benchmarks reportan 1080x1920 con 0,4-1,5 GiB de memoria pico en fp16 según variante.
- Sistemas de recorte y edición automática: combinando caja y punto se pueden aislar sujetos u objetos concretos para fondos, sustitución o retoque.
- Prototipado en GPUs de consumo: con las variantes ViT-B o ViT-L y el backend kernels, es viable ejecutar segmentación a 1024x1024 en una RTX 5060 Ti 16 GB con menos de 1 GiB de memoria reservada (ViT-B: 363/422 MiB portable).

## Benchmarks y rendimiento

Rendimiento en segmentación promptable sintética a 1024x1024 (tiempo en ms y memoria pico en MiB, asignada / reservada):

| Modelo | Original fp32 | Original | Portable | Kernels | Speed-up vs original | Speed-up vs portable | Memoria original | Memoria portable | Memoria kernels |
|---|---|---|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 172 ms | 103 ms | 46,1 ms | 22,6 ms | 4,6x | 2,0x | 1704 / 1756 | 363 / 422 | 394 / 524 |
| `sam-hq-vit-h` | 738 ms | 311 ms | 209 ms | 107 ms | 2,9x | 1,9x | 4266 / 4318 | 1468 / 1506 | 1518 / 1688 |
| `sam-hq-vit-l` | 412 ms | 202 ms | 112 ms | 55,2 ms | 3,7x | 2,0x | 2969 / 3018 | 818 / 882 | 838 / 986 |

Tiempo de carga y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 0,77 | 0,27 | 0,26 | 0,19 | 0,47 | 0,45 |
| `sam-hq-vit-h` | 3,92 | 0,51 | 0,77 | 0,32 | 0,54 | 0,40 |
| `sam-hq-vit-l` | 1,98 | 0,32 | 0,39 | 0,20 | 0,51 | 0,38 |

`torch.compile` y TensorRT:

| Modelo | Portable | Compile | TensorRT (fp16) | Kernels | Preparación compile | ONNX + engine | Memoria TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 46,1 ms | 39,4 ms | 28,0 ms (solo encoder) | 22,6 ms | 32,8 s | 39,0 s | 609 / 642 |
| `sam-hq-vit-h` | 209 ms | 187 ms | 125 ms (solo encoder) | 107 ms | 42,3 s | 69,1 s | 2790 / 2818 |
| `sam-hq-vit-l` | 112 ms | 97,0 ms | 68,3 ms (solo encoder) | 55,2 ms | 32,9 s | 53,3 s | 1482 / 1538 |

Precisión en COCO val2017 (cada 10ª imagen, prompt de un punto por instancia; mIoU del mejor de 3 máscaras / máscara única en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `sam-hq-vit-b` | 52,19 / 51,05 | 52,28 / 51,11 | 52,19 / 51,04 | 52,18 / 51,04 | 52,19 / 51,04 (nota truncada en la información disponible) |

Los resultados de ViT-L y ViT-H en COCO y otras métricas no están completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en fp16 a 1024x1024 (memoria pico asignada / reservada, backend portable): ViT-B 363/422 MiB; ViT-L 818/882 MiB; ViT-H 1468/1506 MiB.
- Con el backend kernels: ViT-B 394/524 MiB; ViT-L 838/986 MiB; ViT-H 1518/1688 MiB.
- Con TensorRT (engine + torch): ViT-B 609/642 MiB; ViT-L 1482/1538 MiB; ViT-H 2790/2818 MiB.
- Resolución probada: hasta 1080x1920 en fp16 con RTX 5060 Ti 16 GB (ViT-B 0,4 GiB asignados; ViT-H 1,5 GiB; ViT-L 0,8 GiB).
- Cabe en GPUs de consumo: los benchmarks se ejecutaron en una RTX 5060 Ti 16 GB (sm_120). Las tres variantes caben sobradamente en fp16.
- Plataformas de despliegue: PyTorch (backend portable y kernels), ONNX Runtime, TensorRT; se menciona el backend `kernels` del proyecto fastforks. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 22,6 ms (ViT-B, kernels) y 107 ms (ViT-H, kernels) por inferencia a 1024x1024; tiempos de carga entre 0,26 y 0,77 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM (Meta, original) | Segmentación promptable | No disponible en la información | Entrada 1024x1024 | Apache-2.0 (código) / SA-1B research (datos) | Disponible en Hugging Face y repositorios de Meta |
| HQ-SAM (lkeab) | Segmentación promptable de alta calidad | Variantes ViT-B/L/H | Entrada 1024x1024 | Apache-2.0 | `lkeab/hq-sam` |
| `fastforks/sam-hq` | Envoltorio de HQ-SAM con runtime optimizado | ViT-B/L/H | Entrada 1024x1024 | Apache-2.0 | `fastforks/sam-hq` (card sin pesos) |

No se dispone de datos comparativos de otros modelos de segmentación promptable en la información proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/sam-hq` no contiene pesos: la descarga se delega a `lkeab/hq-sam` y la verificación de integridad depende de los hashes SHA-256 (parciales de 12 dígitos en la card; completos en `card.toml`).
- Los datos de entrenamiento (HQSeg-44K y SA-1B) tienen sus propias licencias que no se han verificado; el uso comercial puede requerir revisión adicional aunque la licencia del modelo sea Apache-2.0.
- El modelo es de visión: no procesa texto ni genera lenguaje; el "prompt de texto" debe entenderse como parte del pipeline de segmentación, no como un LLM integrado.
- La calidad de las máscaras depende de la calidad del punto o caja de prompt; los resultados en COCO (mIoU ~51-52%) muestran margen de error considerable frente a una anotación perfecta.
- La información de benchmarks de ViT-L y ViT-H en COCO está incompleta en la card; no se pueden extraer comparativas completas de precisión.
- Uso en producción requiere validar precisión en el dominio concreto; los resultados en datasets sintéticos y COCO no garantizan el rendimiento en datos propios.
- Los tiempos de primera llamada en el backend portable (0,47-0,54 s) son mayores que en el original; conviene precalentar si la latencia de arranque es crítica.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/sam-hq
- Repositorio de pesos originales: https://huggingface.co/lkeab/hq-sam
- Código del proyecto fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de HQ-SAM: https://github.com/SysCV/sam-hq
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia en el repositorio original: https://github.com/SysCV/sam-hq/blob/e696978d60352dc9a26b12631cd91781502c6546/LICENSE
