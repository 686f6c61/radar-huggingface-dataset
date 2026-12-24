# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep` es un repositorio de investigación publicado por el usuario `dimitarpg13` que contiene ocho checkpoints cortos (3.000 pasos cada uno) de un modelo de lenguaje no transformer, basado en la familia Fock-PARFLM v2.1 con un potencial escalar gaussiano anisotrópico condicionado por profundidad (\(V_\theta\)) y regularización de acoplamiento de Fock. El objetivo no es ofrecer un modelo listo para producción, sino barrer el coeficiente de amortiguamiento \(\gamma \in \{0{,}05, 0{,}10, 0{,}15, 0{,}20, 0{,}25, 0{,}30, 0{,}40, 0{,}50\}\) para elegir el valor con el que después se lanzaría un entrenamiento completo de 100.000 pasos a escala d=1024, L=16.

La arquitectura prescinde por completo de bloques de atención: cada capa se interpreta como un paso de dinámica lagrangiana amortiguada en un potencial escalar acotado, con gradientes analíticos y geometría riemanniana (métrica de Jacobi) definida por el propio potencial aprendido. Los pesos se entrenan sobre OpenWebText en inglés. El resultado principal declarado por el autor es que tanto el mínimo de perplejidad como el mínimo del residuo geodésico \(\bar{R}\) caen en \(\gamma = 0{,}050\), el candidato más pequeño probado.

Su relevancia actual es metodológica: documenta de forma inusualmente honesta los límites de sus propios diagnósticos. Una corrección de septiembre de 2026 retira la lectura de que las trayectorias sean geodésicas y califica los checkpoints como apenas entrenados (perplejidad 244–298), lo que convierte el repositorio en un caso de estudio sobre evaluación rigurosa de arquitecturas alternativas al transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1 (no transformer, sin bloque de atención); potencial escalar gaussiano anisotrópico \(V_\theta\) condicionado por profundidad, con mezcla gaussiana de baja precisión y regularización de Fock |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (dispensa de ruteo disperso en las etiquetas, sin cifra declarada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, `library_name`), sin detalles de serialización declarados; tamaño del repositorio 34,9 GB |
| Dimensión del modelo | d=1024, L=16 capas |
| Entrenamiento | 3.000 pasos por checkpoint (8 candidatos de \(\gamma\)) sobre OpenWebText |
| Biblioteca | PyTorch |

## Arquitectura y entrenamiento

El modelo pertenece a la línea PARFLM (*Physics-Informed, Conservative Language Model*) del mismo autor. En lugar de auto-atención y capas feed-forward convencionales, cada capa se formula como una actualización de estado gobernada por un potencial escalar \(V_\theta\) acotado, con gradientes analíticos en vez de autodiferenciación, y un coeficiente de amortiguamiento \(\gamma\) que controla la disipación de la dinámica. La versión usada aquí es la variante gaussiana anisotrópica condicionada por profundidad, con canales múltiples de acoplamiento (\(\xi\)), registros virtuales, canal inverso y ruteo disperso. Las etiquetas del repositorio mencionan además geometría riemanniana, geodésicas y métrica de Jacobi como marco de análisis.

El entrenamiento se limita a 3.000 pasos por checkpoint, lo que el autor describe explícitamente como un barrido diagnóstico y no como un modelo final. Los ocho candidatos de \(\gamma\) se puntuaron con perplejidad en validación de OpenWebText y con un residuo geodésico amortiguado \(\bar{R}(\gamma)\), un diagnóstico de forma cerrada que mide cuánto se parece la trayectoria interna de estados ocultos de cada modelo a una geodésica de la métrica definida por su propio potencial. El autor indica que ambos mínimos coinciden en \(\gamma = 0{,}050\), pero advierte de que el residuo, tal como está implementado, no puede detectar geodésicas en este régimen: omite el término de reparametrización y congela la energía \(E\) en la capa 0.

## Capacidades

- Generación de texto en inglés con un pipeline declarado como `text-generation`.
- Razonamiento estadístico sobre secuencias mediante dinámica conservativa en un potencial escalar, en lugar de atención.
- Potencial acotado con gradiente analítico, lo que hace la dinámica tractable sin autodiferenciación durante la inferencia.
- Ruteo disperso y registros virtuales, que el autor asocia a una mayor interpretabilidad interna.
- Canal inverso y control explícito de la conservatividad (el barrido de \(\gamma\) ajusta la disipación).
- Capacidad de análisis geométrico: cada checkpoint lleva asociado un residuo geodésico \(\bar{R}\) calculable de forma cerrada.
- No consta soporte de *tool calling*, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: comparar el efecto del amortiguamiento \(\gamma\) sobre perplejidad y sobre la geometría interna del modelo, usando los ocho checkpoints ya entrenados.
- Validación de diagnósticos geométricos: reproducir el cálculo de \(\bar{R}\) y calibrarlo contra trayectorias geodésicas conocidas, tal como hace el script `geodesic_residual_calibration.py`.
- Selección de hiperparámetro para un entrenamiento a gran escala: el barrido sirve para fijar \(\gamma\) antes de lanzar un entrenamiento completo de 100.000 pasos a d=1024, L=16.
- Estudio de la convergencia temprana: con solo 3.000 pasos, los checkpoints son útiles para analizar la geometría en la inicialización y en las primeras fases del entrenamiento.
- Benchmark de interpretabilidad: los registros virtuales y el ruteo disperso permiten inspeccionar qué componentes del potencial se activan por token y compararlos con un baseline atendional.
- Reproducción académica y docencia: el repositorio incluye los ocho checkpoints completos e *issues* abiertos de reproducibilidad, lo que permite reentrenar el barrido desde cero.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) en el `model-index`. Se trata de un barrido de 8 candidatos de \(\gamma\) con 3.000 pasos, no de un modelo entrenado completamente.

| Modelo / checkpoint | Conjunto | Métrica | Valor |
|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep (\(\gamma=0{,}05\), mejor de 8) | OpenWebText (validation) | Perplejidad | 244,23 |
| Rango de los 8 checkpoints | OpenWebText (validation) | Perplejidad | 244–298 |
| Residuo geodésico \(\bar{R}\) del sweep | — | \(\bar{R}\) | 1,207–2,295 (0 de 8 por debajo del nulo) |
| Referencia contrastada por el autor: Fock-PARFLM conservativo con integrador CfC+BAOAB (d=384, L=2, 32.500 pasos) | OpenWebText | Deflexión geodésica | 0,0003 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 34,9 GB e incluye los ocho checkpoints completos, por lo que el tamaño de un único checkpoint no viene desglosado.
- GPU recomendadas: no disponibles. No hay datos de latencia, throughput ni perfil de memoria en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la biblioteca declarada es PyTorch, por lo que la vía natural es código Python propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al no usar bloques de atención estándar, es esperable que estas herramientas de servicio no funcionen sin adaptación, pero es una inferencia no confirmada en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión / capas | Entrenamiento | Perplejidad (OpenWebText val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep | PARFLM con \(V_\theta\) gaussiano anisotrópico | d=1024, L=16 | 3.000 pasos (8 candidatos de \(\gamma\)) | 244,23 (mejor, no verificado) | CC-BY-4.0 | Hugging Face (55 descargas) |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext (misma familia, gaussiano isotrópico) | PARFLM con \(V_\theta\) condicionado por profundidad | d=1024 | solo 4 de 8 candidatos completados | no disponible | no disponible en la información | Hugging Face |
| semsimula-fock-parflm-anisogaussian-vtheta | PARFLM con \(V_\theta\) gaussiano anisotrópico y regularización de Fock | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Fock-PARFLM conservativo con integrador CfC+BAOAB | PARFLM sin canal inverso | d=384, L=2 | 32.500 pasos | no disponible | no disponible en la información | Notas y scripts en el repositorio `semsimula-paper` |

## Limitaciones y advertencias

- No es un modelo final: cada checkpoint tiene solo 3.000 pasos de entrenamiento y perplejidades de 244–298, muy lejos de un uso práctico en producción.
- El autor retira explícitamente (corrección de 2026-09-26) la interpretación de que las trayectorias medidas sean geodésicas: el residuo \(\bar{R}\), tal como está codificado, no puede detectar geodésicas en este régimen y arroja 1,207–2,295, por encima del nulo en todos los checkpoints.
- El diagnóstico \(\bar{R}\) omite el término de reparametrización del cálculo geodésico y congela \(E\) en la capa 0; el \(\gamma_{\text{geo}}\) que se ajusta (0,96–0,98) es un artefacto del diagnóstico, no una propiedad del modelo.
- El mínimo de perplejidad y el mínimo de \(\bar{R}\) coinciden en \(\gamma = 0{,}050\), pero eso es un resultado de ranking, no una certificación geométrica.
- El modelo solo está declarado para inglés; no hay soporte multilingüe documentado.
- No hay documentación sobre sesgos, alucinación, cuantización ni despliegue en servidores estándar.
- Licencia CC-BY-4.0: permite uso comercial y obras derivadas con atribución, pero al ser material de investigación sin orientación de seguridad no debe usarse como servicio al cliente sin evaluación y filtros adicionales.
- El repositorio pesa 34,9 GB por contener los ocho checkpoints, un coste de almacenamiento considerable para un barrido diagnóstico.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Repositorio de la serie (variante gaussiana anisotrópica \(V_\theta\)): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Repositorio del barrido gaussiano isotrópico en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Script de calibración del residuo geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas sobre experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset de entrenamiento: https://huggingface.co/datasets/Skylion007/openwebtext
