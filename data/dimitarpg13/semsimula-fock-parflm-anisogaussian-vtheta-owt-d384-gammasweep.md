# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep

## Resumen

Fock-PARFLM v2.1 Anisotropic Gaussian V_theta es un modelo de lenguaje experimental desarrollado por el usuario independiente dimitarpg13 dentro del proyecto de investigación semsimula. Se trata de una arquitectura no transformer y sin atención, basada en mecánica lagrangiana y potenciales escalares aprendidos, que modela la generación de texto como la evolución de un sistema dinámico conservativo en un espacio de Fock con registros virtuales. El repositorio publicado no contiene un modelo final entrenado, sino un barrido de diagnóstico de ocho checkpoints cortos (3.000 pasos cada uno) sobre OpenWebText, con dimensión d=384 y L=16, destinado a seleccionar el coeficiente de amortiguamiento gamma de un entrenamiento posterior de 100.000 pasos.

La relevancia del artefacto es fundamentalmente metodológica: explora si la perplejidad óptima de un modelo de lenguaje coincide con el punto en el que su trayectoria de estados ocultos se aproxima más a una geodésica de la métrica de Jacobi inducida por su propio potencial aprendido. El autor publica una corrección explícita (26 de septiembre de 2026) en la que reconoce que el residuo geodésico tal como está implementado no puede detectar una geodésica en este régimen, por lo que la lectura fuerte del resultado queda retirada y solo se sostiene el ranking relativo entre checkpoints.

El modelo es de uso exclusivamente investigador: los checkpoints están escasamente entrenados (perplejidad entre 244 y 632 en el barrido), el idioma es únicamente inglés y la licencia CC-BY-4.0 permite uso comercial con atribución, aunque la calidad del artefacto no lo hace apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM: no transformer, sin atención, modelo de lenguaje conservativo con potencial escalar anisótropo gaussiano dependiente de profundidad y regularización de acoplamiento de Fock |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch nativo) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoints nativos, librería pytorch); no se publican safetensors ni GGUF |

Otros datos relevantes: dimensión del modelo d=384, 16 capas (L=16), ocho checkpoints correspondientes a gamma en {0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50}, cada uno entrenado 3.000 pasos sobre OpenWebText. Tamaño del repositorio: 7,4 GB.

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque transformer por una dinámica de segundo orden inspirada en mecánica lagrangiana: cada capa aplica un paso de integración sobre un potencial escalar V_theta aprendido, con un potencial gaussiano anisótropo de precisión de bajo rango, acotado y con gradiente analítico. El modelo incorpora canales múltiples xi, un canal inverso que relaja la conservatividad estricta, enrutamiento disperso y registros virtuales propios del formalismo de espacio de Fock. La inferencia se describe como de memoria constante, sin caché KV al no existir atención. El diagnóstico de residuo geodésico se calcula en forma cerrada sobre la métrica de Jacobi inducida por V_theta, sin autodiferenciación a través de una métrica aprendida.

El entrenamiento se realizó sobre el split de OpenWebText con d=384 y L=16, pero solo durante 3.000 pasos por checkpoint, lo que el propio autor califica de modelo apenas entrenado. No se documentan en la información disponible el número total de tokens procesados, la composición del dataset más allá de OpenWebText, ni fases de RLHF o DPO. El autor señala como contraste un Fock-PARFLM plenamente conservativo entrenado con el integrador CfC+BAOAB (sin canal inverso, d=384, L=2, 32.500 pasos) cuyo paso de capa sí constituye un paso geodésico amortiguado seguido de LayerNorm, con una deflexión de 0,0003.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad limitada por el escaso entrenamiento de los checkpoints.
- Modelado de lenguaje con potencial escalar interpretable: el gradiente del potencial es analítico y acotado, lo que permite inspeccionar la dinámica interna.
- Diagnóstico geométrico integrado: cálculo del residuo geodésico amortiguado R barra por checkpoint, como herramienta de análisis y no como capacidad generativa.
- Barrido de hiperparámetros publicado: ocho checkpoints completos que permiten reproducir la comparación entre perplejidad y geometría.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: únicamente inglés.
- Inferencia sin atención, lo que implica memoria constante respecto a la longitud de secuencia según la model card, si bien no se aportan medidas.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el repositorio sirve como base reproducible para estudiar dinámicas lagrangianas en modelado de lenguaje, comparando ocho configuraciones de amortiguamiento con el mismo presupuesto de pasos.
- Estudio de interpretabilidad física: al disponer de un potencial escalar con gradiente analítico, se puede analizar qué regiones del espacio de estados ocultos generan mayor aceleración y correlacionarlo con fenómenos lingüísticos.
- Validación de diagnósticos geométricos: el propio autor incluye un script de calibración sobre una trayectoria geodésica conocida, útil para quien quiera verificar o corregir métricas de residuo en modelos dinámicos.
- Reproducción de barridos de hiperparámetros en modelos de lenguaje pequeños: los ocho checkpoints permiten estudiar la relación entre perplejidad y propiedades dinámicas sin coste de entrenamiento completo.
- Docencia y divulgación sobre mecánica lagrangiana aplicada a aprendizaje automático: la arquitectura y las notas companion del repositorio sirven como material didáctico avanzado.
- Punto de partida para un entrenamiento completo: el barrido selecciona gamma=0.100 como candidato para la ejecución de 100.000 pasos a d=384, que sería el artefacto utilizable en experimentación posterior.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Contexto |
|---|---|---|---|
| OpenWebText (validation) | Perplejidad | 278,27 | gamma=0.10, mejor de 8 candidatos del barrido, 3.000 pasos, no verificado |
| OpenWebText (validation) | Rango de perplejidad del barrido | 244–632 | Ocho checkpoints de 3.000 pasos |
| Diagnóstico geodésico | Residuo R barra | 0,671–1,540 | Cuatro de ocho checkpoints por debajo del nulo; mínimo en gamma=0.100 |

El autor advierte que estos resultados no constituyen un benchmark de calidad de modelo: los checkpoints están apenas entrenados y la perplejidad de 278,27 corresponde al mejor punto de un barrido corto, no a un modelo convergido. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 7,4 GB y contiene ocho checkpoints, por lo que cada checkpoint individual sería del orden de menos de 1 GB en precisión nativa, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible. Al ser un modelo de investigación en PyTorch sin kernels optimizados, se espera que funcione en cualquier GPU con suficiente memoria para el checkpoint, pero no hay cifras publicadas.
- Cabe en GPU de consumo: probablemente sí para un checkpoint individual, dado el tamaño del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: al no publicarse pesos en GGUF ni safetensors, no hay soporte directo en llama.cpp, Ollama, vLLM ni TGI. El despliegue requiere cargar los checkpoints PyTorch con el código del proyecto semsimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fock-PARFLM v2.1 Anisotropic Gaussian V_theta (este) | no disponible (d=384, L=16) | no disponible | Lagrangiano, sin atención, potencial escalar | CC-BY-4.0 | Hugging Face, 8 checkpoints de 3.000 pasos |
| Fock-PARFLM conservativo CfC+BAOAB (mismo autor) | no disponible (d=384, L=2) | no disponible | Lagrangiano plenamente conservativo, sin canal inverso | no disponible en la información | Referenciado en notas companion del repositorio semsimula-paper |
| Transformers pequeños tipo GPT-2 (referencia de categoría) | 124M–355M | 1.024 tokens | Transformer decoder con atención | MIT / Apache-2.0 según variante | Amplia, con GGUF y soporte en llama.cpp |

La comparación con modelos de la misma categoría (arquitecturas no transformer de investigación) no está disponible en la información proporcionada, ya que no se citan alternativas directas con resultados comparables.

## Limitaciones y advertencias

- No es un modelo final: los ocho checkpoints tienen 3.000 pasos de entrenamiento y perplejidades entre 244 y 632, lejos de un modelo utilizable.
- El autor retira explícitamente la lectura fuerte del diagnóstico geodésico: el residuo implementado no puede detectar una geodésica en este régimen por dos defectos (omisión del término de reparametrización y congelación de E en la capa 0).
- El valor gamma_geo ajustado (0,96–0,98) es un artefacto del diagnóstico, no una propiedad del modelo, según la corrección del 26 de septiembre de 2026.
- Solo inglés: no hay capacidades multilingües documentadas.
- Riesgo de alucinación elevado por el escaso entrenamiento y la ausencia de fases de alineación documentadas.
- Sesgos: no documentados, pero OpenWebText arrastra los sesgos del corpus de Reddit del que procede.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la calidad del artefacto lo desaconseja para producción.
- Sin soporte en ecosistemas estándar de inferencia (llama.cpp, vLLM, TGI), lo que complica el despliegue.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con secuencias largas.
- El repositorio incluye advertencias del propio autor sobre la validez de las conclusiones geométricas; cualquier uso debe leer la corrección antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Arquitectura base (Anisotropic Gaussian V_theta): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Repositorio del proyecto semsimula-paper: https://github.com/dimitarpg13/semsimula-paper
- Script de calibración del residuo geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas sobre experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
