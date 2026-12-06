# hraj266/self-versioning-phi

## Resumen

Self-Versioning Φ es un experimento de investigación sobre aprendizaje continuo publicado por Harish Raj (investigador independiente) bajo el identificador `hraj266/self-versioning-phi`. No es un modelo de lenguaje entrenado desde cero, sino una regla de expansión compacta que mapea un vector de 10 escalares libres a un delta de pesos de bajo rango (LoRA) aplicado sobre un GPT-2-small congelado. El objetivo es estudiar cómo una regla de expansión fijada antes del despliegue puede condicionarse a la historia de su propio uso, registrando cada inferencia como un evento de entrenamiento en un libro de memoria versionado (MeMo) que se consolida periódicamente de vuelta en la regla.

La contribución técnica central es la Version-Stratified Anchor Consolidation, que explora el compromiso entre cómputo y olvido catastrófico. En la configuración C10 (K=10), el método reduce el Peak T1 Loss un 78,5 % respecto a la línea base sin MeMo, capturando el 83,0 % de la reducción total de olvido que logra el replay continuo (K=1) usando solo el 51,6 % de sus pasadas de gradiente.

El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que los pesos no están publicados o el repositorio solo contiene el manuscrito y material auxiliar. Es relevante como pieza de investigación sobre continual learning y hypernetworks, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2-small congelado como base + regla de expansión hiperred que genera deltas LoRA de bajo rango |
| Parametros totales | no disponible (base GPT-2-small: 124 M; la regla de expansión mapea 10 escalares a un delta de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de GPT-2-small, 1024 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene el manuscrito `selftraining_llm_v2.pdf`; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un GPT-2-small congelado con una regla de expansión compacta (denominada Φ) que transforma un vector semilla de 10 valores escalares libres en un delta de pesos de bajo rango, aplicado al estilo LoRA. Cada inferencia se registra como un evento de entrenamiento en un libro de memoria versionado (MeMo), que se consolida periódicamente de vuelta en la regla. El mecanismo de consolidación, Version-Stratified Anchor Consolidation, estratifica las anclas por versión para limitar el olvido catastrófico sin necesidad de replay continuo completo.

El entrenamiento se evalúa en términos de Peak T1 Loss y de pasadas de gradiente. La configuración C10 (K=10) reduce el Peak T1 Loss un 78,5 % frente a la línea base sin MeMo, captura el 83,0 % de la reducción de olvido del replay continuo (K=1) y consume el 51,6 % de sus pasadas de gradiente. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre la base GPT-2-small, modulada por deltas LoRA generados por la regla de expansión.
- Aprendizaje continuo: registra cada inferencia como evento de entrenamiento en el libro MeMo y consolida periódicamente la regla.
- Mitigación del olvido catastrófico mediante Version-Stratified Anchor Consolidation.
- Versionado de la propia regla de expansión a lo largo del tiempo (self-versioning).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en continual learning: sirve como banco de pruebas reproducible para estudiar el compromiso entre cómputo de consolidación y olvido catastrófico usando GPT-2-small como base ligera.
- Estudio de hypernetworks y LoRA generativo: permite analizar cómo una regla compacta que mapea 10 escalares a un delta de bajo rango puede adaptar un modelo congelado sin reentrenar los pesos base.
- Experimentos de memoria versionada: el libro MeMo puede usarse para auditar qué inferencias han influido en cada versión de la regla, útil en líneas de investigación sobre trazabilidad del aprendizaje.
- Prototipado académico de bajo coste: al partir de GPT-2-small (124 M), cabe en hardware modesto y permite iterar sobre la consolidación sin grandes presupuestos de GPU.
- Reproducción de resultados: el manuscrito incluido en el repositorio permite replicar las métricas de Peak T1 Loss y pasadas de gradiente de las configuraciones C10 y K=1.
- Docencia sobre olvido catastrófico: útil como ejemplo didáctico de replay continuo frente a consolidación estratificada por versiones en cursos de machine learning.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Peak T1 Loss (C10, K=10) vs. línea base sin MeMo | reducción del 78,5 % |
| Reducción de olvido capturada (C10 vs. replay continuo K=1) | 83,0 % |
| Pasadas de gradiente (C10 vs. K=1) | 51,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al partir de GPT-2-small (124 M) más deltas LoRA de bajo rango, la inferencia cabría holgadamente en GPUs de consumo (8 GB o menos), aunque no se confirma en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) sería suficiente para la base; para el bucle de consolidación conviene una GPU con más memoria, pero no se especifica.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de la base; no confirmado oficialmente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Self-Versioning Φ (este) | GPT-2-small (124 M) + regla compacta | no disponible | Continual learning con MeMo y consolidación | MIT | Repositorio con manuscrito, 0 descargas |
| GPT-2-small | 124 M | 1024 | Transformer decoder estándar | MIT | Ampliamente disponible |
| Modelos LoRA estándar sobre GPT-2 | 124 M + adaptadores | 1024 | Fine-tuning de bajo rango fijo | MIT | Ampliamente disponibles |

No se dispone de comparativas con modelos de la misma categoría de investigación (self-versioning, hypernetworks con memoria versionada) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: 0 descargas y 0 likes; el repositorio parece contener solo el manuscrito, no pesos listos para usar.
- Base GPT-2-small: capacidad lingüística y de razonamiento muy limitada frente a modelos actuales; contexto corto (1024 tokens en la base, no confirmado).
- Solo inglés: no hay soporte multilingüe documentado.
- Sesgos: hereda los sesgos del corpus de entrenamiento de GPT-2, no evaluados en la model card.
- Riesgo de alucinación: alto, propio de un modelo de 124 M sin alineamiento documentado.
- Sin datos de benchmarks estándar: no se puede comparar objetivamente con alternativas en MMLU, HumanEval o GSM8K.
- Licencia MIT: permite uso comercial, pero la ausencia de pesos publicados y de documentación de despliegue limita su aplicabilidad real.
- El mecanismo de consolidación continua puede introducir deriva de comportamiento entre versiones; no se documentan garantías de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/hraj266/self-versioning-phi
- Manuscrito (referenciado en la model card): `selftraining_llm_v2.pdf` dentro del repositorio
- Cita: Raj, Harish (2026), "Self-Versioning Phi: Deferrable Pre-Training via MeMo-Conditioned Expansion Rule Evolution", arXiv preprint
