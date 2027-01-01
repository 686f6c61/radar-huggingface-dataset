# GomGuG/gae-forcing-checkpoints

## Resumen

`gae-forcing-checkpoints` es un repositorio de checkpoints publicados por el usuario GomGuG para los experimentos de Minecraft PAWA del proyecto `kim-sang-hyeob/gae-forcing`. Se trata de pesos de un modelo de generación de vídeo y world model construido sobre Wan 2.1 1.3B en su variante Causal-Forcing (`ar_diffusion.pt`), orientado a predicción de fotogramas y continuidad temporal en entornos tipo Minecraft.

El repositorio no contiene un modelo único, sino tres checkpoints de inferencia (pesos entrenables de tipo LoRA más adaptadores de modulación y bloques `ReadCCTV`) y dos checkpoints completos de reanudación de entrenamiento que incluyen pesos, estado del optimizador AdamW y cursor de datos. El tamaño total del repositorio es de 3,3 GB, con ficheros individuales de entre 255 MiB y 911 MiB.

Su relevancia es acotada: es material de investigación para reproducir los experimentos descritos en el repositorio de GitHub del autor, no un modelo listo para producción. No hay model card de uso general, idiomas declarados ni pipeline asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Wan 2.1 1.3B con `Causal-Forcing` (`ar_diffusion.pt`), capa de LoRA y bloques `ReadCCTV` en 15 bloques impares |
| Parametros totales | No disponible (el modelo base es Wan 2.1 1.3B; los ficheros del repo son pesos entrenables y adaptadores, no un dump completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | `other` (privativa, sin términos detallados en la model card) |
| Formato de pesos | PyTorch `.pt` (checkpoints de entrenamiento) y `checkpoints.json` con metadatos y hashes SHA-256 |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre Wan 2.1 1.3B en variante `Causal-Forcing` (`ar_diffusion.pt`). El primer checkpoint, `single_frame_nvs_step25000_best.pt`, añade pesos entrenables consistentes en `LoRA r=64`, `adapter`, `modulation` y 15 bloques pares/impares denominados `ReadCCTV`, con un tamaño de 376,9 MiB y un val velocity MSE de 0,081450 en el paso 25 000.

Los dos checkpoints de `nvs2vid` corresponden a una etapa 2 (`NVS2Vid`). El experimento `exp1` activa la rama de acción (`Action ON`) con `Video LoRA r=32`, `adapter`, `modulation`, 15 bloques `ReadCCTV` y un `ActionBridge` de doble ruta, partiendo de la base fusionada `Single-25k`; alcanza un val velocity MSE de 0,077809 en el paso 21 500 (303,7 MiB). El experimento `exp2` es el control con la acción desactivada (`Action OFF`), entrenado con los mismos hiperparámetros (`sigma_gate = 0.88`, `low_noise_h0_prob = 0.10`, `global_pairs = 24`), con MSE de 0,078206 en el paso 22 000 (255,0 MiB). Los ficheros `last.pt` asociados (911,4 MiB y 765,1 MiB) incluyen además el estado del optimizador AdamW y el cursor de datos para reanudar el entrenamiento. Los datos de entrenamiento (número de tokens, composición del dataset y técnicas de alineación) no están disponibles en la información proporcionada.

## Capacidades

- Generación y predicción de vídeo en el dominio de Minecraft, orientada a tareas de novel view synthesis (`single-frame-nvs`) y conversión de vistas a vídeo (`nvs2vid`).
- Modelado de mundo causal con continuidad temporal estimada mediante `Val Velocity MSE`.
- Condicionamiento por acción mediante el módulo `ActionBridge` en la variante `exp1` (`Action ON`), frente al control sin acción de `exp2`.
- Preparado para reanudar entrenamiento desde estado completo (pesos, optimizador AdamW y cursor de datos).
- No hay soporte declarado de tool calling, function calling, agentes, capacidades multilingües, razonamiento de texto ni visión general fuera del dominio Minecraft.

## Casos de uso

- Investigación en world models para entornos de vídeo: usar los checkpoints de `nvs2vid` para reproducir los experimentos de predicción del siguiente fotograma condicionados por acción en escenarios de Minecraft.
- Estudio controlado del efecto de la acción: comparar `exp1` (`Action ON`) con `exp2` (`Action OFF`) usando los mismos hiperparámetros (`sigma_gate = 0.88`, `low_noise_h0_prob = 0.10`, `global_pairs = 24`) para aislar el impacto del `ActionBridge`.
- Novel view synthesis de un solo fotograma: emplear `single_frame_nvs_step25000_best.pt` para generar vistas sintéticas a partir de una imagen en entornos voxel.
- Prototipado de agentes basados en modelo de mundo: partir de la base `Single-25k` y entrenar módulos de acción adicionales sobre ella.
- Reanudación de entrenamiento en infraestructura de investigación: cargar los ficheros `last.pt` (con estado de AdamW y cursor de datos) para continuar las ejecuciones a partir del paso 21 725 o 22 129.
- Evaluación comparativa de técnicas de difusión causal: medir `Val Velocity MSE` de los checkpoints publicados frente a nuevas variantes de entrenamiento sobre Wan 2.1 1.3B.

## Benchmarks y rendimiento

| Checkpoint | Rama | Paso | Val Velocity MSE | Tamano |
|---|---|---|---|---|
| `single_frame_nvs_step25000_best.pt` | `single-frame-nvs` | 25 000 | 0,081450 | 376,9 MiB |
| `nvs2vid_exp1_action_on_g088_step21500_best.pt` | `nvs2vid` | 21 500 | 0,077809 | 303,7 MiB |
| `nvs2vid_exp2_action_off_g088_step22000_best.pt` | `nvs2vid` | 22 000 | 0,078206 | 255,0 MiB |

No se han publicado resultados de benchmarks en la información disponible más allá de la métrica de validación anterior. No hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es Wan 2.1 1.3B y los checkpoints de inferencia pesan entre 255,0 MiB y 376,9 MiB, por lo que el requisito vendrá dominado por el modelo base y el estado de inferencia de vídeo.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los ficheros se distribuyen como checkpoints PyTorch `.pt`, sin formato GGUF ni integración declarada con vLLM, llama.cpp, Ollama o TGI. El código de referencia está en `https://github.com/kim-sang-hyeob/gae-forcing`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los modelos comparables en la categoría de world models de vídeo construidos sobre Wan 2.1 no están documentados en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gae-forcing-checkpoints` | No disponible (base Wan 2.1 1.3B) | No disponible | Val Velocity MSE 0,0778–0,0815 | `other` | Hugging Face |
| Alternativas sobre Wan 2.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio de investigación: no es un modelo autónomo, requiere el código de `kim-sang-hyeob/gae-forcing` y el base `Causal-Forcing` de Wan 2.1 1.3B para funcionar.
- Licencia `other`: los términos concretos no están descritos en la model card, por lo que el uso comercial no está garantizado; conviene revisar la licencia original de Wan 2.1 y del repositorio GitHub.
- Cero descargas y un único like en el momento de la consulta: no hay evidencia de uso ni validación externa.
- Dominio muy restringido (Minecraft y novel view synthesis); no hay garantía de generalización a otros entornos.
- Idiomas no declarados: no hay soporte multilingüe documentado.
- Sin formatos cuantizados ni pipeline de inferencia listo para producción.
- Los checkpoints `last.pt` incluyen estado del optimizador AdamW y cursor de datos, por lo que no son directamente aptos para inferencia ligera.
- Riesgo de alucinación en la generación de vídeo no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/GomGuG/gae-forcing-checkpoints
- Repositorio GitHub: https://github.com/kim-sang-hyeob/gae-forcing
- Fichero de metadatos y hashes: https://huggingface.co/GomGuG/gae-forcing-checkpoints/blob/main/checkpoints.json
