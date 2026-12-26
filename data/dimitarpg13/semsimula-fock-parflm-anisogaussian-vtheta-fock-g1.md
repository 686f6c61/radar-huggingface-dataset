# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-fock-g1

## Resumen

Fock-G1 es un modelo de lenguaje de investigación de 26,6 millones de parámetros desarrollado por dimitarpg13 dentro del marco Semantic Simulation (SemSimula). Se trata de un PARFLM (potential-assisted reservoir-free language model) alternativo a la arquitectura transformer: no usa bloques de atención, sino un potencial escalar aprendido V_theta con estructura de gaussiana anisotrópica multicanal y regularización de acoplamiento tipo Fock, sobre el que se define una dinámica de gradiente que actualiza los estados ocultos capa a capa.

El checkpoint es una ablación de primer orden del modelo ancla de segundo orden (semsimula-fock-parflm-anisogaussian-vtheta): misma arquitectura, mismos datos, misma semilla y mismo presupuesto de entrenamiento, pero con el término de memoria de velocidad (delta = h - h_prev) forzado a cero en todas las capas. El resultado principal es una perplejidad de validación de 8,95 en TinyStories, ligeramente mejor que el ancla (9,04).

Su relevancia es fundamentalmente científica: sirve para estudiar si la dinámica inercial de segundo orden aporta algo real en modelos de lenguaje conservativos pequeños, y si la forma del potencial aprendido cambia al eliminar el término de velocidad. No está validado a escala OpenWebText ni en dominios generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARFLM no transformer (sin bloques de atención): potencial escalar V_theta gaussiano anisotrópico multicanal con estructura de baja precisión (precisión de rango bajo), condicionado a profundidad, con regularización de acoplamiento Fock; dinámica de flujo de gradiente de primer orden |
| Parametros totales | 26,6 M |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch; el repo no documenta cuantizaciones GGUF u otras) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB) |

## Arquitectura y entrenamiento

Fock-G1 sustituye el bloque de atención por una dinámica conservativa definida sobre un potencial escalar V_theta. El potencial tiene forma analítica de gaussiana anisotrópica multicanal, con precisión de rango bajo, condicionada por profundidad (depth-conditioned) y con múltiples contextos (multi-context), y se le añade un término de regularización de acoplamiento Fock (Fock-G1). El gradiente de V_theta es analítico, lo que permite actualizar los estados ocultos capa a capa mediante un paso de flujo de gradiente puro: h_new = LN(h + beta * f). En el ancla de segundo orden ese paso incluye memoria de velocidad implícita (delta = h - h_prev) con integración de Störmer-Verlet amortiguada; aquí delta se fuerza a cero en todas las capas, de modo que no hay buffer de velocidad ni coeficiente de amortiguamiento en inferencia.

El modelo se entrenó sobre el dataset roneneldan/TinyStories, con registros causales prefijados (prefix_causal_registers=True) desde el paso 0, de modo que no requirió reentrenamiento para evitar fugas causales; la model card indica que las pruebas de perturbación de futuro bit a bit y las comprobaciones de PPL honesta frente a estándar pasan limpiamente durante todo el entrenamiento. Se mantienen constantes la arquitectura, los datos, la semilla, el presupuesto y los hiperparámetros respecto al ancla, cambiando únicamente el orden de la dinámica. No se detallan el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, orientada a historias infantiles del dominio TinyStories.
- Modelo de lenguaje conservativo con potencial escalar interpretable: los estados evolucionan por gradiente de V_theta, lo que permite inspeccionar curvatura, anisotropía de pozos y espaciado de atractores.
- Condicionamiento por profundidad y multi-contexto en el potencial (depth-conditioned, multi-context V_theta).
- Gradiente analítico estructurado, que hace el cálculo diferenciable y trazable capa a capa.
- Enrutamiento disperso (sparse routing) y registros virtuales (virtual registers).
- Conservatividad controlada y capacidad de ablación de orden de dinámica (primer orden frente a segundo orden).
- No documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre dinámica conservativa en modelos de lenguaje: comparar el entrenamiento de primer orden con el de segundo orden manteniendo arquitectura, datos y presupuesto, como hace este checkpoint frente a su ancla.
- Estudio de interpretabilidad del potencial aprendido: analizar el espectro de curvatura, la anisotropía de pozos, la entropía de los pesos de mezcla y la forma del código de profundidad de V_theta.
- Reproducción de experimentos de ablación: al ser idéntico al ancla salvo en el integrador, sirve como control en experimentos controlados de dinámica.
- Validación de proxies de fuga causal: sus comprobaciones de perturbación de futuro bit a bit y de PPL honesta frente a estándar permiten auditar metodologías de evaluación en modelos pequeños.
- Generación de texto en el dominio TinyStories para prototipado de modelos de lenguaje de escala reducida (26,6 M de parámetros, 0,3 GB de repo), desplegables en entornos de laboratorio con recursos muy limitados.
- Docencia y experimentación en arquitecturas no transformer: permite estudiar de forma práctica una alternativa sin bloques de atención basada en mecánica lagrangiana y geometría riemanniana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor | Notas |
|---|---|---|---|---|
| Generación de texto | TinyStories (validation) | Perplejidad | 8,95 | Flujo de gradiente de primer orden, Fock-G1; frente a 9,04 del ancla de segundo orden (diferencia dentro de la banda de ruido pre-registrada de 1,00 PPL con una sola semilla) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26,6 M de parámetros y un repo de 0,3 GB, la inferencia en precisión completa cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en fp32 para pesos).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente; en CPU también es viable.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales.
- Opciones de despliegue: el repo es PyTorch (library_name: pytorch); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL TinyStories (val) | Dinamica | Licencia |
|---|---|---|---|---|---|
| dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta (ancla) | 26,6 M | no disponible | 9,04 | Segundo orden (Störmer-Verlet amortiguado) | CC BY 4.0 |
| dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-fock-g1 (este) | 26,6 M | no disponible | 8,95 | Primer orden (flujo de gradiente) | CC BY 4.0 |

No se dispone de datos de otros modelos comparables de la misma familia o categoría en la información proporcionada; el resto de la comparativa es "no disponible".

## Limitaciones y advertencias

- Entrenado exclusivamente en TinyStories (inglés); su dominio es muy acotado y no está validado a escala OpenWebText ni en texto general.
- Resultado de una sola semilla; la ventaja de 0,09 PPL frente al ancla está dentro de la banda de ruido pre-registrada de 1,00 PPL, por lo que no debe interpretarse como superioridad robusta.
- La model card advierte explícitamente de que la conclusión sobre la dispensabilidad del término inercial es dependiente del corpus y de la escala, y no se generaliza automáticamente a otros datos.
- Riesgo de alucinación no caracterizado fuera de TinyStories; al ser un modelo de 26,6 M de parámetros, la coherencia en texto abierto será limitada.
- Sesgos conocidos: no documentados; al entrenarse en TinyStories, hereda las limitaciones de ese corpus (sintaxis y vocabulario infantiles).
- Licencia CC BY 4.0: permite uso comercial y derivados con atribución; no obstante, no hay validación de calidad en aplicaciones reales.
- No dispone de cuantizaciones documentadas ni de soporte confirmado de despliegue en servidores de inferencia (vLLM, TGI, etc.).
- Longitud de contexto no documentada: no debe asumirse una ventana estándar de varios miles de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-fock-g1
- Modelo ancla (segundo orden): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Framework Semantic Simulation: https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: roneneldan/TinyStories (en Hugging Face)
