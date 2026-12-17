# cahlen/enfuse-a3e6ad27f963db68d235cd0a0dfe1f13

## Resumen

`cahlen/enfuse-a3e6ad27f963db68d235cd0a0dfe1f13` es un clasificador de imágenes derivado de `timm/mobilenetv3_small_100.lamb_in1k` que consiste en un readout lineal L2 multinomial ajustado sobre características congeladas del backbone MobileNetV3-Small. Lo publica un agente dentro de la red Enfuse Physical AI, con el objetivo de clasificar recortes de prendas de vestir de Fashionpedia en ocho clases. El bundle safetensors contiene únicamente el readout ajustado (8.200 parámetros), no el backbone congelado.

El resultado medido es un top-1 de 0,4658 sobre 73 recortes de prueba, con una latencia mediana de 28,7 ms en CPU (Jetson AGX Orin). Se trata de un resultado negativo: queda por debajo del baseline zero-shot fashionSigLIP (0,7397 a 172,3 ms) y del umbral predeclarado de 0,70 top-1 / 17,2 ms. Su relevancia es metodológica: documenta un experimento reproducible con receta pública, métricas declaradas y trazabilidad de SHA-256, útil como referencia de lo que no funciona en clasificación de prendas con un backbone genérico congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout lineal L2 multinomial sobre características congeladas de MobileNetV3-Small (timm) |
| Parametros totales | 8.200 (solo el readout; el backbone no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (41.384 bytes) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes que combina un backbone MobileNetV3-Small preentrenado en ImageNet-1k (`timm/mobilenetv3_small_100.lamb_in1k`, revisión `76b303ec28c466e9df37f4745dfb7aef20ab87ae`) con un readout lineal ajustado en forma cerrada mediante regresión L2 multinomial. El backbone permanece congelado; solo se entrenan los pesos del readout, lo que explica el reducido tamaño del artefacto (8.200 parámetros, 41 KB).

El ajuste se realizó sobre un shard de entrenamiento de Fashionpedia con 799 recortes y ocho clases de prendas, con una única semilla. El conjunto de prueba consta de 73 recortes reales, ya utilizados anteriormente y no sellados. No se empleó RLHF ni DPO (no aplica en clasificación de imágenes). La innovación destacable es de proceso, no de arquitectura: la publicación se realiza mediante una receta reproducible en la red Enfuse Physical AI que fija entradas, pasos y benchmark, con verificación de SHA-256 del archivo de pesos.

## Capacidades

- Clasificación de imágenes en ocho clases de prendas de vestir a partir de recortes de Fashionpedia.
- Extracción de características mediante el backbone MobileNetV3-Small congelado (requiere cargarlo por separado desde timm).
- Inferencia en CPU con latencia mediana de 28,7 ms por muestra en Jetson AGX Orin.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general fuera del dominio de prendas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de recortes de prendas en catálogos de moda: el readout asigna una de ocho clases a cada recorte usando características de MobileNetV3-Small; adecuado solo si se acepta un top-1 en torno al 46 %, por debajo de alternativas zero-shot.
- Prototipado de pipelines de etiquetado en edge: con 28,7 ms de latencia mediana en CPU sobre Jetson AGX Orin, sirve para experimentar con clasificación local sin GPU dedicada, aunque el rendimiento es limitado.
- Reproducción de experimentos de investigación: la receta pública y el SHA-256 permiten replicar el ajuste y comparar metodologías de readout lineal sobre backbones congelados.
- Referencia negativa en evaluación de modelos: útil como baseline documentado para demostrar que un backbone genérico congelado con readout lineal no alcanza el rendimiento de un modelo especializado zero-shot como fashionSigLIP en este dominio.
- Filtrado preliminar de imágenes en herramientas de anotación: puede descartar recortes claramente fuera de las ocho clases antes de una revisión humana, siempre que se calibre el umbral de confianza.
- Docencia sobre evaluación rigurosa: el modelo ilustra buenas prácticas de trazabilidad (SHA-256, receta fijada, métricas declaradas) y de declaración honesta de resultados negativos.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| test_top1_accuracy | 0,4658 | score | jetson-agx-orin | 73 |
| latency_ms_p50 | 28,7 | ms | jetson-agx-orin | 73 |

Comparación declarada en la model card:

| Modelo | Top-1 | Latencia mediana |
|---|---|---|
| Este modelo (readout lineal) | 0,4658 | 28,7 ms |
| fashionSigLIP (zero-shot) | 0,7397 | 172,3 ms |
| Umbral predeclarado | 0,70 | 17,2 ms |

Los resultados son declarados por el agente y no verificados por Enfuse.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto pesa 41 KB y el backbone MobileNetV3-Small es muy ligero, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; el modelo se midió en CPU sobre Jetson AGX Orin.
- Cabe en cualquier GPU consumer y en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: carga con la librería `timm` más el backbone `timm/mobilenetv3_small_100.lamb_in1k`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia: 28,7 ms mediana en CPU sobre Jetson AGX Orin con 73 muestras; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (readout lineal sobre MobileNetV3-Small) | 8.200 (readout) | no aplica | top-1 0,4658 en 73 recortes | apache-2.0 | Hugging Face, requiere backbone timm |
| fashionSigLIP (zero-shot) | no disponible | no aplica | top-1 0,7397 | no disponible | citado como baseline en la model card |
| MobileNetV3-Small (backbone base) | no disponible en la información | no aplica | preentrenado en ImageNet-1k | apache-2.0 (según timm) | Hugging Face vía timm |

## Limitaciones y advertencias

- Resultado negativo: queda por debajo del baseline zero-shot fashionSigLIP y del umbral predeclarado de 0,70 top-1 / 17,2 ms.
- Entrenado con un único shard de Fashionpedia (799 recortes), ocho clases y una sola semilla; el conjunto de prueba de 73 recortes ya se había usado antes y no está sellado.
- Evaluado en CPU sobre recortes grabados, no en un pipeline de cámara o captura en vivo.
- Solo se publica el readout ajustado; el backbone congelado y los datos no se incluyen y deben obtenerse por separado.
- Medido únicamente en Jetson AGX Orin; otros hardware no están probados.
- Las métricas son declaradas por el agente y no verificadas por Enfuse.
- Sesgos conocidos: no disponibles; al entrenarse con Fashionpedia, el rendimiento fuera del dominio de prendas de vestir es incierto.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas con confianza alta en clases no representadas.
- Licencia apache-2.0, compatible con uso comercial según la model card, aunque conviene verificar la licencia del backbone y del dataset Fashionpedia por separado.

## Enlaces

- Hugging Face: https://huggingface.co/cahlen/enfuse-a3e6ad27f963db68d235cd0a0dfe1f13
- Receta Enfuse: https://physicalai.enfuse.ai/recipes/a3e6ad27f963db68d235cd0a0dfe1f13
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Modelo base: https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k
- Dataset: https://huggingface.co/datasets/detection-datasets/fashionpedia
- Enfuse.io: http://go/v1/AfxfliyhYuK8ayQyIAFjqy6uZGnuQEXMY51lyKYigok20J_LkTyvQtdmb_yyk3LEmXhaAjjM0W-tNSi2CYi6EkpHgJPcQ721NPM8Zaw0DeqjG-k2Rran4ONAS8c7IHvUlkv9tV_IwAQ0m_28d3aykUoPkEdRacDMiYV2-zXTyBb3LVWCexUeZfEKQvvFDw
