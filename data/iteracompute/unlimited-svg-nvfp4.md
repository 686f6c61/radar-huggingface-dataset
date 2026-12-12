# IteraCompute/Unlimited-SVG-NVFP4

## Resumen

Unlimited-SVG-NVFP4 es una cuantización de precisión mixta del modelo multimodal baidu/Unlimited-SVG, publicada por IteraCompute. El modelo original de Baidu es un sistema image-to-SVG construido sobre la arquitectura DeepSeek-VL2 / DeepSeek-OCR, con un encoder visual de alta resolución (2048×2048) que comprime la imagen a 1.024 tokens visuales y un decodificador de lenguaje de tipo Mixture-of-Experts. Su tarea principal es generar SVG estructurados y largos (más de 10.000 tokens) a partir de una imagen de entrada.

La aportación de esta versión es puramente de eficiencia: aplica cuantización NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits) mediante compressed-tensors, reduciendo el peso del checkpoint de 6,21 GiB en BF16 a 2,94 GiB, un 52,7 % menos. Mantiene en BF16 nativo el encoder visual completo (CLIP-L, SAM-ViT-B y proyector), las proyecciones de self-attention, los expertos compartidos, los routers y las normas, de modo que solo se cuantizan las matrices FFN y de expertos enrutados.

El resultado es un modelo desplegable en GPUs consumer de gama media-baja con arquitectura Blackwell (RTX 5070, 5080, 5090), con espacio para caché KV de 32K tokens. Está pensado para desarrolladores que necesitan vectorizar imágenes a SVG en local sin depender de APIs externas. Cuenta con unos 3.336 millones de parámetros totales y alrededor de 0,5B de parámetros activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (DeepSeek-VL2 / DeepSeek-OCR), encoder visual DeepEncoder + decodificador de lenguaje con 12 bloques y 11 capas MoE de 64 expertos enrutados |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token (según model card) |
| Longitud de contexto | 32K tokens de caché KV (según la model card); longitud de contexto nativa no especificada explícitamente |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque); tensores protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base sigue la familia DeepSeek-VL2 / DeepSeek-OCR: un encoder visual de doble rama (SAM-ViT-B para trazos y texto espacial a 1024×1024, más CLIP-L-14-224) con un proyector MLP que reduce la imagen de 2048×2048 a 1.024 tokens visuales, conectado a un decodificador de lenguaje de tipo transformer con atención completa en 12 bloques y 11 capas MoE con 64 expertos enrutados cada una. La cabeza de salida genera SVG estructurado, lo que exige coherencia de largo alcance sobre secuencias de más de 10.000 tokens.

Esta versión no reentrena el modelo: es una cuantización post-entrenamiento. Se cuantizan a NVFP4 las 2.115 matrices FFN y de expertos enrutados (capa 0 densa más 11 capas MoE × 64 expertos × 3 proyecciones), con escalas FP8-E4M3 por bloque y una escala global compartida alineada con vLLM para cada par gate_proj/up_proj. Se preservan en BF16 nativo el DeepEncoder completo, las proyecciones q/k/v/o de los 12 bloques de self-attention, los expertos compartidos, los routers, los embeddings, el lm_head y las normas, sumando 1,65 GiB de tensores protegidos. La fidelidad de la cuantización se reporta con un SQNR medio de 20,441 dB en las matrices MoE. No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de SVG estructurado y de gran longitud (más de 10.000 tokens) a partir de imágenes, incluyendo trazos vectoriales, tipografía y coordenadas precisas.
- Comprensión de imagen a texto (pipeline image-text-to-text) mediante el encoder visual de alta resolución.
- Reconocimiento de texto en imagen (OCR) heredado de la arquitectura DeepSeek-OCR.
- Razonamiento multimodal sobre documentos, diagramas e ilustraciones.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de mantener coherencia de largo alcance en secuencias SVG extensas gracias a la atención preservada en BF16 y a la caché KV de 32K.
- No se ha documentado soporte de tool calling, function calling ni comportamiento agéntico en la información disponible.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo convierte una imagen rasterizada en SVG editable con coordenadas exactas, adecuado para pipelines de diseño que necesitan activos vectoriales sin intervención manual.
- Digitalización de diagramas técnicos y esquemas: gracias al encoder SAM-ViT-B a 1024×1024 y a la coherencia sobre secuencias largas, puede reconstruir trazos finos y etiquetas de texto en SVG.
- Extracción de texto estructurado en documentos escaneados: la rama OCR permite reconocer tipografía pequeña y convertirla en texto vectorial, útil en digitalización de archivos.
- Generación de ilustraciones vectoriales para web: el SVG resultante es ligero y escalable, apropiado para sustituir imágenes raster en sitios con requisitos de rendimiento.
- Despliegue local en estaciones de trabajo con GPU consumer: con 2,94 GiB de pesos, cabe en tarjetas de 6-8 GB Blackwell, lo que permite vectorizar imágenes en local sin enviar datos a servicios externos.
- Prototipado de herramientas de diseño asistido: integración en editores gráficos que ofrezcan conversión imagen-a-SVG en tiempo real sobre hardware modesto.
- Investigación en generación de código estructurado: sirve como banco de pruebas para estudiar la coherencia de modelos MoE pequeños en secuencias de salida muy largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio en matrices MoE | 20,441 dB |
| Tamano del checkpoint BF16 (base) | 6,21 GiB |
| Tamano del checkpoint NVFP4 (este) | 2,94 GiB |
| Reduccion de memoria de pesos | 52,7 % |
| Tensores protegidos en BF16 | 1,65 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,94 GiB solo de pesos; con caché KV de 32K y overhead de runtime, la model card sitúa el despliegue práctico en GPUs de 6-8 GB o más.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5070, RTX 5080, RTX 5090) por el soporte nativo de NVFP4. En arquitecturas anteriores (Hopper, Ada, Ampere) el soporte de NVFP4 es limitado o requiere emulación.
- Cabe en GPU consumer: sí, en RTX 5070/5080/5090 y previsiblemente en modelos Blackwell de gama inferior con 6-8 GB.
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors. Para GPUs no Blackwell, la variante MXFP4 del mismo autor (IteraCompute/Unlimited-SVG-MXFP4) es la alternativa indicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-SVG-NVFP4 | ~3,34B totales, ~0,5B activos | 32K KV | NVFP4 W4A16, 2,94 GiB | MIT | Hugging Face, vLLM |
| baidu/Unlimited-SVG (BF16) | ~3,34B totales, ~0,5B activos | 32K KV | BF16, 6,21 GiB | MIT | Hugging Face |
| IteraCompute/Unlimited-SVG-MXFP4 | ~3,34B totales, ~0,5B activos | 32K KV | MXFP4, 2,87 GiB, SQNR 18,981 dB | MIT | Hugging Face, vLLM, Marlin, ROCm |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros sistemas image-to-SVG en la información proporcionada. La diferencia clave entre NVFP4 y MXFP4 es la fidelidad (20,441 dB frente a 18,981 dB) y la compatibilidad de hardware (NVFP4 requiere Blackwell; MXFP4 cubre también RTX 30-40 y Hopper vía Marlin, además de ROCm).

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización NVFP4 requiere hardware Blackwell para aprovecharse plenamente; en GPUs anteriores el rendimiento puede degradarse o no ser compatible.
- Riesgo de alucinación en la generación de SVG: coordenadas y trazos pueden ser incorrectos en imágenes complejas o con mucho detalle.
- La fidelidad de cuantización (20,441 dB) implica una pérdida no nula respecto al BF16; puede afectar a la precisión en trazos finos o tipografía pequeña, aunque el encoder visual se preserva íntegro.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base baidu/Unlimited-SVG, también MIT.
- Modelo con pocas descargas (44) y sin likes en el momento de la ficha; ecosistema de validación limitado.
- No hay información sobre sesgos específicos, datos de entrenamiento ni evaluaciones de seguridad.
- El modelo está orientado a una tarea muy concreta (image-to-SVG); no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-SVG-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante MXFP4: https://huggingface.co/IteraCompute/Unlimited-SVG-MXFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
