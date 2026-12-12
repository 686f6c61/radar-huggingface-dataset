# Hanlard/ProtScribe-RL-Stage1

## Resumen

ProtScribe-RL-Stage1 es un modelo de 9.475 millones de parámetros (9B) desarrollado por Hanlard que convierte una descripción en lenguaje natural de una función proteica deseada en una secuencia de aminoácidos. Se construye sobre el backbone Qwen/Qwen3.5-9B mediante ajuste fino supervisado (SFT) seguido de aprendizaje por refuerzo condicionado por recuperación de información. Forma parte de una trayectoria de cuatro etapas publicada junto al preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, diciembre de 2026), y cada etapa se libera como repositorio independiente para inspeccionar el efecto del currículo.

Este checkpoint concreto (Stage1-RL70k-step1450) se inicializa desde ProtScribe-SFT y aplica RL sobre 70.000 prompts y 1.450 pasos de optimización. Es la configuración principal del artículo: alcanza un 99,89 % de secuencias válidas, la mejor novedad de la familia (34,01) y una ganancia de +8,82 puntos en la recompensa funcional de ProTrek respecto a SFT, a cambio de un pLDDT más bajo (71,19) y menor recuperación InterPro que el checkpoint SFT.

El modelo es relevante porque demuestra que un LLM generalista de 9B, sometido a un currículo de RL con recuperación, puede igualar o superar a sistemas de referencia en diseño de proteínas guiado por lenguaje natural. La licencia Apache 2.0 y el formato safetensors facilitan su uso en investigación y en pipelines de ingeniería de proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5-9B) |
| Parametros totales | 9.475.349.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 18,9 GB en disco; repo de 19,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-9B. Sobre ella se aplica un currículo de cuatro etapas: preentrenamiento continuado sobre un corpus anotado automáticamente de aproximadamente 60.000 millones de tokens; ajuste fino supervisado sobre diseños filtrados por verificador; RL condicionado por recuperación (esta etapa); y RL composicional que construye nuevos prompts a partir de los puntos de conocimiento que el checkpoint anterior todavía falla.

En esta etapa, para cada punto de conocimiento el currículo recupera datos de entrenamiento relevantes y construye con ellos los prompts de RL. El entrenamiento parte de ProtScribe-SFT y cubre 70.000 prompts en 1.450 pasos de optimización. La recompensa de validación en ProTrek (escala x100) pasa de 14,92 en SFT a 23,74 en esta etapa. El modelo se evaluó con decodificación a temperatura 0,6 y top-p 0,95 con max_tokens=2048 para la pista de diseño de ProteinArena (870 prompts, diez candidatos por prompt), y a temperatura 0,2 para las filas de estructura.

## Capacidades

- Generación de secuencias de proteínas a partir de una descripción en lenguaje natural de la función deseada (tarea función → secuencia, chat de un solo turno).
- Generación de texto conversacional y razonamiento heredados del backbone Qwen3.5-9B.
- Validación implícita del alfabeto de 20 aminoácidos estándar con longitud entre 1 y 1024 residuos (99,89 % de secuencias válidas en la pista de diseño).
- Diseño orientado a novedad: mejor puntuación de novedad dura de la familia (34,01).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible (aunque el tag image-text-to-text aparece en los metadatos, la model card no describe visión).

## Casos de uso

- Diseño de enzimas de novo: dado un texto que describa la reacción o sustrato objetivo, el modelo genera candidatos de secuencia que después se filtran con ESMFold (pLDDT) e InterProScan (recuperación de dominios) antes de síntesis.
- Ingeniería de proteínas terapéuticas: generación de variantes con novedad de secuencia alta (34,01), útil para explorar el espacio fuera de las proteínas naturales conocidas.
- Generación de bibliotecas de candidatos: producción de diez candidatos por prompt con decodificación a temperatura 0,6 y top-p 0,95, integrable en pipelines de cribado masivo.
- Anotación funcional inversa asistida: uso del modelo como generador de hipótesis de secuencia para funciones descritas en literatura, con validación posterior por verificadores automáticos.
- Investigación en RL para descubrimiento científico: el checkpoint sirve como punto de partida reproducible para estudiar el efecto del currículo de RL condicionado por recuperación, comparándolo con ProtScribe-SFT y ProtScribe-RL-Stage2.
- Integración en flujos de diseño con filtro de validez: combinado con un filtro de reglas de validez (alfabeto de 20 aminoácidos, longitud 1-1024) para elevar la tasa de secuencias válidas al 100 % en producción.
- Evaluación comparativa de modelos de proteínas: referencia para comparar con Claude Opus 5 (0813) y con modelos de la familia DPLM2 en la pista de diseño de ProteinArena.

## Benchmarks y rendimiento

Pista de diseño de ProteinArena (870 prompts, diez candidatos por prompt; validez sobre todos los candidatos, pLDDT/IPR/novedad sobre los que pasan validez):

| Configuracion | SR / Valid ↑ | pLDDT ↑ | IPR ↑ | Novelty-Hard (Seq) ↑ |
|---|---:|---:|---:|---:|
| ProtScribe-SFT | 100,00 | 77,69 | 78,11 | 29,29 |
| ProtScribe-RL-Stage1 (este checkpoint) | 99,89 | 71,19 | 68,09 | 34,01 |
| ProtScribe-RL-Stage2 | 95,30 | 75,04 | 72,55 | 26,58 |
| ProtScribe-CPT + RL | 93,07 | 78,35 | 69,66 | 27,67 |
| Referencia: Claude Opus 5 (0813) | 79,89 | 76,23 | 75,90 | 34,05 |

Recompensa de validación en ProTrek (x100):

| Configuracion | Recompensa ProTrek |
|---|---:|
| ProtScribe-SFT | 14,92 |
| ProtScribe-RL-Stage1 | 23,74 |
| ProtScribe-RL-Stage2 | 29,18 |
| Referencia: datos de laboratorio | 28,44 |
| Referencia: Claude Opus 5 (0813) | 25,24 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB de pesos más overhead de activaciones; se recomienda al menos 24 GB para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con margen ajustado; cuantizaciones de 8 o 4 bits reducirían el requisito, aunque la model card no publica pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ProTrek (x100) | pLDDT | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| ProtScribe-RL-Stage1 | 9B | no disponible | 23,74 | 71,19 | apache-2.0 | Hugging Face |
| ProtScribe-SFT | 9B | no disponible | 14,92 | 77,69 | apache-2.0 | Hugging Face |
| ProtScribe-RL-Stage2 | 9B | no disponible | 29,18 | 75,04 | apache-2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | 25,24 | 76,23 | propietaria | API |

## Limitaciones y advertencias

- El pLDDT cae a 71,19, por debajo del checkpoint SFT (77,69) y de Claude Opus 5 (76,23); las secuencias generadas pueden plegarse peor.
- La recuperación InterPro baja a 68,09 frente a 78,11 en SFT, lo que sugiere menor conservación de dominios funcionales.
- El modelo solo declara inglés; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación funcional: la descripción de función puede no corresponder a una proteína realizable; se recomienda validación con ESMFold e InterProScan antes de cualquier síntesis.
- La tasa de validez del 99,89 % no es del 100 %; en producción conviene aplicar un filtro de reglas (alfabeto de 20 aminoácidos, longitud 1-1024).
- No se han publicado datos sobre sesgos, tool calling, agentes ni cuantizaciones; no asumir su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigación y no se ha validado en entornos clínicos o industriales.
- El checkpoint forma parte de una trayectoria de cuatro etapas; usar una etapa intermedia sin el resto del currículo puede dar resultados distintos a los reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Colección ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design-6b10f41faeef5d8f199d549d
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- Checkpoint RL Stage2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Repositorio de código y resultados: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
