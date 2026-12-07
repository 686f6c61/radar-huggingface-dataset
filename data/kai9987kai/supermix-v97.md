# Kai9987kai/supermix-v97

## Resumen

Supermix v97 es un checkpoint experimental de generación de texto publicado por el usuario Kai9987kai bajo el marco que el autor denomina "SCF Cognitive Fabric". Se trata de una continuación del modelo `supermix-v96` (etiquetado como `v96_physio_neurogenesis.selected.pt`) y se distribuye como un fichero PyTorch (`v97_scf_connectome.selected.pt`) dentro de un repositorio de apenas 0,2 GB, lo que sugiere un modelo de dimensiones muy reducidas. El autor lo presenta como la primera iteración que introduce plasticidad hebbiana rápida ("fast Hebbian trace plasticity") y una parada temprana basada en la entropía latente normalizada ("normalized latent-entropy early halting").

La arquitectura declarada combina etiquetas de mezcla de expertos (MoE), "connectome" (una estructura de conectividad inspirada en el sistema nervioso central, con 832 ranuras bilaterales) y componentes neuro-simbólicos. El modelo tiene 6 capas y un vocabulario de 9.415 tokens, según la model card. No es un transformer convencional de gran escala, sino un artefacto de investigación con un diseño idiosincrásico y un vocabulario extremadamente pequeño, lo que limita severamente su aplicabilidad general.

El interés actual de esta ficha es acotado: se trata de un release experimental, no promovido a "default" por el propio autor (que mantiene v96 como versión promocionada), con 60 descargas y ningún "like". Es relevante únicamente como referencia para quienes siguen el proyecto Supermix en GitHub o investigan arquitecturas alternativas con plasticidad hebbiana y halting por entropía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos ("cognitive fabric" / connectome) con plasticidad hebbiana, según tags del autor; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos como `.pt` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, fichero `v97_scf_connectome.selected.pt`) |

## Arquitectura y entrenamiento

Según la model card, el modelo parte de `v96_physio_neurogenesis.selected.pt` (warm start) y se entrena sobre `datasets/v97/v97_evolution_mix.jsonl`. La arquitectura se describe como un "SCF Cognitive Fabric connectome" con 6 capas, vocabulario de 9.415 tokens y una estructura de conectividad de 832 ranuras bilaterales modelada sobre un sistema nervioso central masculino. Incorpora dos innovaciones declaradas: una modulación de ganancia hebbiana rápida de inicialización cero y acotada (`cns_hebbian_trace=True`), y una parada temprana por ciclo basada en la estabilidad de la entropía latente (`thinking_entropy_halt=True`).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El proceso de entrenamiento reportado es muy corto: la pérdida de desarrollo seleccionada (`0.059501`) se alcanzó en el paso 12 de 36. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`, aunque el vocabulario de 9.415 tokens y las 6 capas limitan la calidad y cobertura lingüística esperables.
- Razonamiento multi-paso con halting por entropía: el autor declara un mecanismo de parada temprana por ciclo (`thinking_entropy_halt`), orientado a razonamiento iterativo.
- Componente neuro-simbólico: la model card menciona un "verifier-backed SCF", es decir, un verificador externo que valida las salidas; no se detalla su funcionamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explícita.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación sobre plasticidad hebbiana en redes neuronales: el checkpoint sirve como referencia reproducible para estudiar la modulación de ganancia hebbiana de inicialización cero en un modelo pequeño de 6 capas.
- Experimentación con halting por entropía: útil para quienes investigan mecanismos de parada temprana en razonamiento iterativo, comparando el comportamiento de `thinking_entropy_halt` frente a baselines.
- Reproducción de resultados del proyecto Supermix: el ejemplo `example_usage.py` y los recibos de evaluación (`results/eval_v97_seed82.json`, `results/scf_bench_v97_seed82.json`) permiten replicar las métricas declaradas por el autor.
- Prototipado de arquitecturas neuro-simbólicas: el esquema "verifier-backed SCF" puede servir de plantilla para pipelines donde un verificador externo filtra o corrige las salidas del modelo.
- Docencia y divulgación: como ejemplo didáctico de arquitecturas no convencionales (connectome, MoE, plasticidad) en cursos de aprendizaje automático.
- No se recomienda para producción: con 60 descargas, estado experimental y sin datos de idiomas ni benchmarks estándar, no es adecuado para atención al cliente, generación de código en producción ni tareas generales de texto.

## Benchmarks y rendimiento

Los únicos datos publicados son los recibos del propio autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin comparación con modelos de referencia:

| Evaluación | Resultado | Notas |
|---|---|---|
| Pérdida de desarrollo seleccionada | 0,059501 | Paso 12 de 36 |
| Neural standalone, semilla 82, límite de 96 tokens | 34 / 41 (0,8293) | Recibo `results/eval_v97_seed82.json` |
| SCF con verificador, semilla 82, neural activado | 41 / 41 (1,0000) | Recibo `results/scf_bench_v97_seed82.json` |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer (incluso 4 GB).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el autor indica `pip install torch numpy flask huggingface_hub` y ejecutar `example_usage.py`, es decir, inferencia directa con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean compatibles dado el formato `.pt` y la arquitectura no estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; las arquitecturas "connectome" con plasticidad hebbiana y halting por entropía no tienen equivalentes directos entre los modelos de texto convencionales, y el autor no ofrece comparaciones con alternativas.

## Limitaciones y advertencias

- Estado experimental: el propio autor mantiene v96 como versión promocionada por defecto ("Rule 9 promotion gating"); v97 no está promocionado.
- Vocabulario muy reducido (9.415 tokens) y solo 6 capas: cobertura lingüística y capacidad de generalización muy limitadas.
- Sin idiomas declarados: no se puede garantizar un comportamiento correcto en castellano ni en ningún otro idioma.
- Sin benchmarks estándar: las métricas publicadas son internas y no comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: no evaluado; el verificador externo del esquema SCF podría mitigarlo parcialmente, pero no hay datos.
- Sesgos: no documentados; la estructura "connectome bilateral male-CNS" sugiere una modelización biológica concreta cuyas implicaciones no se detallan.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y de documentación técnica desaconseja su uso en producción.
- Dependencia de código propio: requiere el runtime del repositorio Supermix en GitHub; no es un modelo plug-and-play con las herramientas estándar del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-v97
- Repositorio GitHub del proyecto: https://github.com/kai9987kai/Supermix
- Commit de integración del release: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Recibo de evaluación: `results/eval_v97_seed82.json` (en el repositorio)
- Recibo SCF: `results/scf_bench_v97_seed82.json` (en el repositorio)
