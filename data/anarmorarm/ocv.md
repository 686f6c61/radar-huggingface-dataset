# anarmorarm/ocv

## Resumen

OCV Packs es un repositorio de pesos publicado por el usuario anarmorarm en Hugging Face que contiene paquetes preentrenados de vectores de steering (concept vectors) para el sistema Objective Concept Vectors (OCV), una técnica de representation engineering orientada a controlar el comportamiento de modelos de lenguaje de pesos abiertos sin reentrenarlos. No se trata de un modelo generativo conventional, sino de artefactos de inferencia que se aplican sobre las representaciones internas de modelos base concretos: Qwen/Qwen3-4B y google/gemma-2-9b-it.

El repositorio agrupa 106 paquetes distribuidos en cinco carpetas (pulled, upgraded_9p_sepguard, ocv5d_packs, direct_chat_packs y fourier16_opt1_17p), orientados a 9 objetivos de comportamiento (incluidos deception y otros) y 3 marcos de revisión distintos. Su motivación principal es la seguridad de IA y la interpretabilidad: permiten modular rasgos como la veracidad o la adherencia a instrucciones mediante la manipulación de activaciones, con métricas reportadas de preservación de perplejidad (WikiText PPL 1.00000x) en los packs principales.

El proyecto está vinculado a un repositorio público de documentación, benchmarks y scripts de entrenamiento y chat. El tamaño del repositorio es de aproximadamente 0.1 GB, coherente con almacenar vectores y matrices de proyección ligeras en lugar de pesos completos de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de activation steering sobre modelos Qwen3-4B y Gemma-2-9b-it) |
| Parametros totales | No disponible (el repositorio pesa 0.1 GB; no corresponde a pesos de un LLM) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada del modelo base sobre el que se aplica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Los paquetes OCV no son un modelo Transformer en sentido estricto, sino componentes de steering que se incrustan en las capas intermedias de modelos base existentes. La model card indica que el sistema se aplica sobre Qwen/Qwen3-4B (27 paquetes en pulled, 11 en upgraded_9p_sepguard, 20 en ocv5d_packs, 4 en direct_chat_packs y 17 en fourier16_opt1_17p) y google/gemma-2-9b-it (27 paquetes en pulled). La variante OCV-5D combina dos etapas de multi-framing residual, y fourier16_opt1_17p emplea una implementación FourierKAN con K=16 como mecanismo de steering no lineal. El sistema upgraded_9p_sepguard referencia un guard automático de separabilidad (auto_separability_guard) y mantiene una perplejidad WikiText de 1.00000x, lo que sugiere una calibración dirigida a no degradar la distribución lingüística base.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO para construir los vectores. La model card remite al repositorio de GitHub para la formulación matemática, los benchmarks y los scripts de entrenamiento y chat. La principal innovación técnica declarada es el control adaptativo de comportamiento mediante representation engineering aplicado a 9 objetivos × 3 marcos de revisión y el soporte de combinación de packs en stacks como el Clean Flagship NMC de 17 packs.

## Capacidades

- Steering de comportamiento: modulación de objetivos concretos sobre modelos Qwen3-4B y Gemma-2-9b-it (9 objetivos × 3 marcos de revisión en la carpeta pulled).
- Aplicación de los packs al chat mediante el script scripts/chat.py del repositorio principal.
- Combinación de paquetes en stacks: 17-pack Clean Flagship NMC combinando upgraded_9p_sepguard y ocv5d_packs.
- Modo Direct-Chat calibrado sin revisión (--review off) mediante direct_chat_packs.
- Steering no lineal mediante FourierKAN con K=16 (fourier16_opt1_17p).
- Preservación de perplejidad: los packs principales reportan 1.00000x WikiText PPL.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües o modalidades adicionales, ya que estas dependen de los modelos base y no del propio artefacto.

## Casos de uso

- Investigación en AI safety: aplicación de los packs de deception y otros objetivos para estudiar la respuesta de Qwen3-4B y Gemma-2-9b-it a modificaciones de activaciones, con fines de análisis de robustez y alineamiento.
- Interpretabilidad de representaciones: uso de los vectores extraídos como sondas para localizar direcciones latentes asociadas a comportamientos específicos en los modelos base.
- Mitigación de comportamientos indeseados en producción: aplicación de stacks combinados (por ejemplo el Clean Flagship NMC de 17 packs) para modular la respuesta de un modelo desplegado sin reentrenamiento.
- Evaluación de trade-offs de steering: comparación entre los packs lineales de pulled y la variante no lineal FourierKAN para medir impacto en perplejidad y en capacidad generativa.
- Auditoría de modelos propios o de terceros: integración de los packs en pipelines de evaluación que midan la deriva de comportamiento antes y después de aplicar steering.
- Experimentación con control adaptativo por marco de revisión: comparar los 3 marcos disponibles por objetivo para elegir el más adecuado según la política de seguridad deseada.
- Prototipado en modo Direct-Chat: uso de los 4 packs de direct_chat_packs para experimentos sin etapa de revisión, con perplejidad controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card únicamente reporta métricas de perplejidad de los packs (WikiText PPL 1.00000x en upgraded_9p_sepguard y en direct_chat_packs), y remite al repositorio de GitHub para benchmarks completos.

| Metrica | Valor | Fuente |
|---|---|---|
| WikiText PPL (upgraded_9p_sepguard) | 1.00000x | Model card |
| WikiText PPL (direct_chat_packs) | 1.00000x | Model card |
| MMLU, HumanEval, GSM8K, etc. | No disponible | No consta |

## Requisitos de hardware

- VRAM: no disponible de forma específica para los packs (0.1 GB en disco). El consumo real depende del modelo base usado: Qwen3-4B o Gemma-2-9b-it.
- GPU recomendadas: no disponibles. Cualquier GPU capaz de ejecutar los modelos base (A100, H100, RTX 4090, etc.) sirve, ya que el overhead de aplicar steering sobre las activaciones es marginal.
- Encaje en GPU de consumo: depende del modelo base. Qwen3-4B cabe en GPUs con 8 GB o más en cuantización baja; Gemma-2-9b-it requiere aproximadamente 18-20 GB en precisión completa y puede caber en 12-16 GB con cuantización.
- Despliegue: no se documentan opciones específicas de despliegue para los packs; la integración se realiza a través del repositorio scripts/chat.py del proyecto, y la compatibilidad con vLLM, llama.cpp, Ollama o TGI dependerá del modelo base y de si estos motores soportan hooks de activación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCV Packs (anarmorarm/ocv) | Repositorio de vectores de steering | No aplica (0.1 GB en disco) | Depende del modelo base | Apache-2.0 | Hugging Face |
| Direcciones de representación tipo RepE (Rim, Zou et al.) | Metodológica, no publicada como pesos | No aplica | Depende del modelo base | Según proyecto | Repositorios académicos |
| publicly disponibles SAE (sparse autoencoders) | Features interpretables | No aplica | No aplica | Variable | Hugging Face, Neuronpedia |
| Fine-tuning LoRA para alineamiento conductual | Adaptadores de pesos | Variable | Depende del modelo base | Depende | Hugging Face |

La comparativa técnica cuantitativa no está disponible en la información proporcionada; las alternativas listadas se ofrecen como categorías contiguas (otros métodos de representation engineering y adaptadores LoRA de control de comportamiento) para situar la propuesta OCV.

## Limitaciones y advertencias

- Sesgos: no documentados. La aplicación de steering puede introducir sesgos no previstos según el objetivo y el marco de revisión seleccionados.
- Riesgo de alucinación: no está caracterizado; el efecto de cada pack sobre la veracidad requiere validación independiente.
- Limitación de dominio: los packs están entrenados únicamente para Qwen/Qwen3-4B y google/gemma-2-9b-it; su transferencia a otros modelos no está garantizada.
- Cobertura idiomática: no se especifica; depende del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar también las licencias de los modelos base (Qwen3 y Gemma-2 tienen condiciones propias).
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y no se han publicado benchmarks externos; conviene tratarlo como material experimental y validar el comportamiento resultante antes de desplegarlo.
- La preservación de perplejidad (1.00000x) no equivale a garantía de calidad aguas abajo: puede haber efectos en tareas específicas que no captura la perplejidad de WikiText.
- Los packs no son un modelo autónomo; requieren el proyecto OCV y sus scripts para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/anarmorarm/ocv
- Repositorio GitHub: https://github.com/ramongougis/ocv
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base Qwen3-4B (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Gemma-2-9b-it (referenciado en la model card): https://huggingface.co/google/gemma-2-9b-it
