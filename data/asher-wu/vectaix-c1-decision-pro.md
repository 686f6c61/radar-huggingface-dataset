# Asher-Wu/vectaix-c1-decision-pro

## Resumen

Vectaix C1 Decision Pro es un modelo de verificación química calibrada y decision-gating multimodal, desarrollado por Vectaix Lab (University of Colorado Boulder y University of Illinois Urbana-Champaign) en colaboración con OpenMined, y publicado en Hugging Face por el usuario Asher-Wu. Se construye sobre el backbone híbrido `Qwen/Qwen4-35B-A3B`, una arquitectura que combina MoE disperso con Gated-DeltaNet, con 35B parámetros totales y 3,0B activos por token. El modelo resuelve un problema concreto: emitir veredictos calibrados (ACCEPT, REJECT o ABSTAIN) sobre soluciones químicas candidatas, incluyendo trazas visuales como espectros, esquemas de reacción y estereoquímica 2D.

La relevancia de este modelo radica en su enfoque de selective prediction: no solo clasifica, sino que cuantifica la incertidumbre mediante probabilidades calibradas con temperatura (`T* = 1.1850`) y ofrece abstención explícita cuando faltan parámetros experimentales. Incorpora además un modo de crítica estructurada bilingüe (inglés y chino) que audita errores de signo, conversiones de unidades, inversiones estereoquímicas y fallos estequiométricos antes de emitir el veredicto final.

El modelo forma parte de la escalera de verificación Vectaix C1 (0,75B v1 → 4,21B Decision → 35B-A3B Decision Pro) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 111,9 GB e incluye pesos en safetensors, un ViT de 1,3B parámetros y una tabla N-gram de 20,5B parámetros anclada en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido con Gated-DeltaNet (backbone Qwen4-35B-A3B) más ViT para visión |
| Parámetros totales | 35B (backbone); 56,8B pesos almacenados en disco incluyendo ViT de 1,3B y tabla N-gram de 20,5B |
| Parámetros activos | 3,0B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards verificados con SHA-256) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos dispersa (MoE) que activa 3,0B parámetros por token sobre un total de 35B, combinado con capas Gated-DeltaNet. Sobre este backbone se aplica un ajuste fino con LoRA por capas cuyo rango se asigna mediante un problema MILP resuelto con Gurobi 14.0.0 (asignación heterogénea de rangos por capa). La fusión de los adaptadores se realiza con una técnica denominada Modality-Decoupled WiSE-FT, que mergea los pesos de forma lossless a BF16, resultando en 22 shards safetensors verificados con SHA-256.

El modelo incorpora un ViT de 1,3B parámetros para verificación visual multimodal de seis paneles (estereoquímica esquelética 2D, espectros NMR/IR/MS, esquemas de reacción y gráficas de química física). También incluye una tabla N-gram de 20,5B parámetros anclada en CPU, aunque la model card no detalla su función exacta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La calibración de temperatura (`T* = 1.1850`) se aplica sobre los logits de los tres tokens de veredicto (`[93997, 762, 1803]`) para producir probabilidades calibradas en un solo forward pass.

## Capacidades

- Verificación química calibrada en tres clases (ACCEPT, REJECT, ABSTAIN) con probabilidades calibradas por temperatura en un solo forward pass (modo A).
- Crítica estructurada paso a paso bilingüe (inglés y chino) que detecta errores de signo, conversiones de unidades, inversiones estereoquímicas, fallos estequiométricos y parámetros experimentales ausentes (modo B, `reasoning_effort="high"`).
- Verificación visual multimodal de seis paneles: estereoquímica 2D, espectros NMR/IR/MS, esquemas de reacción y gráficas de química física.
- Selective prediction con abstención explícita cuando la información es insuficiente para emitir un veredicto fundamentado.
- Procesamiento image-text-to-text mediante `AutoProcessor` y `Qwen4MoeForConditionalGeneration`.
- Soporte de plantilla de chat con parámetro `reasoning_effort` para alternar entre modo de scoring y modo de crítica.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Verificación automática de soluciones químicas en plataformas educativas: el modelo evalúa si la respuesta de un estudiante es químicamente válida y emite ABSTAIN cuando faltan datos experimentales, evitando falsos positivos en la corrección automática.
- Auditoría de pipelines de cálculo termodinámico: integrado como verificador en un sistema que genera cálculos de ΔG, ΔH o ΔS, detecta errores de signo y conversiones de unidades antes de que los resultados lleguen a producción.
- Revisión de literatura científica con trazas visuales: el modelo puede verificar si una estructura estereoquímica representada en 2D coincide con la descrita en el texto o si un espectro NMR es coherente con la molécula propuesta.
- Reward model en pipelines de RLHF para química: las probabilidades calibradas de ACCEPT/REJECT permiten puntuar soluciones candidatas generadas por otros modelos y construir señales de recompensa con abstención controlada.
- Control de calidad en síntesis química asistida por IA: verificación de esquemas de reacción y estequiometría antes de ejecutar protocolos experimentales, con capacidad de rechazar propuestas que omiten parámetros críticos.
- Filtrado de datasets químicos a gran escala: uso del modo A (single-forward) para clasificar rápidamente pares problema-solución y descartar candidatos inválidos con umbrales de confianza calibrados.
- Sistemas de tutoría bilingüe (inglés-chino): el modo B genera críticas detalladas que explican por qué una solución es incorrecta, útiles en entornos educativos donde se requiere feedback estructurado.

## Benchmarks y rendimiento

| Benchmark / Métrica | Vectaix C1 Decision (4,21B) | Vectaix C1 Decision Pro (35B-A3B / 3,0B act.) |
|---|---|---|
| Matched Unseen-Stem Held-Out (N=1.169) precisión 3 vías | 90,76% | 92,13% |
| Matched Unseen-Stem Held-Out (N=1.169) AUROC verificador | 0,9531 | 0,9598 |
| Matched Unseen-Stem Held-Out (N=1.169) Macro-F1 / ABSTAIN F1 | 0,9096 / 1,0000 | 0,9341 / 1,0000 |
| Matched Unseen-Stem Held-Out (N=1.169) ECE calibrado | 0,0251 | 0,0087 |
| Image-Disjoint Multimodal Held-Out precisión 3 vías / AUROC | solo texto | 91,67% / 0,9503 |
| OOD MMLU-Pro Chemistry (N=1.132) AUROC candidato | 0,7286 | 0,8656 |
| OOD MMLU-Pro Chemistry (N=1.132) BoN / WVote accuracy | 69,96% / 73,32% | 77,65% / 78,98% |
| Official ChemBench 2.0.9 (N=2.785) panel compacto BoN / WVote | 56,19% / 56,98% | 58,92% / 60,18% |
| Official ChemBench 2.0.9 (N=2.785) Ultra Cross-Scale + Decision Pro WVote | — | 68,90% |
| Official ChemBench 2.0.9 (N=2.785) Frontier Selective Prediction AURC | — | 0,1550 |
| Unseen ChemVision-120 (240 trazas visuales) AUROC multimodal | solo texto | 0,5300 |

## Requisitos de hardware

- El repositorio ocupa 111,9 GB e incluye pesos en BF16, ViT de 1,3B y tabla N-gram de 20,5B anclada en CPU. La VRAM necesaria para inferencia en BF16 no se especifica en la información disponible.
- La tabla N-gram de 20,5B parámetros está anclada en CPU, por lo que parte de la memoria se reserva en RAM del sistema en lugar de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del backbone (35B parámetros en BF16) y el ViT adicional, se requiere hardware de clase数据中心 (A100, H100) o múltiples GPU consumer, pero no se confirma en la model card.
- Opciones de despliegue: el quickstart oficial usa `transformers` con `AutoProcessor` y `Qwen4MoeForConditionalGeneration` con `device_map="auto"` y `torch_dtype=torch.bfloat16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Decision Pro | 35B totales / 3,0B activos | no disponible | Verificación química multimodal calibrada | Apache 2.0 | Hugging Face |
| Vectaix C1 Decision | 4,21B | no disponible | Verificación química (solo texto) | no disponible | Hugging Face (familia Vectaix) |
| Vectaix C1 0.75B v1 | 0,75B | no disponible | Verificación química (versión inicial) | no disponible | Hugging Face (familia Vectaix) |

No se dispone de información sobre modelos comparables de otros desarrolladores en la misma categoría (verificación química calibrada con selective prediction) en la información proporcionada.

## Limitaciones y advertencias

- El AUROC multimodal en ChemVision-120 es de 0,5300, apenas por encima del azar, lo que indica que la verificación visual en dominios no vistos es débil y no debe usarse como única señal en producción.
- El modelo solo soporta inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en el modo B (crítica estructurada), donde el modelo genera texto libre antes del veredicto.
- La calibración de temperatura (`T* = 1.1850`) y los IDs de veredicto (`[93997, 762, 1803]`) están fijados para esta versión concreta; cualquier cambio de tokenizador o de pesos invalidaría el scoring calibrado.
- El uso de `trust_remote_code=True` en el quickstart implica ejecutar código del repositorio, lo que requiere auditoría previa en entornos de producción.
- La tabla N-gram de 20,5B parámetros anclada en CPU puede introducir latencia adicional y consumo de RAM no trivial.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de los benchmarks incluidos.
- No se han publicado datos sobre sesgos demográficos, de género o culturales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-decision-pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
