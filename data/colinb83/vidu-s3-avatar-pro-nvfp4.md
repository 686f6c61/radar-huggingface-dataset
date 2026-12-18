# colinb83/Vidu-S3-Avatar-Pro-NVFP4

## Resumen
Vidu-S3-Avatar-Pro-NVFP4 es una re-cuantización a formato NVFP4 (FP4 de precisión de 4 bits con escalado por bloques) del backbone del modelo Avatar Pro de la familia Vidu S3, desarrollada por el usuario colinb83 sobre el modelo base GensPI/Vidu-S3. Se trata de un modelo de generación de vídeo con avatares guiados por audio, con una arquitectura MoE de 132,8 mil millones de parámetros totales, 256 expertos, enrutamiento top-8 y 28 bloques MoE, de los que aproximadamente 23,6 mil millones están activos por token.

El objetivo de esta versión es reducir el peso del backbone de 248 GB (bf16) o 89 GB (W4A8) a 80 GB, aprovechando los tensor cores FP4 de las GPU NVIDIA Blackwell, lo que permite ejecutar el modelo en tarjetas de 32 GB o más mediante streaming de bloques. La re-cuantización afecta a 126,3 mil millones de parámetros (112,7 mil millones en expertos enrutados y 13,6 mil millones en 289 capas de proyección), sin entrenamiento adicional.

Es relevante porque demuestra que un modelo de vídeo de gran escala puede ejecutarse en hardware de consumo de gama alta (RTX 5090 de 32 GB) con una pérdida de calidad visual imperceptible en comparación con bf16, a costa de requerir hardware Blackwell, Triton 3.6+ y un nodo específico de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 256 expertos, top-8 routing, 28 bloques MoE; backbone de generación de vídeo con router, norms, embeddings y AdaLN |
| Parametros totales | 132,8 mil millones (backbone completo); 126,3 mil millones re-cuantizados a NVFP4 |
| Parametros activos | ~23,6 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 entradas y escala FP32 por matriz de experto); exportación W4A8 original como referencia |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license (other) |
| Formato de pesos | safetensors (archivos por bloque MoE: experts-blockNN.safetensors, dense-blockNN.safetensors, rest/) |

## Arquitectura y entrenamiento
El backbone sigue una arquitectura MoE con 28 bloques, cada uno con 256 expertos y enrutamiento top-8. Los expertos enrutados (112,7 mil millones de parámetros) se almacenan en `experts-blockNN.safetensors` (60 GB) y las 289 capas de proyección de atención QKV/output y MLP fc1/fc2 (13,6 mil millones de parámetros) en `dense-blockNN.safetensors` (7,2 GB). El resto del backbone (`rest/`, 12,8 GB) incluye router, norms, embeddings, AdaLN y capas bf16 residuales, copiadas byte a byte del export W4A8 oficial.

La cuantización NVFP4 usa valores E2M1 con una escala E4M3 por cada 16 entradas y una escala FP32 por matriz de experto. Los slices tensor-parallel del export bf16 original se concatenaron de forma exacta (bf16 no tiene escalas por slice) y los MLP mantienen su anchura real de 16.320 sin el padding del export W4A8. No hubo entrenamiento, fine-tuning ni destilación: el error relativo por matriz frente a bf16 es del 8,8%. En inferencia, las activaciones se cuantizan a NVFP4 por fila enrutada y ambos operandos pasan por `tl.dot_scaled` (Triton 3.6, sm_120). Los scripts de conversión (`quantize_nvfp4_experts.py`, `quantize_nvfp4_dense.py`) están en el repositorio del nodo de ComfyUI; en una RTX PRO 6000 los expertos se convierten en unos 3 minutos y las proyecciones en unos 20 segundos.

## Capacidades
- Generación de vídeo con avatares guiados por audio (audio-driven avatar).
- Generación de vídeo de alta resolución (ejemplo oficial a 512).
- Edición de vídeo (variante Editing Pro disponible en el mismo formato NVFP4).
- Ejecución con el refiner, VAEs y encoders originales de GensPI/Vidu-S3.
- Inferencia por streaming de bloques en tarjetas con menos VRAM que el backbone completo.
- Aceleración mediante tensor cores FP4 de NVIDIA Blackwell.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingües: no disponible (no es un modelo de lenguaje general, es un modelo de generación de vídeo).

## Casos de uso
- Generación de avatares parlantes para marketing y formación: el modelo produce clips de vídeo con un avatar sincronizado con audio de entrada; con el preset de 32 GB puede generar el ejemplo oficial de 30 segundos en unos 830 segundos en una RTX 5090.
- Creación de contenido para redes sociales: clips cortos (5 segundos) en ComfyUI con un tiempo de 42,1 segundos incluyendo la carga del modelo, adecuado para flujos iterativos de edición.
- Edición de vídeo existente: la variante Editing Pro del mismo formato permite modificar vídeos ya generados manteniendo el backbone en NVFP4.
- Prototipado en estaciones de trabajo con GPU Blackwell de 32 GB: el streaming de bloques mantiene la VRAM por debajo de 28 GiB y la RAM por debajo de 54 GB, permitiendo ejecutar el modelo en hardware de consumo de gama alta.
- Producción en servidores con RTX PRO 6000: el backbone completo residente (80,7 GiB de pico) reduce el tiempo por paso de 1,63 s a 0,80 s (2,04×) frente a W4A8, útil para pipelines con muchos clips.
- Investigación en cuantización FP4: los scripts de conversión y el formato documentado (E2M1, escalas E4M3 y FP32) sirven como referencia reproducible para cuantizar otros modelos MoE a NVFP4.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo por paso del backbone (W4A8, ComfyUI comunitario) | 1,63 s |
| Tiempo por paso del backbone (NVFP4) | 0,80 s (2,04×) |
| Clip completo de 5 s en ComfyUI (W4A8) | 54,2 s |
| Clip completo de 5 s en ComfyUI (expertos NVFP4) | 42,1 s |
| Clip completo de 5 s con todo en NVFP4 (semilla nueva) | 47 s |
| Ejemplo oficial de 30 s en RTX 5090 (preset 32 GB) | 830 s |
| Error relativo de pesos frente a bf16 | 8,8% por matriz |
| Calidad visual | sin diferencia perceptible en comparaciones lado a lado |

Mediciones realizadas en Linux con RTX PRO 6000 Blackwell (96 GB), PyTorch 2.11 (CUDA 13.0) y Triton 3.6, usando ComfyUI-Vidu-S3-NVFP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM: 80,7 GiB de pico para mantener el backbone completo residente (unos 75 GiB de pesos); en tarjetas menores se hace streaming de bloques.
- GPU recomendadas: NVIDIA Blackwell (tensor cores FP4), RTX PRO 6000 Blackwell (96 GB) para el backbone completo; RTX 5090 (32 GB) con el preset de 32 GB (VRAM bajo 28 GiB, RAM bajo 54 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB mediante streaming de bloques.
- Despliegue: nodo ComfyUI-Vidu-S3-NVFP4 (obligatorio, incluye kernels, scripts de conversión y workflows); requiere Triton 3.6+ y PyTorch 2.11 con CUDA 13.0 según las pruebas del autor.
- Latencia y throughput: 0,80 s por paso del backbone en RTX PRO 6000; 42,1 s para un clip de 5 s en ComfyUI; 830 s para el ejemplo oficial de 30 s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano backbone | Licencia | Hardware |
|---|---|---|---|---|---|
| Vidu-S3-Avatar-Pro-NVFP4 | 132,8B (23,6B activos) | NVFP4 | 80 GB | vidu-s3-community-model-license | Blackwell 32 GB+ |
| Vidu S3 Avatar Pro (W4A8) | 132,8B (23,6B activos) | W4A8 | 89 GB | vidu-s3-community-model-license | no disponible |
| Vidu S3 Avatar Pro (bf16) | 132,8B (23,6B activos) | bf16 | 248 GB | vidu-s3-community-model-license | no disponible |

No se dispone de datos de otros modelos de generación de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias
- Requiere hardware NVIDIA Blackwell con tensor cores FP4; no funciona en GPU anteriores.
- Requiere el nodo ComfyUI-Vidu-S3-NVFP4 y Triton 3.6+; los pesos no son utilizables de forma independiente.
- El refiner, los VAEs y los encoders no están incluidos y deben obtenerse del release original GensPI/Vidu-S3.
- La licencia vidu-s3-community-model-license impone restricciones de uso comercial que deben revisarse antes de producción; la sección III.1(c) exige documentar modificaciones (el autor lo hace en la model card).
- El error de cuantización del 8,8% por matriz frente a bf16 puede afectar a casos límite, aunque el autor reporta ausencia de diferencias perceptibles en comparaciones de clips completos.
- El rendimiento en RTX 5090 (830 s para 30 s de vídeo) está simulado según el autor, no medido en hardware real.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación en la documentación disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una versión reciente (creada en diciembre de 2026) sin validación comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/colinb83/Vidu-S3-Avatar-Pro-NVFP4
- Modelo base: https://huggingface.co/GensPI/Vidu-S3
- Variante Editing Pro: https://huggingface.co/colinb83/Vidu-S3-Editing-Pro-NVFP4
- Nodo ComfyUI y código: https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4
- Scripts de conversión: https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4/tree/main/nvfp4_tools
