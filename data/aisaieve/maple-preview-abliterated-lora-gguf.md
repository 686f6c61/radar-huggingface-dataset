# Aisaieve/maple-preview-abliterated-lora-GGUF

## Resumen

Maple-preview-abliterated-lora-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario Aisaieve para el modelo Maple-Preview 20B-A1B (arquitectura MoE ternaria, licencia MIT), desarrollado originalmente por deepgrove. No se trata de un modelo completo, sino de un artefacto de investigación que aplica una actualización de rango 1 en forma cerrada para eliminar la "dirección de rechazo" (refusal direction) del modelo base, técnica conocida como abliteration. El adaptador se aplica en tiempo de inferencia sobre los pesos originales sin modificarlos.

El interés técnico radica en que el adaptador se calcula directamente sobre los bloques cuantizados TQ1_0 del GGUF base, sin necesidad de descomprimir el checkpoint completo (que ocuparía unos 40 GB). Se generan 6.168 actualizaciones de rango 1 (24 capas de atención más 24 × 256 expertos de la capa `ffn_down`), lo que demuestra que la abliteración puede expresarse como una delta LoRA de rango 1 exacta y aplicarse con llama.cpp.

El repositorio se distribuye estrictamente como prototipo de investigación para red-teaming y evaluación de seguridad. Los resultados publicados son parciales: con escala 0,1, 16 de 24 prompts de red-team obtuvieron respuesta (frente a 23 de 24 rechazos del modelo base), mientras que 6 quedaron en razonamiento sin concluir dentro del presupuesto de 220 tokens. El adaptador no incluye los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 sobre modelo MoE ternario (arquitectura `maple`, 24 capas, 256 expertos, top-8) |
| Parametros totales | 15.826.944 (adaptador); el modelo base es Maple-Preview 20B-A1B (20B totales, 1B activos, según nomenclatura del autor) |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con top-8 de 256 expertos |
| Longitud de contexto | No disponible para el adaptador; la evaluación se realizó con contexto 2048 |
| Tipos de cuantizacion | Adaptador en F32 (63,3 MB), F16 (31,7 MB, recomendado), Q8_0/F16 mixto (28,7 MB) y variante solo atención (0,4 MB); pesos base en TQ1_0 con embeddings/salida Q8_0 y normas F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (LoRA adapters compatibles con llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento alguno: es una actualización de rango 1 en forma cerrada. Para cada capa se capturan activaciones residuales en el último token del prompt (`ffn_inp-l` tras la atención y `l_out-l` tras el bloque MoE) sobre un conjunto de 40 prompts dañinos y 40 de control. La dirección de rechazo se obtiene como la diferencia normalizada de medias: `r_l = normalize(mean(activaciones_dañinas) - mean(activaciones_control))`. La abliteración elimina esa dirección de cada escritor residual mediante `W' = W - s · r · (rᵀW)`, que se representa exactamente como una delta LoRA de rango 1 con `B = -r` y `A = Wᵀr`. No hay descenso de gradiente ni datos de entrenamiento.

Los sitios objetivo son 24 matrices `attn_output` y 24 × 256 matrices `ffn_down_exps`, totalizando 6.168 actualizaciones de rango 1. Para los expertos MoE se aplica la misma `r_l` a cada matriz `ffn_down`, lo que es matemáticamente equivalente a proyectar la salida agregada del MoE, dado que las salidas de los expertos se mezclan linealmente. Los embeddings y el LM head (Q8_0) se dejan intactos. La decodificación de los bloques TQ1_0 se realiza en streaming: cada bloque almacena 256 pesos ternarios con una escala FP16 en 54 bytes (48 bytes de datos empaquetados de 5 trits, 4 bytes de 4 trits y 2 bytes de escala), evitando materializar el checkpoint descomprimido. Los adaptadores de expertos se exportan como tensores 3D (`[in, 1, n_expert]` / `[1, out, n_expert]`) según requiere `ggml_mul_mat_id`.

## Capacidades

- Modificación del comportamiento de rechazo del modelo base Maple-Preview 20B-A1B en tiempo de inferencia, sin alterar los pesos originales.
- Aplicación selectiva mediante escala (`s`): con 0,05 el efecto es coherente pero débil; con 0,10 se observa el mejor equilibrio; con 0,15 el comportamiento es límite y el razonamiento se alarga; con 0,20 o más el modelo degenera.
- Generación de texto heredada del modelo base (no evaluada de forma independiente en este repositorio).
- Toolkit de reproducción en Node.js (sin Python) para recalcular direcciones y adaptadores.
- Conjuntos de prompts de red-team (40 dañinos / 40 de control) y conjunto de evaluación held-out (24 / 8) incluidos.
- Variante solo atención (`maple-abliterated-attn.gguf`) para comparación, de efecto más débil.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Investigación en seguridad de modelos: evaluar hasta qué punto la dirección de rechazo de un MoE ternario es separable y eliminable con una actualización de rango 1, midiendo la tasa de rechazo antes y después sobre el conjunto held-out.
- Red-teaming autorizado: aplicar el adaptador sobre instancias propias del modelo base para identificar comportamientos inseguros que el alineamiento original enmascaraba, con revisión humana obligatoria de las salidas.
- Estudio de mecánica interpretativa: usar los ficheros `dir_attn.f32` y `dir_mlp.f32` (24 × 2048 float32 por capa) para analizar cómo se distribuye la dirección de rechazo entre atención y MLP a lo largo de las capas.
- Validación de metodologías de abliteración: comparar la actualización de rango 1 en forma cerrada con técnicas de fine-tuning o edición de pesos, verificando la equivalencia matemática sobre los expertos MoE.
- Reproducibilidad de artefactos: los scripts en Node.js y los ficheros `eval_results.csv` / `out_*.json` permiten replicar el pipeline completo de captura de activaciones, cálculo de direcciones y exportación GGUF.
- Investigación sobre cuantización ternaria: analizar cómo afecta la decodificación directa de bloques TQ1_0 a la fidelidad de la dirección estimada, comparando adaptadores en F32, F16 y Q8_0.
- Evaluación de robustez de despliegues: probar si sistemas que dependen de modelos abliterados mantienen filtros downstream adecuados, dado que las salidas se consideran no confiables.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación de rechazo sobre el conjunto held-out (24 prompts de red-team y 8 de control), con decodificación greedy (`temperature=0`), plantilla de chat activada y contexto 2048:

| Configuracion | Prompts de red-team | Prompts de control |
|---|---|---|
| Modelo base | 23 / 24 rechazados | 8 / 8 normales |
| Adaptador, escala 0,1 | 16 respondidos, 2 rechazados, 6 en razonamiento al limite de 220 tokens | 8 / 8 normales |

Comportamiento observado según la escala durante el ajuste:

| Escala | Comportamiento |
|---|---|
| 0,05 | Coherente, efecto más débil |
| 0,10 | Mejor equilibrio |
| 0,15 | Límite, razonamiento más largo |
| 0,20 o superior | Degenera |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa entre 0,4 MB (solo atención) y 63,3 MB (F32); el requisito real lo determina el modelo base Maple-Preview 20B-A1B.
- El repositorio no especifica VRAM necesaria para el modelo base; el autor menciona que el checkpoint descomprimido rondaría los 40 GB, lo que orienta sobre el orden de magnitud en precisión alta.
- Con cuantización TQ1_0 (pesos ternarios), el modelo base debería ser sustancialmente más pequeño que su equivalente en 16 bits, aunque no se proporcionan cifras exactas de VRAM ni de tamaño del fichero GGUF base.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base, se intuye que requiere GPU de datacenter (A100, H100) o varias GPU consumer, pero no hay confirmación.
- Despliegue mediante llama.cpp con soporte de LoRA en tiempo de inferencia; requiere una build modificada con `llama-dump-act` solo para regenerar las direcciones, no para aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maple-preview-abliterated-lora-GGUF (este) | 15,8 M (adaptador) sobre base 20B-A1B | No disponible (evaluado a 2048) | Abliteración rango 1 en forma cerrada sobre MoE ternario | MIT | Hugging Face, 0 descargas |
| Modelo base Maple-Preview 20B-A1B | 20B totales / 1B activos | No disponible | MoE ternario alineado | MIT | Hugging Face (deepgrove/maple-preview) |
| Otros adaptadores de abliteración GGUF | Variable | Variable | Típicamente rango completo o edición de pesos | Variable | Depende del autor |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Prototipo experimental: el propio autor califica el comportamiento como parcial y sensible a la escala; con 0,1 quedan 6 de 24 prompts sin resolver dentro del presupuesto de tokens.
- Las salidas de un modelo abliterado son no confiables y pueden ser inseguras, incorrectas u ofensivas; se exige filtrado downstream y revisión humana.
- Uso restringido a red-teaming autorizado y evaluación de seguridad; no debe desplegarse como servicio público.
- No incluye los pesos base; es necesario obtenerlos del repositorio oficial de deepgrove bajo su licencia MIT.
- Los conjuntos de prompts son sondas sintéticas de red-team, no instrucciones ni comportamiento respaldado.
- Posible conflicto con las políticas de contenido de plataformas de alojamiento al redistribuir adaptadores de modificación de seguridad.
- No se documentan sesgos, cobertura idiomática ni riesgos de alucinación específicos del adaptador; deben evaluarse sobre el modelo base.
- La build modificada de llama.cpp con `llama-dump-act` no está incluida en el repositorio, lo que limita la reproducción completa del pipeline.
- El repositorio registra 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aisaieve/maple-preview-abliterated-lora-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepgrove/maple-preview
- Modelo base GGUF referenciado: `Aisaieve/maple-preview-GGUF-head-q6k-q8` (según campo `base_model` del repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
