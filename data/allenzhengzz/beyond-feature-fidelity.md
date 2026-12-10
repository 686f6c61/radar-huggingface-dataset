# allenzhengzz/beyond-feature-fidelity

## Resumen

Beyond Feature Fidelity es un conjunto de pesos publicados como artefacto de investigacion asociado al articulo "Recovery and Readout Adaptation in Multimodal Large Language Models" (arXiv:2611.36966), firmado por Zhiliang Zhu, Jiazheng Huang, Chubin Peng, Zijie Yang, Puyue Wang, Yuquan Xue y Dawei Zhao. No es un modelo generativo completo, sino los cuatro componentes aprendidos de un sistema experimental DINOv3 → LLaVA-1.5: un modulo de recuperacion de caracteristicas (VAE dual-stream con preservacion de estructura) y tres cabezas de lectura (readout) de aproximadamente 83,9 MB cada una.

El repositorio cubre las cuatro celdas de un diseno factorial 2 × 2 (caracteristicas crudas frente a recuperadas, leidas por un readout entrenado en limpio frente a uno adaptado). El resultado central del trabajo es que la recuperacion de caracteristicas mejora la fidelidad, pero con un readout entrenado en limpio solo mejora 6 de 36 pares modelo-benchmark; adaptar el readout a las mismas caracteristicas recuperadas mejora 33 de 36.

Es relevante para investigadores que trabajen en la interfaz vision-lenguaje de modelos multimodales: permite reproducir el analisis de si conviene invertir en modulos de recuperacion de features o en adaptar la capa de lectura. No esta pensado como modelo de produccion ni como asistente listo para usar; requiere aportar por separado el codificador base, el modelo de lenguaje y el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multimodal DINOv3 (vision) + LLaVA-1.5; modulo de recuperacion VAE dual-stream con preservacion de estructura y readouts tipo proyector |
| Parametros totales | no disponible (los pesos publicados suman aproximadamente 22,1 MB + 3 × 83,9 MB; el modelo base LLaVA-1.5 no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del LLaVA-1.5 base que se aporte) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth para el modulo de recuperacion, .pt para los readouts), con state_dict y config embebidos |

## Arquitectura y entrenamiento

El sistema combina un codificador visual DINOv3 con el stack LLaVA-1.5. Sobre las caracteristicas de DINOv3 se aplica un modulo de recuperacion implementado como VAE dual-stream que preserva la estructura de las features (Stage1_Purifier), seguido de un proyector/readout que las mapea al espacio del modelo de lenguaje. El diseno experimental separa dos ejes: si las features que llegan al readout son crudas o recuperadas, y si el readout se entreno sobre features limpias (P1) o se adapto a las features que realmente va a recibir (M6 sobre recuperadas, M7 sobre crudas).

Los checkpoints liberados corresponden a la semilla 123 y al modelo LLaVA-1.5. El repositorio no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion debe consultarse en el articulo. La innovacion tecnica central es metodologica: aislar el efecto del modulo de recuperacion (M6 − M4) frente al efecto de adaptar el readout (M6 − M7), demostrando que la adaptacion del readout explica la mayor parte de la ganancia.

## Capacidades

- Extraccion y transformacion de caracteristicas visuales: el modulo de recuperacion mapea tokens DINOv3 a representaciones de mayor fidelidad.
- Proyeccion de features visuales al espacio de un modelo de lenguaje LLaVA-1.5 (dimension de salida 4096 en el ejemplo de la model card).
- Reproduccion controlada de cuatro condiciones experimentales (M1, M4, M6, M7) para analisis de robustez y fidelidad de features.
- Evaluacion multimodal imagen-respuesta cuando se combina con el codificador, el LLM y el tokenizador adecuados (no incluidos).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo instructivo).
- Capacidades multilingues: solo ingles.
- Capacidad especial: verificacion de integridad mediante SHA-256 de cada exportacion de inferencia.

## Casos de uso

- Reproduccion de resultados academicos: cargar los cuatro checkpoints y replicar la tabla de GQA del articulo para validar el pipeline antes de extenderlo a otros MLLMs.
- Investigacion sobre recuperacion de features: usar el VAE dual-stream como modulo intercambiable delante de distintos proyectores para medir cuanto de la ganancia proviene de la recuperacion y cuanto del readout.
- Analisis de robustez visual: comparar M1 frente a M4 sobre el mismo readout congelado para cuantificar el efecto aislado de las features recuperadas.
- Desarrollo de proyectores para LLaVA: partir de P1 o M6 como inicializacion al adaptar LLaVA-1.5 a un codificador visual distinto.
- Auditoria de pipelines multimodales: emplear `check_features.py` para verificar que la forma y el rango de los tensores de features son correctos antes de entrenar.
- Docencia y formacion: ilustrar con un caso real y reproducible el diseno factorial 2 × 2 en evaluacion de modelos multimodales.
- Base para experimentos con otros MLLMs: el articulo reporta resultados en cuatro MLLMs, lo que permite usar estos pesos como referencia de comparacion.

## Benchmarks y rendimiento

Resultados reportados en la model card para GQA (porcentaje), condicion LLaVA-1.5, semilla 123:

| Condicion | Recuperacion | Readout | GQA (%) |
|---|---|---|---|
| Raw-Frozen (M1) | No | P1 | 58,99 |
| Recovered-Frozen (M4) | Si | P1 | 58,82 |
| Raw-Adapted (M7) | No | M7 | 59,74 |
| Recovered-Adapted (M6) | Si | M6 | 59,67 |

El articulo reporta ademas resultados en nueve benchmarks para cuatro MLLMs, disponibles en el sitio del proyecto, pero no se incluyen en la informacion proporcionada. No se han publicado en esta ficha resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM para los pesos liberados: inferior a 1 GB en total (22,1 MB del modulo de recuperacion mas 3 × 83,9 MB de readouts); el ejemplo de la model card se ejecuta en CPU.
- VRAM para inferencia imagen-respuesta completa: no disponible, ya que depende del LLaVA-1.5 base y del codificador DINOv3 que se aporten por separado (tipicamente 7B u 13B parametros para LLaVA-1.5).
- GPU recomendadas: cualquier GPU consumer para ejecutar `check_features.py`; para el pipeline completo, las habituales para LLaVA-1.5 (RTX 4090, A100, H100) segun el tamano del LLM base.
- Cabe en GPU consumer: si, los componentes liberados caben en cualquier GPU con mas de 1 GB de VRAM.
- Opciones de despliegue: PyTorch >= 2.6 y `huggingface_hub` para la descarga; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beyond Feature Fidelity (este) | Modulo de recuperacion + readouts para LLaVA-1.5 | no disponible (componentes de 22,1 MB y 83,9 MB) | no disponible | Apache-2.0 | Hugging Face, 15 descargas |
| LLaVA-1.5 | MLLM completo | 7B / 13B | 4096 tokens (tipico) | LLaMA 2 (uso comercial restringido en algunas versiones) | Ampliamente disponible |
| Proyectores LLaVA publicos (p. ej. variantes de la comunidad) | Proyector visual | decenas de millones | depende del LLM base | variable | Hugging Face |

La comparacion directa con otros modulos de recuperacion de features no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin codificador DINOv3, LLM base y tokenizador no produce respuestas a partir de imagenes.
- Solo ingles; no hay soporte multilingue declarado.
- Entrenado unicamente con la semilla 123 y sobre LLaVA-1.5; la generalizacion a otras semillas o arquitecturas no esta documentada en el repositorio.
- Riesgo de alucinacion: aplica el del LLM base que se conecte, no evaluado en este repositorio.
- Sesgos: no documentados; al depender de DINOv3 y del dataset de LLaVA-1.5 hereda los sesgos de ambos.
- La licencia Apache-2.0 cubre los pesos liberados, pero el uso comercial del pipeline completo depende de las licencias del codificador y del LLM base que se aporten.
- El repositorio tiene un tamano de 0,3 GB y solo 15 descargas; no hay garantia de mantenimiento ni de soporte.
- Las rutas relativas del repositorio deben conservarse para que `check_features.py` funcione.
- No hay resultados publicados de cuantizacion ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/allenzhengzz/beyond-feature-fidelity
- Articulo (arXiv): https://arxiv.org/abs/2611.36966
- PDF del articulo: https://arxiv.org/pdf/2611.36966
- Sitio del proyecto: https://allenzg.github.io/beyond-feature-fidelity/
- Repositorio GitHub: https://github.com/allenzg/beyond-feature-fidelity
