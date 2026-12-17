# fastforks/pe-core-t16-384-fp16

## Resumen

`fastforks/pe-core-t16-384-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/vit_pe_core_tiny_patch16_384.fb`, un Vision Transformer (ViT) de la familia Perception Encoder Core desarrollada por Meta Platforms y distribuida a través de la librería `timm`. El modelo original emplea arquitectura ViT con parches de 16x16 píxeles y resolución de entrada de 384x384, en su variante "tiny". La conversión, realizada por el usuario fastforks el 17 de diciembre de 2026, no implica reentrenamiento: únicamente reduce el peso de los tensores a FP16 manteniendo en FP32 los vectores y tensores sensibles a la precisión.

El interés de esta ficha radica en que se trata de un artefacto de infraestructura más que de un modelo nuevo: su propósito es reducir el tamaño del checkpoint de 24,58 MB a 12,59 MB para acelerar descargas y ahorrar almacenamiento en inferencia CUDA FP16. El autor valida la equivalencia funcional frente al original en una RTX 5060 Ti, obteniendo tensores y salidas doradas idénticos en los modos "portable" y "kernels". Es relevante para desarrolladores que despliegan modelos de visión de timm en pipelines de producción con restricciones de ancho de banda o memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), patch size 16x16, resolución 384x384 |
| Parámetros totales | no disponible (variante "tiny" de la familia PE-Core; cifra exacta no publicada en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 384x384 píxeles) |
| Tipos de cuantización | FP16 con vectores y tensores sensibles en FP32 (precisión mixta) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas declaradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de la familia Perception Encoder Core de Meta, con parches de 16x16 y entrada de 384x384 píxeles. La variante "tiny" corresponde al escalón más pequeño de la familia PE-Core, orientada a tareas de representación visual y percepción. El checkpoint original fue distribuido por `timm` bajo licencia Apache-2.0.

La conversión realizada por fastforks no modifica la arquitectura ni reentrena pesos: aplica precisión mixta FP16 a la mayoría de tensores y conserva en FP32 los vectores y tensores identificados como sensibles a la precisión. El proceso se documenta con herramientas de conversión en el repositorio `kleinicke/fastforks` y verifica el SHA-256 del fichero fuente contra `base_model_sha256` en `config.json`. El SHA-256 esperado del fichero convertido es `f7e111343b28bd3e8a9a6081ae0bb5c9a2b8dc9d48545bcc399cc28ad3383649`. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni técnicas de ajuste (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Extracción de características visuales mediante Vision Transformer con parches de 16x16 a 384x384 píxeles.
- Inferencia en precisión mixta FP16 con tensores sensibles preservados en FP32.
- Compatibilidad con el ecosistema `timm` y con el runner de FastForks para selección automática del checkpoint en descargas nuevas.
- Validación de equivalencia funcional frente al checkpoint original en CUDA FP16 (tensores y salidas doradas idénticos).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se declaran modos especiales como thinking mode, visión generativa, audio o decodificación especulativa.

## Casos de uso

- Despliegue de extracción de características visuales en producción: el checkpoint FP16 reduce el tamaño a 12,59 MB, lo que facilita su inclusión en imágenes de contenedor y su carga en memoria en entornos con restricciones de almacenamiento.
- Pipelines de visión por computador con `timm`: al mantener la compatibilidad con el modelo base `timm/vit_pe_core_tiny_patch16_384.fb`, puede sustituir al original en flujos existentes de clasificación o representación visual sin cambios de código.
- Inferencia en GPU de consumo: validado en RTX 5060 Ti en modos "portable" y "kernels", es adecuado para prototipado y pruebas locales en equipos con VRAM limitada.
- Distribución de modelos en entornos con ancho de banda reducido: la reducción de 24,58 MB a 12,59 MB aproximadamente a la mitad del tamaño de descarga, relevante para despliegues edge o réplicas múltiples.
- Reproducibilidad y auditoría de conversiones: el repositorio incluye herramientas de conversión y verificación SHA-256, útil para equipos que necesitan certificar la integridad de checkpoints en cadena de suministro de modelos.
- Evaluación comparativa de precisión mixta: sirve como referencia para medir el impacto de FP16 frente a FP32 en modelos ViT pequeños antes de aplicar la misma técnica a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas doradas |
|---|---:|---:|
| portable | 169 | 1 |
| kernels | 241 | 2 |

En ambos modos, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas doradas idénticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 12,59 MB en disco, por lo que la huella en memoria es reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: validado en RTX 5060 Ti; por el tamaño del modelo, es compatible con GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, así como A100 y H100 para despliegues en servidor.
- Cabe en GPU de consumo: sí, validado en RTX 5060 Ti.
- Opciones de despliegue: runner de FastForks (modos "portable" y "kernels"); compatible con el ecosistema `timm` para inferencia con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un ViT de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/pe-core-t16-384-fp16 | no disponible (variante tiny) | 384x384 píxeles | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| timm/vit_pe_core_tiny_patch16_384.fb | no disponible (variante tiny) | 384x384 píxeles | Apache-2.0 | Hugging Face (checkpoint original, 24,58 MB) |
| Otros ViT tiny de timm (p. ej. vit_tiny_patch16_384) | no disponible | 384x384 píxeles | Apache-2.0 | Hugging Face / timm |

La comparativa se limita al modelo base y a la familia de ViT tiny de `timm`; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no aporta capacidades adicionales respecto al checkpoint original.
- La precisión mixta FP16 puede introducir diferencias numéricas en tensores no protegidos; el autor recomienda usar el checkpoint original para precisión completa.
- No se declaran idiomas soportados ni capacidades lingüísticas; es un modelo de visión.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; no obstante, no se documentan evaluaciones de robustez visual.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; debe respetarse el NOTICE del autor y la licencia del modelo base.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, lo que sugiere que el artefacto puede no estar completamente publicado o indexado.
- La fecha de creación (2026-12-17) es futura respecto a la mayoría de referencias habituales; conviene verificar la disponibilidad real del fichero antes de integrarlo en producción.
- No se documentan benchmarks de precisión ni comparativas con el original en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/pe-core-t16-384-fp16
- Modelo base: https://huggingface.co/timm/vit_pe_core_tiny_patch16_384.fb
- README del modelo base: https://huggingface.co/timm/vit_pe_core_tiny_patch16_384.fb/blob/29e4ebb6cc0502b84ba432add45499f4ffa44238/README.md
- Checkpoint original: https://huggingface.co/timm/vit_pe_core_tiny_patch16_384.fb/resolve/29e4ebb6cc0502b84ba432add45499f4ffa44238/model.safetensors
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
