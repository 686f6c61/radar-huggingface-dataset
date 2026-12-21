# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep` es un repositorio de investigación publicado por el usuario `dimitarpg13` que contiene ocho checkpoints de un modelo de lenguaje no-transformer, de arquitectura Fock-PARFLM (Potential-Aware Residual Field Language Model) con potencial gaussiano anisotrópico dependiente de la profundidad (`V_theta`) y regularización de acoplamiento de Fock. El modelo se escala a dimensión oculta d=768 y 16 capas, y se entrena sobre OpenWebText en inglés.

No se trata de un modelo final entrenado, sino de un barrido diagnóstico de 3.000 pasos por candidato sobre el coeficiente de amortiguamiento gamma (valores 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40 y 0.50), cuyo objetivo es seleccionar el gamma para un entrenamiento completo posterior de 100.000 pasos. Su relevancia es metodológica: explora modelos de lenguaje conservativos basados en mecánica lagrangiana, sin atención, con memoria constante en inferencia e interpretabilidad mediante potenciales escalares.

La model card incluye una corrección explícita (fechada el 2026-09-26) que retira la interpretación de los resultados como evidencia de trayectorias geodésicas: el residual geodésico medido (`R` entre 1,281 y 3,579) está por encima del valor nulo en los ocho checkpoints, por lo que las trayectorias no son geodésicas de la métrica inducida por su propio potencial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no-transformer, attention-free, energy-based, physics-informed); potencial gaussiano anisotrópico dependiente de la profundidad con regularización de Fock |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE; se menciona enrutamiento disperso como etiqueta) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería declarada: `pytorch`); formatos concretos de fichero no disponibles |

Datos adicionales del repositorio: dimensión oculta d=768, 16 capas (L=16), tamaño del repo 21,6 GB, 48 descargas, 0 likes, creado el 2026-08-18 y actualizado el 2026-12-19.

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo basado en un potencial escalar `V_theta` con forma de gaussiana anisotrópica condicionada por la profundidad, con precisión de bajo rango y gradiente analítico. Incorpora un espacio de Fock con canales múltiples (`multi-channel-xi`), registros virtuales (`virtual-registers`), canal inverso (`reverse-channel`) y control de conservatividad. La inferencia es de memoria constante al prescindir de mecanismo de atención. Las etiquetas también mencionan geometría riemanniana, geodésicas riemannianas, residual geodésico y métrica de Jacobi como marcos de análisis, aunque la corrección de la model card aclara que el diagnóstico geodésico implementado no detecta geodésicas en este régimen.

El entrenamiento se realiza sobre el split de validación de OpenWebText (`Skylion007/openwebtext`), en inglés. Cada uno de los ocho checkpoints corresponde a 3.000 pasos de entrenamiento, lo que la propia model card califica de "apenas entrenado" (PPL entre 327 y 393). El barrido compara ocho valores de gamma y evalúa cada checkpoint con perplejidad y con el residual geodésico amortiguado `R(gamma)`, un diagnóstico en forma cerrada que no requiere entrenamiento adicional. El resultado principal declarado es que tanto el mínimo de perplejidad como el mínimo de `R` caen en gamma = 0.050, un óptimo de frontera (el menor candidato probado), a diferencia del mínimo interior observado en el barrido equivalente a d=384.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Modelo de lenguaje de tipo energy-based con potencial escalar interpretable.
- Inferencia con memoria constante (sin atención), según las etiquetas del repositorio.
- Gradiente analítico del potencial y precisión de bajo rango (low-rank precision).
- Enrutamiento disperso (`sparse-routing`) y registros virtuales.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el repositorio sirve como material reproducible para estudiar modelos conservativos basados en potenciales escalares y comparar su comportamiento frente a transformers de tamaño similar.
- Selección de hiperparámetros de amortiguamiento: los ocho checkpoints permiten reproducir el barrido de gamma y verificar que el mínimo de perplejidad y el del residual geodésico coinciden en gamma = 0.050.
- Estudio de interpretabilidad física: al exponer un potencial `V_theta` con gradiente analítico, el modelo facilita analizar la dinámica de los estados ocultos como trayectorias en un espacio con métrica de Jacobi.
- Validación de diagnósticos geométricos: el repositorio incluye la calibración del residual geodésico frente a una trayectoria geodésica amortiguada conocida, útil para depurar métricas de fidelidad geométrica en modelos de lenguaje.
- Experimentos de eficiencia en inferencia: la ausencia de atención y la memoria constante permiten estudiar el coste de inferencia en secuencias largas sin caché KV.
- Reproducción académica de resultados negativos: la corrección documentada (residual por encima del nulo en los ocho checkpoints) es un caso de estudio sobre cómo retirar afirmaciones no soportadas por los datos.
- No se recomienda su uso en producción para generación de texto de calidad: los checkpoints están entrenados solo 3.000 pasos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor | Notas |
|---|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad | 326,97 | gamma=0.05, mejor de 8 candidatos del barrido de gamma, barrido corto de 3.000 pasos; no es un modelo totalmente entrenado |

Rango de perplejidad declarado en el texto de la model card para los ocho checkpoints: 327–393. Residual geodésico `R` medido: entre 1,281 y 3,579, con 0 de 8 checkpoints por debajo del valor nulo. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 21,6 GB e incluye ocho checkpoints completos, por lo que el tamaño por checkpoint no se puede derivar con precisión de la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La librería declarada es PyTorch, por lo que el despliegue requeriría cargar los pesos con código propio del autor.
- Latencia y throughput: no disponibles. La arquitectura declara memoria constante en inferencia al no usar atención, pero no se aportan mediciones.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia interna del propio autor, existe un barrido equivalente a menor escala:

| Modelo | Dimensión / capas | Pasos | Perplejidad | Licencia |
|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep | d=768, L=16 | 3.000 | 326,97 (mejor gamma=0.05) | CC-BY-4.0 |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | d=384 | no disponible | no disponible (mínimo interior de gamma) | no disponible |
| Fock-PARFLM conservativo con integrador CfC+BAOAB | d=384, L=2 | 32.500 | no disponible (deflexión geodésica 0,0003) | no disponible |

## Limitaciones y advertencias

- Los checkpoints están entrenados solo 3.000 pasos (PPL 327–393): la geometría medida está cerca de la de la inicialización y el modelo no es apto para generación de texto de calidad.
- La corrección del 2026-09-26 retira la lectura de los resultados como demostración de trayectorias geodésicas: el residual `R` (1,281–3,579) está por encima del nulo en los ocho checkpoints y añadir los términos de Christoffel y amortiguamiento no mejora frente a ignorarlos.
- El diagnóstico geodésico tiene dos defectos reconocidos: omite el término de reparametrización de la ecuación geodésica y congela la energía `E` en la capa 0; el valor `gamma_geo` ajustado (0,96–0,98) es un artefacto del diagnóstico, no una propiedad del modelo.
- La afirmación de "geometría preferida intrínseca" queda retirada por el propio autor.
- Solo se declara inglés; no hay datos de rendimiento multilingüe.
- Riesgo de alucinación: no evaluado; al ser un modelo apenas entrenado, la generación libre no es fiable.
- Sesgos: no documentados, pero el entrenamiento usa únicamente OpenWebText, con los sesgos propios de ese corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el estado de investigación del modelo desaconseja su despliegue en producción.
- El repositorio pesa 21,6 GB al incluir los ocho checkpoints completos, lo que condiciona el almacenamiento y la descarga.
- No hay información sobre cuantización, contexto máximo ni formatos de pesos estándar (GGUF, safetensors), lo que complica la integración con herramientas habituales.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Modelo base de la arquitectura (d=384): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Barrido de gamma a d=384: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Script de calibración del residual geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas de experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
