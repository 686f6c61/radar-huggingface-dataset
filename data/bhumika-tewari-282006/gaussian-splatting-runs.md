# bhumika-tewari-282006/gaussian-splatting-runs

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino el resultado de reproducir el método de 3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023) sobre la escena interior `playroom` del conjunto de datos Deep Blending. Lo publica el usuario bhumika-tewari-282006 y consiste en dos optimizaciones completas de 30.000 iteraciones, cada una con su nube de puntos entrenada en formato PLY, métricas de evaluación sobre vistas retenidas, renders, previsualizaciones y registros de ejecución. El objetivo es la síntesis de vistas noveles (novel-view synthesis) a partir de 225 fotografías calibradas de una única escena.

La relevancia es de tipo reproducibilidad: se ejecuta la implementación oficial sin modificar (commit `54c035f`) con los hiperparámetros por defecto y se documentan tanto el entorno como los hashes SHA-256 de cada fichero. Se comparan dos plataformas de cómputo (Tesla T4 en Google Colab y una partición MIG de RTX PRO 6000 Blackwell en Hugging Face ZeroGPU) y se contrastan los resultados con los valores publicados en el artículo original.

No se trata de un modelo generativo de propósito general: cada modelo entrenado describe exclusivamente esta escena y no generaliza a otras ni genera contenido nuevo. La licencia es la del proyecto original de INRIA (graphdeco-inria), orientada a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting (representación explícita de gaussianas 3D con renderizado por splatting diferenciable) |
| Parametros totales | No aplica en el sentido de un modelo neuronal; cada escena entrenada contiene entre 1.839.139 y 1.844.860 gaussianas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (los pesos se publican como PLY de precisión nativa; la copia web `.splat` usa 32 bytes por gaussiana) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | gaussian-splatting-license (other), enlazada al LICENSE.md de graphdeco-inria |
| Formato de pesos | PLY (3DGS estándar: posiciones, color por armónicos esféricos, opacidad, escala y rotación); además `.splat` podado para previsualización web y checkpoints reanudables en `wip/` |

## Arquitectura y entrenamiento

El método representa la escena mediante un conjunto de gaussianas 3D anisótropas, cada una con posición, covarianza (escala y rotación), opacidad y coeficientes de armónicos esféricos para el color dependiente de la vista. El renderizado se realiza proyectando y mezclando dichas gaussianas de forma diferenciable, lo que permite optimizar directamente la representación contra las imágenes de entrada. No hay una red neuronal profunda en el sentido habitual; el "modelo" es la propia nube de gaussianas optimizada.

El entrenamiento sigue el procedimiento oficial: `train.py -s <scene> -m <model> --eval --iterations 30000 --save_iterations 7000 30000 --test_iterations 7000 30000`, seguido de `render.py --skip_train` y `metrics.py`. Se emplean los hiperparámetros por defecto, sin supervisión de profundidad ni antialiasing, y la retención de cada octava imagen como vista de test (29 vistas de evaluación). Los datos provienen de `tandt_db.zip` con SHA-256 verificado y la escena `playroom`. La ejecución en ZeroGPU se dividió en fragmentos reanudables con `--checkpoint_iterations`/`--start_checkpoint`; como el estado del generador aleatorio no se conserva entre fragmentos, el resultado es estadísticamente equivalente, no idéntico bit a bit, a una ejecución única. En la ejecución de Colab se aplicaron dos parches menores al código fuente (`#include <cstdint>` en `rasterizer_impl.h` y `rasterizer.h`); en ZeroGPU no se aplicó ningún parche.

## Capacidades

- Reconstrucción 3D y síntesis de vistas noveles de una escena interior concreta (`playroom`) a partir de fotografías calibradas.
- Renderizado en tiempo real de la escena entrenada mediante visores de Gaussian Splatting.
- Evaluación cuantitativa de calidad de reconstrucción (PSNR, SSIM, LPIPS) sobre vistas retenidas.
- Reanudación y auditoría del entrenamiento gracias a checkpoints intermedios y manifiesto de hashes.
- Previsualización web mediante la copia podada `.splat` (1.000.000 de gaussianas más visibles).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni generación de contenido nuevo.
- No dispone de modo de pensamiento, visión general ni audio; la entrada es un conjunto de imágenes calibradas de una escena.

## Casos de uso

- Verificación de reproducibilidad: investigadores pueden comparar sus propias ejecuciones del código oficial contra estos resultados documentados, con entornos, comandos y hashes registrados, para aislar diferencias debidas a hardware o versiones de CUDA/PyTorch.
- Ejemplo didáctico de reconstrucción evaluada: sirve como caso de referencia en cursos o tutoriales sobre Gaussian Splatting, mostrando el flujo completo desde datos hasta métricas y renders.
- Evaluación comparativa de hardware: los dos runs (T4 y MIG de RTX PRO 6000) permiten estimar tiempos de entrenamiento y consumo de memoria (8,7 GiB de pico en T4) para planificar recursos.
- Auditoría de pipelines de entrenamiento: el manifiesto SHA-256 y los logs permiten comprobar la integridad de datos y artefactos en flujos de investigación reproducibles.
- Base para experimentos de renderizado y visualización: la nube PLY puede cargarse en visores estándar de 3DGS para probar técnicas de visualización, poda o compresión sobre una reconstrucción ya validada.
- Demostración de despliegue en plataformas cloud: el run en ZeroGPU documenta cómo ejecutar entrenamientos largos en infraestructura con particiones MIG y reanudación por fragmentos.
- Referencia para estudiar el efecto del hardware en métricas finales: la comparación con los valores del artículo (PSNR 30,04) frente a los obtenidos (30,14 y 30,21) ilustra la variabilidad esperable entre entornos.

## Benchmarks y rendimiento

Datos de vistas retenidas con `metrics.py` oficial (29 vistas de test; PSNR y SSIM más alto es mejor, LPIPS más bajo es mejor):

| Run | Plataforma | GPU | PSNR (dB) | SSIM | LPIPS | Gaussianas | Tiempo de entrenamiento |
|---|---|---|---|---|---|---|---|
| `playroom-30000-colab-t4` | Google Colab | Tesla T4 | 30,14 | 0,9088 | 0,2404 | 1.839.139 | 1 h 19 min |
| `playroom-30000-zerogpu` | Hugging Face ZeroGPU | RTX PRO 6000 Blackwell Server Edition MIG 2g.48gb | 30,21 | 0,9093 | 0,2402 | 1.844.860 | 26 min 48 s |
| Artículo (código original) | n/a | n/a | 30,04 | 0,906 | 0,241 | n/a | n/a |

Valores del artículo: Kerbl et al. 2023, arXiv:2308.04079, tablas suplementarias 7-9. La evaluación periódica interna del código en 30.000 iteraciones reportó PSNR de test de 30,36 dB (Colab) y 30,43 dB (ZeroGPU), con PSNR de train de 36,43 dB y 36,84 dB respectivamente. Memoria GPU pico en T4: 8,7 GiB; en ZeroGPU no medible por permisos de `nvidia-smi`.

## Requisitos de hardware

- VRAM estimada para entrenamiento: aproximadamente 8,7 GiB de pico observados en una Tesla T4 para esta escena con los ajustes por defecto.
- GPU recomendadas: Tesla T4 (validada), particiones MIG de RTX PRO 6000 Blackwell (validada); por la naturaleza del método, cualquier GPU CUDA con suficiente memoria sirve, aunque no se han publicado mediciones en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no se documenta explícitamente, pero el pico de 8,7 GiB sugiere que tarjetas con 12 GB o más podrían alojar esta escena; no hay confirmación del autor.
- Opciones de despliegue: código oficial `graphdeco-inria/gaussian-splatting` (entrenamiento y renderizado), visores de Gaussian Splatting para el PLY, y previsualización web con el fichero `.splat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se publican tiempos totales de entrenamiento (1 h 19 min en T4; 26 min 48 s en ZeroGPU, con corrección posterior de los segundos registrados).

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Escena | PSNR (dB) | SSIM | LPIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este repositorio (ZeroGPU) | 3DGS, código oficial | playroom | 30,21 | 0,9093 | 0,2402 | gaussian-splatting-license | Hugging Face, 24,5 GB |
| Este repositorio (Colab T4) | 3DGS, código oficial | playroom | 30,14 | 0,9088 | 0,2404 | gaussian-splatting-license | Hugging Face |
| Artículo original (Kerbl et al.) | 3DGS, referencia | playroom | 30,04 | 0,906 | 0,241 | licencia del proyecto original | arXiv y repositorio oficial |

No se dispone de comparaciones con otros métodos de reconstrucción (NeRF, Mip-NeRF 360, etc.) en la información proporcionada. Las diferencias frente al artículo son pequeñas y coherentes con la limpieza posterior del código upstream.

## Limitaciones y advertencias

- El modelo entrenado es específico de la escena `playroom`; no generaliza a otras escenas ni genera contenido nuevo.
- Las reconstrucciones son modelos visuales, no geometría medida; no deben usarse para medición o ingeniería de precisión.
- La copia `.splat` está podada a 1.000.000 de gaussianas y no debe emplearse para evaluación; hay que usar el PLY completo.
- La licencia del proyecto original está orientada a investigación y evaluación no comercial; es necesario revisar el LICENSE.md enlazado antes de cualquier otro uso.
- La ejecución en ZeroGPU no es idéntica bit a bit a una ejecución única por la pérdida del estado aleatorio entre fragmentos; los tiempos publicados fueron corregidos tras la publicación.
- El pico de memoria GPU no está disponible en ZeroGPU por limitaciones de permisos del entorno.
- Riesgo de sesgo o alucinación: no aplica en el sentido de modelos generativos, pero la calidad de la reconstrucción depende de la cobertura y calibración de las 225 fotografías; zonas poco observadas pueden reconstruirse con artefactos.
- La escena es una captura interior; el autor declara que no se añadieron datos personales, pero no se detalla el contenido de la escena original.
- El repositorio ocupa 24,5 GB, lo que puede dificultar su descarga y almacenamiento en entornos limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bhumika-tewari-282006/gaussian-splatting-runs
- Dataset asociado: https://huggingface.co/datasets/bhumika-tewari-282006/gaussian-splatting-tandt-db
- Código oficial de 3D Gaussian Splatting: https://github.com/graphdeco-inria/gaussian-splatting
- Licencia del proyecto original: https://github.com/graphdeco-inria/gaussian-splatting/blob/main/LICENSE.md
- Artículo: Kerbl et al., 3D Gaussian Splatting for Real-Time Radiance Field Rendering, arXiv:2308.04079 (https://arxiv.org/abs/2308.04079)
