# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep

## Resumen

semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep es un modelo de lenguaje de investigación desarrollado por dimitarpg13 (proyecto semsimula) que implementa la arquitectura Fock-PARFLM v2.1 con un potencial gaussiano anisotrópico V_theta, regularización de acoplamiento de Fock y un residual geodésico. No es un transformer: carece de bloque de atención y sustituye el mecanismo de self-attention por dinámica de espacio de Fock sobre un potencial escalar aprendido, con gradientes analíticos y geometría riemanniana (métrica de Jacobi). El modelo está escalado a dimensión d=384 y L=16 capas y entrenado sobre OpenWebText.

El repositorio contiene en realidad un barrido de diagnóstico: ocho checkpoints de 3.000 pasos cada uno, uno por cada coeficiente de amortiguamiento gamma en {0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50}. El autor indica explícitamente que no es un modelo totalmente entrenado, sino el barrido empleado para seleccionar gamma de cara a una ejecución posterior de 100.000 pasos a esta escala. El mejor resultado de validación (perplejidad 278,27) corresponde a gamma=0,10, valor en el que también cae el mínimo del residual geodésico.

Su relevancia es metodológica más que de producto: sirve como evidencia empírica de arquitecturas conservativas y energy-based en lenguaje natural y como caso de estudio de diagnóstico geométrico en modelos no transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM: PARFLM de espacio de Fock, sin bloques de atención, con potencial escalar gaussiano anisotrópico V_theta condicionado por profundidad, canales xi múltiples, enrutamiento disperso y residual geodésico riemanniano |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara MoE; el enrutamiento disperso es por canales xi, no por expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio PyTorch, tamaño total 7,4 GB) |

## Arquitectura y entrenamiento

La arquitectura Fock-PARFLM modela la capa como una dinámica conservativa en un espacio de Fock de múltiples canales xi. Cada capa aplica un potencial escalar aprendido V_theta (gaussiano anisotrópico, de precisión de bajo rango y acotado) del que se obtiene el gradiente de forma analítica, sin autodiff a través de una métrica aprendida. La regularización de Fock controla el número de ocupación de los registros virtuales, y un canal inverso con amortiguamiento gamma regula la conservatividad. El modelo incluye además enrutamiento disperso por canales y un residual geodésico calculado con la métrica de Jacobi inducida por el propio potencial, lo que permite medir de forma cerrada cuán cerca está la trayectoria de estados ocultos de una geodésica riemanniana.

El entrenamiento se realizó sobre OpenWebText (Skylion007/openwebtext) en d=384 y L=16 capas. Cada checkpoint del barrido se entrenó 3.000 pasos, con una perplejidad de validación en el rango 244–632. El autor corrige explícitamente que el residual geodésico implementado no puede detectar una geodésica en este régimen (omite el término de reparametrización y congela E en la capa 0, y la métrica leída está en 0,671–1,540, con 4 de 8 checkpoints por debajo del valor nulo). El autor retira igualmente la lectura de un "gamma_geo intrínsecamente preferido". Para contraste, un Fock-PARFLM conservativo entrenado con el integrador CfC+BAOAB (sin canal inverso, 32.500 pasos) alcanza una desviación geodésica de 0,0003. No se documentan RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline text-generation).
- Modelado de lenguaje con arquitectura energy-based / conservativa; no dispone de bloques de atención.
- Capacidades de razonamiento y matemáticas: no disponible (no se reportan evaluaciones).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés (idioma declarado: en).
- Capacidades especiales: potencial escalar interpretable, gradientes analíticos, registros virtuales, canal inverso y residual geodésico riemanniano con métrica de Jacobi; modo de pensamiento (etiquetas think) no disponible.

## Casos de uso

- Investigación académica sobre arquitecturas non-transformer y energy-based: el modelo permite comparar la dinámica de un potencial escalar aprendido frente a la atención estándar; su licencia CC-BY-4.0 y su código PyTorch abierto facilitan la reproducción.
- Estudios de diagnóstico geométrico en modelos de lenguaje: el residual geodésico con métrica de Jacobi inducida por V_theta y el barrido de gamma sirven como caso de estudio para medir proximidad a geodésicas; el propio autor documenta las limitaciones del diagnóstico.
- Experimentos de regularización por espacio de Fock: el modelo ofrece un marco reproducible para evaluar el efecto de la ocupación de canales xi y del enrutamiento disperso sobre la perplejidad en OpenWebText.
- Análisis de dinámica y amortiguamiento: los ocho checkpoints permiten estudiar el efecto de gamma en la estabilidad de la trayectoria de estados ocultos sin entrenar nuevos modelos.
- Benchmarking metodológico de métricas riemannianas: adecuado para calibrar sesgos de diagnósticos (como el desplazamiento de gamma_geo) frente a trayectorias geodésicas conocidas.
- Baseline para futuras escalas del proyecto semsimula: el checkpoint gamma=0,10 con PPL 278,27 sirve como punto de partida para la ejecución completa de 100.000 pasos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados; perplejidad de validación sobre OpenWebText):

| Modelo | Perplejidad (validación, OpenWebText) | Notas |
|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep (gamma=0,10) | 278,27 | Mejor de 8 candidatos del barrido gamma, 3.000 pasos, no es un modelo totalmente entrenado |
| Resto de checkpoints del barrido gamma | 244–632 | 3.000 pasos, según nota de modelo del autor |
| Fock-PARFLM conservativo CfC+BAOAB (d=384, L=2, 32.500 pasos) | no disponible | No se reporta perplejidad; se cita desviación geodésica de 0,0003 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio PyTorch ocupa 7,4 GB incluyendo los 8 checkpoints; el tamaño por checkpoint no se declara).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: PyTorch (library_name: pytorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | Fock-PARFLM sin atención, d=384, L=16 | no disponible | no disponible | CC-BY-4.0 | Hugging Face (pytorch) |
| semsimula-fock-parflm-anisogaussian-vtheta (proyecto previo) | Fock-PARFLM con potencial gaussiano anisotrópico | no disponible | no disponible | no disponible | Hugging Face |
| Fock-PARFLM conservativo CfC+BAOAB (d=384, L=2) | Fock-PARFLM conservativo sin canal inverso | no disponible | no disponible | no disponible | Documentado en repositorio semsimula-paper |

No se identifican alternativas externas comparables con arquitectura Fock-PARFLM o energy-based en la información disponible; los modelos de la misma categoría (transformers open-weight en inglés) no se comparan aquí por no disponer de datos en la búsqueda.

## Limitaciones y advertencias

- No es un modelo totalmente entrenado: solo 3.000 pasos por checkpoint, con perplejidad en el rango 244–632; la geometría medida está cerca de la inicialización.
- El residual geodésico implementado no detecta geodésicas en este régimen: la métrica leída está entre 0,671 y 1,540, sin separación del valor nulo; el autor retira la lectura de un gamma_geo intrínsecamente preferido (artefacto del diagnóstico).
- El diagnóstico omite el término de reparametrización (nabla V · x_dot)/(E - V) y congela E en la capa 0.
- Sesgos conocidos: no disponible (modelo entrenado solo sobre OpenWebText en inglés, con dataset web que el autor no filtra; no se reporta evaluación de sesgos).
- Riesgo de alucinación: no disponible; con perplejidad 278,27 y entrenamiento muy corto, la fiabilidad de generación es limitada.
- Idiomas: únicamente inglés.
- Restricciones de licencia: CC-BY-4.0 (permite uso comercial con atribución; no se documentan condiciones adicionales).
- Caveat de producción: el repositorio contiene ocho checkpoints de diagnóstico, no un modelo listo para servir; no se documentan cuantizaciones ni opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Modelo previo (arquitectura base): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Repositorio del paper / cuadernos: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas de experimentos geodésicos CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: dataset:Skylion007/openwebtext
