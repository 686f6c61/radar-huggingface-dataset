# bsanch52/Qwen4-35B-A3B-Supercharged-v2

## Resumen

Qwen4-35B-A3B-Supercharged-v2 es un build merged en formato Apple MLX del modelo Qwen4-35B-A3B (Alibaba), publicado por el usuario bsanch52. Se trata de un fine-tune que aplica un delta de pesos de bajo rango sobre las proyecciones de atención de 74 módulos en las capas 11 a 39 del checkpoint cuantizado `mlx-community/Qwen4-35B-A3B-oQ6e-mtp`, junto con un bundle de router y sidecars (`supercharge_v2/`) que carga el hook de runtime de oMLX.

El objetivo declarado del proyecto es reducir las negativas del modelo base en prompts sensibles sin degradar el comportamiento en STEM, código o inteligencia de amenazas, mediante una proyección de espacio nulo estilo AlphaEdit contra covarianzas de activación recogidas en 40 prompts de calibración. El autor advierte explícitamente de que no es una ablación (no se proyecta fuera ninguna dirección de rechazo) pero sí parte de un LoRA construido para reducir rechazos, por lo que rechaza menos que el modelo stock.

La relevancia es limitada y experimental: es un preprint de software sin paper asociado, con 0 descargas y 0 likes en el momento de la consulta, destinado a ejecución en Apple Silicon vía MLX y oMLX. No hay datos publicados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`, familia Qwen4); delta de atención de bajo rango fusionado en 74 proyecciones de las capas 11 a 39 |
| Parametros totales | 35B según el nombre del modelo (recuento sin verificar; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | 3B según el nombre del modelo (A3B); no disponible como dato verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (oQ6e) en el checkpoint base; las 74 proyecciones modificadas se almacenan en bf16 nativo sin re-cuantizar |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 49.4 GB de tamaño de repo, 10 shards (solo `model-00004` y `model-00005` difieren del base) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos (según nomenclatura), distribuido en checkpoint MLX cuantizado a 6 bits con oQ. Sobre ese checkpoint, Supercharged-v2 fusiona un delta LoRA de rango 32 (`delta_lora.safetensors`, 746.586.112 parámetros) en 74 proyecciones de atención de las capas 11 a 39. Las capas 0 a 10 se descartan y el delta restante se somete a denoising por módulo.

El delta parte del attention LoRA Spellbreaker de benthecarman (rango 32, entrenado con IPO acotado y penalización KL para mantenerse cerca del base, tag `qwen4_r2_kl4`), construido para eliminar rechazos. V2 lo modifica con una proyección de espacio nulo estilo AlphaEdit (ridge) contra covarianzas de activación de entrada recogidas en 40 prompts de calibración (STEM, código algorítmico, inteligencia técnica de amenazas), declarados disjuntos de AIME, GPQA, LiveCodeBench, WMDP-Cyber y CTIBench. La variante seleccionada (exp_005) se eligió entre 8 variantes por KL held-out frente al base (0,0467 nats), acuerdo top-1 y un test de margen de cumplimiento ciber.

La fusión es "zero-requant": re-cuantizar W + BA a 8 bits grupo 64 añadiría ~0,0085 de RMSE de pesos (≈81% de la norma del delta) y +40% de KL held-out, por lo que las 74 proyecciones tocadas se guardan en bf16 nativo, eliminando ruido de re-cuantización y el overhead del wrapper LoRA en runtime a cambio de +0,75 GB de RAM. El bundle `supercharge_v2/` ("Hybrid v2.0", eje 1 retirado, ejes 2 a 4 mantenidos) incluye un presupuesto de thinking acotado en el hook de runtime. No hay paper asociado; el código está en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto y razonamiento en modo thinking con presupuesto acotado gestionado por el hook de runtime.
- Reducción de negativas en prompts sensibles respecto al modelo stock (no es una ablación; parte de un LoRA anti-rechazo).
- Preservación declarada de comportamiento en STEM, código algorítmico e inteligencia técnica de amenazas mediante la proyección de espacio nulo.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Evaluación de técnicas de edición de pesos en MLX: el repositorio incluye scripts de construcción y fusión (`build_surgical_delta_lora.py`, `fit_hybrid_v2.py`, `merge_delta_lora_checkpoint.py`) que sirven como referencia reproducible para experimentos de deltas LoRA fusionados sin re-cuantización.
- Investigación sobre mitigación de rechazos: útil para estudiar el compromiso entre reducción de negativas y preservación de capacidades mediante proyección de espacio nulo, con métricas de KL held-out documentadas.
- Pruebas de inferencia local en Apple Silicon: al estar en formato MLX con cuantización 6-bit, encaja en flujos de trabajo con oMLX en equipos con memoria unificada amplia.
- Análisis de seguridad y cumplimiento: el test de margen de cumplimiento ciber del proyecto permite evaluar cómo un delta anti-rechazo afecta a respuestas en dominios de amenazas técnicas.
- Benchmarking de robustez de cuantización: la comparación entre re-cuantizar a 8 bits frente a mantener bf16 nativo (+0,75 GB de RAM a cambio de eliminar ~0,0085 de RMSE) es un caso de estudio concreto para decidir estrategias de almacenamiento.
- Reproducción de experimentos de selección de variantes: los 8 candidatos evaluados por KL, acuerdo top-1 y margen de cumplimiento documentan un protocolo de selección aplicable a otros fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que V1 reportaba una mejora en AIME 2024+2025 de 36,7% a 51,7% medida contra un control stock con 28 de 60 generaciones desbocadas, y que V2 se compara contra un control stock sin límite de tokens; sin embargo, no se incluyen cifras de V2 en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 49,4 GB; el delta añade +0,75 GB de RAM respecto al checkpoint base al mantener 74 proyecciones en bf16. El recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Cabe en consumer GPU: no disponible; requiere memoria unificada de Apple Silicon suficiente para ~50 GB de pesos más overhead de runtime.
- Opciones de despliegue: MLX y oMLX (runtime con hook que carga `supercharge_v2/`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bsanch52/Qwen4-35B-A3B-Supercharged-v2 | 35B totales / 3B activos (sin verificar) | no disponible | sin benchmarks publicados | apache-2.0 | HF, MLX 6-bit |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B (base) | no disponible | no disponible | apache-2.0 | HF, MLX 6-bit |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B / 3B (base) | no disponible | no disponible | apache-2.0 | HF, LoRA PEFT |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | apache-2.0 | HF, pesos originales |

## Limitaciones y advertencias

- No es una ablación: parte de un LoRA construido para eliminar rechazos, por lo que rechaza menos que el modelo stock en prompts sensibles.
- No debe interpretarse como resultado ni respaldo del equipo Qwen ni de benthecarman.
- Preprint de software sin paper ni revisión por pares; 0 descargas y 0 likes en el momento de la consulta.
- Solo inglés y chino; sin datos de contexto máximo.
- Sin benchmarks publicados de V2; las cifras de V1 se midieron contra un control con generaciones desbocadas, lo que el propio autor califica de evidencia insuficiente.
- El recuento de parámetros no está verificado.
- El delta se calibró con 40 prompts escritos ad hoc; su generalización fuera de esos dominios no está documentada.
- Licencia Apache 2.0 compatible con uso comercial, pero el requisito de declarar cambios recae en quien redistribuya el derivado.
- Dependencia de runtime específico (MLX/oMLX con hook); no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-v2
- Repositorio de código: https://github.com/Brsanch/qwen4-supercharge
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Spellbreaker: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Código Spellbreaker: https://github.com/benthecarman/spellbreaker
- Sitio Spellbreaker: https://spellbreak.ai/
- Versión V1: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Repo solo adaptador: bsanch52/Qwen4-35B-A3B-Supercharged-v2-Adapter (sin URL directa en la información disponible)
