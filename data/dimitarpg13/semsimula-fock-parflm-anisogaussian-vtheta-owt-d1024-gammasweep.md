# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep

## Resumen

semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep es un artefacto de investigación publicado por el usuario dimitarpg13 (proyecto semsimula) en Hugging Face. No es un modelo listo para producción, sino un barrido de diagnóstico compuesto por ocho checkpoints de un modelo de lenguaje de arquitectura no-transformer, denominada FockMultiXiPARFLM, entrenados durante 3.000 pasos cada uno sobre OpenWebText con dimensión oculta d=1024 y 16 capas. Cada checkpoint corresponde a un coeficiente de amortiguamiento distinto (gamma entre 0,05 y 0,50), y el propósito declarado es seleccionar el valor de gamma para un entrenamiento completo posterior de 100.000 pasos.

La arquitectura se aparta del transformer: es un modelo de lenguaje conservativo, sin atención, basado en un potencial escalar aprendido V_theta (gaussiana anisótropa con mezcla y precisión de bajo rango) y en mecánica lagrangiana con espacio de Fock. Incorpora canales múltiples xi, V_theta condicionado por profundidad, registros virtuales, un canal inverso y enrutamiento disperso. El autor la presenta como interpretable, con gradiente analítico, inferencia de memoria constante y geometría riemanniana (métrica de Jacobi, geodésicas amortiguadas).

El resultado principal del barrido es que tanto el mínimo de perplejidad como el mínimo del residual geodésico medio caen en gamma = 0,050, con una perplejidad de validación de 244,23. El propio autor advierte en una corrección de septiembre de 2026 que el residual implementado no puede detectar geodésicas en este régimen y que los checkpoints están apenas entrenados, por lo que cualquier lectura geométrica absoluta debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM (modelo de lenguaje conservativo, sin atención, informado por física; potencial escalar anisótropo con regularización de Fock) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio PyTorch, 34,9 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM: en lugar de atención por producto escalar, cada capa se describe como un paso dinámico en un potencial escalar aprendido V_theta, con canales múltiples xi, registros virtuales y un canal inverso que controla el grado de conservatividad. La variante aquí publicada usa un potencial gaussiano anisótropo con mezcla gaussiana y precisión de bajo rango, condicionado por profundidad (V_theta dependiente de la capa) y con regularización de acoplamiento de Fock. El autor etiqueta el diseño como attention-free, non-transformer, de memoria constante en inferencia y con gradiente analítico, lo que permite calcular derivadas del potencial sin autodiferenciación a través de una métrica aprendida.

El entrenamiento se realizó sobre OpenWebText (dataset Skylion007/openwebtext) con d=1024 y L=16, en ocho ejecuciones cortas de 3.000 pasos, una por cada valor de gamma del barrido. No se documentan en la información disponible el número total de tokens procesados, la composición detallada del dataset ni si hubo RLHF o DPO. El autor indica explícitamente que estos checkpoints no constituyen un modelo completamente entrenado y que la geometría medida está próxima a la de la inicialización. El diagnóstico asociado calcula un residual geodésico medio R-barra mediante la ecuación de geodésicas amortiguadas con símbolos de Christoffel y un término de amortiguamiento, sin entrenamiento adicional.

## Capacidades

- Generación de texto autorregresiva en inglés, como tarea declarada en el pipeline text-generation.
- Modelado de lenguaje con potencial escalar aprendido y dinámica lagrangiana, orientado a investigación sobre arquitecturas alternativas al transformer.
- Inferencia de memoria constante según el autor, gracias al esquema sin atención.
- Gradiente analítico del potencial, útil para diagnósticos geométricos y análisis de trayectorias de estados ocultos.
- Enrutamiento disperso y canales múltiples xi como mecanismos internos de cómputo.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigación en arquitecturas sin atención: el artefacto sirve para reproducir el barrido de gamma y estudiar cómo varía la perplejidad con el amortiguamiento en un modelo lagrangiano de 16 capas. Es adecuado porque incluye los ocho checkpoints completos y el código de diagnóstico asociado.
- Análisis de geometría interna: el residual geodésico permite comparar trayectorias de estados ocultos entre checkpoints y comprobar si se acercan a geodésicas de la métrica de Jacobi inducida por su propio potencial, con la cautela de calibración indicada por el autor.
- Estudio de modelos de energía y potenciales escalares: investigadores interesados en energy-based models pueden inspeccionar la parametrización gaussiana anisótropa con precisión de bajo rango y su gradiente analítico.
- Selección de hiperparámetros para entrenamientos mayores: el mínimo de perplejidad en gamma = 0,050 justifica ese valor para la ejecución completa de 100.000 pasos que el autor planea a esta escala.
- Reproducibilidad de experimentos de física informada: el repositorio enlaza scripts de calibración y notas companion, lo que facilita replicar el diagnóstico en otras trayectorias conocidas.
- Docencia y divulgación sobre alternativas al transformer: los checkpoints, aunque poco entrenados, permiten ilustrar el comportamiento de un modelo conservativo frente a uno basado en atención en una tarea de modelado de lenguaje.
- Despliegue en producción o atención al cliente: no recomendado; el propio autor indica que no es un modelo final y la perplejidad de 244,23 refleja un entrenamiento mínimo.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Contexto |
|---|---|---|---|
| OpenWebText (validation) | Perplejidad | 244,23 | gamma = 0,05, mejor de 8 candidatos del barrido de gamma, 3.000 pasos; no verificado y no es un modelo completamente entrenado |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 34,9 GB e incluye ocho checkpoints completos, pero no se detalla el tamaño por checkpoint ni la huella en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, por lo que la ejecución requeriría cargar los pesos con código propio del proyecto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep | FockMultiXiPARFLM, sin atención, conservativo | no disponible | no disponible | PPL 244,23 en OpenWebText (3.000 pasos) | CC-BY-4.0 | Hugging Face, 20 descargas |
| semsimula-fock-parflm-anisogaussian-vtheta (modelo base de la familia) | FockMultiXiPARFLM con potencial gaussiano anisótropo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext (barrido isotrópico d=1024) | FockMultiXiPARFLM con potencial gaussiano isótropo | no disponible | no disponible | no disponible (solo completó 4 de 8 candidatos) | no disponible | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño equivalente porque la información proporcionada no incluye parámetros totales ni resultados de benchmarks adicionales.

## Limitaciones y advertencias

- No es un modelo final: los ocho checkpoints tienen solo 3.000 pasos de entrenamiento y una perplejidad de validación entre 244 y 298, muy lejos de un modelo utilizable.
- El propio autor corrige que el residual geodésico implementado no puede detectar geodésicas en este régimen: mide R-barra entre 1,207 y 2,295, con los ocho checkpoints por encima del nulo, y el ajuste de gamma_geo (0,96-0,98) es un artefacto del diagnóstico, no una propiedad del modelo.
- La lectura de los checkpoints como "geométricamente fieles" está retirada por el autor; solo se sostiene la comparación relativa de dónde cae el mínimo.
- Sesgos conocidos: no documentados, aunque el entrenamiento con OpenWebText (texto web en inglés) implica los sesgos habituales de ese corpus.
- Riesgo de alucinación: alto en la práctica por el escaso entrenamiento; no hay evaluación de fidelidad factual.
- Limitaciones de idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, su uso en producción no está respaldado por el autor.
- Ausencia de datos sobre contexto máximo, cuantizaciones, formato de pesos y requisitos de hardware, lo que dificulta cualquier despliegue reproducible.
- El diagnóstico de calibración enlazado por el autor muestra que la implementación original omitía el término de reparametrización y congelaba E en la capa 0; cualquier reutilización del código debe corregir ambos defectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Modelo base de la familia: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Barrido isotrópico d=1024: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Script de calibración del residual geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas sobre experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
