# hraj266/self-versioning-phi

## Resumen

Self-Versioning Φ es un trabajo de investigación publicado por Harish Raj (hraj266) que propone un mecanismo de aprendizaje continuo ("deferrable pre-training") sobre un modelo base GPT-2-small congelado. En lugar de fijar una regla de expansión antes del despliegue, el método aprende una regla compacta que mapea una semilla de 10 valores escalares libres a un delta de pesos de bajo rango (LoRA) aplicado sobre el modelo congelado. Cada inferencia se registra como un evento de entrenamiento en un libro de memoria versionado (MeMo), que se consolida periódicamente de vuelta en la regla.

El objetivo es mitigar el olvido catastrófico (catastrophic forgetting) en escenarios de aprendizaje continuo sin necesidad de reentrenar el modelo base. La contribución principal es la "Version-Stratified Anchor Consolidation", que permite un compromiso entre coste computacional y olvido: la configuración C10 (intervalo de consolidación K=10) reduce el Peak T1 Loss un 78,5 % frente al baseline sin MeMo y captura el 83,0 % de la reducción total de olvido del replay continuo (K=1), usando solo el 51,6 % de los pases de gradiente (1.544 frente a 2.993).

El repositorio tiene un tamaño de 0,0 GB y no contiene pesos del modelo, sino el manuscrito preprints y un notebook reproducible con los experimentos sobre GPT-2-small (estacionario T=500 y no estacionario T=600).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2-small congelado + delta de pesos LoRA de bajo rango generado por una regla de expansión condicionada por una semilla de 10 escalares |
| Parametros totales | No disponible (el modelo base es GPT-2-small, ~124 M; el delta LoRA y la regla de expansión no se cuantifican en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no contiene pesos; solo manuscrito PDF y notebook) |

## Arquitectura y entrenamiento

El método se construye sobre GPT-2-small congelado. La "regla de expansión" es una función compacta que recibe una semilla de 10 valores escalares libres y produce un delta de pesos de bajo rango (LoRA) que se aplica al modelo base. Cada inferencia se registra en un libro de memoria versionado (MeMo), y periódicamente se consolida mediante "Version-Stratified Anchor Consolidation", que estratifica por versión los anclajes de consolidación.

El entrenamiento se evalúa en dos regímenes: estacionario (T=500) y no estacionario (T=600). La configuración C10 (K=10) reduce el Peak T1 Loss un 78,5 % respecto al baseline sin MeMo, captura el 83,0 % de la reducción total de olvido del replay continuo (K=1) y usa el 51,6 % de los pases de gradiente (1.544 frente a 2.993). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre GPT-2-small con adaptación LoRA dinámica.
- Aprendizaje continuo con registro de inferencias como eventos de entrenamiento (MeMo).
- Consolidación periódica versionada para reducir el olvido catastrófico.
- Adaptación de bajo rango (LoRA) generada por una regla de expansión condicionada por una semilla de 10 escalares.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en aprendizaje continuo: el método permite estudiar el compromiso entre coste computacional y olvido catastrófico variando el intervalo de consolidación K, con un notebook reproducible sobre GPT-2-small (T=500 y T=600).
- Experimentos de "deferrable pre-training": la regla de expansión puede condicionarse a la historia de su propio uso, lo que permite comparar frente a reglas fijadas antes del despliegue.
- Prototipado de adaptación LoRA dinámica: la regla mapea una semilla de 10 escalares a un delta LoRA, útil para explorar adaptaciones de bajo rango sin reentrenar el modelo base.
- Evaluación de olvido catastrófico: el repositorio incluye benchmarks reproducibles que miden Peak T1 Loss y pases de gradiente, adecuados para comparar estrategias de replay y consolidación.
- Estudio de libros de memoria versionados (MeMo): el registro de cada inferencia como evento de entrenamiento sirve para analizar trazabilidad y consolidación por versiones.
- Base para investigación académica: el manuscrito preprint y el notebook permiten reproducir y extender el método sobre otros modelos base congelados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Peak T1 Loss (C10, K=10) vs. baseline sin MeMo | Reducción del 78,5 % |
| Reducción de olvido capturada (C10 vs. replay continuo K=1) | 83,0 % |
| Pases de gradiente (C10) | 1.544 |
| Pases de gradiente (replay continuo K=1) | 2.993 |
| Uso de pases de gradiente (C10 vs. K=1) | 51,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es GPT-2-small (~124 M de parámetros), por lo que cabría en GPU consumer, pero no se documentan requisitos concretos.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, al tratarse de GPT-2-small con delta LoRA, aunque no se especifica.
- Opciones de despliegue: no disponible (el repositorio no incluye pesos ni scripts de despliegue; solo manuscrito PDF y notebook).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría (aprendizaje continuo con hiperredes o LoRA dinámico).

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo (tamaño 0,0 GB); solo incluye el manuscrito preprint y un notebook reproducible, por lo que no es desplegable directamente.
- El modelo base es GPT-2-small, con capacidad limitada en comparación con modelos actuales.
- Solo se documenta soporte para inglés.
- El manuscrito está en prescreening en Research Square y el DOI está pendiente, por lo que los resultados no están revisados por pares.
- No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que limita la evaluación de sesgos y riesgos de alucinación.
- La licencia MIT permite uso comercial, pero el método se presenta como trabajo de investigación sin garantías de robustez en producción.
- No se documentan capacidades de tool calling, agentes ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/hraj266/self-versioning-phi
- ORCID del autor: https://orcid.org/0009-0007-1459-9658
- Manuscrito preprint: `selftraining_llm_v2.pdf` (en el repositorio de Hugging Face, bajo CC BY 4.0)
- Notebook reproducible: `demo.ipynb` (en el repositorio de Hugging Face)
