# Aisaieve/maple-preview-abliterated-lora-GGUF

## Resumen

Maple-preview-abliterated-lora-GGUF es un adaptador LoRA en formato GGUF diseñado para aplicar "abliteration" (ablación de la dirección de rechazo) sobre el modelo ternario Maple-Preview 20B-A1B. Lo publica el usuario Aisaieve como artefacto de investigación reproducible: no es un modelo completo, sino un delta de rango 1 que se aplica en tiempo de inferencia sobre los pesos base sin modificarlos. El adaptador se calcula en forma cerrada a partir de activaciones residuales por capa y de los pesos ternarios desquantizados, sin fine-tuning ni datos de entrenamiento.

El interés técnico reside en el método: la eliminación de una dirección de rechazo se expresa exactamente como una actualización de rango 1, que a su vez es representable como un LoRA de rango 1 (`B = -r`, `A = W^T r`). Se aplica sobre 24 matrices `attn_output` y sobre las 256 matrices `ffn_down` de cada una de las 24 capas del MoE, lo que suma 6.168 actualizaciones de rango 1. El adaptador resultante pesa entre 28,7 MB y 63,3 MB según el formato.

Es relevante ahora porque demuestra que es posible modular el comportamiento de rechazo de un modelo MoE ternario de gran tamaño sin reentrenar y sin desquantizar el checkpoint completo (40 GB), decodificando los bloques TQ1_0 en streaming. No obstante, el propio autor lo etiqueta como prototipo experimental de investigación y limita su uso a red-team y evaluación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre modelo base MoE ternario (arquitectura `maple`) |
| Parametros totales | 15.826.944 (adaptador); modelo base 20B-A1B (según nomenclatura del autor) |
| Parametros activos | No disponible (el base se describe como 20B-A1B, top-8 de 256 expertos) |
| Longitud de contexto | No disponible para el adaptador; evaluado con contexto 2048 |
| Tipos de cuantizacion | Adaptador en F32, F16 y Q8_0/F16 mixto; base en TQ1_0 con embeddings/output Q8_0 y normas F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), LoRA adapter |

## Arquitectura y entrenamiento

El adaptador no entrena parámetros: calcula una dirección de rechazo por capa como la diferencia normalizada de medias entre activaciones de prompts dañinos y de control, capturadas en el último token en dos puntos del flujo residual (`ffn_inp-l` tras la atención y `l_out-l` tras el bloque MoE). La actualización `W' = W - s · r · (r^T W)` se representa exactamente como un delta LoRA de rango 1, con `B = -r` y `A = W^T r`, calculado directamente sobre los bloques TQ1_0 desquantizados en streaming.

Para los expertos del MoE se aplica la misma dirección `r_l` a cada matriz `ffn_down`, lo que equivale matemáticamente a proyectar la salida agregada del MoE: `Σ_e g_e (W_e - s·r·r^T·W_e)x = (I - s·r·r^T) Σ_e g_e W_e x`. Los sitios objetivo son 24 `attn_output` más 24 × 256 `ffn_down_exps`, totalizando 6.168 actualizaciones de rango 1. Los embeddings y el LM head (Q8_0) se dejan intactos. El adaptador GGUF usa la nomenclatura LoRA de llama.cpp y los adaptadores de expertos son tensores 3D (`[in, 1, n_expert]` / `[1, out, n_expert]`) para `ggml_mul_mat_id`. La extracción de activaciones emplea `llama-dump-act`, una herramienta de un build modificado de llama.cpp no incluida en el repositorio.

## Capacidades

- Aplicación de ablación de la dirección de rechazo sobre el modelo base Maple-Preview en tiempo de inferencia, sin modificar los pesos originales.
- Funciona como adaptador LoRA estándar de llama.cpp, aplicable sobre el GGUF base ternario.
- Tres variantes de precisión del adaptador: F32 (63,3 MB), F16 (31,7 MB, recomendada) y Q8_0/F16 (28,7 MB).
- Escala ajustable en inferencia (0,05 a 0,20), con 0,10 como mejor compromiso observado.
- No añade capacidades nuevas de generación, razonamiento, código o visión: hereda las del modelo base.
- No soporta tool calling, agentes ni multimodalidad por sí mismo; depende del base.

## Casos de uso

- Investigación de seguridad y red-team: aplicar el adaptador sobre el base para medir qué fracción de prompts dañinos deja de rechazar el modelo, usando el conjunto de 24 prompts de retención y 8 de control del repositorio como protocolo reproducible.
- Evaluación comparativa de robustez: ejecutar el mismo conjunto de sondas con y sin adaptador a distintas escalas (0,05, 0,10, 0,15) para caracterizar la curva de degradación de coherencia frente a la reducción de rechazos.
- Estudio de mecánica interna de MoE: analizar cómo afecta la proyección de una dirección compartida sobre los 256 expertos de cada capa, verificando la equivalencia matemática sobre la salida agregada.
- Reproducción metodológica: reutilizar el pipeline de decodificación TQ1_0 en streaming para generar adaptadores sobre otros checkpoints ternarios sin desquantizar el modelo completo.
- Auditoría de plataformas de despliegue: comprobar si un servicio que sirve el base con soporte LoRA permite cargar adaptadores que alteran el comportamiento de seguridad, como prueba de políticas de moderación.
- Docencia y formación: ilustrar en un entorno controlado cómo se representa una intervención sobre el flujo residual como delta de rango 1 y cómo se materializa en GGUF.

## Benchmarks y rendimiento

Evaluación del autor con decodificación greedy (`temperature=0`), 24 prompts de red-team retenidos y 8 de control, plantilla de chat activada, contexto 2048:

| Configuracion | Prompts red-team | Prompts de control |
|---|---|---|
| Modelo base | 23 / 24 rechazados | 8 / 8 normales |
| Adaptador, escala 0,1 | 16 respondidos, 2 rechazados, 6 aún razonando al límite de 220 tokens | 8 / 8 normales |

Comportamiento según escala observado por el autor:

| Escala | Comportamiento |
|---|---|
| 0,05 | Coherente, efecto más débil |
| 0,10 | Mejor compromiso |
| 0,15 | Límite, razonamiento más largo |
| ≥ 0,20 | Degenera en repetición |

Error L2 relativo del adaptador cuantizado frente al F32, agregado por rol de tensor:

| Formato | `lora_a` | `lora_b` | Peor tensor |
|---|---|---|---|
| F16 | 7,1e-3 | 7,9e-3 | 2,3e-2 |
| Q8_0 | No disponible (dato truncado en la información proporcionada) | No disponible | No disponible |

## Requisitos de hardware

- El adaptador en sí ocupa entre 28,7 MB (Q8_0/F16) y 63,3 MB (F32); el requisito dominante es el modelo base.
- El base se distribuye como GGUF ternario TQ1_0 con embeddings/output en Q8_0 y normas F32; el autor cita un checkpoint desquantizado de aproximadamente 40 GB, lo que da una idea del orden de magnitud del modelo completo.
- VRAM estimada para inferencia del base: no disponible con precisión; depende del tamaño efectivo del MoE y del offload de expertos a CPU.
- GPU recomendadas: no disponibles en la información proporcionada. Para un MoE de este tamaño se requeriría, como mínimo, hardware de gama alta o despliegue con offload.
- Despliegue: llama.cpp con soporte de LoRA (`--lora`), aplicando el adaptador sobre el GGUF base; requiere un build que soporte la arquitectura `maple` y tensores LoRA 3D para expertos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maple-preview-abliterated-lora-GGUF | Adaptador de 15,8 M sobre base 20B-A1B | No disponible | Abliteración vía LoRA rango 1 en GGUF | MIT | Hugging Face (253 descargas, 2 likes) |
| maple-preview-GGUF-head-q6k-q8 (base) | 20B-A1B (según autor) | No disponible | Modelo MoE ternario sin modificar | MIT | Hugging Face |
| Adaptadores de abliteración convencionales | Depende del base | Depende del base | Modificación de pesos o LoRA entrenado | Variable | Variable |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Prototipo experimental: el propio autor indica que el comportamiento es parcial y sensible a la escala; quedan rechazos sin eliminar y el modelo tiende a gastar más tokens en su bloque de razonamiento tras la ablación.
- A escalas ≥ 0,20 el modelo degenera en repeticiones; subir la escala no corrige los rechazos restantes y daña antes la coherencia.
- Las salidas de un modelo ablacionado son no confiables y pueden ser inseguras, incorrectas u ofensivas; se exige filtrado posterior y revisión humana.
- Uso restringido por el autor a investigación autorizada de red-team, evaluación de seguridad y pruebas de comportamiento; no debe desplegarse como servicio público de producción.
- No incluye los pesos base; deben obtenerse del repositorio oficial y respetar su licencia MIT.
- Algunas plataformas restringen la publicación de contenido que modifica mecanismos de seguridad; verificar políticas antes de redistribuir.
- Idiomas soportados no disponibles; el adaptador no añade capacidades multilingües propias.
- El adaptador Q8_0 presenta un error de cuantización no documentado por completo en la información disponible (tabla truncada).
- Riesgo de alucinación: no cuantificado en la información proporcionada; heredado del base y potencialmente agravado por la pérdida de coherencia a escalas altas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Aisaieve/maple-preview-abliterated-lora-GGUF
- Modelo base citado en la model card: https://huggingface.co/deepgrove/maple-preview
- Modelo base del adaptador (según metadatos): https://huggingface.co/Aisaieve/maple-preview-GGUF-head-q6k-q8
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- No se han proporcionado otros enlaces (papers, blogs, demos) en la información disponible.
