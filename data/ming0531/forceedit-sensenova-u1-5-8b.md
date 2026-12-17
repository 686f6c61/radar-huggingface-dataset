# ming0531/ForceEdit-SenseNova-U1.5-8B

## Resumen

ForceEdit-SenseNova-U1.5-8B es un adaptador LoRA de rango 16 (194 MB) desarrollado por ming0531 sobre el modelo base SenseNova-U1.5-8B-MoT, un editor de imágenes unificado y libre de VAE (VAE-free) basado en un Mixture-of-Transformers (MoT) que opera directamente en parches de píxel. El adaptador implementa la técnica Debiased Self-Forcing (DSF) descrita en el paper ForceEdit (arXiv:2612.16323), orientada a escalar la edición multi-turno de imágenes hasta 1.000 ediciones consecutivas activas (ActiveEdit-1000) manteniendo latencia y VRAM constantes.

El problema que resuelve es la degradación acumulativa típica de los editores multi-turno: los enfoques con caché KV creciente (como MT Forcing) o los métodos de guiado por cola (TailSteer) acumulan errores y aumentan el coste computacional con cada turno. ForceEdit mantiene 1,09 s por turno y 33,3 GiB de VRAM sin caché creciente, con una adherencia del 100 % dentro de caja en ActiveEdit-1000.

Es relevante porque demuestra que un LoRA pequeño sobre un modelo MoT sin VAE puede superar a alternativas más lentas y con mayor huella de memoria en tareas de edición iterativa, con licencia Apache 2.0 y solo 8 pasos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) VAE-free sobre parches de píxel; adaptador LoRA de rango 16 con Debiased Self-Forcing (DSF) |
| Parametros totales | 8B (modelo base SenseNova-U1.5-8B-MoT); adaptador LoRA de 194 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (edición multi-turno hasta 1.000 turnos activos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors + lora_meta.json) |

## Arquitectura y entrenamiento

El modelo base SenseNova-U1.5-8B-MoT es un editor de imágenes unificado de tipo Mixture-of-Transformers que prescinde del VAE y trabaja directamente en parches de píxel (pixel-patch MoT). Sobre él, ForceEdit aplica un LoRA de rango 16 entrenado con Debiased Self-Forcing (DSF), una variante de self-forcing que corrige el sesgo acumulado en cadenas largas de edición. La inferencia se realiza en 8 pasos con rectified flow y re-codificación en espacio de píxel (pixel re-encoding) junto con pixel-space PAB.

El entrenamiento se documenta en el paper ForceEdit (arXiv:2612.16323, 2026) de Lee, Chang, Li, Liu y Hsu. No se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO. La innovación destacable es la capacidad de mantener latencia y VRAM constantes (1,09 s/turno, 33,3 GiB) sin caché creciente, frente a MT Forcing con caché FIFO8 y TailSteer con 50 pasos.

## Capacidades

- Edición de imágenes multi-turno iterativa, escalable hasta 1.000 ediciones consecutivas activas (ActiveEdit-1000).
- Edición guiada por instrucciones en espacio de píxel sin VAE (VAE-free).
- Generación en 8 pasos mediante rectified flow.
- Adherencia dentro de caja del 100 % en ActiveEdit-1000 según la model card.
- Integración con la librería diffusers y pipeline image-to-image.
- Soporte de LoRA con escala recomendada de 1,00.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: refinar imágenes de catálogo con múltiples instrucciones sucesivas (cambiar fondo, ajustar color, eliminar objetos) manteniendo coherencia visual gracias a la edición multi-turno de hasta 1.000 turnos con latencia constante.
- Retoque fotográfico por lotes: aplicar cadenas de ediciones sobre fotografías con 8 pasos de inferencia y 1,09 s por turno, adecuado para pipelines de procesado masivo.
- Prototipado creativo en estudios de diseño: explorar variaciones sucesivas de una imagen base con instrucciones encadenadas sin degradación acumulativa.
- Edición interactiva en aplicaciones web: el Space de demostración en Hugging Face permite probar la edición multi-turno en tiempo real con coste de VRAM estable (33,3 GiB).
- Generación de variaciones controladas para investigación en visión por computador: usar el adaptador como referencia reproducible en experimentos de edición multi-turno con licencia Apache 2.0.
- Integración en pipelines de aumentación de datos: generar versiones editadas de imágenes de entrenamiento de forma iterativa y controlada, con adherencia dentro de caja del 100 % en cadenas largas.

## Benchmarks y rendimiento

Resultados publicados en la model card para SenseNova-U1.5-8B-MoT con 8 pasos y re-codificación de píxel:

| Metodo | Pasos | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | A&P PSNR@10 ↑ | A&P COA@10 ↑ | T200 CLIP-I ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 8 | 29,47 | 0,0496 | 3,73 | 16,17 | — | 0,2435 | 1,09 s |
| TailSteer | 50 | 27,06 | 0,0910 | 5,24 | — | — | — | 5,91 s (5,4×) |
| MT Forcing (FIFO8 KV) | 8 | 25,39 | 0,0824 | 4,55 | 26,13 | 10,10 % | — | 1,33 s (1,2×) |
| ForceEdit (Ours) | 8 | 43,82 | 0,0051 | 0,88 | 29,15 | 78,00 % | 0,9804 | 1,09 s (1,0×) |

## Requisitos de hardware

- VRAM estimada: 33,3 GiB en inferencia según la model card (constante a lo largo de la cadena de edición).
- GPU recomendadas: no se especifican modelos concretos; 33,3 GiB excede la VRAM de una RTX 4090 (24 GB), por lo que se requiere una GPU de clase profesional como A100 (40/80 GB), H100 (80 GB) o L40S (48 GB).
- No cabe en GPU de consumo estándar (RTX 4090, 3090) sin cuantización o técnicas de ahorro de memoria no documentadas.
- Opciones de despliegue: librería diffusers con pipeline image-to-image; el repositorio GitHub incluye scripts/train_sensenova.py y forceedit/pab.py para la re-codificación de píxel y el PAB en espacio de píxel. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 1,09 s por turno, constante a lo largo de la cadena de edición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / turnos | Rendimiento (LME-15 PSNR) | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForceEdit-SenseNova-U1.5-8B | 8B + LoRA 194 MB | Hasta 1.000 turnos activos | 43,82 | 1,09 s/turno | Apache 2.0 | Hugging Face, GitHub, Space |
| Vanilla SenseNova-U1.5-8B-MoT | 8B | No disponible | 29,47 | 1,09 s | Apache 2.0 (base) | Hugging Face |
| MT Forcing (FIFO8 KV) | 8B | Caché FIFO8 | 25,39 | 1,33 s/turno | no disponible | no disponible |
| TailSteer | 8B | No disponible | 27,06 | 5,91 s/turno | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo de edición de imágenes, el riesgo se traduce en ediciones no fieles a la instrucción, aunque los benchmarks muestran alta adherencia dentro de caja.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; las instrucciones de edición se asumen en inglés por los benchmarks publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SenseNova-U1.5-8B-MoT debe verificarse por separado.
- Caveats para producción: es obligatorio ejecutar con re-codificación en espacio de píxel (pixel re-encoding) y pixel-space PAB; no hacerlo produce resultados incorrectos. La escala de LoRA recomendada es 1,00. El requisito de 33,3 GiB de VRAM limita el despliegue a GPUs profesionales.
- El adaptador tiene solo 97 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-SenseNova-U1.5-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Project Page: https://ming053l.github.io/ForceEdit/
- Space (demo): https://huggingface.co/spaces/ming0531/ForceEdit
- Colección HF: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- GitHub: https://github.com/ming053l/ForceEdit
- Model Zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
