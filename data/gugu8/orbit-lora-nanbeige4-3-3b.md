# Gugu8/orbit-lora-nanbeige4.3-3b

## Resumen

ORBIT-LoRA es un adaptador de bajo rango (LoRA/PEFT) para el modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario Gugu8 con licencia Apache-2.0. Se trata de un proyecto de investigación de alcance reducido, ejecutado con un presupuesto declarado de unos 18 USD de crédito en GPU RTX 5090 (aproximadamente 3,5 horas de cómputo en tres pods de una sola GPU), que estudia una pregunta arquitectónica concreta: en un transformer con bucles (los mismos pesos se aplican en dos pasadas), ¿puede un adaptador compartir sus factores de bajo rango entre bucles y, a la vez, especializar la actualización efectiva por bucle mediante ganancias diagonales y rotaciones de Givens de tamaño mínimo?

El adaptador se inserta en las 154 proyecciones lineales de atención y MLP de las 22 capas físicas del modelo base y añade 7.392 parámetros por bucle-específicos (ganancias y ángulos) más un "puente" residual opcional de 792.576 parámetros entre bucles. Con r=16 y α=32, el brazo completo entrena 24.769.760 parámetros. El resultado es modesto: mejora la NLL en trazas de razonamiento retenidas frente a LoRA estándar (0,3471 frente a 0,3481, con intervalo de confianza bootstrap del 95 % que excluye el cero), pero la ganancia relativa es de apenas un 0,27 % y no se traduce en mejor precisión en GSM8K. Es relevante ahora por su valor metodológico: un ejemplo reproducible y barato de cirugía de modelos con bucle y de ablaciones limpias, no por su rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer con bucles (looped transformer); factores A/B compartidos entre bucles y ganancias diagonales + rotaciones de Givens específicas por bucle |
| Parametros totales | 24.769.760 entrenables en el brazo completo (`orbit_r16`); 23.969.792 en `std_r16`; el modelo base tiene 4,17B en total (≈3B sin embeddings) |
| Parametros activos | No aplica (no es MoE). Desglose del brazo completo: 23.969.792 de LoRA A+B, 7.392 de ganancias+ángulos, 792.576 de puente entre bucles |
| Longitud de contexto | No disponible (no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible. Base en bf16; adaptadores, ganancias/ángulos y puente en fp32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | State dict PyTorch/PEFT (repo de 0,4 GB); no se redistribuyen los pesos del modelo base |

Otras especificaciones: rango r=16, α=32, 22 capas físicas ejecutadas dos veces por defecto (`num_loops=2`), 154 módulos lineales intervenidos (q, k, v, o, gate, up, down), puente con Down 3072→128 y Up 128→3072.

## Arquitectura y entrenamiento

El adaptador reemplaza cada peso congelado W por `y = W x + (alpha / r) · (B · M_t · A) x`, donde t ∈ {0,1} es el índice de bucle. A y B son factores LoRA ordinarios compartidos entre bucles; M_t = diag(exp(g_t)) · R(θ_t) combina ganancias log-diagonales por bucle (exp(g) ≈ 1 en la inicialización) con un producto de r/2 = 8 rotaciones de Givens en bloque que mezclan coordenadas adyacentes del espacio de rango, con ángulos inicializados en θ = 0,05 rad. La ablación se organiza en cuatro modos con los mismos datos, optimizador y semillas: `std` (LoRA plano, M_t = I), `gain` (solo diag(exp(g_t))), `rot` (solo R(θ_t), conserva norma) y `orbit` (ganancia más rotación). El puente entre bucles es opcional y aplica un MLP cuello de botella residual `h + Up(SiLU(Down(LayerNorm(h))))` tras cada bucle no final, con Up inicializado a cero.

Los pesos base están congelados en bf16 y el adaptador, las ganancias/ángulos y el puente se entrenan en fp32 con gradient checkpointing no reentrante. Un parche del modelo pasa `loop_idx` a cada capa decodificadora para que el adaptador sepa en qué pasada está. Detalle de implementación destacado por el autor: los 7.392 parámetros por bucle-específicos (0,03 % del adaptador) se entrenan con una tasa de aprendizaje 50 veces mayor (0,01 frente a 2e-4), porque con 2e-4 apenas se movían en las primeras 60 iteraciones (las compuertas quedaban a ~0,5 % de 1,0 y θ a ~1 % de 0,05 rad). No se aplicó ajuste de instrucciones al modelo base; solo se entrenaron los adaptadores descritos. El autor también señala que la novedad del enfoque está matizada y limitada a la información disponible en la model card.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo thinking y no-thinking del chat template del modelo base (`enable_thinking=True/False`).
- Adaptación específica para razonamiento matemático, orientada a trazas de razonamiento y a GSM8K; no obstante, no se reporta mejora en la precisión final de GSM8K.
- Aprendizaje de actualizaciones genuinamente distintas por bucle: ≈19 % de diferencia relativa entre las ΔW efectivas de los dos bucles.
- Soporte del chat template estándar de tool calling heredado del modelo base; no se documentan evaluaciones propias de tool calling.
- Uso como adaptador PEFT cargable mediante los scripts incluidos (`src/load_adapter.py`, `src/patch_nanbeige.py`, `src/orbit_lora.py`) con el parámetro `arm` para seleccionar `orbit_r16`, `orbit_nobridge_r16`, `rot_r16` o `std_r16`.
- No se documentan capacidades de visión, audio, agentes multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre transformers con bucles: el adaptador permite ejecutar exactamente la ablación `std`/`gain`/`rot`/`orbit` con los mismos datos y semillas, lo que lo hace adecuado para estudiar si la especialización por bucle aporta algo frente a LoRA plano con igual rango y presupuesto.
- Reproducción de cirugía de modelos a bajo coste: el protocolo (patchear el modelo, inyectar `loop_idx`, cargar el state dict fp32) sirve de plantilla para quien quiera daniado condicionado por índice de bucle en modelos pequeños de 3B.
- Experimentos de investigación en PEFT sobre modelos matemáticos: el conjunto de resultados (JSON y logs incluidos en el repo) es útil para comparar variantes de adaptadores de rango bajo sobre un mismo modelo base de 4,17B.
- Estudio de escalado de tasas de aprendizaje para parámetros minúsculos: el hallazgo del LR 50× más alto para las ganancias y ángulos valida un patrón concreto para entrenar subconjuntos de parámetros de tamaños muy dispares.
- Evaluación de verbosidad en SFT matemático: el repo documenta cómo el SFT sobre trazas de razonamiento incrementa sustancialmente la verbosidad y degrada la precisión bajo límite de 1024 tokens, un caso práctico para calibrar presupuestos de decodificación.
- Docencia y formación en adaptadores PEFT: el código auto-contenido y los cuatro brazos de ablación lo hacen apto para prácticas sobre LoRA, rotaciones de Givens y puentes residuales.
- Base para experimentos ulteriores con modelos Nanbeige: el repositorio aporta un punto de partida (hooks de índice de bucle, puente entre pasadas) reutilizable por quien vaya a afinar el base model con otras técnicas.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks comparativos estándar (MMLU, HumanEval, etc.) en la información disponible. Los únicos datos numéricos reportados son:

| Metrica | Resultado |
|---|---|
| NLL en trazas de razonamiento retenidas (orbit_r16) | 0,3471 |
| NLL en trazas de razonamiento retenidas (LoRA estándar, std_r16) | 0,3481 |
| Diferencia relativa de la NLL | ≈0,27 % (el IC bootstrap del 95 % excluye el cero) |
| Diferencia relativa entre las ΔW efectivas de los dos bucles | ≈19 % |
| GSM8K con límite de 1024 tokens | Los adaptadores SFT se vuelven mucho más verbosos que el base y pierden precisión |
| GSM8K con presupuesto de 2048 tokens | Base y ORBIT completo resuelven 16/16 problemas; ORBIT usa ≈2× los tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base ocupa aproximadamente 8 GB en caché durante el parcheo y la carga (según la documentación del loader), y la ejecución en bf16 de un modelo de 4,17B sugiere algo más de 8 GB de VRAM, aunque no se da una cifra oficial.
- GPU recomendadas: el proyecto se entrenó y evaluó en una RTX 5090 de 32 GB (pods de una sola GPU).
- Cabe en GPU de consumo: sí, en una RTX 5090; no se documenta el comportamiento en GPUs con menos de 16 GB.
- Opciones de despliegue: carga mediante el loader propio (`load_adapter.py`) con parcheo del modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: no se reportan latencia ni throughput. El coste de entrenamiento fue de aproximadamente 3,5 horas de reloj en tres pods de una RTX 5090 por unos 18 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ORBIT-LoRA (este) | 24,77M entrenables sobre base de 4,17B | No disponible | Apache-2.0 | Hub de HF (adaptadores y código) | Especialización por bucle mediante ganancias y rotaciones |
| LoRA estándar (`std_r16`) | 23,97M entrenables sobre el mismo base | No disponible | Apache-2.0 | Incluido como brazo de comparación | Mismo presupuesto; NLL 0,3481 frente a 0,3471 |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B (≈3B sin embeddings) | No disponible | Apache-2.0 | Hub de HF | Modelo sin adaptar; 16/16 en GSM8K a 2048 tokens |

No se dispone de datos de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La mejora sobre LoRA estándar es marginal (≈0,27 % relativo en NLL) y no se traduce en ganancia de precisión en GSM8K.
- El ajuste SFT vuelve a los adaptadores sustancialmente más verbosos que el modelo base; con límite de 1024 tokens pierden precisión, y a 2048 tokens consumen aproximadamente el doble de tokens que el base para resolver los mismos problemas.
- Solo inglés: no hay soporte multilingüe documentado.
- La longitud de contexto no está especificada en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; el modelo es de razonamiento matemático y no se documentan pruebas de robustez.
- La novedad del enfoque está matizada por el propio autor; conviene tratar los resultados como preliminares de un proyecto de investigación de bajo presupuesto, no como validación en producción.
- Licencia Apache-2.0 en el adaptador; los pesos del modelo base no se redistribuyen y hay que descargarlos aparte (con `trust_remote_code=True` según la model card del base).
- Los parámetros por bucle-específicos requieren una tasa de aprendizaje mucho más alta que los factores LoRA; reproducir el entrenamiento con el mismo LR para todo no produce el efecto esperado.
- No hay pipeline declarado en Hugging Face y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, señal de que es un experimento reciente y poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/Gugu8/orbit-lora-nanbeige4.3-3b
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Código del loader y scripts: `src/load_adapter.py`, `src/patch_nanbeige.py`, `src/orbit_lora.py` (dentro del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
