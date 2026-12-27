# heyanzhuo/kandinsky-sr-pyramid-tae

## Resumen

`heyanzhuo/kandinsky-sr-pyramid-tae` es un decodificador VAE ligero en formato ONNX (con soporte para el backend QNN de Qualcomm) pensado como sustituto directo ("drop-in replacement") de `taef1_dec_576x704.bin` en el decodificador del VAE de FLUX. El autor, `heyanzhuo`, lo entrena mediante destilación de características en 4 etapas contra el decodificador completo del VAE de FLUX (`49.55M` parámetros), reduciendo el tamaño a `6.28M` parámetros, es decir, aproximadamente un 87 % menos.

La arquitectura se denomina `pyramid_tae` y emplea canales `[256, 192, 96, 48]`. El entrenamiento añade pérdidas LPIPS específicas sobre rostro y tiras de doble ojo, además de una adaptación latente de estudiante del 50 % sobre un modelo base de `0.75B`. El resultado reportado es de `32.60 dB` de PSNR y `0.08073` de LPIPS en validación frente al decodificador completo de FLUX.

Su relevancia radica en el despliegue en dispositivos con presupuesto de cómputo muy limitado: un repo de `0.1 GB`, etiquetas `onnx` y `qnn`, y una licencia `other` propia del ecosistema FLUX. Las cifras de uso en Hugging Face son mínimas (3 descargas, 0 likes) y el modelo es muy reciente (creado y actualizado el 27 de diciembre de 2026), por lo que debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `pyramid_tae` (decodificador VAE convolucional en piramide), canales `[256, 192, 96, 48]` |
| Parametros totales | 6.28M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision / decodificador latente) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; soporte QNN en tags) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | other (licencia personalizada; consultar la del proyecto FLUX) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un decodificador VAE convolucional con estructura piramidal de cuatro niveles de canales (`256`, `192`, `96` y `48`), con `6.28M` parámetros, frente a los `49.55M` del decodificador completo del VAE de FLUX (`FLUX-Dec`). Se emplea como reemplazo del fichero `taef1_dec_576x704.bin`, es decir, decodifica latentes de FLUX a imágenes de resolución `576x704` (y compatible en el pipeline del TAE de FLUX).

El entrenamiento se realizó con destilación de características en 4 etapas contra el decodificador completo de FLUX, combinando tres señales adicionales: pérdidas LPIPS sobre rostro, pérdidas LPIPS sobre tiras de doble ojo y una adaptación latente de estudiante del 50 % sobre un modelo de `0.75B`. El autor reporta `12` épocas y `22 488` pasos con batch de 16, sobre una `NVIDIA A100 80GB PCIe`, con un tiempo total de entrenamiento de `420.5 min`. No se detalla en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO (no aplicables en un decodificador de imagen).

## Capacidades

- Decodificación de latentes FLUX a imágenes de alta resolución (salida esperada en el rango `576x704`) como sustituto del decodificador VAE estándar de FLUX.
- Superresolución implícita vía decodificación latente de alta calidad, con foco especial en fidelidad de rostro y ojos (pérdidas LPIPS dedicadas).
- Ejecución en formato ONNX, con etiquetas que apuntan a soporte del backend QNN de Qualcomm para aceleración en NPU.
- Decodificación rápida: `6.28M` parámetros frente a `49.55M` del decodificador original, con una huella de repo de `0.1 GB`.
- Sin capacidades de texto, visión por comprensión, tool calling, agentes ni multilingüismo: es un componente puramente de imagen.
- No se indica si soporta "thinking mode" ni otras capacidades de razonamiento (no disponible).

## Casos de uso

- **Generación de imágenes en móvil o edge con NPU Qualcomm**: al exportarse en ONNX y estar etiquetado con `qnn`, puede integrarse en pipelines de inferencia on-device con FLUX latente, reduciendo el coste del decodificador un ~87 % en parámetros.
- **Aceleración de pipelines de difusión FLUX**: sustituir `taef1_dec_576x704.bin` por este decodificador en un pipeline existente para bajar el tiempo de decodificación final de imagen sin cambiar el resto de la pila.
- **Prototipado rápido en local**: con solo `0.1 GB` de pesos, permite iterar en máquinas de escritorio sin cargar el decodificador completo de FLUX.
- **Generación de retratos y avatares**: las pérdidas LPIPS específicas de rostro y ojos aumentan la fidelidad perceptual en caras, útil en aplicaciones de avatar o fotografía generativa.
- **Servicios de superresolución sobre latentes**: al interpretarse como modelo de super-resolution en los tags, encaja en flujos que reconstruyen detalles finos a partir de latentes comprimidos.
- **Investigación sobre destilación de VAE**: como ejemplo reproducible de destilación de características en 4 etapas con `6.28M` frente a `49.55M` parámetros, es útil como baseline en estudios de compresión de decodificadores.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Val PSNR vs Full FLUX-Dec | 32.60 dB | Decodificador completo FLUX (`49.55M`) |
| Val LPIPS vs Full FLUX-Dec | 0.08073 | Decodificador completo FLUX (`49.55M`) |
| Val Student-Latent LPIPS | 0.10991 | Adaptación latente de estudiante (50 %, `0.75B`) |
| Parámetros | 6.28M | vs 49.55M del decodificador completo |
| Entrenamiento | 12 épocas / 22 488 pasos (batch 16) | A100 80GB PCIe |
| Tiempo de entrenamiento | 420.5 min | A100 80GB PCIe |

No se han publicado resultados de benchmarks adicionales (por ejemplo, FID, CLIP-I o comparativas frente a otros decodificadores) en la información disponible.

## Requisitos de hardware

- El modelo tiene `6.28M` parámetros y un repo de `0.1 GB` en ONNX: la inferencia cabe holgadamente en cualquier GPU de consumo, incluso en CPU o NPU.
- VRAM estimada: no disponible de forma explícita; con pesos en ONNX de ~0.1 GB y salida `576x704`, el pico de memoria activa queda muy por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: `NVIDIA A100 80GB PCIe` es la plataforma usada en entrenamiento; para inferencia cualquier GPU moderna (RTX 3060 o superior) es suficiente. El tag `qnn` indica intención de ejecución en NPU Qualcomm (Snapdragon).
- Opciones de despliegue: runtime ONNX (ONNX Runtime, TensorRT), backend QNN; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un decodificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `heyanzhuo/kandinsky-sr-pyramid-tae` | 6.28M | Decodificador VAE `pyramid_tae` | ONNX | other | Sustituto de `taef1_dec_576x704.bin` |
| Decodificador completo FLUX (`FLUX-Dec`) | 49.55M | Decodificador VAE | no disponible | FLUX (other) | Referencia de destilación, `32.60 dB` PSNR frente a él |
| `taef1_dec_576x704.bin` | no disponible | Decodificador TAE de FLUX | binario | FLUX (other) | Fichero reemplazado por este modelo |

No se dispone de información sobre otros decodificadores VAE comparables en las fuentes proporcionadas.

## Limitaciones y advertencias

- Licencia `other`: hereda las restricciones del proyecto FLUX; no asumir uso comercial libre sin revisar los términos de la licencia original.
- Modelo experimental y sin validación comunitaria: 3 descargas y 0 likes; no hay evidencia pública de robustez en producción.
- Entrenado específicamente contra el decodificador completo de FLUX: puede degradarse con latentes fuera de la distribución de FLUX o resoluciones distintas de `576x704`.
- Al ser un decodificador VAE, puede introducir artefactos y pérdida de detalle en texturas finas, texto en imagen o estructuras geométricas complejas, no medidas en la model card.
- No se reportan sesgos de contenido; al ser un componente de imagen, los sesgos dependerán del modelo generador de latentes y de los datos de entrenamiento originales de FLUX.
- No apto para tareas de texto, razonamiento, código o agentes: es un componente de imagen.
- No se proporcionan datos de cuantización, latencia ni consumo energético en NPU, por lo que las cifras de despliegue en edge son desconocidas.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-pyramid-tae
- Repositorio FLUX (referencia del decodificador `taef1`): no disponible en la búsqueda
- Paper o blog de la destilación: no disponible en la búsqueda
- Demo o espacio asociado: no disponible en la búsqueda
