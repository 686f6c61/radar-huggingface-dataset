# ming0531/ForceEdit-GLM-Image

## Resumen

ForceEdit-GLM-Image es un adaptador LoRA de rango 16 (31 MB) desarrollado por ming0531 que se aplica sobre el modelo base zai-org/GLM-Image, una arquitectura híbrida de generación y edición de imágenes que combina un componente autorregresivo (AR) de 9B parámetros con un transformer de difusión (DiT) de 7B. El adaptador implementa la técnica Debiased Self-Forcing (DSF) descrita en el artículo ForceEdit (arXiv:2612.16323) y está orientado a edición de imágenes multi-turno, es decir, cadenas largas de instrucciones de edición sucesivas sobre una misma imagen sin degradación acumulativa.

El problema que resuelve es la deriva acumulativa en edición iterativa: cuando se aplican muchas ediciones consecutivas, los métodos convencionales degradan la fidelidad respecto a la imagen original. ForceEdit combina perturbación de tokens AR con PAB (perturbation-based anchoring) sobre flujo y KV para mantener la coherencia a lo largo de cientos de turnos. Según la model card, el adaptador eleva el PSNR en LME-15 de 21,94 dB a 34,17 dB y sostiene métricas estables hasta 200 turnos (LPIPS 0,0024; CLIP-I 0,9969).

Es relevante porque extiende ForceEdit a arquitecturas híbridas AR+DiT a resolución nativa 1024×1024 trabajando en 16 pasos de muestreo, con una latencia declarada de 55,6 s por edición. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB (el LoRA ocupa 31 MB según la model card).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida AR + DiT (9B autorregresivo + 7B transformer de difusión), adaptador LoRA rango 16 sobre GLM-Image |
| Parámetros totales | 9B (AR) + 7B (DiT) en el modelo base; adaptador LoRA de 31 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta cadenas de hasta 200 turnos de edición según la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors, librería diffusers) |

## Arquitectura y entrenamiento

El adaptador se monta sobre GLM-Image, un modelo híbrido que combina un componente autorregresivo de 9B parámetros con un DiT de 7B parámetros que opera mediante rectified flow. ForceEdit introduce Debiased Self-Forcing (DSF) con rango 16, aplicando perturbación sobre los tokens AR discretos junto con un esquema PAB que mezcla anclaje en el espacio KV y en el flujo de difusión. El resultado es un LoRA que se aplica en 16 pasos de muestreo a resolución nativa 1024×1024 con escala recomendada de 1,00.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se especifica que el adaptador se entrena con anclaje de tokens AR discretos y PAB combinado KV/flow, y que el modo "PAB only" es libre de entrenamiento (train-free), mientras que DSF requiere el ajuste LoRA. La innovación principal es la estabilización de la edición multi-turno a largo plazo, mitigando la acumulación de error que degrada los métodos de edición iterativa convencionales.

## Capacidades

- Edición de imágenes multi-turno: mantiene la fidelidad de la imagen original a lo largo de cadenas de hasta 200 turnos sucesivos de edición.
- Edición guiada por instrucciones en lenguaje natural sobre una imagen de entrada (pipeline image-to-image).
- Resolución nativa de trabajo 1024×1024, sin reescalado intermedio.
- Muestreo eficiente en 16 pasos mediante rectified flow.
- Anclaje de tokens AR discretos y PAB combinado (KV y flujo) para preservar identidad y estructura.
- Compatibilidad con la librería diffusers y con el ecosistema del modelo base zai-org/GLM-Image.
- No se documentan capacidades de tool calling, agentes, visión general o audio; el modelo está especializado exclusivamente en edición de imagen.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: aplicar una secuencia larga de retoques (fondo, iluminación, color, encuadre) sobre una foto de catálogo manteniendo la identidad del artículo gracias a la estabilidad multi-turno del adaptador.
- Postproducción fotográfica por pasos: un fotógrafo puede encadenar decenas de instrucciones de ajuste sobre un retrato en 1024×1024 sin que la imagen derive, apoyándose en las métricas de LPIPS y CLIP-I sostenidas hasta 200 turnos.
- Generación de variantes de material gráfico: partiendo de una imagen base, producir versiones sucesivas para campañas o pruebas A/B, aprovechando el pipeline image-to-image y los 16 pasos de muestreo.
- Flujos de trabajo creativos conversacionales: integrar el LoRA en una interfaz donde el usuario refina una imagen mediante diálogo continuo, con la latencia declarada de 55,6 s por edición como referencia.
- Investigación en edición de imágenes: reproducir los experimentos del artículo ForceEdit sobre arquitecturas híbridas AR+DiT y comparar frente a métodos como Emu Edit, FreqEdit o VAE-LFA.
- Anclaje de identidad en series de imágenes: mantener la coherencia visual de un personaje u objeto a lo largo de múltiples ediciones encadenadas, útil en preproducción audiovisual o ilustración.
- Evaluación de robustez de modelos de edición: emplear el escenario de estrés de 200 turnos como banco de pruebas para medir deriva acumulativa en pipelines propios.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre zai-org/GLM-Image con 16 pasos y recodificación de píxeles:

| Método | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 21,94 | 0,2045 | 9,35 | 0,7024 | 0,3932 | 0,9909 | — | 57,9 s |
| Emu Edit (CVPR24) | 26,89 | 0,1336 | 6,32 | 0,5687 | 0,6672 | — | 3,25 / — | 57,9 s |
| VAE-LFA (2026.05.07) | 21,18 | 0,2441 | 12,12 | 0,8916 | 0,3870 | — | 1,75 / — | 57,9 s |
| FreqEdit (CVPR26) | 23,16 | 0,1713 | 8,63 | 0,8950 | 0,4682 | — | 2,75 / — | 57,9 s |
| DSF only | 22,25 | 0,1964 | 8,79 | — | — | — | — | 58,5 s |
| PAB only (train-free) | 36,19 | 0,1221 | 7,46 | — | — | — | — | 58,3 s |
| ForceEdit (Ours) | 34,17 | 0,1085 | 7,00 | 0,0024 | 0,9969 | 0,0875 | 5,00 / 5,00 | 55,6 s |

## Requisitos de hardware

- El adaptador LoRA ocupa 31 MB, pero requiere cargar el modelo base GLM-Image completo (9B AR + 7B DiT), por lo que la VRAM necesaria la determina el modelo base, no el adaptador.
- No se especifica en la información disponible la VRAM exacta requerida para inferencia a 1024×1024; debe consultarse la documentación de zai-org/GLM-Image.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo base (16B parámetros combinados) se requiere hardware de gama alta tipo A100/H100, aunque no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería diffusers; el repositorio enlaza a un Space de demostración y a código en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión).
- Latencia declarada: 55,6 s por edición en la configuración de referencia (16 pasos, 1024×1024). No se aportan datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-GLM-Image (este) | LoRA sobre híbrido AR+DiT | 31 MB (base 9B+7B) | 1024×1024 | apache-2.0 | Hugging Face |
| Emu Edit (CVPR24) | Edición por instrucciones | no disponible | no disponible | no disponible | paper CVPR24 |
| FreqEdit (CVPR26) | Edición por instrucciones | no disponible | no disponible | no disponible | paper CVPR26 |
| VAE-LFA (2026.05.07) | Edición por instrucciones | no disponible | no disponible | no disponible | referencia en model card |

Los tres comparadores aparecen únicamente como líneas base en la tabla de benchmarks de la model card; no se dispone de sus especificaciones técnicas ni de sus licencias en la información proporcionada.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11); se trata de una publicación muy reciente y sin validación comunitaria.
- El tamaño del repo figura como 0,0 GB, lo que puede indicar que los pesos no están subidos o que la información de Hugging Face no refleja el contenido real; conviene verificar antes de usarlo.
- La model card no documenta sesgos conocidos, comportamiento multilingüe ni riesgos de alucinación específicos.
- No se detalla el dataset de entrenamiento, lo que impide evaluar la cobertura de dominios y estilos.
- La licencia apache-2.0 se declara para el adaptador, pero el uso comercial depende también de la licencia del modelo base zai-org/GLM-Image, que debe verificarse por separado.
- La latencia de 55,6 s por edición limita su uso en aplicaciones interactivas en tiempo real.
- Los benchmarks proceden exclusivamente de la model card del autor; no se han replicado de forma independiente.
- Requiere cargar el modelo base completo (16B parámetros combinados), lo que condiciona los requisitos de hardware pese al reducido tamaño del LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ming0531/ForceEdit-GLM-Image
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Artículo (arXiv): https://arxiv.org/abs/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Colección ForceEdit en Hugging Face: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model Zoo ForceEdit (11 backbones): https://huggingface.co/ming0531/ForceEdit
- Código en GitHub: https://github.com/ming053l/ForceEdit
