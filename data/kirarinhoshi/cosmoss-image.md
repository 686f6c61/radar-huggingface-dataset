# KirarinHoshi/COSMOSS-Image

## Resumen

COSMOSS-Image es un modelo de generación de imágenes texto-a-imagen desarrollado por KirarinHoshi, una cuantización y destilación de MOSS-Image-Base (OpenMOSS-Team) orientada a reducir drásticamente los requisitos de memoria. El modelo base emplea una arquitectura DiT (Diffusion Transformer) y en esta variante se sustituye el codificador de texto original de 9B parámetros (unos 18 GiB) por Qwen3.5-2B, con pesos de menos de 1 GiB en GPU, y se aplica destilación DMD para reducir el muestreo a 8 pasos.

El resultado es un modelo que cabe en 5,37 GiB de VRAM en su variante W4A8 (550A) y 11,17 GiB en la variante BF16 de 20 pasos (550W), frente a los aproximadamente 28,5 GiB del MOSS-Image-Base original. El autor reporta que la variante 550W supera al modelo base en su batería de evaluación bilingüe (80/128 frente a 64/128 en pruebas estrictas).

La relevancia actual radica en que permite generar imágenes de 1024x1024 en GPU de consumo (6 GB en adelante) con inferencia en C++/CUDA sin Python, ComfyUI, MLX para Apple Silicon y OpenVINO para Intel/AMD, además de soporte para plugins de conocimiento ("cartridges") de pocos cientos de KB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilacion DMD; codificador de texto Qwen3.5-2B |
| Parametros totales | no disponible (repo de 24,7 GB con 3 variantes; 550A 5,3 GB, 550C 6,7 GB, 550W 12 GB en disco) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; ventana del codificador de texto no especificada) |
| Tipos de cuantizacion | W4A8 (Lloyd-Max 4-bit en FFN, INT8 en las 42 proyecciones de atencion), INT8 completo, BF16, NVFP4 (solo RTX 50) |
| Idiomas soportados | zh, en (bilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo unico con DiT, codificador de texto, VAE y tokenizador integrados) |

## Arquitectura y entrenamiento

El modelo es una cuantización y post-entrenamiento sobre MOSS-Image-Base. La parte de generación es un Diffusion Transformer (DiT) que opera en el espacio latente de un VAE, con el texto condicionado mediante un codificador Qwen3.5-2B en lugar del codificador de 9B original. La variante 550W mantiene el DiT y el VAE en BF16 con 20 pasos de muestreo; las variantes 550A y 550C incorporan destilación DMD (Distribution Matching Distillation) para reducir a 8 pasos, y 550A aplica cuantización W4A8 híbrida (Lloyd-Max 4-bit en los FFN con reconstrucción a INT8 en tiempo de ejecución, INT8 en las 42 proyecciones de atencion).

El autor reporta que el cambio de codificador de texto reduce el tiempo de codificación de 0,407 s (9B) a 0,049 s (2B), un factor de 8,3x. No se detallan en la ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. Sí se menciona una técnica de "post-entrenamiento con destilación basada en el campo de velocidad del DiT", que eleva la tasa de aprobación estricta en la batería de 128 pruebas de 48/128 (37,50%) a 78/128 (60,94%) con el mismo codificador de 2B y el mismo modelo de 8 pasos.

## Capacidades

- Generación de imágenes texto-a-imagen en 1024x1024, en 8 pasos (550A/550C) o 20 pasos (550W).
- Seguimiento de instrucciones bilingües (chino e inglés): restricciones de cantidad, enlace de colores, posición espacial, texto en carteles y restricciones de fondo.
- Generación de texto dentro de la imagen (carteles, rótulos, texto chino en neones, pósters).
- Alineación de múltiples objetos con posiciones relativas (p. ej. "copa roja arriba a la izquierda, jarrón azul abajo a la derecha").
- "Cartridges" de conocimiento: plugins `.safetensors` de decenas a cientos de KB que se cargan en caliente sin reentrenar, con escala ajustable y apilamiento de varios plugins.
- Inferencia multiplataforma: C++/CUDA sin Python (`moss-infer`), nodos de ComfyUI, Apple Silicon MLX y OpenVINO para Intel/AMD.
- Modo texto-a-imagen y flujos de imagen-a-imagen (según los ejemplos incluidos en el repositorio).
- No se reportan capacidades de visión, audio ni agentes.

## Casos de uso

- **Generación en GPU de consumo**: con 550A (5,37 GiB de pico en 1024x1024) un modelo de 6 GB puede generar imágenes de 1024x1024 en menos de 1 segundo en caliente en una RTX PRO 6000 Blackwell, permitiendo prototipado local sin alquiler de GPU.
- **Producción con texto en imagen**: la variante 550C mantiene INT8 en todas las capas y logra 100% en el bloque de "texto en cartel" de la batería de 128 pruebas, adecuado para generar carteles, pósters y rótulos bilingües en tiendas o catálogos.
- **Personalización de personajes por plugin**: el modelo permite añadir conceptos nuevos mediante carpetas `.safetensors` de pocos KB sin reentrenar, útil para mantener un catálogo de personajes, marcas o estilos que se cargan según la petición de cada usuario.
- **Pipelines creativos con ComfyUI**: la integración como nodos de ComfyUI (Loader, Apply Cartridge, Text Encode) permite encadenar el modelo con控制和 de estilo, reescalado y postprocesado dentro de un flujo visual en el editor.
- **Flujos en Apple Silicon**: la exportación MLX permite ejecutar la generación 8 pasos en Mac con memoria unificada y usar los mismos plugins, adecuada para diseño en local en equipos de oficina sin GPU dedicada.
- **Despliegue en GPU de precio medio**: el modelo 550W en BF16 con 20 pasos cabe en 11,17 GiB, para estudios con RTX 4090 o superior que priorizan calidad en escenas complejas sobre velocidad.
- **Evaluación de calidad por lotes**: la batería de 128 pruebas estrictas y 12 abiertas con juez `Qwen3-VL-8B-Instruct` sirve como referencia reproducible para comparar versiones antes de un despliegue en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en la batería de 128 pruebas bilingües y 12 abiertas (512x512, semilla 13711; juez `Qwen/Qwen3-VL-8B-Instruct`):

| Configuracion | VRAM (1024x1024) | Pasos | Estricto (128) | Chino | Ingles | Puntaje global | Recuento | Enlace color | Posicion | Rotulo | Fondo | Abierto (12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MOSS-Image-Base (9B + BF16) | ~28,5 GiB | 20 | 64/128 (50,00%) | 43,75% | 56,25% | 0,8736 | 53,91% | 81,25% | 89,84% | 100,00% | 100,00% | 10/12 (83,33%) |
| 550W (20 pasos BF16) | ~11,17 GiB | 20 | 80/128 (62,50%) | 60,94% | 64,06% | 0,8955 | 64,84% | 75,00% | 93,75% | 100,00% | 100,00% | 11/12 (91,67%) |
| 550C (8 pasos INT8) | 6,75 GiB | 8 | 66/128 (51,56%) | 46,88% | 56,25% | 0,8781 | 54,69% | 76,56% | 94,53% | 100,00% | 100,00% | 9/12 (75,00%) |
| 550A (8 pasos W4A8) | 5,37 GiB | 8 | 65/128 (50,78%) | 43,75% | 57,81% | 0,8752 | 54,69% | 73,44% | 95,31% | 98,44% | 100,00% | 7/12 (58,33%) |
| NVFP4 (solo RTX 50) | 5,64 GiB | 8 | 78/128 (60,94%) | 57,81% | 64,06% | 0,9107 | 64,84% | 84,38% | 96,09% | 98,44% | 100,00% | 7/12 (58,33%) |

Rendimiento adicional reportado:
- Codificación de texto: 0,049 s (2B) frente a 0,407 s (9B), 8,3x más rápido.
- 15 pruebas de cel-shading 1024x1024: 0,708 s/imagen (8 pasos) frente a 6,042 s/imagen (20 pasos), 8,53x más rápido.
- 550A en RTX PRO 6000 Blackwell: 0,87 s/imagen en caliente. 550C: 1,01 s/imagen en el primer cuadro. 550W: 5,68 s/imagen en caliente.
- NVFP4 en RTX 50: 0,71 s/imagen en caliente.

No se reportan benchmarks de MMLU, HumanEval ni GSM8K por tratarse de un modelo de imagen.

## Requisitos de hardware

- VRAM estimada a 1024x1024: 5,37 GiB (550A), 6,75 GiB (550C), 11,17 GiB (550W), 5,64 GiB (NVFP4 en RTX 50).
- GPU objetivo según el autor: serie RTX 20/30/40/50 en todas las variantes salvo NVFP4, que requiere RTX 50.
- Cabe en GPU de consumo: 550A y la combinación NVFP4 en tarjetas de 6 GB (con `--mode min_memory --vram-budget 5.0`); 550C en tarjetas de 8 GB; 550W en tarjetas de 12 GB.
- Medición de referencia con `moss-infer` en RTX PRO 6000 Blackwell y evaluaciones en A100 80G (`sm_80`, `q8_fp16`).
- Opciones de despliegue: binario `moss-infer` (C++/CUDA sin Python), nodos de ComfyUI (`COSMOSS Loader`, `COSMOSS Apply Cartridge`, `COSMOSS Text Encode`), MLX en Apple Silicon y OpenVINO para Intel/AMD.
- Latencia y throughput: 0,708 s/imagen para la versión de 8 pasos en 15 pruebas de cel-shading; 5,68 s/imagen en la versión de 20 pasos; primer cuadro de 550C en 1,01 s.
- Disco: archivo único de 5,3 GB (550A), 6,7 GB (550C), 12 GB (550W) y ~5,8 GB para NVFP4; el repositorio completo ocupa 24,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COSMOSS-Image 550A | no disponible (archivo 5,3 GB) | 8 pasos | 65/128 estricto, 7/12 abierto | Apache-2.0 | Hugging Face, pesos safetensors, C++/CUDA, ComfyUI |
| COSMOSS-Image 550W | no disponible (archivo 12 GB) | 20 pasos | 80/128 estricto, 11/12 abierto | Apache-2.0 | Hugging Face, pesos safetensors, C++/CUDA |
| MOSS-Image-Base (original, 9B + BF16) | 9B en codificador de texto + DiT no cuantizado | 20 pasos | 64/128 estricto, 10/12 abierto, ~28,5 GiB | no disponible en la información | Referencia base sobre la que se construye COSMOSS |

No se ha proporcionado información sobre alternativas externas al ecosistema MOSS (como Flux, SDXL, etc.), por lo que no se incluyen datos comparativos de esos modelos.

## Limitaciones y advertencias

- Las versiones de 8 pasos (550A, 550C) presentan un color más claro y un aspecto más plano; para escenas abiertas, iluminación en clave baja o texturas gruesas se recomienda la versión de 20 pasos (550W).
- Los resultados de 550W y NVFP4 provienen de la ruta de evaluación en PyTorch, con distinto generador de ruido e implementación de atención, por lo que las comparaciones son aproximadas.
- La variante NVFP4 solo es ejecutable en GPU RTX 50.
- Los benchmarks no cubren escritura en la imagen (MMLU/HumanEval no aplican), ni datos de sesgo; no se reportan tasas de alucinación en términos de fidelidad de instrucciones más allá de la batería descrita.
- El número de parámetros del DiT y la composición del dataset de entrenamiento no están disponibles en la información proporcionada.
- La licencia declarada es Apache-2.0, pero la información no detalla restricciones adicionales de uso comercial de los modelos base (MOSS-Image-Base) ni de Qwen3.5-2B.
- El repositorio tiene 0 descargas y 1 like; se trata de una variante recién publicada (31 de diciembre de 2026), sin validación externa amplia.
- Los "cartridges" requieren la variante correcta y compatibilidad con el motor de inferencia; los valores SHA256 de los archivos deben verificarse antes del uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KirarinHoshi/COSMOSS-Image
- Modelo base: OpenMOSS-Team/MOSS-Image-Base (https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base)
- Codificador de texto: Qwen/Qwen3.5-2B (https://huggingface.co/Qwen/Qwen3.5-2B)
- Variante destilada: lodestones/MOSS-Image-Base-8-steps-dmd (https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd)
- Documentación de despliegue: `README_DEPLOY.md` en el repositorio del autor
- Juez de evaluación: Qwen/Qwen3-VL-8B-Instruct (https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
