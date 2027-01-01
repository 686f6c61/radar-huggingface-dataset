# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep` es un repositorio de investigación publicado por el usuario de Hugging Face `dimitarpg13` que contiene ocho checkpoints de un modelo de lenguaje no transformer denominado Fock-PARFLM (v2.1), con potencial gaussiano anisótropo condicionado por profundidad y regularización de acoplamiento de Fock. El modelo se escala a dimensión oculta d=768 y L=16 capas y se entrena sobre OpenWebText en inglés, pero cada checkpoint corresponde a una tirada corta de 3.000 pasos, no a un entrenamiento completo: es un barrido de diagnóstico del coeficiente de amortiguación gamma con candidatos {0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50}.

El problema que aborda es de investigación fundamental: sustituir el bloque de atención por una dinámica conservativa derivada de un potencial escalar aprendido V_theta, con métrica de Jacobi y residual geodésico como diagnóstico de fidelidad geométrica. Su relevancia actual es limitada fuera del ámbito de la investigación en arquitecturas alternativas: la propia model card incluye una corrección de 2026-09-26 que retira la lectura de las trayectorias como geodésicas y califica los checkpoints como "apenas entrenados" (perplejidad 327–393 en validación de OpenWebText).

El resultado principal declarado es que el mínimo de perplejidad y el mínimo del residual geodésico coinciden en gamma=0.050 (perplejidad 326,97), un óptimo de frontera. El repositorio ocupa 21,6 GB e incluye los ocho checkpoints completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM: modelo de lenguaje conservativo no transformer, sin bloque de atención, con potencial escalar gaussiano anisótropo condicionado por profundidad, espacio de Fock, canales xi múltiples y residual geodésico sobre métrica de Jacobi |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE; se menciona enrutamiento disperso y registros virtuales) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en el formato nativo de PyTorch) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; sin safetensors ni GGUF indicados) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia PARFLM de "conservative language models": en lugar de autoatención, cada capa aplica una dinámica derivada de un potencial escalar V_theta con gradiente analítico, un potencial de mezcla de gaussianas acotado, precisión de bajo rango y métrica de Jacobi para definir geodésicas de Riemann. La variante v2.1 usa un potencial gaussiano anisótropo condicionado por profundidad (V_theta multi-contexto), canales xi múltiples, un canal inverso con conservatividad controlada, registros virtuales y enrutamiento disperso. En esta tirada se escala a d=768 con L=16 capas.

El entrenamiento se realiza sobre OpenWebText (`Skylion007/openwebtext`) en inglés, con 3.000 pasos por candidato de gamma y ocho ejecuciones independientes para el barrido. No se indica número total de tokens, composición del dataset más allá del corpus citado, ni uso de RLHF o DPO. La model card advierte explícitamente de que estos checkpoints no son un modelo totalmente entrenado, sino el barrido de diagnóstico para elegir gamma antes de una ejecución completa de 100.000 pasos. También se documenta una corrección importante: el residual geodésico implementado no detecta geodésicas en este régimen (valores de R de 1,281 a 3,579, con los ocho checkpoints por encima del nulo), porque omite el término de reparametrización y congela la energía en la capa 0; la correspondencia de mínimos se mantiene como resultado de ordenación, no como certificado geométrico.

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline `text-generation`.
- Modelado de lenguaje y estimación de perplejidad sobre OpenWebText.
- Arquitectura experimental con gradiente analítico e "interpretabilidad" declarada por el autor.
- Enrutamiento disperso y registros virtuales como mecanismos internos de cómputo.
- No se documentan capacidad de tool calling ni de function calling.
- No se documentan capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan modos de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar dinámicas conservativas con potencial escalar aprendido, comparando el comportamiento de ocho valores de amortiguación gamma sobre el mismo corpus.
- Estudio de la relación entre perplejidad y geometría del espacio oculto: los checkpoints permiten recalcular el residual geodésico y verificar, o refutar, la coincidencia de mínimos en gamma=0.050 que declara el autor.
- Reproducción de barridos de hiperparámetros a escala d=768: los ocho checkpoints completos permiten validar metodologías de selección de coeficientes de amortiguación antes de lanzar entrenamientos largos.
- Análisis de calibración de diagnósticos: el propio repositorio documenta que el residual geodésico falla en este régimen, por lo que los checkpoints son útiles como caso de prueba para desarrollar métricas geométricas más fiables.
- Docencia y divulgación sobre modelos basados en energía: la combinación de potencial gaussiano anisótropo, métrica de Jacobi y gradiente analítico ofrece un ejemplo concreto de modelado físico aplicado a lenguaje.
- Línea base para comparativas de escalado: al ser un barrido corto y no un modelo final, sirve para medir cuánto separa el régimen de 3.000 pasos del de 100.000 pasos en perplejidad y geometría.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor | Notas |
|---|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad | 326,97 | gamma=0.05, mejor de 8 candidatos del barrido de gamma, barrido corto de 3.000 pasos; no es un modelo totalmente entrenado; `verified: false` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica que el rango de perplejidad de los checkpoints del barrido va de 327 a 393.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 21,6 GB e incluye los ocho checkpoints completos, lo que sugiere aproximadamente 2,7 GB por checkpoint si los ocho son de tamaño similar, pero el dato no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica que los pesos estén en formatos cuantizados para consumo.
- Opciones de despliegue: la librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep | no disponible (d=768, L=16, 8 checkpoints de 3.000 pasos) | no disponible | Perplejidad 326,97 en OpenWebText validation (gamma=0.05) | CC-BY-4.0 | Hugging Face, 84 descargas, 0 likes |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | no disponible (d=384, L=2 en la variante CfC+BAOAB citada) | no disponible | no disponible en la información proporcionada | CC-BY-4.0 (según el repositorio de la serie) | Hugging Face, enlazado desde la model card |
| semsimula-fock-parflm-anisogaussian-vtheta | no disponible | no disponible | no disponible en la información proporcionada | CC-BY-4.0 (según la serie) | Hugging Face, enlazado desde la model card |

No se dispone de modelos comparables de propósito general (por ejemplo, transformers de tamaño similar) con datos en la información proporcionada; la comparativa con ellos queda como no disponible.

## Limitaciones y advertencias

- No es un modelo final: los ocho checkpoints tienen 3.000 pasos de entrenamiento y perplejidades de 327 a 393, lo que la propia model card describe como "apenas entrenado" y próximo a la inicialización.
- El diagnóstico de residual geodésico está retirado como evidencia de trayectorias geodésicas: los valores medidos (R entre 1,281 y 3,579) están todos por encima del nulo, y la corrección de 2026-09-26 retira las lecturas de "geometría preferida intrínseca" y de "tasa de contracción".
- El término de reparametrización de la ecuación geodésica se omite y la energía se congela en la capa 0, por lo que la métrica no es fiable en el régimen de un paso por periodo.
- Riesgo de alucinación: alto en términos prácticos, dado el escaso entrenamiento y la perplejidad elevada; no se recomienda su uso en producción para generación de texto.
- Sesgos conocidos: no disponible; el corpus es OpenWebText en inglés, sin filtrado declarado de sesgos.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero la ausencia de evaluación de calidad hace desaconsejable cualquier despliegue productivo.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones de contexto largo.
- No se publican datos de cuantización, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Repositorio del autor con scripts y notas: https://github.com/dimitarpg13/semsimula-paper
- Script de calibración del residual geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas de experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Checkpoint de referencia d=384: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Arquitectura base: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
