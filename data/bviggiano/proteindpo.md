# bviggiano/ProteinDPO

## Resumen

ProteinDPO es un modelo de diseño de proteínas que afina ESM-IF1 mediante Direct Preference Optimization (DPO) sobre mediciones experimentales de estabilidad proteica. Para una estructura de esqueleto dada, el modelo prefiere secuencias estabilizantes frente a desestabilizantes. Lo desarrollan Talal Widatalla, Rafael Rafailov y Brian Hie en el Laboratory of Evolutionary Design, y el peso base es ESM-IF1 (`esm_if1_gvp4_t16_142M_UR50`), un modelo de inverse folding de Meta AI.

El repositorio de Hugging Face es un espejo sin modificar de los pesos publicados en Zenodo (DOI 10.5281/zenodo.11218181), mantenido para que sigan siendo descargables desde redes donde Zenodo está bloqueado. El artefacto principal es `paired_weights.pt.zip` (526.918.292 bytes), que contiene un único `paired_weights.pt` de 566.807.302 bytes con el state dict de ESM-IF1.

Es relevante porque aplica DPO, una técnica de alineamiento habitual en modelos de lenguaje, a un modelo generativo de proteínas, demostrando que las preferencias derivadas de fitness experimental pueden guiar la generación de secuencias hacia variantes más estables. El repositorio ocupa 0,5 GB y está etiquetado con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-IF1 (inverse folding, GVP-GNN + transformer, `esm_if1_gvp4_t16_142M_UR50`) |
| Parametros totales | 142M (según el identificador del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | en (etiqueta de la model card; el modelo opera sobre secuencias de aminoácidos, no texto) |
| Licencia | MIT (Copyright 2024 Laboratory of Evolutionary Design) |
| Formato de pesos | PyTorch state dict (`paired_weights.pt` dentro de `paired_weights.pt.zip`) |

## Arquitectura y entrenamiento

El modelo parte de ESM-IF1 (`esm_if1_gvp4_t16_142M_UR50`), un modelo de inverse folding que, dada la estructura tridimensional de un esqueleto proteico, genera secuencias de aminoácidos compatibles. Sobre esa base se aplica Direct Preference Optimization utilizando mediciones experimentales de estabilidad proteica como señal de preferencia: pares de secuencias para un mismo esqueleto donde una es más estabilizante que la otra.

El resultado es un state dict afinado que, ante un backbone dado, sesga la distribución de secuencias hacia variantes con mayor estabilidad experimental. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de preferencias ni hiperparámetros de DPO.

## Capacidades

- Inverse folding: generación de secuencias de aminoácidos condicionadas a una estructura de esqueleto proteico.
- Diseño de proteínas con sesgo hacia estabilidad: el ajuste DPO prioriza secuencias estabilizantes sobre desestabilizantes para un mismo backbone.
- Puntuación de secuencias: al ser un state dict de ESM-IF1, puede usarse para evaluar la compatibilidad secuencia-estructura.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Diseño de variantes estabilizantes: dado el backbone de una proteína de interés, generar secuencias candidatas enriquecidas en variantes con mayor estabilidad térmica, aprovechando el sesgo aprendido por DPO.
- Optimización de enzimas industriales: proponer mutaciones que aumenten la estabilidad de una enzima para condiciones de proceso (temperatura, pH) antes de validación experimental.
- Ingeniería de anticuerpos: rediseñar regiones de framework para mejorar la estabilidad sin alterar la estructura del esqueleto.
- Priorización de bibliotecas de mutantes: puntuar secuencias candidatas generadas por otros métodos y priorizar las que el modelo considera más estables.
- Diseño de proteínas terapéuticas: generar secuencias compatibles con un backbone cristalográfico con menor propensión a desplegarse.
- Investigación en alineamiento de modelos generativos biológicos: usar el checkpoint como referencia para reproducir o extender el método DPO sobre ESM-IF1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint tiene 566.807.302 bytes en precisión nativa (aproximadamente 0,57 GB), por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: carga directa del state dict con el código de `evo-design/protein-dpo` y el paquete `esm` de `facebookresearch/esm`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinDPO | 142M | no disponible | Inverse folding con sesgo de estabilidad | MIT | Hugging Face (espejo) y Zenodo |
| ESM-IF1 (base) | 142M | no disponible | Inverse folding | MIT | `facebookresearch/esm` |
| ProteinMPNN | no disponible | no disponible | Inverse folding | MIT | GitHub (dauparas/ProteinMPNN) |
| LigandMPNN | no disponible | no disponible | Inverse folding condicionado a ligando | MIT | GitHub (dauparas/LigandMPNN) |

ProteinDPO se diferencia de ESM-IF1 por el ajuste DPO con fitness experimental; frente a ProteinMPNN y LigandMPNN, que son modelos de inverse folding sin alineamiento por preferencias, ProteinDPO incorpora una señal explícita de estabilidad. No se dispone de comparativas cuantitativas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no modificado: cualquier actualización o corrección debe buscarse en el repositorio original `evo-design/protein-dpo` o en Zenodo.
- El sesgo hacia estabilidad puede reducir la diversidad de secuencias generadas o comprometer otras propiedades (actividad, solubilidad, plegamiento) no incluidas en la señal de preferencia.
- Riesgo de sobreajuste a las mediciones experimentales utilizadas para construir las preferencias; el rendimiento fuera de la distribución de esos datos no está documentado.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- La licencia MIT permite uso comercial, pero el usuario debe verificar también los términos del modelo base ESM-IF1 (MIT) y del código asociado.
- No hay información sobre requisitos de entrada (formato exacto del backbone), normalización ni pasos de preprocesado en la model card; deben consultarse en el repositorio de código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/bviggiano/ProteinDPO
- Zenodo (fuente original): https://zenodo.org/records/11218181
- DOI Zenodo: https://doi.org/10.5281/zenodo.11218181
- Código: https://github.com/evo-design/protein-dpo
- Paper (bioRxiv): https://doi.org/10.1101/2024.05.20.595026
- Paper (URL bioRxiv): https://www.biorxiv.org/content/early/2024/05/21/2024.05.20.595026
- Modelo base ESM-IF1: https://github.com/facebookresearch/esm
