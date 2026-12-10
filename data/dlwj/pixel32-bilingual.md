# dlwj/pixel32-bilingual

## Resumen

Pixel32 Bilingual es una familia de generadores de pixel-art de 32×32 píxeles con canal alfa (RGBA) desarrollada por el usuario dlwj, entrenada desde cero sobre Google Colab y publicada bajo licencia Apache-2.0. El modelo resuelve un nicho muy concreto: generar sprites y assets de pixel-art transparentes a partir de prompts en inglés y chino simplificado, con la particularidad de que la inferencia completa se ejecuta en el navegador mediante ONNX y WebGPU, sin servidores ni GPU remota.

La versión recomendada, `v3_reflow/`, es un transformer de difusión (DiT) de 50,7 millones de parámetros que opera en espacio de píxeles continuo OKLab + alfa mediante flow matching. Sustituye a la generación anterior basada en difusión discreta de tokens (107M parámetros) y consigue mejor calidad con la mitad de parámetros, un 47 % menos de peso INT8 y solo 4 pasadas de modelo en lugar de 32. El checkpoint INT8 ONNX ocupa 60,15 MB, lo que lo hace viable en navegadores de consumo.

El modelo parte del codificador de texto congelado `google/siglip2-base-patch16-224` (contexto de 64 tokens) y está pensado para desarrolladores que necesitan generar sprites pixel-art localmente, con privacidad total y sin dependencia de APIs. Su relevancia actual radica en demostrar que la generación de imágenes por difusión puede ejecutarse íntegramente en el cliente con un presupuesto de memoria mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flow matching en espacio de píxeles OKLab + alfa (PixFlow32), con codificador de texto SigLIP-2 congelado |
| Parametros totales | 50,7 M (v3 Reflow y v3 Teacher); 107 M en versiones v2/v2.1 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto (max_length del codificador SigLIP-2) |
| Tipos de cuantizacion | INT8 por canal (68 MatMul con DequantizeLinear), FP16, FP32 (PyTorch EMA) |
| Idiomas soportados | inglés (en) y chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Opset 18, INT8 y FP16), PyTorch `.pt` (EMA), JSON para embeddings de preset |

## Arquitectura y entrenamiento

La versión v3 sustituye el modelo de difusión discreta sobre tokens (Hourglass MDLM de 107M) por un Diffusion Transformer continuo de 50,7M que modela directamente el estado de píxel premultiplicado `(L, a, b, alpha)` en espacio OKLab, normalizado con `center=[0.5, 0, 0]` y `scale=[0.5, 0.35, 0.35]`. El entrenamiento parte de ruido `N(0, I)` en `t=0` y aprende un campo de velocidad (flow matching) condicionado por el `last_hidden_state` y el `pooler_output` de SigLIP-2, inyectados vía cross-attention con una máscara booleana de tokens válidos.

El pipeline de destilación es el elemento técnico más destacable: primero se entrena un teacher con sampler Euler de 16 pasos y CFG 3.5, y después se aplica Rectified Flow (Reflow) en una sola etapa sobre 200 000 pares teacher (2 millones de vistas) para enderezar las trayectorias. El resultado es un student de 4 pasadas, sin CFG (condicional 1×), que con sampler Midpoint 2s alcanza una cosine de endpoint de 0,9986 frente al teacher FP32 a 4 pasos y 0,99998 a 8 pasos. La decodificación incluye conversión OKLab → sRGB y una proyección de paleta de 20 medoides ponderada por frecuencia para obtener paletas nítidas propias del pixel-art.

## Capacidades

- Generación de imágenes pixel-art de 32×32 píxeles con transparencia (canal alfa real, no fondo simulado).
- Text-to-image condicionado por prompt en inglés y chino simplificado.
- Salida en formato RGBA con paleta limitada a 20 colores mediante proyección de medoides.
- Ejecución 100 % local en navegador mediante ONNX Runtime Web y WebGPU.
- Inferencia con 4 pasadas de modelo (sampler Midpoint 2s) sin classifier-free guidance.
- Presets de embeddings precalculados (41 presets EN + ZH) para generación reproducible.
- Integración por contrato ONNX documentado: entradas `z`, `t`, `text`, `pooled`, `text_mask`, `tier`; salida `velocity`.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vídeo).

## Casos de uso

- Generación de sprites para videojuegos indie: el modelo produce assets de 32×32 con alfa listos para motores 2D, y su licencia Apache-2.0 permite incorporarlos a proyectos comerciales sin restricciones de atribución adicionales.
- Herramienta de creación en navegador: al ejecutarse vía ONNX/WebGPU con un checkpoint INT8 de 60 MB, se puede integrar en un editor web de pixel-art sin backend, manteniendo la privacidad del usuario y sin costes de GPU.
- Prototipado rápido de assets en pipelines de diseño: los 4 pasos de inferencia y el tamaño reducido permiten generar variantes en bucle para explorar direcciones visuales antes de encargar arte final a un artista.
- Localización bilingüe de prompts: equipos que trabajan en inglés y chino pueden usar el mismo modelo con prompts en ambos idiomas, útil para estudios con equipos distribuidos o para productos con audiencias en ambos mercados.
- Generación de iconos y tilesets: la salida RGBA de 32×32 encaja en tilesets de mapas, iconos de inventario y elementos de UI de juegos retro, con paleta controlada de 20 colores que facilita la coherencia visual.
- Investigación en modelos generativos pequeños: sirve como banco de pruebas reproducible para técnicas de Reflow, destilación de samplers y cuantización INT8 en ONNX, con checkpoints teacher y student publicados para comparar.
- Aplicaciones educativas offline: al no requerir conexión ni GPU dedicada, puede desplegarse en entornos con recursos limitados o sin acceso a servicios en la nube.

## Benchmarks y rendimiento

La model card incluye una evaluación estandarizada de 3 semillas sobre prompts no vistos en inglés, `val_unseen` y chino. Las métricas son cosine de similitud (mayor es mejor):

| Modelo | Prefijo | Arquitectura / Params | ONNX INT8 | Pasadas (CFG) | Cos 3s Comp | Cos EN (Top-1) | Cos VU | Cos CN (Top-1) |
|---|---|---|---|---|---|---|---|---|
| Pixel32 v3 Teacher | `v3_teacher/` | 50,7M OKLab Flow | 102,0 MB (FP16) | 32 (Euler 16s, CFG 3.5) | 0,1900 | 0,1997 (100 %) | 0,1903 | 0,1800 (95,8 %) |
| Pixel32 v3 Reflow (por defecto) | `v3_reflow/` | 50,7M OKLab Reflow | 60,2 MB | 4 (Midpoint 2s, 1× cond) | 0,1852 | 0,1978 (100 %) | 0,1820 | 0,1757 (95,8 %) |
| Pixel32 v2.1 Teacher | `v2_1/` | 107M Discrete MDLM | — | 32 (16s, CFG 3.5) | 0,1839 | — | — | — |
| Pixel32 v2.1 Turbo | `v2_1/` | 107M Discrete MDLM | 113,5 MB | 12 (12s min_p, 1× cond) | 0,1763 | — | — | — |
| Pixel32 v2 Turbo | `v2/` | 107M Discrete MDLM | 113,5 MB | 8 (8s fg_conf, 1× cond) | 0,1711 | 0,1795 | 0,1712 | 0,1627 |
| Pixel32 v1 (original) | `onnx/` | 48,4M Discrete MDLM | 53,5 MB | 32 (16s, CFG 3.0) | — | 0,1991* | — | 0,1679* |

\*Los valores de v1 provienen de una evaluación original de 1 semilla (Gate 3, 16 vías); las filas v2–v3 usan el mismo benchmark estandarizado de 3 semillas.

Además, la model card reporta fidelidad de cuantización: el student INT8 alcanza cosine de endpoint de 0,9986 a 4 pasos y 0,99998 a 8 pasos frente al teacher PyTorch FP32; el FP16 alcanza 0,9999998 a 4 pasos. No se han publicado resultados en benchmarks estándar de la literatura (MMLU, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el student INT8 (60,15 MB de pesos + activaciones y codificador de texto INT8 de 133 MB); el teacher FP16 requiere aproximadamente 250-300 MB.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para el despliegue en navegador; para despliegue servidor, GPU consumer básica (GTX 1060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer, incluida gráfica integrada, y en navegadores de escritorio y portátiles modernos con WebGPU habilitado.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) para navegador, ONNX Runtime nativo, y PyTorch para los pesos EMA del teacher/student.
- Latencia y throughput: no se han publicado cifras concretas de latencia en la información disponible; la model card enfatiza las 4 pasadas de modelo como métrica de coste computacional frente a las 32 del teacher.

## Comparativa con modelos similares

| Modelo | Params | Contexto texto | Resolución | Licencia | Despliegue |
|---|---|---|---|---|---|
| Pixel32 v3 Reflow | 50,7 M | 64 tokens | 32×32 RGBA | Apache-2.0 | ONNX / WebGPU en navegador |
| Pixel32 v2.1 Turbo | 107 M | 64 tokens | 32×32 RGBA | Apache-2.0 | ONNX / WebGPU en navegador |
| Pixel32 v1 | 48,4 M | 64 tokens | 32×32 RGBA | Apache-2.0 | ONNX / WebGPU en navegador |

No se dispone en la información proporcionada de comparaciones con otros generadores de pixel-art de la literatura (por ejemplo, modelos de difusión de propósito general adaptados a pixel-art), por lo que la comparativa se limita a las versiones de la propia familia. No disponible para alternativas externas.

## Limitaciones y advertencias

- Resolución fija de 32×32 píxeles: no es un modelo de propósito general, sino un generador de sprites de muy baja resolución.
- Contexto de texto limitado a 64 tokens y prompts en minúsculas; prompts largos o complejos se truncan.
- Solo soporta inglés y chino simplificado; otros idiomas degradan la calidad de forma no documentada.
- Riesgo de alucinación visual: la evaluación mide similitud coseno, no fidelidad semántica exacta; los prompts ambiguos pueden producir sprites que no correspondan a la descripción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base SigLIP-2 (`google/siglip2-base-patch16-224`) tiene su propia licencia que conviene revisar antes de redistribuir el codificador de texto.
- El contrato ONNX exige seguir la regla de enmascaramiento de SigLIP-2 (pasar solo `input_ids` al codificador y la máscara booleana a PixFlow32); un uso incorrecto degrada la salida sin error explícito.
- El repositorio ocupa 91,8 GB, aunque los artefactos de inferencia son pequeños; conviene descargar solo los archivos necesarios.
- No se han publicado evaluaciones con métricas estándar de generación de imágenes (FID, CLIP score), lo que dificulta la comparación objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/pixel32-bilingual
- Demo en navegador (Space): https://huggingface.co/spaces/dlwj/pixel32-bilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/pixel32-bilingual-dataset
- Codificador de texto base: https://huggingface.co/google/siglip2-base-patch16-224
