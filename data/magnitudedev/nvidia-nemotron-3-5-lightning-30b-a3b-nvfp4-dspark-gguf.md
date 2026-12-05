# magnitudedev/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark-GGUF

## Resumen

Este repositorio contiene una conversión a GGUF del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark`, publicada por el usuario magnitudedev. Se trata de un artefacto orientado a decodificación especulativa (speculative decoding) dentro del ecosistema Magnitude, construido sobre llama.cpp y empaquetado en formato NVFP4. El modelo base pertenece a la familia Nemotron de NVIDIA, con nomenclatura que sugiere una arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque estos datos no se confirman en la información disponible.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de inferencia especializado: el bloque "draft" emplea atención causal con ventana deslizante de 1024 tokens en todas las capas y propuestas generadas desde filas de máscara posteriores al ancla (`sample_from_anchor = false`). Por otro, advierte de una discrepancia crítica: el campo de parámetros en safetensors del repo declara 967.580.116 parámetros, muy por debajo de los 30B que sugiere el nombre, lo que indica que el repositorio aloja únicamente el módulo draft y no el modelo completo.

El resultado es un componente de aceleración, no un modelo autónomo. Cualquier evaluación de capacidades, benchmarks o uso en producción debe hacerse contra el checkpoint base de NVIDIA, no contra este GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decodificación especulativa (bloque draft con atención causal y ventana deslizante de 1024); detalles del modelo base no disponibles |
| Parámetros totales | 967.580.116 (según safetensors del repo); el nombre indica 30B-A3B en el modelo base |
| Parámetros activos | no disponible (el nombre sugiere ~3B en el base, sin confirmar) |
| Longitud de contexto | no disponible para el modelo base; ventana deslizante de 1024 tokens en el draft |
| Tipos de cuantización | NVFP4 (nativo, sin re-cuantización adicional documentada) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es una conversión directa del checkpoint de NVIDIA mediante llama.cpp en la revisión `620d2225cc436ab0b001e3200e590e3b286ef9ab`, partiendo de la revisión fuente `6d127b50ecd98562cea85d0087680b7d86091fb0`. La cuantización es NVFP4, un formato de coma flotante de 4 bits con escala por bloque orientado a hardware Blackwell de NVIDIA; su presencia en GGUF implica que la conversión preserva el esquema de cuantización original en lugar de aplicar Q4_K_M u otras variantes de llama.cpp.

La metadata "dflash" describe el comportamiento del bloque draft: atención causal activada, ventana deslizante de 1024 en cada capa y propuestas muestreadas desde filas de máscara que comienzan después del ancla. Este diseño es coherente con un módulo de decodificación especulativa tipo draft model, que propone varios tokens candidatos por paso y los valida contra el modelo objetivo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` en el repo indica un ajuste orientado a diálogo, aunque las capacidades reales residen en el modelo base.
- Decodificación especulativa: el bloque draft genera propuestas de tokens para acelerar la inferencia del modelo objetivo.
- Integración con llama.cpp: compatible con el runtime de ggml-org y con la pila Magnitude.
- Soporte de tool calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Aceleración de inferencia en producción: el artefacto se carga junto al modelo objetivo para reducir la latencia por token mediante propuestas draft validadas, adecuado cuando se sirve el Nemotron base en GPUs Blackwell con soporte NVFP4.
- Despliegue en el stack Magnitude: pensado para integrarse en el runtime de magnitudedev, que gestiona la orquestación entre draft y target.
- Evaluación de decodificación especulativa: útil para medir la tasa de aceptación de propuestas con ventana deslizante de 1024 y ajustar parámetros de muestreo.
- Servicio conversacional de baja latencia: si se combina con el checkpoint base completo, permite atender diálogos multi-turno con menor tiempo hasta el primer token.
- Investigación en cuantización NVFP4: referencia práctica para estudiar cómo se comporta un draft en 4 bits frente a alternativas GGUF convencionales.
- Pipeline de CI para validación de artefactos: el SHA-256 publicado permite verificar la integridad de la descarga en procesos automatizados de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,0 GB, por lo que el bloque draft cabe holgadamente en cualquier GPU consumer con 4 GB o más; el modelo objetivo de 30B requiere VRAM adicional no especificada.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50, B200) para aprovechar NVFP4 de forma nativa; en arquitecturas anteriores el soporte de NVFP4 depende del runtime y puede degradarse a emulación.
- Cabe en GPU consumer: sí para el draft; el modelo base completo requiere planificación aparte.
- Opciones de despliegue: llama.cpp (revisión indicada), runtime Magnitude; vLLM, TGI y Ollama no están confirmados para este artefacto.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptación del draft y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (draft DSpark) | 967.580.116 | ventana deslizante 1024 | GGUF NVFP4 | openmdw-1.1 | Hugging Face, 163 descargas |
| Checkpoint base NVIDIA Nemotron 3.5 Lightning 30B-A3B NVFP4 DSpark | 30B (nominal) | no disponible | safetensors NVFP4 | openmdw-1.1 | Hugging Face (NVIDIA) |
| Otros draft models GGUF para llama.cpp | no disponible | no disponible | GGUF | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Discrepancia de parámetros: el repo declara 967.580.116 parámetros frente a los 30B del nombre, lo que confirma que no es un modelo autónomo sino un componente draft.
- No es utilizable por sí solo: requiere el modelo objetivo para producir texto válido; cargarlo aislado en llama.cpp no ofrece generación completa.
- Soporte NVFP4 limitado: fuera de hardware Blackwell, el rendimiento puede degradarse o requerir conversión adicional.
- Idiomas no documentados: no hay información sobre cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; heredado del modelo base en su caso.
- Licencia openmdw-1.1: conviene revisar los términos completos antes de uso comercial, ya que Hugging Face la etiqueta como `other`.
- `inference: false` en la model card: el autor no garantiza inferencia directa del artefacto sin el target.
- Sin benchmarks ni métricas de aceptación publicadas: no hay evidencia cuantitativa de la aceleración real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magnitudedev/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark-GGUF
- Modelo base en NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark
- Revisión fuente del checkpoint: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark/tree/6d127b50ecd98562cea85d0087680b7d86091fb0
- Runtime Magnitude: https://github.com/magnitudedev/magnitude
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
